#!/usr/bin/env python3
"""lifecycle_fixture.py — the lifecycle requests' fixture (TOOL-dWellOiledMachine-3 S11, the §7 arm).

    python lifecycle_fixture.py [--case <name>] [--plant <break>]   # every case, or one; exit 0 held, 1 a check failed
    python lifecycle_fixture.py --list                              # the case names

Each case builds its world with `owner_fixture.World`, the owner items' world builder: a bare remote and the clone
`a` under %TEMP% with a short name, the unattended conf with `RUN_CLAIMS` on, each build committed with a running
run-state file and its build lease held by fleet tag `a` as session `o48-s1`, and the case's policy planted with
`flow.wait-ceiling`, `run.owner-deadline` and `runtime.act-ceiling` small. This fixture adds the clone `b`, fleet
tag `b` as session `w18-b` with a node home of its own, as `waits_fixture.py` does. Every verb runs as a child
process in its node's clone through this file's `--child` form, which plants the terminal proof or withholds it,
applies the case's plant and runs the named module's `main`: the owner's terminal is a planted proof, since a win32
node has no pseudo-terminal to give a child. The unattended driver, the loop kit, the policy kit and the kickoff
engine are the ones `resolve_kit_dir` finds beside this kit, or the one tracked engine of this repository. Every
verb's last line and exit is printed as `lifecycle-fixture: <case> · <node> <verb> · exit <n> · <line>`, every check
as `lifecycle-fixture: ok|FAIL · <case> · <check>`, and the run ends `lifecycle-fixture: PASS|FAIL — <n> failed`.
A case past CASE_BOUND_S of wall clock fails, named; each verb is bounded by VERB_BOUND_S.

THE PLANTS, each a break the cases it names must catch, red: `no-snapshot`, a close with its snapshot step removed
(AC3, on `withdraw`; the witness reads no snapshot, so `witnesses` holds under it); `no-pause-wait`, a pause that declares no wait (AC2); `proof-ignored`, a request written without the
terminal proof (AC1); `scope-ignored`, every override read as `repository` (AC6); `since-ignored`, a reader taking a record of any age for one written since (`attend-release`);
`witness-ignores-leases`, a close
witness that reads no lease (AC8, red on the build whose move is recorded while its lease is live). A queued claim that replays over a tombstone and a wake run twice are breaks of
the unattended driver and of `waits.py`, staged there by whoever observes this arm (AC4, AC5).

The builds are `fxLife`, `fyLife` and `fzLife`, not the spec's `fx`, `fy` and `fz`: the slug grammar refuses a
two-letter slug. `fzLife` names `fxLife` its parent.

WHAT IT DOES NOT CHECK: a real terminal, which the planted proof stands for; a second node's clock; and the count of
`mailbox-message` records beyond the planted three, since the close's own quiesce question and notice are messages
the build wrote too.
"""
from __future__ import annotations

import argparse
import contextlib
import io
import os
import pathlib
import queue
import re
import subprocess
import sys
import threading
import time
from unittest import mock

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import FX_REMOTE  # noqa: E402  the fixtures' one remote name
import launch  # noqa: E402  the kit's inline resolve_kit_dir
import lifecycle  # noqa: E402  the kickoff engine's resolver; each verb runs in a child
import owner_fixture  # noqa: E402  the world builder this fixture extends
import owner_items  # noqa: E402  the driver's verbs
import waits  # noqa: E402  the wait id
import waits_fixture  # noqa: E402  the second node's clone and its environment

SAY = "lifecycle-fixture"
FX, FY, FZ = "fxLife", "fyLife", "fzLife"
#: The wall clock one case may take, and one verb in it (PINNED 2026-12-15).
CASE_BOUND_S = 1200
VERB_BOUND_S = 600
#: How long a case waits past a deadline it planted: the deadline is judged strictly after, in whole seconds.
PAST_S = 3
SMALL_HOURS = 0.0003
ATTESTED = "keepalive-reaped: yes\nparked-surfaced: yes\n"
#: The kits a close's record writers resolve inside the tree they write in, each named by one file it holds.
TREE_KITS = (("memory-tree", "record-kinds.toml"), ("loop", "loop_transition.py"), ("runtime", "session_binding.py"),
             ("policy", "policy.py"), ("unattended", "unattended.sh"), ("playbook", "render_playbook.py"))


def render_life_policy(**keys):
    keys.setdefault("flow.wait-ceiling", SMALL_HOURS)
    keys.setdefault("runtime.act-ceiling", SMALL_HOURS)
    return owner_fixture.render_policy(**keys)


