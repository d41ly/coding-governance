#!/usr/bin/env python3
"""owner_fixture.py — the owner items' fixture (TOOL-dWellOiledMachine-48 S11).

    python owner_fixture.py [--case <name>] [--plant <break>]   # every case, or one; exit 0 held, 1 a check failed
    python owner_fixture.py --list                              # the case names

Each case builds a scratch world under %TEMP% with a short name: a bare remote and one clone `a` holding the build
`fxOwn` (its README, one spec and a running run-state file), the unattended kit's conf with `RUN_CLAIMS` on and the
case's planted `.governance/policy.toml`, committed and pushed so `policy.py get` reads it at the landed revision;
`run.owner-deadline` planted at 0.0003 hours unless the case says otherwise. It runs as the session `SID` on fleet
tag `a` with a scratch `GOV_NODE_HOME`, its transcript planted under a scratch `CLAUDE_CONFIG_DIR` with a keepalive
fire as its newest turn, so the `owner-question` door reads the owner away (TOOL-dFurnishedOrders-16); holds the build lease, and plants an owner's I17 binding whose transcript is
fresh or stale. A recording channel row is planted at `point.notification-adapters` in a copy of the point registry,
which `owner_items.py`'s POINTS_FILE names for the run, so every push lands in the world's `pushes.txt`. The verbs
run in this process, `owner_items.main`, in the clone; the unattended driver, the policy kit and the roles kit are
the ones `resolve_kit_dir` finds beside the runtime kit, run as subprocesses. Every verb's last line and exit is
printed as `owner-fixture: <case> · <verb> · exit <n> · <line>`, every check as `owner-fixture: ok|FAIL · <case> ·
<check>`, and the run ends `owner-fixture: PASS|FAIL — <n> failed`.

THE PLANTS, each a break the cases it names must catch, red: `silence-always-apply`, a silence table that applies
the recommendation under every value and to every kind (AC1, AC2, AC7); `push-ignores-presence`, a push that reads
the owner away whatever the binding says (AC3); `ask-whole-line`, an `ask` comparing the door's whole line with
`resolve`, so a question the key resolves is raised (TOOL-dFurnishedOrders-16 AC3). A mailbox that reads `project` as `build:project`, one refusing an
answer to an acked or expired question, and a `--mail post` whose deadline is always `flow.wait-ceiling` are breaks
of the unattended driver, staged there by whoever observes this arm (AC12, AC13).

The builds are `fxOwn`, `fxOld`, `fyNew`, `dAdep` and `dBdep`, not the spec's `fx` and `fy`: the slug grammar
refuses a two-letter slug.

WHAT IT DOES NOT CHECK: a real notification adapter, none of which ships; the owner's terminal, which a fixture has
none of, so AC8's proof is observed absent only; and a second node's clock.
"""
from __future__ import annotations

import argparse
import calendar
import contextlib
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import FX_REMOTE  # noqa: E402  the fixtures' one remote name
import launch  # noqa: E402  the kit's inline resolve_kit_dir
import owner_items  # noqa: E402  the verbs under test, run in this process
import session_binding  # noqa: E402  the I17 binding shape

SAY = "owner-fixture"
FX = "fxOwn"
SID, OWNER_SID = "00000000-0000-4000-8000-000000000048", "o48-owner"   # the first a UUID, as the runlog kit reads one
#: The user fleet.toml gives tag `a`, which GOV_NODE names outright.
FLEET_USER = "daily-agent"
#: How long a case waits past a deadline it planted: the stamp is whole seconds, judged strictly after.
PAST_S = 3
#: The owner deadline of a case that decides before it too: 108 s outlast the driver runs between a raise and its
#: early decide on a loaded Windows node, each of which reads the remote (PINNED 2026-12-15).
LONG_HOURS = 0.03
CONF = """MEMORY_ROOT=memory
UNITS_REGION_CUTOFF="2026-08-19"
SPEC_THIN_CUTOFF=""
SPEC_AUDIT_DEFAULT=""
PROMPT_BRIEF_CUTOFF="2099-01-01"
PROMPT_BRIEF_SKELETON_CUTOFF="2099-01-01"
LANDER="echo land"
LANDER_MODE="primary"
BYPASS_BAN="--no-verify"
GATE_CMD="true"
GATE_BOUND="3600"
GATE_WALL="21600"
UNIT_STALL_BOUND="1800"
TASK_STALL_BOUND="5400"
RESUME_STALE_BOUND="5400"
WIRING_CHECK="true"
KEEPALIVE_CREATE="CronCreate"
KEEPALIVE_DELETE="CronDelete"
RUN_CLAIMS="on"
PHASES_EXTRA=""
DOD_EXTRA=""
"""
README = """---
slug: {slug}
opened: 2026-12-15
ids: TOOL-{slug}-1
{parents}---

# {slug}

<!-- gen:build-index -->
**Build status:** OPEN · 1 unit(s)

<!-- gen:build-units -->
| Unit | Status | Rev | Last change |
|---|---|---|---|
| [TOOL-{slug}-1 — the unit](spec/2026-12-15-spec-TOOL-{slug}-1.md) | OPEN | rev-1 | 2026-12-15 |
<!-- /gen:build-units -->
<!-- /gen:build-index -->
{edges}"""
SPEC = "# TOOL-{slug}-1 — the fixture's unit\n\n**Status:** OPEN · rev-1 · 2026-12-15 · node a · Tier-1\n"
RUN_STATE = ("# {slug} - run state\n\n## Run facts\nphase: RUNNING\nmode: slug\nlease-utc: 2026-12-15T00:00:00Z\n"
             "host: none\npid: absent\nsession: " + SID + "\nkeepalive: absent\n")
