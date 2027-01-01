#!/usr/bin/env python3
"""unit_holder.py — a unit of a leased build offered to another session or node as `build.unit-holders` says
(TOOL-dWellOiledMachine-41).

    python unit_holder.py offer <slug> <unit> --to <fleet tag>[/<session>]   0 written · 1 refused · 2 not written
    python unit_holder.py fixture [--plant no-key|no-branch-check]          AC1-AC5 over a bare remote and two clones

THE KEY (S1). `read_unit_holders(repo)` reads `build.unit-holders`, `any-session` or `driver-only`, once per verb
through the policy kit's `policy.py get` as a process (`conformance.read_policy_value`). A refused read, or a value
the key does not allow, reads `driver-only`, the narrower value, with one `unit holders — NOTE · <why>` line on
stderr: deny by default.

THE OFFER (S2). `run_unit_offer(repo, slug, unit, target)` first asks whether this session holds the build lease
`refs/gov/leases/<slug>/build`: the loop kit's `placement.read_lease_class`, the kit found by the inline
`resolve_kit_dir` and imported, as the record door's `read_mint_authority` does, so the lease comparison stays
one. No loop kit, or any answer but `mine`, prints `offer refused — not the driver · <slug>`, exit 1, the class's
fact on stderr. Then `check_unit_offer(value, target, holder)` refuses, under `driver-only`, every target but the
build lease's own holder `<fleet tag>/<session>`, read from `--lease status build <slug>`:
`offer refused — driver-only · <slug>/unit/<unit> · <target>`, exit 1, before any write. Otherwise the offer is
the unattended driver's `--lease offer unit <slug> <unit> --to <target>` (TOOL-dPlacedRequest-20 S1), its lines
and exit passed through.

THE DECISIONS (S5). `read_holder_decisions(repo, slug, unit)`, which `workspace.integrate_unit` calls after it
merges the unit branch, prints one `holder decision — <unit> · <key>` line for each register
`refs/gov/decisions/<slug>/<key>` whose `session` is the unit lease's holder, the registers fetched from the remote
into `refs/gov/remote/decisions/<slug>/` as `--register` caches them, and one for each `Decided:` trailer on the
range the build tip's merge brought in. The unit lease is read only where a register exists.

The other halves live where their seams are: the door's `check_holder_lease` (`gov_record.py`) refuses a holder's
unit-lease write under `driver-only` (S3); `workspace.allocate_workspace(..., held=True)` gives a held unit its
per-unit worktree whatever `build.worktree` says (S4); `workspace.check_holder_branch` refuses a unit branch carrying
a transition or another unit's pass (S6).

WHAT IT DOES NOT CHECK: a holder's push outside the commit queue; whether a `Decided:` trailer was the holder's or
the driver's own on the unit branch, both printed; a register whose writer unset its session id, which reads
`absent` and is no holder's.
"""
from __future__ import annotations

import contextlib
import io
import os
import pathlib
import subprocess
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from bindings import FX_REMOTE, remove_tree  # noqa: E402  the fixtures' remote, and the tree removal
import cadence  # noqa: E402 - the unattended kit's driver, found once
import commit_queue  # noqa: E402
import conformance  # noqa: E402 - the one `policy.py get` reader
import facts  # noqa: E402 - the remote ladder
import hosts  # noqa: E402
import workspace  # noqa: E402

SAY = "unit-holder"
KEY = "build.unit-holders"
VALUES = ("any-session", "driver-only")
CASE_BOUND = 600   # seconds one fixture case may take, its driver calls included


# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir


def read_unit_holders(repo) -> str:
    """S1: `build.unit-holders` at `repo`; `driver-only` with one NOTE line where it is not read or not allowed."""
    lines, why = conformance.read_policy_value(KEY, cwd=str(repo))
    value = lines[0].strip() if lines else ""
    if value in VALUES:
        return value
    why = why or (f"{KEY} reads {value!r}, none of {', '.join(VALUES)}" if value else "policy.py get printed nothing")
    print(f"unit holders — NOTE · {why}; {KEY} reads driver-only", file=sys.stderr)
    return "driver-only"


