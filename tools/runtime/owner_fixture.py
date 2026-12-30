#!/usr/bin/env python3
"""owner_fixture.py — the owner items' fixture (TOOL-dWellOiledMachine-48 S11).

    python owner_fixture.py [--case <name>] [--plant <break>]   # every case, or one; exit 0 held, 1 a check failed
    python owner_fixture.py --list                              # the case names

Each case builds a scratch world under %TEMP% with a short name: a bare remote and one clone `a` holding the build
`fxOwn` (its README, one spec and a running run-state file), the unattended kit's conf with `RUN_CLAIMS` on and the
case's planted `.governance/policy.toml`, committed and pushed so `policy.py get` reads it at the landed revision;
`run.owner-deadline` planted at 0.0003 hours unless the case says otherwise. It runs as the session `SID` on fleet
tag `a` with a scratch `GOV_NODE_HOME`, its transcript planted under a scratch `CLAUDE_CONFIG_DIR` with a keepalive
fire as its newest turn, so the `owner-question` door reads the owner away (TOOL-dFurnishedOrders-16). The planted run is
live and `SID` holds it, so the door reads its lease as the run's start (TOOL-aLeanOrder-1): the planted turns come after
it, an owner's typed one attending inside the run, and one older than it, as the prompt that launched the run is, attends
nothing. A case that tests the answer outside a run puts the record at `HELD`. The world holds the build lease, and plants
an owner's I17 binding whose transcript is fresh or stale. A recording channel row is planted at `point.notification-adapters` in a copy of the point registry,
which `owner_items.py`'s POINTS_FILE names for the run, so every push lands in the world's `pushes.txt`. The verbs
run in this process, `owner_items.main`, in the clone; the unattended driver, the policy kit and the roles kit are
the ones `resolve_kit_dir` finds beside the runtime kit, run as subprocesses. Every verb's last line and exit is
printed as `owner-fixture: <case> · <verb> · exit <n> · <line>`, every check as `owner-fixture: ok|FAIL · <case> ·
<check>`, and the run ends `owner-fixture: PASS|FAIL — <n> failed`.

THE STOPPED CASES (TOOL-aNarrowedTick-2), `stopped-*`: a run whose transcript ends in a login or usage-limit error,
planted under the world's own CLAUDE_CONFIG_DIR as synthetic records holding the word MARKER. Three of them run the
whole `resume-tick.sh` with no session id, from a copy of the kits the tick reaches, since the verb is a process there
and reads the point registry beside it. TWO RULES keep a tick off this node: its world holds no lease, which `run_tick`
proves with `--claims`, since a live one starts a supervisor where the node's tick is registered; and a STALE run is
ticked with `--dry-run` alone, since its real row launches the CLI.

THE PLANTS, each a break the cases it names must catch, red: `silence-always-apply`, a silence table that applies
the recommendation under every value and to every kind (AC1, AC2, AC7); `push-ignores-presence`, a push that reads
the owner away whatever the binding says (AC3); `ask-whole-line`, an `ask` comparing the door's whole line with
`resolve`, so a question the key resolves is raised (TOOL-dFurnishedOrders-16 AC3). A mailbox that reads `project` as `build:project`, one refusing an
answer to an acked or expired question, and a `--mail post` whose deadline is always `flow.wait-ceiling` are breaks
of the unattended driver, staged there by whoever observes this arm (AC12, AC13).

The builds are `fxOwn`, `fxOld`, `fyNew`, `dAdep` and `dBdep`, not the spec's `fx` and `fy`: the slug grammar
refuses a two-letter slug.

WHAT IT DOES NOT CHECK: a real notification adapter, none of which ships; the owner's terminal, which a fixture has
none of, so AC8's proof is observed absent, and where an answer is given it is planted, by `run_proven`; and a second node's clock.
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
#: The kits a whole node tick reaches, each by the file `resolve_kit_dir` finds it with.
INSTALL_KITS = (("runtime", "resume-tick.sh"), ("unattended", "unattended.sh"), ("policy", "policy.py"),
                ("roles", "handoff.py"), ("memory-tree", "gov_record.py"), ("loop", "position.py"),
                ("playbook", "render_playbook.py"))
#: The bound on one whole tick of a scratch world: one over four builds took over four minutes on a node at full load
#: (PINNED 2026-12-23).
TICK_TIMEOUT_S = 900
#: A word in the text of every planted API error: it may reach no item, push or health line.
MARKER = "zqMarkerzq"
#: Planted in a scratch install's `owner_items.py`: the verb dies once the item of `fxLim` is posted and pushed.
DIES_AFTER_POST = """
_push_owner_item = push_owner_item