RECORDER = "import sys\nopen(sys.argv[1], 'a', encoding='utf-8').write(sys.stdin.read() + '\\n<<pushed>>\\n')\n"


def render_policy(**keys):
    """A policy file of dotted keys, the run.owner-deadline at 0.0003 hours unless a key says otherwise."""
    keys.setdefault("run.owner-deadline", 0.0003)
    lines = []
    for k, v in keys.items():
        lines.append(f'{k} = {v!r}'.replace("'", '"') if isinstance(v, str) else f"{k} = {v}")
    return "\n".join(lines) + "\n"


class World:
    """One scratch world: `top` holding `origin.git`, the clone `a`, the recorder and its `pushes.txt`."""

    def __init__(self, case, policy, builds=(FX,), parents=None, present=False, channel=True):
        self.case = case
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="o48-", dir=os.environ.get("TEMP") or None)).absolute()
        self.origin, self.clone = self.top / "origin.git", self.top / "a"
        self.pushes = self.top / "pushes.txt"
        self.saved_env = dict(os.environ)
        self.saved_points = owner_items.POINTS_FILE
        for k in [k for k in os.environ if k.startswith("GIT_") or k in ("GOV_DOOR_VERB", "GOV_SESSION_KIND",
                                                                         "GOV_ACT")]:
            del os.environ[k]
        os.environ.update(CLAUDE_CODE_SESSION_ID=SID, GOV_NODE="a", GOV_RUNLOG="0", USERNAME=FLEET_USER,
                          USER=FLEET_USER, GOV_NODE_HOME=str(self.top / "node-home"), PYTHONIOENCODING="utf-8",
                          CLAUDE_CONFIG_DIR=str(self.top / "claude"))
        self.write_turns("wake")
        files = {".unattended.conf": CONF, ".memory-tree.conf": 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\n'
                 'FAMILIES="tooling:TOOL"\n', ".governance/policy.toml": policy}
        children = {}
        for slug, parent in (parents or {}).items():
            children.setdefault(parent, []).append(slug)
        for slug in builds:
            edges = ""
            if children.get(slug):
                gen = launch.resolve_kit_dir("memory-tree", "gen_build_index.py", HERE)
                sys.path.insert(0, str(gen))
                from gen_build_index import render_edges  # noqa: PLC0415  the memory-tree kit's renderer, as plants use
                edges = "\n" + render_edges({"parents": [], "children": sorted(children[slug]), "relations": [],
                                             "relation_types": []}) + "\n"
            par = f"parents: {(parents or {})[slug]}\n" if slug in (parents or {}) else ""
            files[f"memory/builds/{slug}/README.md"] = README.format(slug=slug, parents=par, edges=edges)
            files[f"memory/builds/{slug}/spec/2026-12-15-spec-TOOL-{slug}-1.md"] = SPEC.format(slug=slug)
            files[f"memory/builds/{slug}/RUN.md"] = RUN_STATE.format(slug=slug)
        self.run_git(self.top, "init", "-q", "--bare", "-b", "main", str(self.origin))
        self.run_git(self.top, "init", "-q", "-b", "main", str(self.clone))
        for rel, text in files.items():
            path = self.clone / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(text.encode("utf-8"))
        (self.top / "no-hooks").mkdir()
        for k, v in (("user.email", "fx@owner.test"), ("user.name", "owner fixture"), ("core.autocrlf", "false"),
                     ("core.hooksPath", str(self.top / "no-hooks"))):
            self.run_git(self.clone, "config", k, v)
        self.run_git(self.clone, "add", "-A")
        self.run_git(self.clone, "commit", "-q", "--no-verify", "-m", "the owner fixture's base")
        self.run_git(self.clone, "remote", "add", FX_REMOTE, str(self.origin))
        self.run_git(self.clone, "push", "-q", FX_REMOTE, "main")
        self.run_git(self.clone, "remote", "set-head", FX_REMOTE, "-a")
        self.write_binding(SID, "machine", "none")
        self.transcript = self.top / "transcript.jsonl"
        self.transcript.write_bytes(b"{}\n")
        self.write_binding(OWNER_SID, "yes", str(self.transcript))
        self.set_presence(present)
        if channel:
            recorder = self.top / "recorder.py"
            recorder.write_bytes(RECORDER.encode("utf-8"))
            planted = self.top / "points.toml"
            planted.write_bytes(owner_items.POINTS_FILE.read_bytes() + (
                '\n[[adapter]]\npoint = "point.notification-adapters"\nname = "recorder"\n'
                f'run = ["{{python}}", "{recorder.as_posix()}", "{self.pushes.as_posix()}"]\n'
                'tenancy = "local"\nretention = "none"\nregion = "local"\n'
                'grant = { service = "local", scopes = [], secret = "anonymous" }\n').encode("utf-8"))
            owner_items.POINTS_FILE = planted
        for slug in builds:
            self.run_driver("--lease", "acquire", "build", slug)

    def run_git(self, cwd, *args):
        p = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=120,
                           env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
        if p.returncode != 0:
            raise OSError(f"git {' '.join(args[:2])} exited {p.returncode}: {p.stderr.strip()[-200:]}")
        return p.stdout.strip()

    def write_binding(self, sid, owner, transcript):
        header = {"session": sid, "owner": owner, "build": "none", "act": "none", "node": "a",
                  "transcript": transcript}
        path = session_binding.resolve_binding_path(sid, self.clone)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(session_binding.render_binding(header, []), encoding="utf-8", newline="\n")

    def write_turns(self, newest):
        """This session's transcript: a cron job whose prompt is `wake`, then the turn `newest` opened, a keepalive
        fire where it is that prompt and an owner's typed turn otherwise; None leaves no transcript."""
        path = self.top / "claude" / "projects" / "fx" / f"{SID}.jsonl"
        if newest is None:
            path.unlink()
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        rows = ({"type": "assistant", "uuid": "a1", "timestamp": "2026-01-01T00:00:00.000Z", "message": {
                    "id": "m1", "role": "assistant", "content": [{"type": "tool_use", "id": "t1", "name": "CronCreate",
                                                                 "input": {"cron": "*/5 * * * *", "prompt": "wake"}}]}},
                {"type": "user", "uuid": "u1", "timestamp": "2026-01-01T00:05:00.000Z",
                 "message": {"role": "user", "content": newest}})
        path.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8", newline="\n")

    def set_presence(self, present):
        """The owner's transcript fresh, or an hour stale."""
        when = time.time() - (0 if present else 3600)
        os.utime(self.transcript, (when, when))

    def print_verb(self, verb, rc, out):
        print(f"{SAY}: {self.case} · {verb} · exit {rc} · {owner_items.read_last_line(out)}", flush=True)

    def run_items(self, *argv):
        """(exit, output) of `owner_items.py <argv>` in this process, in the clone, stderr redirected."""
        out, err, cwd = io.StringIO(), io.StringIO(), os.getcwd()
        os.chdir(self.clone)
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                rc = owner_items.main(list(argv))
        finally:
            os.chdir(cwd)
        text = out.getvalue() + err.getvalue()
        self.print_verb(f"owner_items.py {argv[0]}", rc, text)
        return rc, text

    def run_driver(self, *argv):
        rc, out = owner_items.run_driver(self.clone, *argv)
        self.print_verb(f"unattended.sh {' '.join(argv[:2])}", rc, out)
        return rc, out

    def run_raise(self, kind="fork", *flags, key="k1", options=("fix", "skip"), recommend="fix"):
        rc, out = self.run_items("raise", kind, FX, "--option", *options, "--recommend", recommend, "--key", key,
                                 *flags)
        m = re.search(r"^mail — posted ([0-9a-f]{12}) ", out, re.M)
        return rc, out, (m[1] if m else None)

    def read_rows(self, who="project"):
        """{id: TAB cells} of `--mail read <who>`."""
        rc, out = owner_items.run_driver(self.clone, "--mail", "read", who)
        return {ln.split("\t")[0]: ln.split("\t") for ln in out.splitlines() if ln.count("\t") >= 15}

    def read_state(self, item):
        return (self.read_rows().get(item) or ["-"] * 16)[3]

    def read_reply_bodies(self, item):
        """The body of every answer to `item` on the remote, through the mailbox's own rows and their commits."""
        bodies = []
        for row in self.read_rows(FX).values():
            if row[1] == "answer" and row[7] == item:
                bodies.append(self.run_git(self.clone, "log", "-1", "--format=%B", row[9]))
        return bodies

    def read_pushes(self):
        text = self.pushes.read_text(encoding="utf-8") if self.pushes.is_file() else ""
        return [p.strip() for p in text.split("<<pushed>>") if p.strip()]

    def read_lease(self, slug=FX):
        rc, out = owner_items.run_driver(self.clone, "--lease", "status", "build", slug)
        cells = (out.strip().splitlines() or [""])[0].split("\t")
        return cells[3] if len(cells) > 3 else out.strip()

    def remove(self):
        owner_items.POINTS_FILE = self.saved_points
        os.environ.clear()
        os.environ.update(self.saved_env)

        def remove_readonly(func, path, _exc):   # git writes its objects read-only on Windows
            with contextlib.suppress(OSError):
                os.chmod(path, 0o700)
                func(path)
        shutil.rmtree(self.top, onexc=remove_readonly)