def read_lease_class(repo, slug) -> str:
    """The loop kit's class of the build lease of `slug` for this session: `mine`, `free` or the failing fact."""
    try:
        loop = resolve_kit_dir("loop", "placement.py", HERE)
    except LookupError as exc:
        return f"no loop kit reads the build lease: {exc}"
    if str(loop) not in sys.path:
        sys.path.insert(0, str(loop))
    import placement  # noqa: E402  the loop kit's lease comparison, kept one (§8 F4)
    return placement.read_lease_class(repo, slug)


def check_unit_offer(value, target, holder):
    """S2: None where `value` admits an offer to `target`; else `driver-only`, which admits only `holder`, the build
    lease's own `<fleet tag>/<session>`."""
    return None if value == "any-session" or (holder and target == holder) else "driver-only"


def run_driver(repo, *args) -> tuple:
    """(exit, output lines) of the unattended driver run in `repo`, bounded; its `NOTE` lines dropped."""
    sh = cadence.resolve_unattended_sh()
    p = subprocess.run([hosts.resolve_bash(str(sh)), str(sh), *args], cwd=str(repo), stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=cadence.VERB_BOUND)
    return p.returncode, [ln for ln in (p.stdout + p.stderr).replace("\r", "").split("\n")
                          if ln and not ln.startswith("unattended: NOTE")]


def run_unit_offer(repo, slug, unit, target) -> int:
    """S2: the offer of `unit` to `target`, written only by the build's driver and only as the key admits."""
    value = read_unit_holders(repo)
    cls = read_lease_class(repo, slug)
    if cls != "mine":
        print(f"offer refused — not the driver · {slug}")
        print(f"{SAY}: the build lease reads {cls}", file=sys.stderr)
        return 1
    row = workspace.read_lease_row(repo, f"{workspace.LEASE_NS}{slug}/build")
    holder = f"{row[1]}/{row[2]}" if isinstance(row, list) else None
    why = check_unit_offer(value, target, holder)
    if why:
        print(f"offer refused — {why} · {slug}/unit/{unit} · {target}")
        return 1
    try:
        rc, lines = run_driver(repo, "--lease", "offer", "unit", slug, unit, "--to", target)
    except (LookupError, OSError, subprocess.TimeoutExpired) as exc:
        rc, lines = 2, [f"offer not written — the driver did not run: {exc}"]
    print("\n".join(lines))
    return rc


def read_decision_registers(repo, slug) -> list:
    """[(key, session)] of every decision register of `slug`: the remote's, fetched into this node's cache ref, else
    this repository's own where it names no remote. No register, and the ladder's reason on stderr, where a declared
    landing branch cannot be followed: the merge it is read after stands, so it does not raise."""
    ns = f"refs/gov/decisions/{slug}/"
    remote, _branch, _observed, refusal = facts.resolve_remote(repo)
    if refusal.startswith(".governance/landing-branch at "):
        print(f"{SAY}: the decision registers of {slug} were not read · {refusal}", file=sys.stderr)
        return []
    if remote:
        cache = f"refs/gov/remote/decisions/{slug}/"
        commit_queue.run_git(repo, "fetch", "-q", "--no-tags", "--no-write-fetch-head", remote, f"+{ns}*:{cache}*")
        ns = cache
    rc, out, _err = commit_queue.run_git(repo, "for-each-ref", "--format=%(refname)", ns)
    regs = []
    for ref in out.splitlines() if rc == 0 else []:
        body = commit_queue.run_git(repo, "log", "-1", "--format=%B", ref, "--")[1]
        sess = next((ln[len("session: "):].strip() for ln in body.splitlines() if ln.startswith("session: ")), "")
        regs.append((ref[len(ns):], sess))
    return regs


def read_holder_decisions(repo, slug, unit) -> list:
    """S5: the `holder decision — <unit> · <key>` lines, printed: each register whose session is the unit lease's
    holder, then each `Decided:` trailer the build tip's merge brought in."""
    lines = []
    regs = read_decision_registers(repo, slug)
    if regs:
        row = workspace.read_lease_row(repo, f"{workspace.LEASE_NS}{slug}/unit/{unit}")
        holder = row[2] if isinstance(row, list) else None
        lines += [f"holder decision — {unit} · {key}" for key, sess in regs if holder and sess == holder]
    rc, out, _err = commit_queue.run_git(repo, "rev-list", "--parents", "-n", "1", workspace.derive_build_branch(slug))
    tip = out.split() if rc == 0 else []
    if len(tip) == 3:
        for c in workspace.read_commits(repo, [f"{tip[1]}..{tip[2]}"], ["Decided"]):
            lines += [f"holder decision — {unit} · {v}" for v in c["trailers"]["Decided"] if v]
    for line in lines:
        print(line)
    return lines


