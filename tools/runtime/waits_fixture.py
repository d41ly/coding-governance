#!/usr/bin/env python3
"""waits_fixture.py — the event waits' fixture (TOOL-dWellOiledMachine-18 S10).

    python waits_fixture.py [--case <name>] [--plant <break>]   # every case, or one; exit 0 held, 1 a check failed
    python waits_fixture.py --list                              # the case names

Each case builds its world with `owner_fixture.World`, the owner items' world builder: a bare remote and the clone
`a` under %TEMP% with a short name, the unattended conf with `RUN_CLAIMS` on, the builds `fxWait` and `fxHeld`
committed and their build leases held by fleet tag `a` as session `o48-s1`. This fixture adds the clone `b`, fleet
tag `b` as session `w18-b` with a node home of its own. Each `waits.py` verb runs as a child process in its node's
clone, through this file's `--child` form, which registers a recording `wake` for the kind `owner-request` (its line
appended to the world's `wakes.txt`), a stand-in for the driver's `--deploy close` whose exits a case plants (`CLOSE_EXITS`), the outcome `holder-only` marked holder-only, and the case's plant, then runs
`waits.main`. The unattended driver and `resume-tick.sh` are the ones `resolve_kit_dir` finds beside this kit. Every
verb's last line and exit is printed as `waits-fixture: <case> · <node> <verb> · exit <n> · <line>`, every check as
`waits-fixture: ok|FAIL · <case> · <check>`, each wait ref's state and each owner item posted as an `-> ` line, and
the run ends `waits-fixture: PASS|FAIL — <n> failed`. A case past CASE_BOUND_S of wall clock fails, named.

THE PLANTS, each a break the cases it names must catch, red: `no-cas-no-raised-check`, a sweep whose lost
compare-and-swap reads as won, whose `raised` check is removed and whose owner item is keyed by the run's time (AC4,
AC5, AC8); `id-by-time`, a wait id keyed by the run's time (AC1); `wake-unchanged`, a wait read as arrived with its
`on` tip unchanged (AC2); `wake-ignores-lease`, a wake run with no lease read and none taken (AC3);
`wake-keyed-by-id`, every wake of a wait under one lease name, so its second never runs (`woken-twice`,
DEPL-dShippedRelease-4 AC15); `no-release-hold`, the outcome of a release's wait gone (`release-wait`,
DEPL-dShippedRelease-5 AC4); and `outcome-once`, a raise whose outcome did not end its wait never run again (the same case).
A dry run that writes is a break of `resume-tick.sh`, staged there by whoever observes this arm (AC6).

The builds are `fxWait`, `fxFree` and `fxHeld`, not the spec's `fx`: the slug grammar refuses a two-letter slug.

WHAT IT DOES NOT CHECK: a second node's clock, since both clones share this one; and that the two sweeps of
`two-nodes` overlap, which the processes' start order decides: one that finishes before the other reads the wait
leaves that other nothing to raise, green under the plant as well as without it.
"""
from __future__ import annotations

import argparse
import contextlib
import hashlib
import io
import os
import pathlib
import re
import subprocess
import sys
import time
from unittest import mock

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import FX_REMOTE  # noqa: E402  the fixtures' one remote name
import hosts  # noqa: E402  the kit's bash rule
import launch  # noqa: E402  the kit's inline resolve_kit_dir
import lifecycle  # noqa: E402  the owner-request wake's own module
import owner_fixture  # noqa: E402  the world builder this fixture extends
import owner_items  # noqa: E402  the driver's verbs and the item the owner-item outcome raises
import session_binding  # noqa: E402  the I17 binding node b's lease writes need
import waits  # noqa: E402  the verbs under test

SAY = "waits-fixture"
FX, FREE, HELD = "fxWait", "fxFree", "fxHeld"
SID_B = "w18-b"
#: The fleet.toml user each node runs as; GOV_NODE names the tag outright.
NODE_USERS = {"a": owner_fixture.FLEET_USER, "b": "agent5"}
#: How long a case waits past a deadline it planted: the deadline is judged strictly after, in whole seconds.
PAST_S = 3
#: A deadline no case reaches.
LONG_S = 86400
#: The closed wait's deadline under `closed-and-holder`: longer than its declaration and close take together.
CLOSE_S = 30
#: The wall clock one case may take, every verb in it bounded by VERB_BOUND_S (PINNED 2026-12-15).
CASE_BOUND_S = 900
VERB_BOUND_S = 600
#: The record of a `core-settled` wait, and what the stand-in close exits with the first time it is asked about it; asked again it exits 0.
#: `filed` is the close that a filed red holds, which declares its wait again with the seconds left before it answers.
CLOSE_EXITS = {"dead": 2, "cut": 124, "held": 3, "filed": 3}
CORE_ON, LEFT_S = "refs/gov/core-verdict/", 4321