def push_owner_item(item, repo, **keys):
    _push_owner_item(item, repo, **keys)
    if " · fxLim · " in item:
        raise OSError("planted after the post")

"""
IDLE = {"type": "user", "timestamp": "2026-12-20T09:00:00.000Z", "message": {"content": "the idle wake " + "w" * 1000}}
REPLY = {"type": "assistant", "isSidechain": False, "timestamp": "2026-12-20T01:00:00.000Z", "message": {"content": "ok"}}


def build_stop_record(stamp, error="authentication_failed", **keys):
    """One synthetic main-chain API error record, its text holding MARKER; never a copy of a real transcript's."""
    return {"type": "assistant", "isSidechain": False, "isApiErrorMessage": True, "error": error, "timestamp": stamp,
            "message": {"content": [{"type": "text", "text": f"API Error {MARKER}"}]}, **keys}


def render_policy(**keys):
    """A policy file of dotted keys, the run.owner-deadline at 0.0003 hours unless a key says otherwise."""
    keys.setdefault("run.owner-deadline", 0.0003)
    lines = []
    for k, v in keys.items():
        lines.append(f'{k} = {v!r}'.replace("'", '"') if isinstance(v, str) else f"{k} = {v}")
    return "\n".join(lines) + "\n"


class World:
    """One scratch world: `top` holding `origin.git`, the clone `a`, the recorder and its `pushes.txt`."""

    def __init__(self, case, policy, builds=(FX,), parents=None, present=False, channel=True, conf=CONF, lease=True):
        self.case, self.tick = case, None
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
        files = {".unattended.conf": conf, ".memory-tree.conf": 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\n'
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
        for slug in builds if lease else ():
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

    def write_turns(self, newest, day="2026-12-16"):
        """This session's transcript: a cron job whose prompt is `wake`, then the turn `newest` opened, a keepalive
        fire where it is that prompt and an owner's typed turn otherwise; None leaves no transcript. Both stand on
        `day`, by default one after the lease of `RUN_STATE`."""
        path = self.top / "claude" / "projects" / "fx" / f"{SID}.jsonl"
        if newest is None:
            path.unlink()
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        rows = ({"type": "assistant", "uuid": "a1", "timestamp": f"{day}T00:00:00.000Z", "message": {
                    "id": "m1", "role": "assistant", "content": [{"type": "tool_use", "id": "t1", "name": "CronCreate",
                                                                 "input": {"cron": "*/5 * * * *", "prompt": "wake"}}]}},
                {"type": "user", "uuid": "u1", "timestamp": f"{day}T00:05:00.000Z",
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

    def run_proven(self, item, option):
        """`run_items("answer", ...)` past a planted terminal proof, as the owner's own terminal gives one."""
        held = owner_items.profile.check_terminal_proof
        owner_items.profile.check_terminal_proof = lambda: "tty-cli"
        try:
            return self.run_items("answer", item or "none", option)
        finally:
            owner_items.profile.check_terminal_proof = held

    def run_driver(self, *argv, **put):
        rc, out = owner_items.run_driver(self.clone, *argv, **put)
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
        if rc:   # no rows is an empty mailbox, never a failed read
            raise OSError(f"--mail read {who} exited {rc} · {owner_items.read_last_line(out)}")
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

    def write_transcript(self, sid, *records, path=None):
        """`records` as the transcript of session `sid`, where the driver looks for it under this world's own
        CLAUDE_CONFIG_DIR, or at `path` -> its path."""
        os.environ["CLAUDE_CONFIG_DIR"] = str(self.top / "claude")
        root = re.sub(r"[:\\/.]", "-", self.run_git(self.clone, "rev-parse", "--show-toplevel"))
        path = path or self.top / "claude" / "projects" / root / f"{sid}.jsonl"
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes("".join(json.dumps(r) + "\n" for r in records).encode("utf-8"))
        return path

    def write_run_facts(self, slug, sid, phase="RUNNING", *facts):
        """The run-state file of `slug` naming session `sid`, this branch and no host, committed, since the tick reads
        the lease off the index."""
        lines = [f"phase: {phase}", "mode: slug", "lease-utc: 2026-12-15T00:00:00Z", "host: absent", "pid: absent",
                 f"session: {sid}", "keepalive: absent", "run-branch: refs/heads/main", *facts]
        rel = f"memory/builds/{slug}/RUN.md"
        (self.clone / rel).write_bytes(f"# {slug} - run state\n\n## Run facts\n{chr(10).join(lines)}\n".encode("utf-8"))
        self.run_git(self.clone, "add", rel)
        self.run_git(self.clone, "commit", "-q", "--no-verify", "-m", f"the run facts of {slug}")

    def build_install(self):
        """A copy of the kits the node tick reaches, in a repository of its own under `top`, its point registry the
        planted one: the tick runs `owner_items.py` as a process, where this process's POINTS_FILE does not reach."""
        kits = self.top / "kits"
        for home, anchor in INSTALL_KITS:
            src = launch.resolve_kit_dir(home, anchor, HERE)
            shutil.copytree(src, kits / src.name, ignore=shutil.ignore_patterns("__pycache__", "fixtures", "*.test.sh"))
        shutil.copyfile(owner_items.POINTS_FILE, kits / HERE.name / "points.toml")
        self.run_git(self.top, "init", "-q", str(kits))
        return kits / HERE.name / "resume-tick.sh"

    def run_tick(self, *args, remote=None):
        """(exit, stdout, stderr) of this world's own tick over the clone, with no session id, as a scheduler starts
        it. The world is built with `lease=False`, and nothing runs until `--claims` shows no live or held lease:
        where the node's tick is registered, one starts a supervisor. `remote` is the URL the clone's remote takes once
        that is shown."""
        rc, out = owner_items.run_driver(self.clone, "--claims")
        held = [ln for ln in out.splitlines() if set(ln.split("\t")[2:3]) & {"live", "held"}]
        if rc or held:
            raise OSError(f"no tick runs: --claims exited {rc} over {held}")
        if remote:
            self.run_git(self.clone, "remote", "set-url", FX_REMOTE, remote)
        self.tick = self.tick or self.build_install()
        env = {k: v for k, v in os.environ.items() if k != "CLAUDE_CODE_SESSION_ID" and not k.startswith("GIT_")}
        p = subprocess.run([owner_items.hosts.resolve_bash(str(self.tick)), self.tick.as_posix(), "--repo",
                            self.clone.as_posix(), *args], cwd=str(self.top), capture_output=True, encoding="utf-8",
                           errors="replace", stdin=subprocess.DEVNULL, timeout=TICK_TIMEOUT_S, env=env)
        self.print_verb(f"resume-tick.sh {' '.join(args)}".strip(), p.returncode, p.stdout + p.stderr)
        return p.returncode, p.stdout, p.stderr

    def read_stops(self, slug=FX, rows=None):
        """(the bodies of the `session-stopped` items of `slug`, the pushes of them, their health lines), off `rows`
        where the caller already read the mailbox."""
        rows = [r for r in (self.read_rows() if rows is None else rows).values()
                if r[6].startswith(f"owner item session-stopped {slug} ")]
        log = self.clone / ".git" / "runlog" / "health.log"
        health = log.read_text(encoding="utf-8").splitlines() if log.is_file() else []
        return ([self.run_git(self.clone, "log", "-1", "--format=%B", r[9]) for r in rows],
                [p for p in self.read_pushes() if f"owner item — session-stopped · {slug} " in p],
                [ln for ln in health if "\tclass=session-stop" in ln and f"\tdetail={slug} " in ln])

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
    stays open before its deadline. Under the default, an owner turn older than the live run's lease raises nothing
    (TOOL-aLeanOrder-1), outside a run an unread transcript raises too, and no flag types attendance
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
            w.write_turns("go", day="2026-12-14")
            launch_turn = w.run_items("ask", "fork", FX, "--option", "fix", "--recommend", "fix", "--key", "launch")
            w.write_run_facts(FX, SID, "HELD")
            w.write_turns(None)
            unread = w.run_items("ask", "fork", FX, "--option", "fix", "--recommend", "fix", "--key", "unread")
            try:
                typed = w.run_items("ask", "fork", FX, "--attended", "--option", "fix", "--recommend", "fix")[0]
            except SystemExit as exc:
                typed = exc.code
            more = [("an owner turn older than the live run's lease raises none",
                     launch_turn[0] == 0 and "owner item — not raised" in launch_turn[1], launch_turn),
                    ("AC3 no transcript raises one outside a run, the owner read as attending",
                     unread[0] == 0 and "owner item — fork" in unread[1], unread),
                    ("AC3 ask --attended is a usage error", typed == 2, typed)]
        return more + [(f"AC4 {value}: away {'raises one item' if want else 'raises none'}", rc == 0 and raised == want,
                 (rc, out)),
                (f"AC4 {value}: attended raises one, left open by decide before its deadline",
                 rc2 == 0 and m and decide[0] == 0 and state == "open", (rc2, out2, decide, state))]


def run_case_question_no_policy():
    """AC4: the policy kit hidden from the roles kit, outside a run: the posture is unread, so ask raises the item though the
    newest turn is a keepalive fire (TOOL-dFurnishedOrders-16 S3); a kind the door refuses exits 2 with its line, nothing
    posted."""
    with build_world("question-no-policy", render_policy()) as w:
        w.write_run_facts(FX, SID, "HELD")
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
        ans = w.run_proven(item, "fix")
        answered = w.read_state(item)
        again = w.run_proven(item, "fix")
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
        ans = w.run_proven(item, "skip")
        return [("AC12 an expired item takes an answer and reads answered",
                 rc == 0 and expired == "expired" and ans[0] == 0 and w.read_state(item) == "answered",
                 (rc, expired, ans))]


def run_case_answer_unproven():
    """DEPL-dShippedRelease-144, the closing review's H3: what a reply to an item is worth. The driver's plain `--mail answer` takes no
    decision on one, and a reply with no proof that got past it reads open, with why. The owner's own answer and the silence rule's
    read as they were given. Then one fact out of each answer at a time, over the reader's one test."""
    with build_world("answer-unproven", render_policy(**{"run.owner-deadline": LONG_HOURS})) as w:
        rc, _out, bare = w.run_raise(key="bare")
        _rc, _out, own = w.run_raise(key="own")
        _rc, out, silent = w.run_raise(key="silent")
        body = w.top / "answer.txt"
        body.write_bytes(b"I think so.\ndecided fix\n")
        door = w.run_driver("--mail", "answer", "project", bare or "none", str(body))
        stood = w.read_state(bare)
        body.write_bytes(b"owner fix\n")
        past = w.run_driver("--mail", "answer", "project", bare or "none", str(body), **{owner_items.ANSWER_MARK: bare or "none"})
        w.run_proven(own, "skip")
        time.sleep(derive_wait_seconds(out))
        w.run_items("decide")
        read = w.run_items("read", "fork", FX)
        rows = {ln.split("\t")[0]: ln.split("\t")[3] for ln in read[1].splitlines() if ln.count("\t") == 3}
        row = w.read_rows()[silent]
        question = w.run_git(w.clone, "log", "-1", "--format=%B", row[9])
        utc, now = row[14], int(time.time())

        def derive_said(line, sender="project", posted=now, kind="fork"):
            cells = [*row[:6], row[6].replace(" fork ", f" {kind} "), *row[7:]]
            return owner_items.derive_item_answer(cells, question, sender, posted, f"gov-mail x/y\n\nid: y\n\n{line}\n")[0]
        proven, silence = "owner skip · proof tty-cli", f"decided fix · witness deadline {utc} · run.on-owner-silence apply-recommendation"
        whole = [derive_said(proven), derive_said(silence)]
        short = {"no proof": derive_said("owner skip"), "another word for a proof": derive_said("owner skip · proof mine"),
                 "a later line": derive_said("I think so.\n" + proven), "an option nobody offered": derive_said(proven.replace("skip", "merge")),
                 "another sender": derive_said(proven, sender=FX), "no default": derive_said(silence.replace("fix", "skip")),
                 "ahead of the deadline": derive_said(silence, posted=now - 86400), "another deadline": derive_said(silence.replace(utc, "2026-01-01T00:00:00Z")),
                 "the owner's alone": derive_said(silence, kind="ratification")}
        return [("H3 a plain --mail answer that decides an owner item is refused, exit 2, the item open", rc == 0 and door[0] == 2
                 and f"{bare} is an owner item, and its owner decides it at a terminal" in door[1] and stood == "open", (rc, door, stood)),
                ("H3 a reply with no proof that got past it reads as no answer, and why", past[0] == 0 and rows.get(bare) == "-"
                 and f"owner item — {bare} · its reply is no answer: its first line is neither" in read[1], (past, read)),
                ("H3 the owner's own answer and the silence rule's read as they were given", (read[0], rows.get(own), rows.get(silent)) == (
                    0, "skip", "fix"), read),
                ("H3 one fact out of an answer and it is none", whole == ["skip", "fix"] and not any(short.values()), (whole, short))]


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


def run_case_stopped_tick():
    """TOOL-aNarrowedTick-2 AC1, AC2, AC3, AC7, AC11: the whole tick over four builds, no session id: a login stop behind
    an idle wake's records, a limit stop whose verb dies after its post, a HELD run and a landed one, each transcript
    ending in an error; then again over the first build alone."""
    builds = (FX, "fxLim", "fxHeld", "fxDone")
    with build_world("stopped-tick", render_policy(**{"run.owner-deadline": 1}), builds=builds, lease=False) as w:
        first = build_stop_record("2026-12-20T02:33:32.123Z")
        idle = [IDLE] * 320
        w.write_run_facts(FX, "o48-own")
        w.write_run_facts("fxLim", "o48-lim")
        w.write_run_facts("fxHeld", "o48-held", "HELD", "held-at: 2026-12-20T03:00:00Z", "resume-owed: none · the owner")
        w.write_run_facts("fxDone", "o48-done", "LANDED")
        own = w.write_transcript("o48-own", REPLY, first, *idle)
        behind = sum(len(json.dumps(r)) + 1 for r in idle)
        w.write_transcript("o48-lim", REPLY, build_stop_record("2026-12-20T02:31:58.000Z", "rate_limit", quotaLimits={
            "status": "rejected", "rateLimitType": "five_hour", "resetsAt": 1797735600}))
        for sid in ("o48-held", "o48-done"):
            w.write_transcript(sid, REPLY, first)
        w.write_binding(OWNER_SID, "yes", str(own))
        os.utime(own, (time.time() + 3600,) * 2)   # past TICK_TIMEOUT_S: the owner reads present however slow the tick
        w.tick = w.build_install()
        verb, main_at = w.tick.with_name("owner_items.py"), '\nif __name__ == "__main__":\n'
        source = verb.read_bytes().decode("utf-8")
        verb.write_bytes(source.replace(main_at, DIES_AFTER_POST + main_at).encode("utf-8"))
        rc, out, err = w.run_tick()
        present = owner_items.check_owner_present(w.clone)
        lines = out.splitlines()
        rows = w.read_rows()
        stops, lim = w.read_stops(FX, rows), w.read_stops("fxLim", rows)
        others = w.read_stops("fxHeld", rows)[0] + w.read_stops("fxDone", rows)[0]
        said = [ln for ln in lines if ln.startswith("session stop — ")]
        w.write_transcript("o48-own", REPLY, first, *idle, build_stop_record("2026-12-20T09:01:00.000Z"))
        w.run_git(w.clone, "rm", "-rq", *[f"memory/builds/{slug}" for slug in builds[1:]])   # graded above; each costs a tick
        rc2, out2, err2 = w.run_tick()
        again = w.read_stops()
        one_rc, one_out, one_err = w.run_tick("--build", FX)
        w.write_transcript("o48-own", REPLY, first, *idle, REPLY, build_stop_record("2026-12-21T04:00:00.000Z"))
        rc3, out3 = w.run_items("stopped", FX, str(own))
        third = w.read_stops()
        return [("AC1 a tick with no session id prints the stop and its ordinary beat row, exit 0",
                 rc == 0 and f"session stop — {FX} · authentication_failed · since 2026-12-20T02:33:32Z" in lines
                 and any(ln.startswith(f"resume-tick: {FX} · ") and " · beat · " in ln for ln in lines), (rc, out, err)),
                ("AC1 over 300 KB of idle-wake records stand behind the error", behind > 300 * 1024, behind),
                ("AC1 one item, one push past an open owner session, one health event",
                 [len(x) for x in stops] == [1, 1, 1] and "\tclass=session-stopped\t" in stops[2][0], (stops, out, err)),
                ("AC1 the owner still read as present when that tick ended", present == "yes", present),
                ("a verb that dies after its post still leaves the event session-stopped", "session stop — exited 1; " in err
                 and [ln.count("\tclass=session-stopped\t") for ln in lim[2]] == [1], (lim[2], err)),
                ("AC1 no text of the transcript reaches the three", MARKER not in repr((stops, lim)), (stops, lim)),
                ("AC2 the limit stop: one item, one push, one health event, its body naming the reset",
                 [len(x) for x in lim] == [1, 1, 1] and "stopped: rate_limit · since 2026-12-20T02:31:58Z · resets "
                 "2026-12-20T03:00:00Z" in lim[0][0].splitlines(), lim),
                ("AC7 a HELD and a landed run keep their rows and are not reported",
                 any(ln.startswith("resume-tick: fxHeld · ") and " · skip · HELD" in ln for ln in lines)
                 and any(ln.startswith("resume-tick: fxDone · ") and " · skip · verdict TERMINAL" in ln for ln in lines)
                 and len(said) == 2 and not others, (out, others)),
                ("AC3 the second tick over the same stop prints already open and adds nothing",
                 rc2 == 0 and out2.count("owner item — already open") == 1 and again == stops,
                 (rc2, out2, err2, again)),
                ("AC11 --build prints no session stop line", one_rc == 0 and one_out.strip()
                 and "session stop —" not in one_out + one_err, (one_rc, one_out, one_err)),
                ("AC3 a reply and then a new error is a second item", rc3 == 0 and len(third[0]) == 2
                 and "since 2026-12-21T04:00:00Z" in out3, (rc3, out3, third[0]))]


def run_case_stopped_cleared():
    """TOOL-aNarrowedTick-2 AC4, AC5, AC6: transcripts that raise nothing, each beside a twin that differs in the graded
    record and is a stop, AC4's raised by the verb and AC5's read by its reader; one stop grown past STOP_TAIL_BYTES,
    still one item; a scan that times out; and a stop whose first error carries no stamp, refused."""
    with build_world("stopped-cleared", render_policy(**{"run.owner-deadline": 1}), lease=False) as w:
        path = w.top / "graded.jsonl"

        def run_over(*records):
            """The verb over a transcript of `records` -> (exit, output)."""
            return w.run_items("stopped", FX, str(w.write_transcript(None, *records, path=path)))

        def read_over(*records):
            return owner_items.read_session_stop(w.write_transcript(None, *records, path=path))
        server, side = (lambda s: build_stop_record(s, "server_error")), {"isSidechain": True}
        cleared = run_over(build_stop_record("2026-12-20T01:00:01.5Z"), REPLY)
        scan, scans = owner_items.check_push_text, []
        owner_items.check_push_text = lambda text, repo: scans.append(text)
        try:
            cleared_twin = run_over(build_stop_record("2026-12-20T01:00:01.5Z"))
        finally:
            owner_items.check_push_text = scan
        grown, keys = [REPLY], []
        for minute in range(4):
            grown += [build_stop_record(f"2026-12-20T01:{minute:02}:01.5Z"), *[IDLE] * 600]
            keys += [read_over(*grown), read_over(*grown[1:])]
        long = run_over(*grown)
        other = run_over(build_stop_record("2026-12-20T01:00:02Z"), server("2026-12-20T01:00:03Z"))
        other_twin = read_over(REPLY, server("2026-12-20T01:00:02Z"), build_stop_record("2026-12-20T01:00:03Z"))
        inner = run_over(REPLY, build_stop_record("2026-12-20T01:00:04Z", **side))
        inner_twin = read_over(REPLY, build_stop_record("2026-12-20T01:00:04Z"))
        far = run_over(build_stop_record("2026-12-20T01:00:05Z"), *[IDLE] * 1000)
        gone = w.run_items("stopped", FX, str(w.top / "no-such.jsonl"))
        unread, bound = f"session stop — {FX} · not read · ", owner_items.READ_TIMEOUT_S
        owner_items.READ_TIMEOUT_S = 0.001
        try:
            slow = run_over(build_stop_record("2026-12-20T01:00:07Z"))
        finally:
            owner_items.READ_TIMEOUT_S = bound
        try:
            bare = read_over(build_stop_record(None))
        except owner_items.Refused as exc:
            bare = str(exc)
        odd = [read_over(build_stop_record("2026-12-20T01:00:06Z", "rate_limit", quotaLimits=q)) for q in
               ({"resetsAt": "soon"}, {"resetsAt": 10 ** 18}, {"resetsAt": True}, "none")]
        bodies, pushes, _health = w.read_stops()
        since = [m[1] for b in bodies if (m := re.search(r"^stopped: \S+ · since (\S+)$", b, re.M))]
        login = "authentication_failed"
        return [("AC4 a reply after the login error: nothing printed, exit 0", cleared == (0, ""), cleared),
                ("AC5 a newest server_error: nothing printed, exit 0", other == (0, ""), other),
                ("AC5 an error of a sidechain: nothing printed, exit 0", inner == (0, ""), inner),
                ("AC6 a window with no assistant record is not read, exit 0", far[0] == 0 and far[1].startswith(unread)
                 and "no assistant record" in far[1] and len(far[1].splitlines()) == 1, far),
                ("AC6 a path that does not exist is not read, exit 0", gone[0] == 0 and gone[1].startswith(unread)
                 and "does not read" in gone[1] and len(gone[1].splitlines()) == 1, gone),
                ("AC4 the twin raises the only item, keyed by the opening error's stamp", cleared_twin[0] == 0 and since ==
                 ["2026-12-20T01:00:01Z"], (since, cleared_twin)),
                ("AC5 each twin is a stop, keyed by the opening error's stamp", (other_twin, inner_twin) == (
                    ((login, "2026-12-20T01:00:02Z", None), None), ((login, "2026-12-20T01:00:04Z", None), None)),
                 (other_twin, inner_twin)),
                ("AC3 a stop grown past the window over four errors keeps its key, and is already open", long[0] == 0
                 and "owner item — already open" in long[1] and keys == [((login, "2026-12-20T01:00:01Z", None), None)] * 8,
                 (long, keys)),
                ("a raise scans its text once, and pushes it", len(scans) == len(pushes) == 1, (len(scans), pushes)),
                ("a scan that times out is refused by its own name, nothing posted", slow[0] == 2 and "neither pushed nor "
                 "posted · scan — refused · adapter · no answer within " in slow[1] and "mail — " not in slow[1], slow),
                ("a stop whose first error carries no stamp is refused", "no UTC timestamp" in str(bare), bare),
                ("a reset that is no integer or no date is left out", odd == [
                    (("rate_limit", "2026-12-20T01:00:06Z", None), None)] * 4, odd)]


def run_case_stopped_dry():
    """TOOL-aNarrowedTick-2 AC8: the whole tick with --dry-run over one STALE run that ends in a login error."""
    conf = CONF.replace('RESUME_STALE_BOUND="5400"', 'RESUME_STALE_BOUND="1"')   # the commits above are seconds old
    with build_world("stopped-dry", render_policy(**{"run.owner-deadline": 1}), conf=conf, lease=False) as w:
        w.write_run_facts(FX, "o48-own")
        own = w.write_transcript("o48-own", REPLY, build_stop_record("2026-12-20T02:33:32.123Z"))
        os.utime(own, (time.time() - 3600,) * 2)
        rc, out, err = w.run_tick("--dry-run")
        stops, launched = w.read_stops(), [p.name for p in (w.clone / ".git").rglob(f"resume.{FX}.*")]
        return [("AC8 the dry run names the item it would raise, before the STALE row", rc == 0 and re.search(
                    rf"^session stop — {FX} · authentication_failed · since 2026-12-20T02:33:32Z · would raise "
                    rf"session-stopped \(dry-run\)\nresume-tick: {FX} · .* · resumed · attempt 1 ", out, re.M),
                 (rc, out, err)),
                ("AC8 no item, no push, no health event, nothing launched", stops == ([], [], []) and not launched
                 and not w.read_rows(), (stops, launched))]


def run_case_stopped_turn_end():
    """TOOL-aNarrowedTick-2 AC9: a stop raised with the owner present, under two values of notify.owner-items, and a fork
    beside it under the one that pushes."""
    checks = []
    for value, want in (("turn-end-only", 0), ("push-when-away", 1)):
        policy = render_policy(**{"notify.owner-items": value, "run.owner-deadline": 1})
        with build_world("stopped-turn-end", policy, present=True, lease=False) as w:
            own = w.write_transcript("o48-own", REPLY, build_stop_record("2026-12-20T02:33:32.123Z"))
            rc, out = w.run_items("stopped", FX, str(own))
            pushes = w.read_pushes()
            checks.append((f"AC9 {value}: the stop is posted and pushed {want} time(s) to a present owner", rc == 0
                           and "mail — posted " in out and len(w.read_stops()[1]) == len(pushes) == want, (rc, out, pushes)))
            if want:   # under the other value no kind is pushed, which `push-turn-end-only` shows of a fork
                fork = w.run_raise()
                checks.append((f"AC9 {value}: a fork raised beside it is posted and not pushed", fork[0] == 0 and fork[2]
                               and w.read_pushes() == pushes, (fork, w.read_pushes())))
    return checks


def run_case_stopped_refused():
    """TOOL-aNarrowedTick-2 AC10: the whole tick where the post is refused, its remote's URL holding a credential and not
    answering, beside a run with no transcript; and the verb where RUN_CLAIMS is off."""
    none = "fxNone"
    with build_world("stopped-refused", render_policy(**{"run.owner-deadline": 1}), builds=(FX, none), lease=False) as w:
        w.write_run_facts(FX, "o48-own")
        w.write_run_facts(none, "o48-none")
        own = w.write_transcript("o48-own", REPLY, build_stop_record("2026-12-20T02:33:32.123Z"))
        rc, out, err = w.run_tick(remote=f"https://bot:{MARKER}@no-such-host.invalid/o/r.git")
        health = w.read_stops(rows={})[2]
        log = (w.clone / ".git" / "runlog" / "health.log").read_text(encoding="utf-8")
        said, unread = ([ln for ln in err.splitlines() if f"resume-tick: {s} · session stop — " in ln] for s in (FX, none))
        beats = [s for s in (FX, none) if any(ln.startswith(f"resume-tick: {s} · ") and " · beat · " in ln
                                              for ln in out.splitlines())]
        (w.clone / ".unattended.conf").write_bytes(CONF.replace('RUN_CLAIMS="on"', 'RUN_CLAIMS="off"').encode("utf-8"))
        off = w.run_items("stopped", FX, str(own))
        return [("AC10 the tick keeps its exit and each run's beat row", rc == 0 and beats == [FX, none], (rc, out, err)),
                ("AC10 one line on standard error names the verb's exit", len(said) == 1
                 and f"resume-tick: {FX} · session stop — exited 2; " in said[0], err),
                ("AC10 one session-stop-unreported health event", len(health) == 1
                 and "\tclass=session-stop-unreported\t" in health[0], health),
                ("the verb printed the remote's credential, and the health log holds none of it", MARKER in out
                 and MARKER not in log, (out, log)),
                ("a run with no transcript is not read, on one line of standard error", unread == [f"resume-tick: {none} · "
                 "session stop — not read · the driver names no transcript of its session on this node"]
                 and f"session stop — {none}" not in out, (unread, out)),
                ("AC10 with RUN_CLAIMS off the verb exits 2 and posts nothing", off[0] == 2 and "mail — off" in off[1]
                 and "mail — posted" not in off[1], off)]


CASES = {"stopped-tick": run_case_stopped_tick, "stopped-cleared": run_case_stopped_cleared,
         "stopped-dry": run_case_stopped_dry, "stopped-turn-end": run_case_stopped_turn_end,
         "stopped-refused": run_case_stopped_refused, "loosening-silent": run_case_loosening_silent,
         **{f"silence-{v}": (lambda v=v: run_case_silence(v)) for v in ("apply-recommendation", "remind-then-park",
                                                                        "wait")},
         **{f"push-{v}": (lambda v=v: run_case_push(v)) for v in ("push-when-away", "turn-end-only",
                                                                  "push-items-and-parks")},
         **{f"question-{v}": (lambda v=v: run_case_question(v)) for v in ("best-effort-recorded", "park-item",
                                                                          "park-build", "stop-run")},
         "question-no-policy": run_case_question_no_policy, "guarded-approval": run_case_guarded_approval,
         "core-only": run_case_core_only, "owner-only": run_case_owner_only, "answer-no-tty": run_case_answer_no_tty,
         "answer-unproven": run_case_answer_unproven,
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