# ---- the fixture (§7's arm): a bare remote and clones `na` (session A, node a) and `nb` (session B, node b) ----
FX = "fxHold"   # not the spec's `fx`: the slug grammar refuses a two-letter slug, so `fx` reaches no verb
FX_UNITS = ((f"TOOL-{FX}-1", 1), (f"TOOL-{FX}-2", 1), (f"TOOL-{FX}-3", 2))
NODES = {"na": ("sA", "daily-agent"), "nb": ("sB", "agent5")}   # the users the fleet registry gives tags a and b
PLANTS = ("no-key", "no-branch-check")


class World:
    """The scratch world under the host temp directory, short-named."""

    def __init__(self):
        self.top = pathlib.Path(tempfile.mkdtemp(prefix="uh", dir=os.environ.get("TEMP") or None)).absolute()
        self.origin = self.top / "o.git"

    def run_git(self, cwd, *args):
        return workspace.run_git(cwd, *args)

    def set_node(self, name):
        """This process's identity set to node `name`'s session and user; -> its clone."""
        sid, user = NODES[name]
        os.environ.update(CLAUDE_CODE_SESSION_ID=sid, USERNAME=user, USER=user)
        return self.top / name

    def run_fixture_driver(self, name, *args):
        self.set_node(name)
        return run_driver(self.top / name, *args)

    def write_fixture_policy(self, text):
        """`.governance/policy.toml` committed on `main` in `na`, pushed, and fetched by both clones: the landed
        revision the policy kit reads."""
        na = self.top / "na"
        workspace.write_fixture_file(na / ".governance" / "policy.toml", text)
        self.run_git(na, "add", ".governance/policy.toml")
        self.run_git(na, "commit", "-q", "--no-verify", "--allow-empty", "-m", "policy")
        self.run_git(na, "push", "-q", "--no-verify", FX_REMOTE, "HEAD:refs/heads/main")
        for name in NODES:
            self.run_git(self.top / name, "fetch", "-q", FX_REMOTE)

    def read_remote_tip(self, ref):
        return commit_queue.run_git(self.top, "--git-dir", str(self.origin), "rev-parse", "-q", "--verify", ref)[1]

    def build(self):
        hooks = self.top / "hk"
        hooks.mkdir()
        self.run_git(self.top, "init", "-q", "--bare", "-b", "main", str(self.origin))
        na = self.top / "na"
        self.run_git(self.top, "init", "-q", "-b", "main", str(na))
        workspace.write_fixture_file(na / ".unattended.conf", 'MEMORY_ROOT=memory\nRUN_CLAIMS="on"\n')
        workspace.write_fixture_file(na / ".memory-tree.conf", 'MEMORY_ROOT=memory\nDISCIPLINES="tooling"\n'
                                                              'FAMILIES="tooling:TOOL"\n')
        for unit, order in FX_UNITS:
            workspace.write_fixture_file(na / "memory" / "builds" / FX / "spec" / f"2026-01-01-spec-{unit}.md",
                                         f"# {unit}\n\n**Status:** INPROGRESS · rev-1 · 2026-01-01 · order {order}\n")
        workspace.write_fixture_file(na / ".governance" / "policy.toml", self.derive_policy("any-session"))
        for name in NODES:
            clone = self.top / name
            if name != "na":
                self.run_git(self.top, "clone", "-q", "--template=", str(self.origin), name)
            for k, v in (("user.email", "fx@example.invalid"), ("user.name", "fx"), ("core.autocrlf", "false"),
                         ("core.hooksPath", hooks.as_posix())):
                self.run_git(clone, "config", k, v)
            if name == "na":
                self.run_git(na, "add", "-A")
                self.run_git(na, "commit", "-q", "--no-verify", "-m", "the unit holder fixture's base")
                self.run_git(na, "remote", "add", FX_REMOTE, str(self.origin))
                self.run_git(na, "push", "-q", "--no-verify", FX_REMOTE, "main")
            self.run_git(clone, "remote", "set-head", FX_REMOTE, "-a")
            workspace.write_fixture_file(clone / ".governance" / "deploy.toml",
                                         f'[answers]\nworktree_root = "{(self.top / ("w" + name)).as_posix()}"\n')
            (clone / ".git" / "info").mkdir(exist_ok=True)
            workspace.write_fixture_file(clone / ".git" / "info" / "exclude", ".governance/deploy.toml\n")
            binder = resolve_kit_dir("runtime", "session_binding.py", HERE) / "session_binding.py"
            self.set_node(name)
            subprocess.run([sys.executable, str(binder), "set", NODES[name][0], "node", "ab"[name == "nb"]],
                           cwd=str(clone), capture_output=True, text=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=120)

    @staticmethod
    def derive_policy(value):
        """The policy file for `value`: `build.worktree` shared, so AC3's per-unit worktree is the held unit's own."""
        if value == "strict":
            return 'preset = "strict"\n'
        return f'[build]\nworktree = "shared"\nunit-holders = "{value}"\n'