class WaitWorld(owner_fixture.World):
    """The owner items' world, plus the clone `b`, the wakes' record and the case's plant."""

    def __init__(self, case, plant=None, parents=None):
        super().__init__(case, owner_fixture.render_policy(), builds=(FX, HELD), parents=parents, channel=False)
        self.started, self.plant = time.monotonic(), plant
        self.b, self.wakes = self.top / "b", self.top / "wakes.txt"
        self.run_git(self.top, "clone", "-q", str(self.origin), str(self.b))
        for k, v in (("user.email", "fx@waits.test"), ("user.name", "waits fixture"), ("core.autocrlf", "false"),
                     ("core.hooksPath", str(self.top / "no-hooks"))):
            self.run_git(self.b, "config", k, v)
        self.run_git(self.b, "remote", "set-head", FX_REMOTE, "-a")
        # node b's session binding, which the record door reads before b writes a lease
        path = session_binding.resolve_binding_path(SID_B, self.b)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(session_binding.render_binding({"session": SID_B, "owner": "machine", "build": "none",
                                                        "act": "none", "node": "b", "transcript": "none"}, []),
                        encoding="utf-8", newline="\n")

    def print_verb(self, verb, rc, out):
        print(f"{SAY}: {self.case} · {verb} · exit {rc} · {owner_items.read_last_line(out)}", flush=True)

    def read_env(self, node):
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        if node == "b":
            env.update(GOV_NODE="b", USERNAME=NODE_USERS["b"], USER=NODE_USERS["b"], CLAUDE_CODE_SESSION_ID=SID_B,
                       GOV_NODE_HOME=str(self.top / "node-home-b"))
        return env

    def resolve_clone(self, node):
        return self.clone if node == "a" else self.b

    def check_bound(self):
        if time.monotonic() - self.started > CASE_BOUND_S:
            raise TimeoutError(f"the case ran past its {CASE_BOUND_S} s bound")

    def build_waits_process(self, node, *argv):
        """The child running `waits.py <argv>` in `node`'s clone under this world's plant."""
        self.check_bound()
        return subprocess.Popen([sys.executable, str(HERE / "waits_fixture.py"), "--child", self.plant or "-",
                                 str(self.wakes), *argv], cwd=str(self.resolve_clone(node)), env=self.read_env(node),
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                encoding="utf-8", errors="replace")

    def read_child(self, node, argv, p):
        try:
            out, _ = p.communicate(timeout=VERB_BOUND_S)
        except subprocess.TimeoutExpired:
            p.kill()
            out = f"waits.py {argv[0]} printed nothing within {VERB_BOUND_S} s"
        out = out.replace("\r", "")
        self.print_verb(f"{node} waits.py {argv[0]}", p.returncode, out)
        return p.returncode, out

    def run_waits(self, node, *argv):
        return self.read_child(node, argv, self.build_waits_process(node, *argv))

    def run_driver_on(self, node, *argv):
        self.check_bound()
        driver = launch.resolve_kit_dir("unattended", "unattended.sh", HERE) / "unattended.sh"
        p = subprocess.run([hosts.resolve_bash(driver.as_posix()), driver.as_posix(), *argv],
                           cwd=str(self.resolve_clone(node)), env=self.read_env(node), stdin=subprocess.DEVNULL,
                           capture_output=True, encoding="utf-8", errors="replace", timeout=VERB_BOUND_S)
        out = (p.stdout + p.stderr).replace("\r", "")
        self.print_verb(f"{node} unattended.sh {' '.join(argv[:2])}", p.returncode, out)
        return p.returncode, out

    def run_deploy_parents(self, build):
        """The loop kit's `deploy_items.py parents --build <build>` over clone `a`, as node `a`."""
        self.check_bound()
        tool = launch.resolve_kit_dir("loop", "deploy_items.py", HERE) / "deploy_items.py"
        p = subprocess.run([sys.executable, str(tool), "parents", "--build", build], cwd=str(self.clone),
                           env=self.read_env("a"), stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8",
                           errors="replace", timeout=VERB_BOUND_S)
        out = (p.stdout + p.stderr).replace("\r", "")
        self.print_verb("a deploy_items.py parents", p.returncode, out)
        return p.returncode, out

    def run_tick(self):
        """`resume-tick.sh --dry-run` over clone `a`, as node `a`."""
        self.check_bound()
        tick = launch.resolve_kit_dir("unattended", "resume-tick.sh", HERE) / "resume-tick.sh"
        p = subprocess.run([hosts.resolve_bash(tick.as_posix()), tick.as_posix(), "--repo", self.clone.as_posix(),
                            "--dry-run"], cwd=str(self.clone), env=self.read_env("a"), stdin=subprocess.DEVNULL,
                           capture_output=True, encoding="utf-8", errors="replace", timeout=VERB_BOUND_S)
        out = (p.stdout + p.stderr).replace("\r", "")
        self.print_verb("a resume-tick.sh --dry-run", p.returncode, out)
        return p.returncode, out

    def run_declare(self, node, record, build=FX, on=None, seconds=LONG_S, *flags):
        on = on or f"refs/gov/life/{build}"
        rc, out = self.run_waits(node, "declare", "owner-request", record, build, "--on", on, "--seconds",
                                 str(seconds), *flags)
        return rc, out, waits.derive_wait_id("owner-request", record, build)

    def read_refs(self, build=FX):
        out = self.run_git(self.origin, "for-each-ref", "--format=%(refname)", f"refs/gov/waits/{build}/")
        return [ln for ln in out.split("\n") if ln]

    def read_wait(self, wid, build=FX):
        """The keys of the remote's wait record, printed as one `-> ` line; {} where the remote holds none."""
        try:
            body = self.run_git(self.origin, "log", "-1", "--format=%B", f"refs/gov/waits/{build}/{wid}")
        except OSError:
            body = ""
        fields = dict(ln.split(": ", 1) for ln in body.split("\n") if ": " in ln)
        print(f"{SAY}: {self.case} · -> wait {wid} · {fields.get('state', 'absent')} · by {fields.get('by', '-')}",
              flush=True)
        return fields

    def read_items(self, wid, build=FX):
        subject = f"{owner_items.SAY} wait-deadline {build} {wid}"
        rows = [r for r in self.read_rows().values() if r[6].startswith(subject)]
        print(f"{SAY}: {self.case} · -> owner items {subject} · {len(rows)}", flush=True)
        return rows

    def read_wakes(self, wid):
        text = self.wakes.read_text(encoding="utf-8") if self.wakes.is_file() else ""
        return [ln for ln in text.split("\n") if ln.startswith(wid)]

    def write_on(self, ref):
        """One commit pushed at `ref` on the remote, as the awaited record's arrival -> the commit."""
        tree = self.run_git(self.clone, "mktree", input_text="")
        sha = self.run_git(self.clone, "commit-tree", tree, "-m", f"the record at {ref}")
        self.run_git(self.clone, "push", "-q", FX_REMOTE, f"{sha}:{ref}")
        return sha

    def run_git(self, cwd, *args, input_text=None):
        if input_text is None:
            return super().run_git(cwd, *args)
        p = subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, encoding="utf-8", errors="replace",
                           input=input_text, timeout=120,
                           env={k: v for k, v in os.environ.items() if not k.startswith("GIT_")})
        if p.returncode != 0:
            raise OSError(f"git {' '.join(args[:2])} exited {p.returncode}: {p.stderr.strip()[-200:]}")
        return p.stdout.strip()