@contextlib.contextmanager
def build_world(case, policy, **kw):
    w = World(case, policy, **kw)
    try:
        yield w
    finally:
        w.remove()


def derive_wait_seconds(out):
    """The seconds from now until PAST_S past the deadline the raise's I28 line in `out` names; PAST_S where none."""
    m = re.search(r"^owner item — \S+ · \S+ · deadline (\S+)$", out, re.M)
    until = calendar.timegm(time.strptime(m[1], "%Y-%m-%dT%H:%M:%SZ")) if m else time.time()
    return max(0.0, until - time.time()) + PAST_S


def run_case_loosening_silent():
    """AC1: an approval raising runtime.act-ceiling recommends decline, and silence decides decline past its deadline,
    never before."""
    with build_world("loosening-silent", render_policy(**{"runtime.act-ceiling": 1.5, "run.owner-deadline": LONG_HOURS})) as w:
        rc, out, item = w.run_raise("approval", "--change", "runtime.act-ceiling=3", options=("apply", "decline"),
                                     recommend="apply")
        early = w.run_items("decide")
        early_state = w.read_state(item)
        w.set_presence(False)
        time.sleep(derive_wait_seconds(out))
        late = w.run_items("decide")
        bodies = w.read_reply_bodies(item)
        return [("AC1 the raise prints recommendation — decline · loosens runtime.act-ceiling",
                 rc == 0 and item and "recommendation — decline · loosens runtime.act-ceiling" in out, (rc, out)),
                ("AC1 decide before the deadline decides nothing", early[0] == 0 and early_state == "open",
                 (early, early_state)),
                ("AC1 decide past the deadline answers decided decline · witness deadline",
                 late[0] == 0 and len(bodies) == 1 and any("decided decline · witness deadline" in b for b in bodies), (late, bodies))]