def run_captured(fn, *args):
    """(what `fn(*args)` returned or the WorkspaceRefused it raised, its stdout)."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            got = fn(*args)
        except workspace.WorkspaceRefused as exc:
            got = exc
    return got, out.getvalue()


def run_holder_cases(w, plant):
    """Each case's (name, held, detail), in order: AC5, AC2, AC1, AC3, AC4."""
    unit2, unit3 = FX_UNITS[1][0], FX_UNITS[2][0]
    lease2 = f"refs/gov/leases/{FX}/unit/{unit2}"
    na, nb = w.top / "na", w.top / "nb"
    bb = workspace.derive_build_branch(FX)
    if plant == "no-key":
        globals()["read_unit_holders"] = lambda _repo: "any-session"
    if plant == "no-branch-check":
        workspace.check_holder_branch = lambda *_a: (0, "")
    rc, said = w.run_fixture_driver("na", "--lease", "acquire", "build", FX)
    yield "the driver's build lease", rc == 0, f"exit {rc} · {said[-1:]}"

    w.set_node("nb")
    rc, out = run_captured(run_unit_offer, nb, FX, unit3, "a")
    ok = rc == 1 and f"offer refused — not the driver · {FX}" in out and not w.read_remote_tip(
        f"refs/gov/leases/{FX}/unit/{unit3}")
    yield "AC5", ok, f"exit {rc} · {out.strip()[-160:]}"

    for value in ("driver-only", "strict"):
        w.write_fixture_policy(w.derive_policy(value))
        w.set_node("na")
        rc, out = run_captured(run_unit_offer, na, FX, unit2, "b")
        acq, said = w.run_fixture_driver("nb", "--lease", "acquire", "unit", FX, unit2)
        door = next((ln for ln in said if "door — refused" in ln), "")
        ok = rc == 1 and f"offer refused — driver-only · {FX}/unit/{unit2} · b" in out and acq != 0 \
            and "driver-only" in door and not w.read_remote_tip(lease2)
        yield f"AC2 {value}", ok, f"offer exit {rc} · {out.strip()[-160:]}; acquisition exit {acq} · {door or said[-1:]}"

    w.write_fixture_policy(w.derive_policy("any-session"))
    w.set_node("na")
    rc, out = run_captured(run_unit_offer, na, FX, unit2, "b")
    acq, said = w.run_fixture_driver("nb", "--lease", "acquire", "unit", FX, unit2)
    ok = rc == 0 and acq == 0 and any(ln.startswith(f"lease — {FX}/unit/{unit2}") for ln in said)
    yield "AC1", ok, f"offer exit {rc} · {out.strip()[-160:]}; acquisition exit {acq} · {said[-1:]}"

    w.set_node("nb")
    ws = workspace.allocate_workspace(nb, FX, unit2, lease2, False, held=True)
    on = w.run_git(ws, "symbolic-ref", "--short", "HEAD")
    workspace.write_fixture_file(ws / "ret.txt", "the holder's return\n")
    _sha, said = run_captured(commit_queue.write_return_commit, nb, FX, ws, workspace.FX_ACT, ["ret.txt"],
                              "pass-commit")
    tip = w.run_git(ws, "rev-parse", "HEAD")
    pushed = w.read_remote_tip(f"refs/heads/{on}") == tip and f"build push — {on} {tip[:8]} · pass-commit" in said
    body = w.top / "decision.txt"
    workspace.write_fixture_file(body, "the holder's call\n")
    reg, _said = w.run_fixture_driver("nb", "--register", "decision", FX, unit2, "F1", str(body))
    w.set_node("na")
    tip, out = run_captured(workspace.integrate_unit, na, FX, unit2)
    held = commit_queue.run_git(na, "cat-file", "-e", f"{bb}:ret.txt")[0] == 0
    ok = on == f"gov/{FX}/{unit2}" and pushed and reg == 0 and held \
        and f"holder decision — {unit2} · {unit2}+F1" in out
    yield "AC3", ok, (f"held on {on}, pushed outside the build's fence {pushed}, register exit {reg}, return merged "
                      f"{held}; {out.strip()[-200:]}"
                      + ("" if pushed else f"; the return said {said.strip()[-300:]}"))

    unit1 = FX_UNITS[0][0]
    for trailer, word in (("Gov-Transition: integrating -> done", "holder-transition"),
                          (f"Pass: {unit3}", "holder-scope")):
        before = w.run_git(na, "rev-parse", bb)
        sha = w.run_git(na, "commit-tree", "-p", bb, "-m", f"a planted commit\n\n{trailer}", f"{bb}^{{tree}}")
        w.run_git(na, "update-ref", f"refs/heads/gov/{FX}/{unit1}", sha)
        got, _out = run_captured(workspace.integrate_unit, na, FX, unit1)
        after = w.run_git(na, "rev-parse", bb)
        ok = isinstance(got, workspace.WorkspaceRefused) and str(got) == f"integrate — refused · {word} · {sha[:8]}" \
            and after == before
        yield f"AC4 {word}", ok, f"{got}; the build branch {'moved' if after != before else 'stayed'}"