@contextlib.contextmanager
def build_wait_world(case, plant):
    w = WaitWorld(case, plant, {FX: HELD} if case == "parent-landing" else None)
    try:
        yield w
    finally:
        w.remove()


def run_case_declare(w):
    """AC1: one key declared twice holds one ref; an unknown kind exits 2 and writes nothing."""
    rc, out, wid = w.run_declare("a", "r1")
    rc2, out2, _ = w.run_declare("a", "r1")
    refs = w.read_refs()
    bad = w.run_waits("a", "declare", "no-such-kind", "r1", FX, "--on", "-", "--seconds", "60")
    return [("AC1 the first declaration prints the I29 line",
             rc == 0 and re.search(rf"^wait — owner-request · r1 · {FX} · deadline \S+Z$", out, re.M), (rc, out)),
            ("AC1 the second prints wait — already open", rc2 == 0 and f"wait — already open · {wid}" in out2,
             (rc2, out2)),
            ("AC1 the remote holds one ref under the build", refs == [f"refs/gov/waits/{FX}/{wid}"], refs),
            ("AC1 an unknown kind exits 2 and writes nothing",
             bad[0] == 2 and "wait — refused" in bad[1] and w.read_refs() == refs, bad)]


def run_case_wake(w):
    """AC2: a sweep with `on` unchanged leaves the wait open; one after a commit at `on` wakes it by that commit."""
    _rc, _out, wid = w.run_declare("a", "r2")
    w.run_waits("a", "sweep")
    before = w.read_wait(wid).get("state")
    sha = w.write_on(f"refs/gov/life/{FX}")
    rc, out = w.run_waits("a", "sweep")
    after = w.read_wait(wid)
    return [("AC2 a sweep with on unchanged leaves it open", before == "open", before),
            ("AC2 a sweep after the record arrives reads woken, by that commit",
             rc == 0 and after.get("state") == "woken" and after.get("by") == sha
             and f"wait — woken · owner-request · r2 · {FX}" in out, (rc, out, after, sha))]