def run_case_silence(value):
    """AC2: a silent fork past its deadline under one value of run.on-owner-silence; a second decide changes nothing."""
    name = f"silence-{value}"
    with build_world(name, render_policy(**{"run.on-owner-silence": value})) as w:
        rc, out, item = w.run_raise()
        w.read_rows()   # the node's first sighting
        time.sleep(PAST_S)
        first = w.run_items("decide")
        state, lease, pushes = w.read_state(item), w.read_lease(), w.read_pushes()
        second = w.run_items("decide")
        bodies, pushes2 = w.read_reply_bodies(item), w.read_pushes()
        reminders = [p for p in pushes2 if "reminder" in p]
        if value == "apply-recommendation":
            return [("AC2 apply-recommendation answers decided fix",
                     rc == 0 and first[0] == 0 and state == "answered" and len(bodies) == 1
                     and bodies[0].count("decided fix · witness deadline") == 1, (rc, out, first, state, bodies)),
                    ("AC2 a second decide changes nothing", second[0] == 0 and len(bodies) == 1, (second, bodies))]
        want = 1 if value == "remind-then-park" else 0
        return [(f"AC2 {value} records {want} reminder, a held ack and a released lease",
                 rc == 0 and first[0] == 0 and state == "acked" and lease == "released" and not bodies
                 and len([p for p in pushes if "reminder" in p]) == want, (rc, first, state, lease, bodies, pushes)),
                ("AC2 a second decide changes nothing, no second reminder", second[0] == 0 and len(reminders) == want
                 and w.read_state(item) == "acked", (second, reminders))]


def run_case_push(value):
    """AC3: a raise under one value of notify.owner-items, the owner away then present; the park pushed too under
    push-items-and-parks."""
    name = f"push-{value}"
    with build_world(name, render_policy(**{"notify.owner-items": value, "run.on-owner-silence": "remind-then-park"})) as w:
        rc, _out, item = w.run_raise(key="away")
        away = [p for p in w.read_pushes() if "owner item — fork" in p]
        w.set_presence(True)
        rc2, _out2, item2 = w.run_raise(key="present")
        present = [p for p in w.read_pushes() if "owner item — fork" in p]
        want = 0 if value == "turn-end-only" else 1
        checks = [(f"AC3 {value}: the away owner gets {want} push", rc == 0 and item and len(away) == want, away),
                  (f"AC3 {value}: the present owner gets none", rc2 == 0 and item2 and len(present) == len(away),
                   present)]
        if value == "push-items-and-parks":
            w.set_presence(False)
            w.read_rows()
            time.sleep(PAST_S)
            w.run_items("decide")
            parks = [p for p in w.read_pushes() if "owner item — parked" in p]
            checks.append(("AC3 push-items-and-parks pushes the park too", len(parks) >= 1, w.read_pushes()))
        return checks