def run_holder_fixture(plant=None) -> int:
    """Every case in one world, each bounded by CASE_BOUND; 0 when each holds."""
    for name in ("GOV_REMOTE", "GOV_DEFAULT_BRANCH", "GOV_NODE", "GOV_DOOR_VERB", "GOV_SESSION_KIND", "GOV_ACT",
                 *commit_queue.GIT_ENV_LEAKS):
        os.environ.pop(name, None)
    os.environ.update(GIT_AUTHOR_NAME="fx", GIT_AUTHOR_EMAIL="fx@example.invalid", GIT_COMMITTER_NAME="fx",
                      GIT_COMMITTER_EMAIL="fx@example.invalid", GIT_TERMINAL_PROMPT="0", GOV_RUNLOG="0",
                      PYTHONIOENCODING="utf-8")
    w, failed, n = World(), 0, 0
    try:
        w.build()
        cases = run_holder_cases(w, plant)
        while True:
            start = time.monotonic()
            try:
                name, ok, detail = next(cases)
            except StopIteration:
                break
            except (workspace.WorkspaceRefused, OSError, ValueError, LookupError, TimeoutError,
                    subprocess.SubprocessError) as exc:
                name, ok, detail = "a case", False, f"it did not complete: {exc}"
            took = time.monotonic() - start
            ok = ok and took <= CASE_BOUND
            print(f"{'PASS' if ok else 'FAIL'} {name} — {detail} · {took:.0f}s", flush=True)
            failed, n = failed + (not ok), n + 1
            if name == "a case":
                break
    finally:
        remove_tree(w.top)
    print(f"{SAY}: fixture · {n - failed} of {n} case(s) held{f' · plant {plant}' if plant else ''}")
    return 1 if failed or not n else 0


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8")
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) == 5 and args[0] == "offer" and args[3] == "--to":
        p = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True, encoding="utf-8",
                           stdin=subprocess.DEVNULL, timeout=60)
        if p.returncode != 0:
            print("offer not written — the working directory is in no git repository")
            return 2
        return run_unit_offer(pathlib.Path(p.stdout.strip()), args[1], args[2], args[4])
    if args == ["fixture"]:
        return run_holder_fixture()
    if len(args) == 3 and args[:2] == ["fixture", "--plant"] and args[2] in PLANTS:
        return run_holder_fixture(args[2])
    print(f"{SAY}: usage: offer <slug> <unit> --to <fleet tag>[/<session>] | fixture [--plant {'|'.join(PLANTS)}]",
          file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