def run_case_unleased_request(w):
    """AC3: a woken owner-request wait on a build no lease holds runs the wake once under its cadence lease; on a
    build whose lease another node holds, none."""
    _rc, _out, wid = w.run_declare("a", "r3", build=FREE)
    w.write_on(f"refs/gov/life/{FREE}")
    first = w.run_waits("a", "sweep")
    once = len(w.read_wakes(wid))
    second = w.run_waits("a", "sweep")
    rc_l, lease = w.run_driver_on("a", "--lease", "status", "run", "wake", wid)
    status = ((lease.strip().split("\n") or [""])[0].split("\t") + [""] * 4)[3]
    w.run_driver_on("a", "--lease", "release", "build", HELD)
    held = w.run_driver_on("b", "--lease", "acquire", "build", HELD)
    _rc, _out, hid = w.run_declare("a", "r4", build=HELD)
    w.write_on(f"refs/gov/life/{HELD}")
    third = w.run_waits("a", "sweep")
    return [("AC3 the first sweep runs the wake once, its cadence lease landed",
             first[0] == 0 and once == 1 and rc_l == 0 and status == "landed", (first, once, lease)),
            ("AC3 the second sweep runs nothing", second[0] == 0 and len(w.read_wakes(wid)) == 1,
             (second, w.read_wakes(wid))),
            ("AC3 with the build lease live on node b, no wake runs",
             held[0] == 0 and third[0] == 0 and "wait — woken" in third[1] and not w.read_wakes(hid),
             (held, third, w.read_wakes(hid)))]


def run_case_owner_request_past(w):
    """AC4: an owner-request wait past its 1 s deadline, swept three times: one owner item, the wait raised."""
    rc, _out, wid = w.run_declare("a", "r5", seconds=1)
    time.sleep(PAST_S)
    sweeps = [w.run_waits("a", "sweep") for _ in range(3)]
    items, state = w.read_items(wid), w.read_wait(wid).get("state")
    return [("AC4 exactly one owner item wait-deadline is posted and the wait reads raised",
             rc == 0 and all(s[0] == 0 for s in sweeps) and len(items) == 1 and state == "raised",
             (sweeps, len(items), state))]


def run_case_two_nodes(w):
    """AC5: both clones sweep at once over one wait past its deadline: one wins, one item, the loser raises none."""
    rc, _out, wid = w.run_declare("a", "r6", on="-", seconds=1)
    w.run_waits("b", "show", FX)   # node b's first sighting of the declaration
    time.sleep(PAST_S)
    argv = ("sweep",)
    procs = {node: w.build_waits_process(node, *argv) for node in ("a", "b")}
    outs = {node: w.read_child(node, argv, p) for node, p in procs.items()}
    raised = [n for n, (_rc, out) in outs.items() if "wait — raised" in out]
    items = w.read_items(wid)
    return [("AC5 one node raises the wait, one item is posted, the other prints nothing raised",
             rc == 0 and len(raised) == 1 and len(items) == 1 and w.read_wait(wid).get("state") == "raised",
             (outs, len(items)))]