def run_case_question(value):
    """AC4: ask a fork under one value of run.on-owner-question, away and attended by the newest turn; the attended item
    stays open before its deadline. Under the default, an unread transcript raises too, and no flag types attendance
    (TOOL-dFurnishedOrders-16 AC3)."""
    name = f"question-{value}"
    with build_world(name, render_policy(**{"run.on-owner-question": value, "run.owner-deadline": LONG_HOURS})) as w:
        rc, out = w.run_items("ask", "fork", FX, "--option", "fix", "skip", "--recommend", "fix", "--key", "away")
        raised = "owner item — fork" in out
        w.write_turns("please hold that")
        rc2, out2 = w.run_items("ask", "fork", FX, "--option", "fix", "skip", "--recommend", "fix", "--key", "attended")
        m = re.search(r"^mail — posted ([0-9a-f]{12}) ", out2, re.M)
        decide = w.run_items("decide")
        state = w.read_state(m[1]) if m else "-"
        want = value != "best-effort-recorded"
        more = []
        if not want:
            w.write_turns(None)
            unread = w.run_items("ask", "fork", FX, "--option", "fix", "--recommend", "fix", "--key", "unread")
            try:
                typed = w.run_items("ask", "fork", FX, "--attended", "--option", "fix", "--recommend", "fix")[0]
            except SystemExit as exc:
                typed = exc.code
            more = [("AC3 no transcript raises one, the owner read as attending",
                     unread[0] == 0 and "owner item — fork" in unread[1], unread),
                    ("AC3 ask --attended is a usage error", typed == 2, typed)]
        return more + [(f"AC4 {value}: away {'raises one item' if want else 'raises none'}", rc == 0 and raised == want,
                 (rc, out)),
                (f"AC4 {value}: attended raises one, left open by decide before its deadline",
                 rc2 == 0 and m and decide[0] == 0 and state == "open", (rc2, out2, decide, state))]


def run_case_question_no_policy():
    """AC4: the policy kit hidden from the roles kit: the posture is unread, so ask raises the item though the newest
    turn is a keepalive fire (TOOL-dFurnishedOrders-16 S3); a kind the door refuses exits 2 with its line, nothing
    posted."""
    with build_world("question-no-policy", render_policy()) as w:
        # the roles kit and the memory-tree kit it reads, and no policy kit beside: each copy keeps its
        # resolved directory's own name, so no kit directory is spelled here
        homes = [launch.resolve_kit_dir(home, anchor, HERE)
                 for home, anchor in (("roles", "handoff.py"), ("memory-tree", "id_grammar.py"))]
        kits = w.top / "kits"
        for src in homes:
            shutil.copytree(src, kits / src.name, ignore=shutil.ignore_patterns("__pycache__"))
        roles = kits / homes[0].name
        real = launch.resolve_kit_dir

        def resolve_hidden_kit(home, anchor, here):
            return roles if home == "roles" else real(home, anchor, here)
        launch.resolve_kit_dir = resolve_hidden_kit
        try:
            rc, out = w.run_items("ask", "nonsense", FX, "--option", "fix", "--recommend", "fix")
            rows = w.read_rows()
            unread = w.run_items("ask", "fork", FX, "--option", "fix", "--recommend", "fix")
        finally:
            launch.resolve_kit_dir = real
        return [("AC4 a refused owner-question: its line, exit 2, nothing posted",
                 rc == 2 and "handoff: owner-question:" in out and not rows, (rc, out, rows)),
                ("AC3 no policy kit: the posture is unread, so the item is raised",
                 unread[0] == 0 and "owner item — fork" in unread[1], unread)]


def run_case_guarded_approval():
    """AC5: preset guarded, flow.adapt owner-approves, a --flow-change approval silent past its deadline: decline."""
    with build_world("guarded-approval", render_policy(preset="guarded")) as w:
        adapt, _why = owner_items.read_policy_value("flow.adapt", w.clone)
        rc, out, item = w.run_raise("approval", "--flow-change", options=("apply", "decline"), recommend="apply")
        w.read_rows()
        time.sleep(PAST_S)
        decide = w.run_items("decide")
        bodies = w.read_reply_bodies(item)
        return [("AC5 the preset store reads flow.adapt owner-approves", adapt == "owner-approves", adapt),
                ("AC5 the flow change is decided decline",
                 rc == 0 and "loosens flow" in out and decide[0] == 0 and any("decided decline" in b for b in bodies)
                 and not any("decided apply" in b for b in bodies), (rc, out, decide, bodies))]