class LifeWorld(waits_fixture.WaitWorld):
    """The owner items' world with the case's builds and policy, plus the clone `b` as `waits_fixture` builds it."""

    def __init__(self, case, plant=None, policy=None, builds=(FX,), parents=None, kits=False):   # noqa: PLR0913
        owner_fixture.World.__init__(self, case, policy or render_life_policy(), builds=builds, parents=parents,
                                     channel=False)
        self.started, self.plant = time.monotonic(), plant
        self.b, self.wakes = self.top / "b", self.top / "wakes.txt"
        self.run_git(self.top, "clone", "-q", str(self.origin), str(self.b))
        for k, v in (("user.email", "fx@life.test"), ("user.name", "life fixture"), ("core.autocrlf", "false"),
                     ("core.hooksPath", str(self.top / "no-hooks"))):
            self.run_git(self.b, "config", k, v)
        self.run_git(self.b, "remote", "set-head", FX_REMOTE, "-a")
        self.write_node_binding()
        # the two agent attestations `--abort` reads, as a run attests them before it ends
        for slug in builds:
            path = self.clone / "memory" / "builds" / slug / "RUN.md"
            path.write_bytes(path.read_bytes() + ATTESTED.encode("utf-8"))
        if kits:
            self.write_kit_copies()
        self.run_git(self.clone, "add", "-A")
        self.run_git(self.clone, "commit", "-q", "-m", "the run's attestations")
        self.run_git(self.clone, "push", "-q", FX_REMOTE, "main")

    def write_kit_copies(self):
        """The tracked files of each kit in TREE_KITS copied into the clone at the path this repository tracks them
        under, and the kickoff engine's folder beside them: the record door reads its registry from the tree it
        writes in, and the kickoff engine finds the card's record writer and the build anchor the same way."""
        top = pathlib.Path(self.run_git(HERE, "rev-parse", "--show-toplevel"))
        kits = [launch.resolve_kit_dir(home, anchor, HERE) for home, anchor in TREE_KITS]
        for kit in kits + [lifecycle.resolve_kickoff_engine(top).parent]:
            for rel in self.run_git(kit, "ls-files", "--full-name", "--", ".").split("\n"):
                if rel:
                    dest = self.clone / rel
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes((top / rel).read_bytes())

    def write_node_binding(self):
        """Node b's session binding, which the record door reads before b writes a lease."""
        path = waits_fixture.session_binding.resolve_binding_path(waits_fixture.SID_B, self.b)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(waits_fixture.session_binding.render_binding(
            {"session": waits_fixture.SID_B, "owner": "machine", "build": "none", "act": "none", "node": "b",
             "transcript": "none"}, []), encoding="utf-8", newline="\n")

    def print_verb(self, verb, rc, out):
        print(f"{SAY}: {self.case} · {verb} · exit {rc} · {owner_items.read_last_line(out)}", flush=True)

    def check_bound(self):
        if time.monotonic() - self.started > CASE_BOUND_S:
            raise TimeoutError(f"the case ran past its {CASE_BOUND_S} s bound")

    def run_child(self, node, module, *argv, proof=True, session=True):
        """(exit, output) of `<module>.main(argv)` in `node`'s clone, the proof planted or withheld, its session id
        taken away where `session` is false."""
        self.check_bound()
        env = self.read_env(node)
        if not session:
            env.pop("CLAUDE_CODE_SESSION_ID", None)
        p = subprocess.Popen([sys.executable, str(HERE / "lifecycle_fixture.py"), "--child", "yes" if proof else "no",
                              self.plant or "-", module, *argv], cwd=str(self.resolve_clone(node)),
                             env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
        try:
            out, _ = p.communicate(timeout=VERB_BOUND_S)
        except subprocess.TimeoutExpired:
            p.kill()
            out = f"{module} {argv[0]} printed nothing within {VERB_BOUND_S} s"
        out = out.replace("\r", "")
        self.print_verb(f"{node} {module}.py {argv[0]}", p.returncode, out)
        return p.returncode, out

    def run_life(self, *argv, node="a", proof=True):
        return self.run_child(node, "lifecycle", *argv, proof=proof)

    def run_sweep(self, node="a"):
        return self.run_child(node, "waits", "sweep")

    def read_tip(self, ref):
        """The remote's commit message at `ref`, or '' where it holds none."""
        try:
            return self.run_git(self.origin, "log", "-1", "--format=%B", ref)
        except OSError:
            return ""

    def read_lease_status(self, *name):
        rc, out = owner_items.run_driver(self.clone, "--lease", "status", *name)
        cells = (out.strip().splitlines() or [""])[0].split("\t")
        return cells[3] if len(cells) > 3 else out.strip()

    def read_build_files(self, slug, kind):
        folder = self.clone / "memory" / "builds" / slug / "build"
        return sorted(folder.glob(f"*-{kind}-*.md")) if folder.is_dir() else []

    def write_mail(self, node, subject):
        """One question from fxLife to `project`, posted from `node` -> its id."""
        body = self.top / f"{subject}.txt"
        body.write_bytes(f"the fixture's {subject}\n".encode("utf-8"))
        _rc, out = self.run_driver_on(node, "--mail", "post", FX, "--to", "project", "--kind", "question",
                                      "--subject", subject, "--default", "ok", str(body))
        m = re.search(r"^mail — posted ([0-9a-f]{12}) ", out, re.M)
        return m[1] if m else None


@contextlib.contextmanager
def build_life_world(case, plant, **kw):
    w = LifeWorld(case, plant, **kw)
    try:
        yield w
    finally:
        w.remove()


def run_case_request_record(w):
    """AC1: no proof, exit 2 and no ref; the proof, the tip carries verb: pause and `requests` prints it."""
    rc0, out0 = w.run_life("pause", FX, proof=False)
    absent = w.read_tip(f"refs/gov/life/{FX}")
    w.run_life("pause", FX)
    tip = w.read_tip(f"refs/gov/life/{FX}")
    rc2, listed = w.run_life("requests", FX, proof=False)
    return [("AC1 without the proof: exit 2, a proposal, no life ref",
             rc0 == 2 and "life — proposal" in out0 and not absent, (rc0, out0, absent)),
            ("AC1 with the proof: the tip carries verb: pause", "\nverb: pause\n" in f"\n{tip}\n", tip),
            ("AC1 read_life_requests prints it", rc2 == 0 and f"life — request · {FX} · pause" in listed, listed)]


def run_case_pause_ceiling(w):
    """AC2: a pause past flow.wait-ceiling raises one owner-write item; past run.owner-deadline decide parks the build,
    its lease released; a resume before the ceiling wakes its wait and raises none."""
    rc, out = w.run_life("pause", FX)
    req = re.search(r"^life — life\.request · \S+ · pause · ([0-9a-f]{12})$", out, re.M)
    wid = waits.derive_wait_id("pause", req[1], FX) if req else "-"
    w.run_sweep()
    time.sleep(PAST_S)
    w.run_sweep()
    subject = f"{owner_items.SAY} owner-write {FX} {wid}"
    items = [r for r in w.read_rows().values() if r[6] == subject]
    body = w.run_git(w.clone, "log", "-1", "--format=%B", items[0][9]) if items else ""
    time.sleep(PAST_S)
    w.read_rows()
    time.sleep(PAST_S)
    decide = w.run_child("a", "owner_items", "decide")
    state = w.read_state(items[0][0]) if items else "-"
    lease = w.read_lease(FX)
    # the park's run-state write, committed as the run commits its own records, so the next hold reads a clean tree
    w.run_git(w.clone, "add", "-A")
    w.run_git(w.clone, "commit", "-q", "--allow-empty", "-m", "the park's record")
    rc_r, _o = w.run_life("pause", FY)
    req_y = re.search(r"^life — life\.request · \S+ · pause · ([0-9a-f]{12})$", _o, re.M)
    wid_y = waits.derive_wait_id("pause", req_y[1], FY) if req_y else "-"
    resume = w.run_life("resume", FY)
    w.run_sweep()
    time.sleep(PAST_S)
    w.run_sweep()
    woken = w.read_wait(wid_y, FY).get("state")
    y_items = [r for r in w.read_rows().values() if r[6].startswith(f"{owner_items.SAY} owner-write {FY} ")]
    return [("AC2 the pause declares its wait", rc == 0 and req and w.read_wait(wid, FX).get("kind") == "pause",
             (rc, out)),
            ("AC2 past the ceiling one owner-write item offers resume, withdraw and stay-paused",
             len(items) == 1 and "options: resume+withdraw+stay-paused" in body, (len(items), body)),
            ("AC2 past run.owner-deadline decide parks it: acked, the build lease released",
             decide[0] == 0 and state == "acked" and lease == "released", (decide, state, lease)),
            ("AC2 a resume before the ceiling wakes the wait and posts no item",
             rc_r == 0 and resume[0] == 0 and woken == "woken" and not y_items, (rc_r, resume, woken, len(y_items)))]


def write_close_world(w, unit=True):
    """Three messages of fxLife on both tags, one left open, and a unit lease held on tag b -> the open one's id."""
    m1, m2, m3 = w.write_mail("a", "m1"), w.write_mail("b", "m2"), w.write_mail("a", "m3")
    for mid in (m1, m2):
        w.run_driver_on("a", "--mail", "ack", "project", mid or "none")
    if unit:
        w.run_driver_on("b", "--lease", "acquire", "unit", FX, f"TOOL-{FX}-1")
    return m3


def run_withdraw_through(w, *argv):
    """The close run, and run again after PAST_S while it waits on a unit holder -> every output, joined."""
    outs = []
    for _ in range(3):
        rc, out = w.run_life(*argv)
        outs.append(out)
        if rc != 3:
            return rc, "\n".join(outs)
        time.sleep(PAST_S)
    return rc, "\n".join(outs)


def run_case_withdraw(w):
    """AC3: the close over three messages, one open, with one dependent: the snapshot before any prune, the notice,
    the mail records, every lease withdrawn and the transition into withdrawn."""
    open_id = write_close_world(w)
    rc, out = run_withdraw_through(w, "withdraw", FX)
    snap, unlease = out.find("snapshot — fxLife · withdrawn"), out.find("life — life.unlease · fxLife")
    records = w.read_build_files(FX, "mailbox-message")
    texts = [p.read_text(encoding="utf-8") for p in records]
    # the notice is a message fxLife wrote, so `--unlease` prunes it with the rest: its copy is what stays
    notices = [t for t in texts if re.search(r"^(?:- )?\*\*Kind:\*\* withdrawn\s*$", t, re.M)
               and re.search(rf"^(?:- )?\*\*To:\*\* build:{FZ}\s*$", t, re.M)]
    # `mail-records` writes each message the build wrote `State: undisposed`, so the open one is told by its id
    undisposed = [t for t in texts if open_id and re.search(rf"^(?:- )?\*\*Id:\*\* {open_id}\s*$", t, re.M)
                  and re.search(r"^(?:- )?\*\*State:\*\* undisposed\s*$", t, re.M)]
    leases = (w.read_lease_status("build", FX), w.read_lease_status("unit", FX, f"TOOL-{FX}-1"))
    moves = w.run_git(w.clone, "log", "--format=%(trailers:key=Gov-Transition,valueonly)")
    return [("AC3 the close exits 0 and prints its snapshot before any mail ref is pruned",
             rc == 0 and 0 <= snap < unlease, (rc, out[-2000:])),
            ("AC3 the dependent was sent one withdrawn notice, its copy a mailbox-message record",
             len(notices) == 1 and "1 dependent(s)" in out, [t.split("\n")[0] for t in texts]),
            ("AC3 at least three mailbox-message records, the open one copied undisposed before the prune",
             len(records) >= 3 and len(undisposed) == 1, (open_id, texts)),
            ("AC3 every lease of the build reads withdrawn", leases == ("withdrawn", "withdrawn"), leases),
            ("AC3 the transition record names withdrawn on item.life.close",
             re.search(r"-> withdrawn · build=fxLife · item=item\.life\.close", moves) is not None, moves[-600:])]


def run_case_queued_replay(w):
    """AC4: a claim queued offline in clone b on the released build lease, the build withdrawn from a by the sweep's
    wake, then b's flush yields, the lease still withdrawn, and b's acquire is refused tombstone."""
    w.run_driver_on("a", "--lease", "release", "build", FX)
    w.run_driver_on("b", "--claims")
    url = w.run_git(w.b, "remote", "get-url", FX_REMOTE)
    w.run_git(w.b, "remote", "set-url", FX_REMOTE, str(w.top / "unreachable.git"))
    queued = w.run_driver_on("b", "--lease", "acquire", "build", FX)
    w.run_git(w.b, "remote", "set-url", FX_REMOTE, url)
    w.run_life("withdraw", FX)
    w.run_sweep()
    flush = w.run_driver_on("b", "--lease", "flush")
    lease = w.read_lease_status("build", FX)
    again = w.run_driver_on("b", "--lease", "acquire", "build", FX)
    return [("AC4 the queued claim's flush prints yield", "yield" in flush[1], (queued, flush)),
            ("AC4 the build lease still reads withdrawn", lease == "withdrawn", lease),
            ("AC4 an acquire over it is refused tombstone", again[0] != 0 and "tombstone" in again[1], again)]


def run_case_supersede(w):
    """AC4: supersede fxLife --by fyLife writes T5, the request carrying by: fyLife."""
    rc, out = run_withdraw_through(w, "supersede", FX, "--by", FY)
    tip = w.read_tip(f"refs/gov/life/{FX}")
    moves = w.run_git(w.clone, "log", "--format=%(trailers:key=Gov-Transition,valueonly)")
    return [("AC4 supersede records T5 and its request carries by: fyLife",
             rc == 0 and "\nby: fyLife\n" in f"\n{tip}\n"
             and re.search(r"-> superseded · build=fxLife · item=item\.life\.close", moves) is not None,
             (rc, out[-1500:], tip))]


def run_case_unleased_withdraw(w):
    """AC5: a withdraw on a released build lease is requested and writes no tombstone; the next sweep closes it under
    the wake's cadence lease; a second sweep runs nothing."""
    w.run_driver_on("a", "--lease", "release", "build", FX)
    rc, out = w.run_life("withdraw", FX)
    req = re.search(r"^life — requested · fxLife · withdraw · ([0-9a-f]{12})$", out, re.M)
    before = w.read_lease_status("build", FX)
    wid = waits.derive_wait_id("owner-request", req[1], FX) if req else "-"
    first = w.run_sweep()
    after = w.read_lease_status("build", FX)
    wake = w.read_lease_status("run", "wake", wid)
    second = w.run_sweep()
    return [("AC5 the withdraw prints life — requested and writes no tombstone",
             rc == 0 and req and before == "released", (rc, out, before)),
            ("AC5 the next sweep closes it under run/wake/<wait id>",
             first[0] == 0 and after == "withdrawn" and wake == "landed", (first, after, wake)),
            ("AC5 a second sweep runs nothing", second[0] == 0 and "life — " not in second[1], second)]


def run_case_request_undone(w):
    """The closing review's H1, on the owner's request: whether its wake is over. A step that did not complete, a remote that did not
    answer and a fresh wait nobody could declare are not, so the next sweep runs it again; a request applied, one that waits on a
    fresh wait and one no try can apply are, the last on a line that says why. A pause the owner took back is not applied late."""
    def run_wake(held, code=0, declared=0, read=None):
        """`(what the wake of request r1 answers, what it said)` over the life ref `held`, newest first."""
        said, fresh = io.StringIO(), mock.Mock(return_value=declared)
        with contextlib.redirect_stdout(said), mock.patch.multiple(
                lifecycle, read_life_requests=read or (lambda *_args: held), apply_request=lambda *_args: code, read_wait_seconds=lambda _repo: 60), \
                mock.patch.object(owner_items, "run_driver", lambda *_args: (0, "")), mock.patch.object(waits, "declare_wait", fresh):
            return lifecycle.wake_request({"build": FX, "record": "r1"}), said.getvalue(), fresh.call_count
    close, pause, resume = ({"id": rid, "verb": verb} for rid, verb in (("r1", "withdraw"), ("r1", "pause"), ("r2", "resume")))
    rows = (("a request applied", True, "", 0, run_wake([close])), ("a step refused, exit 2", False, "", 0, run_wake([close], 2)),
            ("a write that lost, exit 1", False, "", 0, run_wake([close], 1)),
            ("a close waiting on a holder, its fresh wait declared", True, "", 1, run_wake([close], 3)),
            ("the same, and that wait not written", False, "", 1, run_wake([close], 3, 2)),
            ("a remote that did not answer", False, "refused", 0, run_wake(None, read=mock.Mock(side_effect=lifecycle.Refused("no answer")))),
            ("a request nobody wrote", True, "no request r1", 0, run_wake([resume])),
            ("a pause the owner has resumed since", True, "overtaken by resume · r2", 0, run_wake([resume, pause], 2)),
            ("a withdrawal with a newer request on it", False, "", 0, run_wake([resume, close], 2)))
    out = [(f"H1 {what}: the wake is {'over' if over else 'not done'}", got[0] is over and says in got[1] and got[2] == fresh, got)
           for what, over, says, fresh, got in rows]
    with contextlib.redirect_stdout(io.StringIO()), mock.patch.object(lifecycle, "read_life_requests", lambda *_args: [{"id": "r1", "verb": "attend"}]):
        odd = lifecycle.wake_request({"build": FX, "record": "r1"})
    return out + [("H1 a verb no step list applies: the wake is over", odd is True, odd)]


def run_case_attend(scope):
    """AC6: attend --value confirm-steps under one scope, read by the writing session, another session and another
    build; unattend reads unattended."""
    def run(w):
        rc, out = w.run_life("attend", FX, "--value", "confirm-steps")
        mine = w.run_life("attendance", "--build", FX, proof=False)[1].strip().split("\n")[-1]
        other = w.run_life("attendance", "--build", FX, node="b", proof=False)[1].strip().split("\n")[-1]
        build = w.run_life("attendance", "--build", FY, proof=False)[1].strip().split("\n")[-1]
        w.run_life("unattend", FX)
        after = w.run_life("attendance", "--build", FX, proof=False)[1].strip().split("\n")[-1]
        want = {"session": ("confirm-steps", "unattended", "unattended"),
                "build": ("confirm-steps", "confirm-steps", "unattended"),
                "repository": ("confirm-steps", "confirm-steps", "confirm-steps")}[scope]
        return [(f"AC6 {scope}: attend writes the override", rc == 0 and w.read_tip("refs/gov/attendance"), (rc, out)),
                (f"AC6 {scope}: the writer, another session, another build read {want}", (mine, other, build) == want,
                 (mine, other, build)),
                (f"AC6 {scope}: unattend reads unattended", after == "unattended", after)]
    return run


def write_fast_record(w):
    """The owner's newest record written again behind itself, as a node whose clock runs a minute fast would stamp it."""
    tip = w.run_git(w.origin, "rev-parse", "refs/gov/attendance")
    fast = re.sub(r"^written-utc: .*$", f"written-utc: {waits.derive_utc(time.time() + 60)}",
                  w.read_tip("refs/gov/attendance"), flags=re.M)
    w.run_git(w.clone, "push", "-q", FX_REMOTE,
              w.run_git(w.clone, "commit-tree", "HEAD^{tree}", "-p", tip, "-m", fast) + ":refs/gov/attendance")


def run_case_attend_release(w):
    """TOOL-aProppedDoor-3 AC3, AC4 and AC7: `attend --repo` from another folder, the owner's record as a release read
    since an instant and past a tip, the wait that ends on it, the confirmation of a held tag, and the cached reads. Round
    2 of the closing review adds the word `none` as a mark, a wait that outlasts a mark its clone lacks, and a ref
    rewritten since the mark; round 3, that such a ref ends the wait too."""
    since_none = ("attendance", "--build", FX, "--since", lifecycle.NO_TIP)
    bare, unmet = w.run_life("attendance", "--build", FX, "--tip", proof=False), w.run_life(*since_none, proof=False)
    rc_old, _out = w.run_life("attend", FX, "--value", "confirm-steps")
    old = w.read_tip("refs/gov/attendance")
    first = w.run_life(*since_none, proof=False)
    time.sleep(PAST_S)
    since = waits.derive_utc(time.time())
    read = ("attendance", "--build", FX, "--since", since)
    none = w.run_life(*read, proof=False)
    wait = subprocess.Popen([sys.executable, str(HERE / "lifecycle_fixture.py"), "--child", "no", w.plant or "-",
                             "lifecycle", *read, "--wait"], cwd=str(w.clone), env=w.read_env("a"),
                            stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            encoding="utf-8", errors="replace")
    time.sleep(PAST_S)
    early = wait.poll()
    p = subprocess.run([sys.executable, str(HERE / "lifecycle_fixture.py"), "--child", "yes", w.plant or "-", "lifecycle",
                        "attend", FX, "--value", "confirm-steps", "--repo", str(w.clone)], cwd=str(w.top),
                       env=w.read_env("a"), stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8",
                       errors="replace", timeout=VERB_BOUND_S)
    wrote, t0 = p.returncode, time.monotonic()
    try:
        said, _ = wait.communicate(timeout=60)
    except subprocess.TimeoutExpired:
        wait.kill()
        said = "the wait did not end within 60 s"
    took = time.monotonic() - t0
    found = w.run_life(*read, proof=False)
    write_fast_record(w)
    mark = w.run_life("attendance", "--build", FX, "--tip", proof=False)[1].strip().split("\n")[-1]
    stood = mark == w.run_git(w.origin, "rev-parse", "refs/gov/attendance")
    held = w.run_life("attendance", "--build", FX, "--since", mark, proof=False)
    lost = w.run_life("attendance", "--build", FX, "--since", "0" * 40, proof=False)
    # node b has fetched no record: its wait opens with the remote gone, says both reasons, and outlasts them
    far = w.resolve_clone("b")
    home = w.run_git(far, "remote", "get-url", FX_REMOTE)
    w.run_git(far, "remote", "set-url", FX_REMOTE, str(w.top / "unreachable.git"))
    late = subprocess.Popen([sys.executable, str(HERE / "lifecycle_fixture.py"), "--child", "no", "quick-fetch",
                             "lifecycle", "attendance", "--build", FX, "--since", mark, "--wait"], cwd=str(far),
                            env=w.read_env("b"), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    # read by a thread, since a wait that says one reason alone would hold a read of its pipe to its own ceiling
    lines, doubts = queue.Queue(), []
    pump = threading.Thread(target=lambda: [lines.put(line) for line in late.stdout], daemon=True)
    pump.start()
    with contextlib.suppress(queue.Empty):
        while len(doubts) < 2:
            doubts.append(lines.get(timeout=60))
    if len(doubts) < 2:
        late.kill()
    w.run_git(far, "remote", "set-url", FX_REMOTE, home)
    odd = w.run_life("attend", FX, "--confirm", "item.build.nothing")
    yes = w.run_life("attend", FX, "--confirm", "item.design.exit")
    past = w.run_life("attendance", "--build", FX, "--since", mark, proof=False)
    try:
        late.wait(timeout=120)
        pump.join(timeout=60)
        outlast = "".join(lines.queue)
    except subprocess.TimeoutExpired:
        late.kill()
        outlast = "the wait did not end within 120 s"
    head = w.run_git(w.clone, "rev-parse", "HEAD")
    url = w.run_git(w.clone, "remote", "get-url", FX_REMOTE)
    w.run_git(w.clone, "remote", "set-url", FX_REMOTE, str(w.top / "unreachable.git"))
    away = w.run_life(*read, proof=False)
    cached = w.run_life("attendance", "--build", FX, "--confirms", "--cached", proof=False)
    w.run_git(w.clone, "remote", "set-url", FX_REMOTE, url)
    adds = [w.run_life("attendance", "--build", b, "--cached", "--adds", "ask-live", proof=False)[0] for b in (FX, FY)]
    # the ref's last record again on a root of its own: the same words and stamp under a commit the mark does not hold
    w.run_git(w.clone, "push", "-q", "-f", FX_REMOTE, w.run_git(
        w.clone, "commit-tree", "HEAD^{tree}", "-m", w.read_tip("refs/gov/attendance")) + ":refs/gov/attendance")
    again = w.run_life("attendance", "--build", FX, "--since", mark, proof=False)
    stuck = subprocess.Popen([sys.executable, str(HERE / "lifecycle_fixture.py"), "--child", "no", w.plant or "-",
                              "lifecycle", "attendance", "--build", FX, "--since", mark, "--wait"], cwd=str(w.clone),
                             env=w.read_env("a"), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                             stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    try:
        ended, _ = stuck.communicate(timeout=60)
    except subprocess.TimeoutExpired:
        stuck.kill()
        ended = "the wait did not end within 60 s"
    # one look that git failed, behind a fetch that answered, and the record at the next
    looks = mock.Mock(side_effect=[lifecycle.Refused("one failed look"), [{"value": "confirm-steps"}]])
    with mock.patch.multiple(lifecycle, read_owner_records=looks, read_node_tag=mock.Mock(), WAIT_LOOK_S=0,
                             read_wait_seconds=lambda repo: 60):
        try:
            once = lifecycle.run_wait(str(w.clone), FX, mark)
        except lifecycle.Refused as exc:
            once = exc
    return [("R2 where no record is: --tip prints none, exit 0, and --since none exits 1",
             (bare[0], bare[1].strip(), unmet[0]) == (0, lifecycle.NO_TIP, 1), (bare, unmet)),
            ("R2 the first record of the repository is past none: exit 0", first[0] == 0 and "confirm-steps" in first[1], first),
            ("R2 a wait whose clone lacks the marked commit outlasts the outage, both reasons said",
             late.returncode == 0 and all("the wait goes on" in d for d in doubts) and "confirm-steps" in outlast,
             (late.returncode, doubts, outlast)),
            ("R3 one failed look does not end the wait", once == {"value": "confirm-steps"}, once),
            ("R3 a wait on a rewritten ref ends at its second look: exit 2, saying so",
             stuck.returncode == 2 and "does not descend from" in ended and "the wait goes on" not in ended,
             (stuck.returncode, ended)),
            ("R2 a record moved to a rewritten ref is no answer: exit 2, saying so",
             again[0] == 2 and "does not descend from" in again[1], again),
            ("PD3 AC4 a record older than the instant is none: exit 1", rc_old == 0 and old and none[0] == 1, none),
            ("PD3 AC4 the wait stands while there is none, and ends 0 within 20 s of the record",
             early is None and wait.returncode == 0 and took < 20, (early, wait.returncode, int(took), said)),
            ("PD3 AC3 attend --repo writes from another folder", wrote == 0 and w.read_tip("refs/gov/attendance") != old,
             (wrote, p.stdout)),
            ("PD3 AC4 the record since the instant: exit 0, its value", found[0] == 0 and "confirm-steps" in found[1], found),
            ("PD3 R1 a record the hold found on the ref is none, though a fast clock stamped it later",
             stood and held[0] == 1, (stood, mark, held)),
            ("PD3 R1 the next record past that tip: exit 0", past[0] == 0, past),
            ("PD3 R1 a tip this clone does not hold: exit 2, never an answer", lost[0] == 2, lost),
            ("PD3 AC7 an unheld tag is refused, the held ones named",
             odd[0] == 2 and "item.build.nothing" in odd[1] and "held: item.design.exit" in odd[1], odd),
            ("PD3 the confirmation prints its tag and HEAD, from the cache too with the remote gone",
             yes[0] == 0 and cached[0] == 0 and f"confirm · item.design.exit · {head} · " in cached[1], (yes, cached)),
            ("PD3 AC4 a remote that does not answer: exit 2, never none", away[0] == 2, away),
            ("PD3 --adds: 0 for the attended build, 1 for the other", adds == [0, 1], adds)]


def run_case_attend_sessionless(w):
    """TOOL-aProppedDoor-3 AC9: under `attendance.scope` `session`, a terminal with no session is refused by name."""
    rc, out = w.run_child("a", "lifecycle", "attend", FX, session=False)
    return [("PD3 AC9 exit 2 naming attendance.scope, nothing written",
             rc == 2 and "attendance.scope" in out and not w.read_tip("refs/gov/attendance"), (rc, out))]


def run_case_supersede_no_by(w):
    """AC7: supersede with no --by exits 2 naming the flag and writes nothing."""
    rc, out = w.run_life("supersede", FX)
    return [("AC7 exit 2 naming --by, no life ref",
             rc == 2 and "--by" in out and not w.read_tip(f"refs/gov/life/{FX}"), (rc, out))]


def run_case_witnesses(w):
    """AC8: item.life.close not witnessed before the withdrawal, witnessed after it; and not witnessed where the move
    is recorded while the build lease is still live, which is the lease half of the witness."""
    before = w.run_life("witness", FX, "item.life.close", proof=False)
    moved = owner_items.run_kit_verb("loop", "loop_transition.py",
                                     ["record", "--build", FY, "--from", "planning", "--item", "item.life.close",
                                      "--outcome", "withdrawn", "--witness", "HEAD", "--fact", "pushed=no"],
                                     w.clone, timeout=VERB_BOUND_S)
    leased = w.run_life("witness", FY, "item.life.close", proof=False)
    rc, out = run_withdraw_through(w, "withdraw", FX)
    after = w.run_life("witness", FX, "item.life.close", proof=False)
    return [("AC8 before the close: not witnessed, exit 1", before[0] == 1 and "not witnessed" in before[1], before),
            ("AC8 the move recorded and the build lease live: not witnessed, exit 1",
             moved[0] == 0 and leased[0] == 1 and "not witnessed" in leased[1], (moved, leased)),
            ("AC8 after the close: witnessed, exit 0", rc == 0 and after[0] == 0 and "· witnessed" in after[1],
             (rc, out[-1500:], after))]


#: Each case: its function, and the world's keywords.
CASES = {"request-record": (run_case_request_record, {}),
         "pause-ceiling": (run_case_pause_ceiling, {"builds": (FX, FY)}),
         "withdraw": (run_case_withdraw, {"builds": (FX, FZ), "parents": {FZ: FX}, "kits": True}),
         "queued-replay": (run_case_queued_replay, {"kits": True}),
         "supersede": (run_case_supersede, {"builds": (FX, FY), "kits": True}),
         "unleased-withdraw": (run_case_unleased_withdraw, {"kits": True}),
         "request-undone": (run_case_request_undone, {}),
         **{f"attend-{s}": (run_case_attend(s), {"builds": (FX, FY),
                                                 "policy": render_life_policy(**{"attendance.scope": s})})
            for s in ("session", "build", "repository")},
         "attend-release": (run_case_attend_release, {"builds": (FX, FY), "policy": render_life_policy(
             **{"attendance.scope": "build", "flow.wait-ceiling": 1})}),
         "attend-sessionless": (run_case_attend_sessionless, {"policy": render_life_policy(
             **{"attendance.scope": "session"})}),
         "supersede-no-by": (run_case_supersede_no_by, {}),
         "witnesses": (run_case_witnesses, {"builds": (FX, FY), "kits": True})}
PLANTS = ("no-snapshot", "no-pause-wait", "proof-ignored", "scope-ignored", "since-ignored", "witness-ignores-leases")


def set_plant(plant, lifecycle):
    """The break `plant` applied to this child's `lifecycle` module, which `waits`' wake imports too."""
    if plant == "no-snapshot":
        lifecycle.run_snapshot = lambda repo, slug, state: 0
    elif plant == "no-pause-wait":
        lifecycle.write_pause_wait = lambda repo, req, seconds: 0
    elif plant == "proof-ignored":
        lifecycle.profile.check_terminal_proof = lambda: "tty-cli"
    elif plant == "scope-ignored":
        read = lifecycle.read_overrides
        lifecycle.read_overrides = lambda repo: [{**o, "scope": "repository"} for o in read(repo)]
    elif plant == "quick-fetch":   # no break: a wait whose next fetch follows its next look
        lifecycle.WAIT_FETCH_S = 1
    elif plant == "since-ignored":
        records = lifecycle.read_owner_records
        lifecycle.read_owner_records = lambda repo, build, since="": records(repo, build)
    elif plant == "witness-ignores-leases":
        # the witness alone, so the close itself still runs and the case reds on the witness
        lifecycle.check_life_witness = lambda slug, item, repo=None: any(
            lifecycle.check_close_recorded(repo or os.getcwd(), slug, s) for s in lifecycle.CLOSES.values())


def run_child(proof, plant, module, argv) -> int:
    """`--child`: the proof planted or withheld and the plant applied, then `<module>.main(argv)`."""
    lifecycle.profile.check_terminal_proof = (lambda: "tty-cli") if proof == "yes" else (lambda: None)
    set_plant(None if plant == "-" else plant, lifecycle)
    return {"lifecycle": lifecycle, "waits": waits, "owner_items": owner_items}[module].main(argv)


def run_fixture(name=None, plant=None) -> int:
    bad = 0
    for case in [name] if name else list(CASES):
        fn, kw = CASES[case]
        t0 = time.monotonic()
        try:
            with build_life_world(case, plant, **kw) as w:
                results = fn(w)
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
    if argv[:1] == ["--child"] and len(argv) >= 4:
        return run_child(argv[1], argv[2], argv[3], argv[4:])
    ap = argparse.ArgumentParser(prog="lifecycle_fixture.py")
    ap.add_argument("--case", choices=sorted(CASES))
    ap.add_argument("--plant", choices=PLANTS)
    ap.add_argument("--list", action="store_true")
    args = ap.parse_args(argv)
    if args.list:
        print("\n".join(CASES))
        return 0
    if not (args.case or args.plant):
        check_suite_grant(os.path.basename(sys.argv[0]), "the runtime lifecycle fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
    return run_fixture(args.case, args.plant)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