def run_case_dry_run_tick(w):
    """AC6: `resume-tick.sh --dry-run` with one wait past its deadline prints the would-be raise; the ref stays open."""
    rc, _out, wid = w.run_declare("a", "r7", on="-", seconds=1)
    time.sleep(PAST_S)
    trc, tout = w.run_tick()
    return [("AC6 the dry run prints wait — raised (dry-run) and the wait still reads open",
             rc == 0 and f"wait — raised · owner-request · r7 · {FX} · owner-item (dry-run)" in tout
             and w.read_wait(wid).get("state") == "open", (trc, tout))]


def run_case_closed_and_holder(w):
    """AC8: a closed timed wait and a holder-only one on tag b, both past their deadlines: a sweep from a leaves
    both, one from b raises only the second."""
    t0 = time.monotonic()
    _rc, _out, cid = w.run_declare("a", "r8", on="-", seconds=CLOSE_S)
    closed = w.run_waits("a", "close", "owner-request", "r8", FX)
    _rc, _out, hid = w.run_declare("b", "r9", FX, "-", 1, "--outcome", "holder-only")
    time.sleep(max(0.0, CLOSE_S + PAST_S - (time.monotonic() - t0)))
    w.run_waits("a", "sweep")
    from_a = (w.read_wait(cid).get("state"), w.read_wait(hid).get("state"))
    w.run_waits("b", "sweep")
    from_b = (w.read_wait(cid).get("state"), w.read_wait(hid).get("state"))
    return [("AC8 the close reads closed", closed[0] == 0 and "wait — closed" in closed[1], closed),
            ("AC8 a sweep from tag a leaves both as they are", from_a == ("closed", "open"), from_a),
            ("AC8 a sweep from tag b raises only the holder-only wait", from_b == ("closed", "raised"), from_b)]


def run_case_parent_landing(w):
    """DEPL-dShippedRelease-11 AC9: `deploy_items.py parents` holds fxWait for its parent fxHeld and declares the
    wait; the parent's `landed` notice wakes it; declared again and past its deadline, two sweeps raise it once, the
    parent route run once."""
    held = w.run_deploy_parents(FX)
    wid = waits.derive_wait_id("parent-landing", HELD, FX)
    declared = w.read_wait(wid)
    body = w.top / "landed.txt"
    body.write_text(w.run_git(w.clone, "rev-parse", "HEAD") + "\n", encoding="utf-8", newline="\n")
    posted = w.run_driver_on("a", "--mail", "post", HELD, "--to", f"build:{FX}", "--kind", "landed", "--subject",
                             f"landing {HELD}", "--pass", "01234567", body.as_posix())
    woke = w.run_waits("a", "sweep")
    woken = w.read_wait(wid).get("state")
    again = w.run_waits("a", "declare", "parent-landing", HELD, FX, "--on", f"refs/gov/mail/{HELD}/", "--seconds", "1")
    time.sleep(PAST_S)
    first = w.run_waits("a", "sweep")
    tip = w.run_git(w.origin, "rev-parse", f"refs/gov/waits/{FX}/{wid}")
    second = w.run_waits("a", "sweep")
    raised = [ln for ln in (first[1] + second[1]).split("\n") if ln.startswith("wait — raised · parent-landing")]
    routes = [ln for ln in (first[1] + second[1]).split("\n") if ln.startswith(f"parent-route — {FX} · {HELD} · ")]
    return [("AC9 a held parent exits 3 and declares one open wait on the parent's mailbox prefix",
             held[0] == 3 and declared.get("state") == "open" and declared.get("on") == f"refs/gov/mail/{HELD}/"
             and declared.get("outcome") == "parent-route", (held, declared)),
            ("AC9 the parent's landed notice wakes it",
             posted[0] == 0 and woke[0] == 0 and woken == "woken", (posted, woke, woken)),
            ("AC9 past its deadline two sweeps raise it once and run the parent route once",
             again[0] == 0 and w.read_wait(wid).get("state") == "raised" and len(raised) == 1
             and routes == [f"parent-route — {FX} · {HELD} · route none"], (again, first, second)),
            ("AC9 the second sweep writes nothing",
             second[0] == 0 and w.run_git(w.origin, "rev-parse", f"refs/gov/waits/{FX}/{wid}") == tip, second)]