def run_case_core_only():
    """AC6: no channel row: channel reports no push channel, exit 0; the standard preset loads."""
    with build_world("core-only", render_policy(), channel=False) as w:
        rc, out = w.run_items("channel")
        presets = launch.resolve_kit_dir("policy", "presets.py", HERE) / "presets.py"
        p = subprocess.run([sys.executable, str(presets), "load", "standard", "--repo", str(w.clone)],
                           cwd=str(w.clone), capture_output=True, encoding="utf-8", errors="replace", timeout=300,
                           stdin=subprocess.DEVNULL)
        w.print_verb("presets.py load standard", p.returncode, p.stdout + p.stderr)
        return [("AC6 channel prints push-when-away: no push channel, exit 0",
                 rc == 0 and "push-when-away: no push channel" in out, (rc, out)),
                ("AC6 presets.py load standard exits 0", p.returncode == 0, (p.returncode, p.stdout[-300:],
                                                                          p.stderr[-300:]))]


def run_case_owner_only():
    """AC7: a ratification silent past its deadline under apply-recommendation: one reminder, a park, no decision."""
    with build_world("owner-only", render_policy()) as w:
        rc, _out, item = w.run_raise("ratification", options=("ratify", "refuse"), recommend="ratify")
        w.read_rows()
        time.sleep(PAST_S)
        decide = w.run_items("decide")
        bodies, pushes = w.read_reply_bodies(item), w.read_pushes()
        return [("AC7 one reminder, parked, its lease released, no answer decided",
                 rc == 0 and decide[0] == 0 and len([p for p in pushes if "reminder" in p]) == 1
                 and w.read_state(item) == "acked" and w.read_lease() == "released"
                 and not any("decided" in b for b in bodies), (rc, decide, pushes, bodies))]


def run_case_answer_no_tty():
    """AC8: answer with stderr redirected: the proposal, exit 2, the item still open."""
    with build_world("answer-no-tty", render_policy(**{"run.owner-deadline": 1})) as w:
        rc, _out, item = w.run_raise()
        arc, aout = w.run_items("answer", item or "none", "fix")
        return [("AC8 no terminal proof: the proposal, exit 2, the item open",
                 rc == 0 and arc == 2 and "proposal" in aout and w.read_state(item) == "open", (rc, arc, aout))]


def run_case_push_token():
    """AC9: an item whose text carries a token shape, the owner away: no push, the scan's refusal printed."""
    with build_world("push-token", render_policy()) as w:
        token = "ghp_" + "A1b2C3d4E5f6G7h8I9j0K1l2M3n4O5p6Q7r8"   # built here, so no file of this kit carries one
        rc, out, _item = w.run_raise(key=token)
        return [("AC9 the recording channel holds no push, and the scan's refusal is printed",
                 not w.read_pushes() and "scan — refused · adapter" in out, (rc, out, w.read_pushes()))]


def run_case_notify_dependents():
    """AC11: notify-dependents fxOld superseded --by fyNew, twice: each dependent holds exactly one notice."""
    builds = ("fxOld", "fyNew", "dAdep", "dBdep")
    with build_world("notify-dependents", render_policy(), builds=builds,
                    parents={"dAdep": "fxOld", "dBdep": "fxOld"}) as w:
        first = w.run_items("notify-dependents", "fxOld", "superseded", "--by", "fyNew")
        second = w.run_items("notify-dependents", "fxOld", "superseded", "--by", "fyNew")
        held = {}
        for dep in ("dAdep", "dBdep"):
            rows = [r for r in w.read_rows(dep).values() if r[1] == "superseded"]
            held[dep] = [w.run_git(w.clone, "log", "-1", "--format=%B", r[9]) for r in rows]
        return [("AC11 each dependent holds exactly one superseded notice naming fyNew",
                 first[0] == 0 and second[0] == 0 and "2 dependent(s)" in first[1]
                 and all(len(v) == 1 and "by: fyNew" in v[0] for v in held.values()), (first, second, held))]


def run_case_project_recipient():
    """AC12: the item's row read as `project`, acked, then answered once; a second item expired still answered."""
    with build_world("project-recipient", render_policy(**{"run.owner-deadline": 1})) as w:
        rc, _out, item = w.run_raise(key="acked")
        rc_open, out_open = w.run_driver("--mail", "read", "project", "--open")
        ack = w.run_driver("--mail", "ack", "project", item or "none")
        acked = w.read_state(item)
        body = w.top / "answer.txt"
        body.write_bytes(b"owner fix\n")
        ans = w.run_driver("--mail", "answer", "project", item or "none", str(body))
        answered = w.read_state(item)
        again = w.run_driver("--mail", "answer", "project", item or "none", str(body))
        return [("AC12 --mail read project --open prints the item's row",
                 rc == 0 and rc_open == 0 and item and item in out_open, (rc, rc_open, out_open)),
                ("AC12 acked, then an answer exits 0 and reads answered",
                 ack[0] == 0 and acked == "acked" and ans[0] == 0 and answered == "answered", (ack, acked, ans)),
                ("AC12 a second answer prints answer — <id> · answered, exit 1",
                 again[0] == 1 and f"answer — {item} · answered" in again[1], again)]


def run_case_project_expired():
    """AC12: an item left past its planted deadline reads expired and takes an answer."""
    with build_world("project-expired", render_policy()) as w:
        rc, _out, item = w.run_raise(key="expired")
        w.read_rows()
        time.sleep(PAST_S)
        expired = w.read_state(item)
        body = w.top / "answer.txt"
        body.write_bytes(b"owner skip\n")
        ans = w.run_driver("--mail", "answer", "project", item or "none", str(body))
        return [("AC12 an expired item takes an answer and reads answered",
                 rc == 0 and expired == "expired" and ans[0] == 0 and w.read_state(item) == "answered",
                 (rc, expired, ans))]


def run_case_owner_deadline():
    """AC13: run.owner-deadline above flow.wait-ceiling 0.0003 h: the post carries the I28 deadline, open past the
    ceiling, expired and decided past its own; a malformed --deadline is refused; no --deadline keeps the ceiling.
    The owner deadline is LONG_HOURS, not the spec's 0.003: ten seconds hold fewer than the three driver runs between
    the raise and the decide on a Windows node, each of which reads the remote."""
    with build_world("owner-deadline", render_policy(**{"run.owner-deadline": LONG_HOURS, "flow.wait-ceiling": 0.0003})) as w:
        rc, out, item = w.run_raise()
        line = re.search(r"^owner item — fork · \S+ · deadline (\S+)$", out, re.M)
        row = w.read_rows().get(item) or ["-"] * 16   # the first sighting; every driver run outlasts the ceiling's 1 s
        mid_state = w.read_state(item)
        mid = w.run_items("decide")
        mid_bodies = w.read_reply_bodies(item)
        time.sleep(derive_wait_seconds(out))
        late_state = w.read_state(item)
        late = w.run_items("decide")
        bodies = w.read_reply_bodies(item)
        body = w.top / "plain.txt"
        body.write_bytes(b"a plain question\n")
        bad = w.run_driver("--mail", "post", FX, "--to", "project", "--kind", "question", "--subject", "malformed",
                           "--default", "x", "--deadline", "2026-13-40T99:00:00Z", str(body))
        bad_rows = [r for r in w.read_rows().values() if r[6] == "malformed"]
        plain = w.run_driver("--mail", "post", FX, "--to", "project", "--kind", "question", "--subject", "plain",
                             "--default", "x", str(body))
        w.read_rows()
        time.sleep(PAST_S)
        plain_rows = [r for r in w.read_rows().values() if r[6] == "plain"]
        return [("AC13 the post's deadline equals the I28 line's",
                 rc == 0 and line and row[14] == line[1], (rc, out, row[14:16])),
                ("AC13 past flow.wait-ceiling, before its own deadline: open, and decide answers nothing",
                 mid_state == "open" and mid[0] == 0 and not mid_bodies, (mid_state, mid, mid_bodies)),
                ("AC13 past its own deadline: expired, and decide answers decided fix",
                 late_state == "expired" and late[0] == 0 and any("decided fix" in b for b in bodies),
                 (late_state, late, bodies)),
                ("AC13 a malformed --deadline exits 2, mail — not written, nothing posted",
                 bad[0] == 2 and "mail — not written" in bad[1] and not bad_rows, (bad, bad_rows)),
                ("AC13 a post with no --deadline reads expired past flow.wait-ceiling",
                 plain[0] == 0 and plain_rows and plain_rows[0][3] == "expired", (plain, plain_rows))]


CASES = {"loosening-silent": run_case_loosening_silent,
         **{f"silence-{v}": (lambda v=v: run_case_silence(v)) for v in ("apply-recommendation", "remind-then-park",
                                                                        "wait")},
         **{f"push-{v}": (lambda v=v: run_case_push(v)) for v in ("push-when-away", "turn-end-only",
                                                                  "push-items-and-parks")},
         **{f"question-{v}": (lambda v=v: run_case_question(v)) for v in ("best-effort-recorded", "park-item",
                                                                          "park-build", "stop-run")},
         "question-no-policy": run_case_question_no_policy, "guarded-approval": run_case_guarded_approval,
         "core-only": run_case_core_only, "owner-only": run_case_owner_only, "answer-no-tty": run_case_answer_no_tty,
         "push-token": run_case_push_token, "notify-dependents": run_case_notify_dependents,
         "project-recipient": run_case_project_recipient, "project-expired": run_case_project_expired,
         "owner-deadline": run_case_owner_deadline}