def run_case_woken_twice(w):
    """DEPL-dShippedRelease-4 AC15: a wait on a whole namespace, declared again after its wake, wakes again under a lease of
    its own; the cache's own namespace stays refused."""
    on = "refs/gov/core-verdict/"
    bad = w.run_waits("a", "declare", "owner-request", "r9", FREE, "--on", "refs/gov/remote/", "--seconds", "60")
    refused = w.read_refs(FREE)
    ran, leases, wid = [], [], ""
    for n in (1, 2):
        rc, _out, wid = w.run_declare("a", "r9", build=FREE, on=on)
        w.write_on(f"{on}{n}")
        swept = w.run_waits("a", "sweep")
        ran.append((rc, swept[0], len(w.read_wakes(wid))))
        name = wid if n == 1 else f"{wid}-{n}"
        _rc, lease = w.run_driver_on("a", "--lease", "status", "run", "wake", name)
        leases.append(((lease.strip().split("\n") or [""])[0].split("\t") + [""] * 4)[3])
    again = w.run_waits("a", "sweep")
    return [("AC15 the cache's own namespace exits 2 and writes no wait",
             bad[0] == 2 and "wait — refused" in bad[1] and not refused, (bad, refused)),
            ("AC15 the first arrival under the namespace runs the wake, its lease the wait id's",
             ran[0] == (0, 0, 1) and leases[0] == "landed", (ran, leases)),
            ("AC15 declared again, the second arrival runs it again under <wait id>-2",
             ran[1] == (0, 0, 2) and leases[1] == "landed", (ran, leases)),
            ("AC15 a sweep with nothing declared again runs none", again[0] == 0 and len(w.read_wakes(wid)) == 2, again)]


def run_case_release_wait(w):
    """DEPL-dShippedRelease-5 AC4: a wait on every release's end is declared with its own outcome, and one naming no outcome
    or the cache's namespace is refused. Its build has no landing record, so the loop kit's program answers exit 1 each time:
    the outcome is run again by the next sweep, and so is the wake."""
    sha, on = w.run_git(w.clone, "rev-parse", "HEAD"), "refs/gov/release-exit/"

    def run_released(build, *flags):
        return w.run_waits("a", "declare", "deploy.released", sha, build, *flags)
    ok = run_released(FX, "--on", on, "--seconds", "0", "--outcome", "release-hold")
    bad = [run_released(FREE, "--on", on, "--seconds", "0", "--outcome", "no-such"),
           run_released(FREE, "--on", "refs/gov/remote/", "--seconds", "0", "--outcome", "release-hold")]
    refused = w.read_refs(FREE)
    wid = waits.derive_wait_id("deploy.released", sha, FX)
    time.sleep(PAST_S)
    raised = [w.run_waits("a", "sweep") for _ in (1, 2)]
    state = w.read_wait(wid).get("state")
    run_released(FREE, "--on", on, "--seconds", str(LONG_S))
    w.write_on(on + "0" * 40)
    woken = [w.run_waits("a", "sweep") for _ in (1, 2)]
    wake = f"wait — wake · deploy.released · {sha} · {FREE} · not done, so the next sweep runs it again"
    ask = f"deploy.released — {FX} · landing — {sha[:8]} · absent"
    return [("AC4 the kind, its outcome and the whole namespace are admitted",
             ok[0] == 0 and f"wait — deploy.released · {sha} · {FX} · deadline " in ok[1], ok),
            ("AC4 an outcome outside the table and the cache's namespace each exit 2 before any write",
             [rc for rc, _out in bad] == [2, 2] and not refused, (bad, refused)),
            ("S2 a raise whose outcome did not end the wait is run again by the next sweep, and raised once",
             ask in raised[0][1] and "wait — raised" in raised[0][1] and ask in raised[1][1] and "wait — again" in raised[1][1]
             and "raised 0" in raised[1][1] and state == "raised", (raised, state)),
            ("S2 a wake that did not get done is run again by the next sweep, and woken once",
             wake in woken[0][1] and "woken 1" in woken[0][1] and wake in woken[1][1] and "woken 0" in woken[1][1], woken)]