PLANTS = ("silence-always-apply", "push-ignores-presence", "ask-whole-line")


@contextlib.contextmanager
def set_plant(plant):
    saved = {n: getattr(owner_items, n) for n in ("OWNER_ONLY_KINDS", "read_policy_value", "check_owner_present",
                                                  "run_kit_verb")}
    if plant == "silence-always-apply":
        owner_items.OWNER_ONLY_KINDS = ()
        real = saved["read_policy_value"]
        owner_items.read_policy_value = lambda key, repo: (("apply-recommendation", None)
                                                           if key == "run.on-owner-silence" else real(key, repo))
    elif plant == "push-ignores-presence":
        owner_items.check_owner_present = lambda repo: "no"
    elif plant == "ask-whole-line":   # the door's line with no separator left to cut at
        verb = saved["run_kit_verb"]

        def run_uncut_verb(*args, **kw):
            rc, out, err = verb(*args, **kw)
            return rc, out.replace(" · ", " - ") if args[1] == "handoff.py" else out, err
        owner_items.run_kit_verb = run_uncut_verb
    try:
        yield
    finally:
        for n, v in saved.items():
            setattr(owner_items, n, v)


def run_fixture(name=None, plant=None) -> int:
    bad = 0
    for case in [name] if name else list(CASES):
        try:
            with set_plant(plant):
                results = CASES[case]()
        except Exception as exc:  # noqa: BLE001 — a case that raised is a failed case, named
            results = [(f"{case} ran", False, f"{type(exc).__name__}: {exc}")]
        for check, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {case} · {check}{'' if ok else ' · %s' % (got,)}", flush=True)
    print(f"{SAY}: {'FAIL' if bad else 'PASS'} — {bad} failed")
    return 1 if bad else 0


# >>> suite_grant_py — canonical copy: suite_grant.py in gov's lib dir (byte-identical; gated)
def check_suite_grant(name, covers):
    """Return when this launch may run the suite <name>; else print the refusal and exit 77."""
    import os
    import re
    import sys
    import time
    if not os.environ.get("CLAUDECODE"):
        return
    life = 43200
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*", sid):
        sid = ""
    now = int(time.time())
    common = ""
    if sid:
        # walk up from the suite's own directory to the nearest .git; a FILE means a linked
        # worktree: its gitdir line, then the commondir file beside it, relative to the file's dir
        d = os.path.abspath(os.path.dirname(sys.argv[0]) or ".")
        while True:
            dot = os.path.join(d, ".git")
            if os.path.isdir(dot):
                common = dot
                break
            if os.path.isfile(dot):
                try:
                    with open(dot, encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                if not line.startswith("gitdir: ") or len(line) == len("gitdir: "):
                    break
                g = line[len("gitdir: "):]
                if not re.match(r"/|[A-Za-z]:", g):
                    g = os.path.join(d, g)
                try:
                    with open(os.path.join(g, "commondir"), encoding="utf-8", errors="replace") as fh:
                        line = fh.readline().rstrip("\n").rstrip("\r")
                except OSError:
                    line = ""
                common = g if not line else line if re.match(r"/|[A-Za-z]:", line) else os.path.join(g, line)
                break
            up = os.path.dirname(d)
            if up == d:
                break
            d = up
    if common:
        try:
            with open(os.path.join(common, "suite-grants", sid + ".tsv"), encoding="utf-8",
                      errors="replace", newline="") as fh:
                for raw in fh:
                    at, s, names = (re.split(r"\t+", raw.rstrip("\n").strip("\t"), maxsplit=2) + ["", ""])[:3]
                    names = names.rstrip("\r")
                    if not at.isdigit() or not at.isascii():
                        continue
                    if s == sid and 0 <= now - int(at) <= life:
                        if (" %s " % name) in (" %s " % names) or " all " in (" %s " % names):
                            return
        except OSError:
            pass
    sys.stdout.flush()
    sys.stdout.buffer.write(("skipped — %s · owner opt-in absent\n  %s covers %s. To let an agent run it "
                             "in this session, the owner types this line in chat: slow suites: %s\n"
                             % (name, name, covers, name)).encode("utf-8"))
    sys.stdout.buffer.flush()
    sys.exit(77)
# <<< suite_grant_py


def main(argv) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    ap = argparse.ArgumentParser(prog="owner_fixture.py")
    ap.add_argument("--case", choices=sorted(CASES))
    ap.add_argument("--plant", choices=PLANTS)
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args(argv)
    if args.list:
        print("\n".join(CASES))
        return 0
    if not (args.case or args.plant):
        check_suite_grant(os.path.basename(sys.argv[0]), "the runtime owner fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    return run_fixture(args.case, args.plant)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