def run_case_close_undone(w):
    """The closing review's H1: one verdict wakes the closes of four landed builds, and none ends 0: a remote that did not answer, a bound, a
    landing somebody else held, and a filed red. The first three are run again by the next sweep, whose close ends 0, and by none
    after it; the fourth waits on for the next verdict, open under the deadline its close declared."""
    held = {}
    for record in CLOSE_EXITS:
        w.run_waits("a", "declare", "core-settled", record, FREE, "--on", CORE_ON, "--seconds", str(LONG_S))
        held[record] = waits.derive_wait_id("core-settled", record, FREE)
    w.write_on(CORE_ON + "1")
    sweeps = [w.run_waits("a", "sweep") for _ in range(3)]
    line = {r: f"wait — wake · core-settled · {r} · {FREE}" for r in CLOSE_EXITS}
    ran = {r: [[ln.partition(line[r])[2] for ln in out.split("\n") if ln.startswith(line[r])] for _rc, out in sweeps] for r in CLOSE_EXITS}
    calls = {r: len(w.read_wakes(f"close {r} ")) for r in CLOSE_EXITS}
    again = w.read_wait(held["filed"], FREE)
    undone = " · not done, so the next sweep runs it again"
    leases = [((w.run_driver_on("a", "--lease", "status", "run", "wake", held[r])[1].split("\n") or [""])[0].split("\t") + [""] * 4)[3]
              for r in ("held", "filed")]
    return [(f"H1 a close that exits {CLOSE_EXITS[r]} is not done, the next sweep runs it again, and one that ends 0 is over",
             ran[r] == [[undone], [""], []] and calls[r] == 2, (ran[r], calls[r], sweeps)) for r in ("dead", "cut", "held")] + [
            ("H1 the wake lease of the one that got done reads landed, and of the other released", leases == ["landed", "released"], leases),
            ("H1 a close that a filed red holds is asked once, and its wait stands open under the seconds it was given",
             ran["filed"] == [[undone], [], []] and calls["filed"] == 1 and (again.get("state"), again.get("deadline-seconds")) == (
                 "open", str(LEFT_S)), (ran["filed"], calls["filed"], again))]


def run_case_every_wake(w):
    """The closing review's H1, over the table: each wake of `WAIT_KINDS`, its program a stub, through `run_wait_wakes` itself. One that
    exits 2 is said as not done and its lease goes back with no `--as landed`; one that exits 0 is done. A wake added to the table is
    asked here with the rest."""
    kinds, got = [k for k, row in waits.WAIT_KINDS.items() if row["wake"]], {}
    for kind in kinds:
        for code in (2, 0):
            wait = {"kind": kind, "record": "r1", "build": FREE, "state": "woken", "id": "0" * 12, "outcome": "default"}
            leased, said = [], io.StringIO()
            with contextlib.redirect_stdout(said), mock.patch.multiple(
                    lifecycle, read_life_requests=lambda *_args: [{"id": "r1", "verb": "withdraw"}], apply_request=lambda *_args, code=code: code), \
                    mock.patch.multiple(owner_items, run_kit_verb=lambda *_args, code=code, **_more: (code, "stub\n", ""),
                                        run_driver=lambda *_args, **_more: (0, "")), \
                    mock.patch.multiple(waits, derive_wake_name=lambda _repo, wait: wait["id"], write_wake_lease=lambda _repo, _name, act, landed=True:
                                        (leased.append((act, landed)), (0, ""))[1]):
                waits.run_wait_wakes(w.clone, [wait], False)
            got[kind, code] = said.getvalue().strip().split("\n")[-1].endswith(" · not done, so the next sweep runs it again"), leased[-1:]
    return [("H1 the table has a wake to ask", len(kinds) >= 4, kinds)] + [
        (f"H1 the wake of {kind} is not done where its program exits 2, and is where it exits 0",
         (got[kind, 2], got[kind, 0]) == ((True, [("release", False)]), (False, [("release", True)])), (got[kind, 2], got[kind, 0]))
        for kind in kinds]


CASES = {"declare": run_case_declare, "wake": run_case_wake, "unleased-request": run_case_unleased_request,
         "owner-request-past": run_case_owner_request_past, "two-nodes": run_case_two_nodes,
         "dry-run-tick": run_case_dry_run_tick, "closed-and-holder": run_case_closed_and_holder,
         "parent-landing": run_case_parent_landing, "woken-twice": run_case_woken_twice, "release-wait": run_case_release_wait,
         "close-undone": run_case_close_undone, "every-wake": run_case_every_wake}
PLANTS = ("no-cas-no-raised-check", "id-by-time", "wake-unchanged", "wake-ignores-lease", "wake-keyed-by-id",
          "no-release-hold", "outcome-once")


def set_plant(plant):
    """The break `plant` applied to this child's `waits` module."""
    if plant == "no-cas-no-raised-check":
        write = waits.write_wait_state

        def write_won(repo, wait, state, by):
            rc, commit, why = write(repo, wait, state, by)
            return (0 if rc == 1 else rc), commit, why
        waits.write_wait_state = write_won
        waits.check_wait_raisable = lambda wait: True
        waits.WAIT_OUTCOMES["owner-item"]["run"] = lambda wait: owner_items.raise_owner_item(
            "wait-deadline", wait["build"], ["keep-waiting", "default"], "default", key=f"{wait['id']} {time.time_ns()}")
    elif plant == "id-by-time":
        waits.derive_wait_id = lambda kind, record, build: hashlib.sha256(
            f"{kind} {record} {build} {time.time_ns()}".encode("utf-8")).hexdigest()[:12]
    elif plant == "wake-unchanged":
        waits.check_wait_arrived = lambda wait, tip: True
    elif plant == "wake-ignores-lease":
        waits.check_wake_due = lambda wait, claims, name: wait["state"] == "woken"
        waits.write_wake_lease = lambda *_args: (0, "planted")
    elif plant == "wake-keyed-by-id":
        waits.derive_wake_name = lambda repo, wait: wait["id"]
    elif plant == "no-release-hold":
        del waits.WAIT_OUTCOMES["release-hold"]
    elif plant == "outcome-once":
        waits.WAIT_OUTCOMES["release-hold"].pop("again")


def run_child(plant, wakes, argv) -> int:
    """`--child`: the recording wake, the stand-in close, the holder-only outcome and the plant registered, then `waits.main(argv)`."""
    def write_wake_line(line):
        with open(wakes, "a", encoding="utf-8", newline="\n") as fh:
            fh.write(f"{line} {os.environ.get('GOV_NODE', '-')}\n")

    def write_wake_record(wait):
        write_wake_line(wait["id"])
        return True

    def run_planted_verb(home, anchor, argv, repo, *args, **more):
        """`owner_items.run_kit_verb`, but for a `--deploy close` of a record of `CLOSE_EXITS`: its planted exit once, then 0."""
        if argv[:2] != ["--deploy", "close"] or argv[3] not in CLOSE_EXITS:
            return run_kit_verb(home, anchor, argv, repo, *args, **more)
        record, path = argv[3], pathlib.Path(wakes)
        first = f"close {record} " not in (path.read_text(encoding="utf-8") if path.is_file() else "")
        write_wake_line(f"close {record}")
        if first and record == "filed":
            waits.declare_wait("core-settled", record, argv[2], CORE_ON, LEFT_S, repo=repo)
        return (CLOSE_EXITS[record] if first else 0), "the stand-in close\n", ""
    run_kit_verb, owner_items.run_kit_verb = owner_items.run_kit_verb, run_planted_verb
    waits.WAIT_KINDS["owner-request"]["wake"] = write_wake_record
    waits.WAIT_OUTCOMES["holder-only"] = {"holder-only": True, "run": None}
    set_plant(None if plant == "-" else plant)
    return waits.main(argv)


def run_fixture(name=None, plant=None) -> int:
    bad = 0
    for case in [name] if name else list(CASES):
        t0 = time.monotonic()
        try:
            with build_wait_world(case, plant) as w:
                results = CASES[case](w)
        except Exception as exc:  # noqa: BLE001 — a case that raised is a failed case, named
            results = [(f"{case} ran", False, f"{type(exc).__name__}: {exc}")]
        for check, ok, got in results:
            bad += not ok
            print(f"{SAY}: {'ok' if ok else 'FAIL'} · {case} · {check}{'' if ok else ' · %s' % (got,)}", flush=True)
        print(f"{SAY}: {case} · {int(time.monotonic() - t0)} s", flush=True)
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
    if argv[:1] == ["--child"] and len(argv) >= 3:
        return run_child(argv[1], argv[2], argv[3:])
    ap = argparse.ArgumentParser(prog="waits_fixture.py")
    ap.add_argument("--case", choices=sorted(CASES))
    ap.add_argument("--plant", choices=PLANTS)
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args(argv)
    if args.list:
        print("\n".join(CASES))
        return 0
    if not (args.case or args.plant):
        check_suite_grant(os.path.basename(sys.argv[0]), "the runtime waits fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    return run_fixture(args.case, args.plant)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
