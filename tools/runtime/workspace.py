#!/usr/bin/env python3
"""workspace.py — workspaces by `build.worktree`: allocated, recorded, integrated before release, and swept only
where this kit allocated them (TOOL-dWellOiledMachine-11, layer-runtime `[isolate]`).

THE SCRATCH ROOT is `<worktree root>/gov/`, the worktree root being the answer the playbook kit's
`render_playbook.py --target <primary tree> --answers worktree_root --user <user> --node <tag>` prints, run as a
subprocess and found through `launch.resolve_kit_dir`, since a kit imports no sibling kit. The user is `USERNAME`,
else `USER`, and the tag `GOV_NODE`; the answer is this node's `[nodes.<tag>]` override, else the stated answer, else
the primary tree's `.claude/worktrees`. A node none of the three names, or one the fleet registry does not hold,
refuses the allocation, naming why. Nothing but this module writes under `gov/`, so a hand-made worktree beside it is
never this kit's:

    <root>/gov/<build>/_build            the build's one worktree, on the build branch `gov/<build>/_build`
    <root>/gov/<build>/<unit>            a unit's worktree (per-unit), on the branch `gov/<build>/<unit>`
    <root>/gov/<build>/<name>.scratch/<agent id>/   one agent's scratch directory beside the workspace <name>
    <git-common-dir>/gov/workspaces/<build>/<unit>.toml   the workspace record, node-local, never committed

`allocate_workspace(repo, build, unit, lease, parallel)` reads `build.worktree` once through
`conformance.read_policy_value`: `shared` hands out `_build`, `per-unit` a worktree on a new unit branch started at
the build branch's tip (never the default branch's), and `parallel-only` per-unit when `parallel` is true (the
unit shares its `order` with another unit holding a live lease) and shared otherwise. The build branch, where this
node has none, starts at the remote's copy of it, else at the default branch's tip, and at HEAD only in a
repository with no remote. Where the remote ladder refuses, `workspace — refused · remote · <its line>`; where a
remote is chosen and no start names a commit,
`workspace — refused · build branch start · no <remote>/<build branch>, and <why>`. Every allocation refuses a
workspace whose `core.hooksPath` differs from the primary tree's, and a fresh one whose `git status --porcelain`
is not empty is removed and refused. Each prints nothing and raises `WorkspaceRefused` with its
`workspace — refused · <why>` line.

`integrate_unit(repo, build, unit)` refuses where the remote ladder does (`integrate — refused · <unit> · remote ·
<its line>`), fetches the build's branches from the remote, then merges the unit branch
(the local one, else the remote's) into the build branch in `_build`, through the commit queue's turn. It refuses
while a unit with a smaller `order` holds a finished (its spec CLOSED at its tip) unmerged branch, and refuses a
unit branch whose changes touch a shared record: a `DECISIONS.md` or `BACKLOG.md`, a path under the build
branch's `.unattended.conf` `SHARED_RECORDS`, or a `GENERATED_INDEXES` index together with its generator
(BUILD-METHOD M6 clause 3). Before all of these, `check_holder_branch` refuses a unit branch carrying a
`Gov-Transition:` trailer (`integrate — refused · holder-transition · <sha8>`) or a `Pass:` naming another unit
(`holder-scope`), and after the merge `unit_holder.read_holder_decisions` prints the holder's decisions
(TOOL-dWellOiledMachine-41 S5, S6). `check_unit_integrated(repo, build_branch, unit_branch)` answers `(0, '')` when the
unit tip is an ancestor of the build tip, else `(1, 'release — refused · ...')`: every release of a unit holding
a workspace asks it first, and a holder on another node asks it of the build branch it fetched.

`sweep_workspaces(repo)` reaps, under `<root>/gov/`, a directory no record names, or one whose records' leases
all read `released`, `stale` or `terminal` through the unattended kit's `--lease status`; a worktree only when it
is also clean and its branch is an ancestor of the build branch, through `git worktree remove`, its records and
its scratch directories with it. `_build` is the build's, so it is first kept while the build lease reads anything
but those three: `sweep — kept <path> · the build lease reads <verdict, or unread>`. One
`sweep — reaped <path> · <why>` or `sweep — kept <path> · <why>` line per candidate.

    python workspace.py --fixture [--plant values|workspace|queue|integrate|second-node|sweep|remote|build-sweep|
                                          node-root]

WHAT IT DOES NOT CHECK: the generated outputs the kits declare as `[[generated]]` rows, which only the unattended
kit's resolver reads; a lease the remote holds none of, or one `--lease status` cannot read, which keeps the
workspace; and who calls these at their moments, which is the supervisor's (TOOL-dWellOiledMachine-6).
"""
from __future__ import annotations

import concurrent.futures
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import time
import tomllib

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import cadence  # noqa: E402 - the unattended kit's driver, found once
import commit_queue  # noqa: E402
import conformance  # noqa: E402 - the one-key policy reader
import facts  # noqa: E402 - the remote ladder
import hosts  # noqa: E402
import launch  # noqa: E402
from bindings import FX_REMOTE, derive_tokens, read_commits, remove_tree  # noqa: E402

SAY = "workspace"
VALUES = ("per-unit", "parallel-only", "shared")
BUILD_LEAF = "_build"
SEGMENT_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]{0,99}")
FREE_VERDICTS = ("released", "stale", "terminal")
SHARED_NAMES = ("DECISIONS.md", "BACKLOG.md")
STATUS_RE = re.compile(r"^\*\*Status:\*\*\s*([A-Z]+)\b(.*)$", re.M)
ORDER_RE = re.compile(r"·\s*order\s+([0-9]+)\b")
CONF_RE = re.compile(r'^(SHARED_RECORDS|GENERATED_INDEXES)="([^"]*)"', re.M)
LEASE_NS = "refs/gov/leases/"
ROOT_BOUND = 120  # seconds the playbook kit's answer may take


class WorkspaceRefused(Exception):
    """An allocation, integration or sweep refused; its message the line that says why."""


def run_git(cwd, *args, env=None):
    """git's stdout in `cwd`; WorkspaceRefused naming the call where it fails."""
    rc, out, err = commit_queue.run_git(cwd, *args, env=env)
    if rc:
        raise WorkspaceRefused(f"{SAY} — refused · git {' '.join(args[:3])} exited {rc}: "
                               f"{(err or out or '-').splitlines()[-1]}")
    return out


def check_git(cwd, *args) -> bool:
    return commit_queue.run_git(cwd, *args)[0] == 0


def derive_key(path) -> str:
    return os.path.normcase(os.path.normpath(os.path.abspath(str(path))))


def check_segment(what, value):
    if not (isinstance(value, str) and SEGMENT_RE.fullmatch(value) and ".." not in value
            and not value.endswith(".lock")):
        raise WorkspaceRefused(f"{SAY} — refused · {what} · {value!r} is not one path segment")


def derive_build_branch(build) -> str:
    return f"gov/{build}/{BUILD_LEAF}"


def read_worktree_root(repo) -> pathlib.Path:
    """S2: the root the playbook kit's `--answers worktree_root` prints for the primary tree and this node, named
    as the unattended kit's `resolve_fleet_tag` names it (TOOL-dWellOiledMachine-1008)."""
    user, node = os.environ.get("USERNAME") or os.environ.get("USER") or "", os.environ.get("GOV_NODE", "")
    if not (user.strip() or node.strip()):   # the verb would answer without reading an override
        raise WorkspaceRefused(f"{SAY} — refused · worktree root unread · "
                               "no USERNAME, USER or GOV_NODE names this node")
    primary = commit_queue.read_common_dir(repo).parent
    try:
        kit = launch.resolve_kit_dir("playbook", "render_playbook.py", HERE)
        p = subprocess.run([sys.executable, str(kit / "render_playbook.py"), "--target", str(primary), "--answers",
                            "worktree_root", f"--user={user}", f"--node={node}"], stdin=subprocess.DEVNULL,
                           capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=ROOT_BOUND)
        value = json.loads(p.stdout).get("worktree_root") if p.returncode == 0 else None
        why = "" if value else ((p.stderr.strip().splitlines() or ["it answered null"])[-1])
    except (LookupError, OSError, ValueError, AttributeError, subprocess.TimeoutExpired) as exc:
        value, why = None, str(exc)
    if not isinstance(value, str) or not value:
        raise WorkspaceRefused(f"{SAY} — refused · worktree root unread · {why}")
    root = pathlib.Path(value)
    return root if root.is_absolute() else primary / root


def read_worktrees(repo) -> dict:
    """{path key: branch short name, '' when detached} of every worktree of the repository."""
    out, cur = {}, None
    for line in run_git(repo, "worktree", "list", "--porcelain").splitlines():
        if line.startswith("worktree "):
            cur = derive_key(line[len("worktree "):])
            out[cur] = ""
        elif line.startswith("branch refs/heads/") and cur:
            out[cur] = line[len("branch refs/heads/"):]
    return out


def read_hooks_path(cwd) -> str:
    rc, out, _err = commit_queue.run_git(cwd, "config", "core.hooksPath")
    return out if rc == 0 else ""


def write_workspace_record(repo, build, unit, path, branch, lease) -> pathlib.Path:
    """S5: the record `<git-common-dir>/gov/workspaces/<build>/<unit>.toml`, replaced by a rename."""
    check_segment("build", build)
    check_segment("unit", unit)
    home = commit_queue.read_common_dir(repo) / "gov" / "workspaces" / build
    home.mkdir(parents=True, exist_ok=True)
    fields = (("build", build), ("unit", unit), ("path", pathlib.Path(path).as_posix()), ("branch", branch),
              ("lease", lease or ""), ("allocated-utc", time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())))
    rec = home / f"{unit}.toml"
    tmp = home / f".{unit}.toml.{os.getpid()}"
    tmp.write_text("".join(f"{k} = {json.dumps(v)}\n" for k, v in fields), encoding="utf-8", newline="\n")
    os.replace(tmp, rec)
    return rec


def read_workspace_records(repo) -> list:
    """Every workspace record of this node, each its fields and `file`; an unreadable one is skipped."""
    out = []
    for f in sorted((commit_queue.read_common_dir(repo) / "gov" / "workspaces").glob("*/*.toml")):
        try:
            rec = tomllib.loads(f.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        out.append(dict(rec, file=f))
    return out


def remove_fresh_workspace(repo, path, branch, made_branch):
    commit_queue.run_git(repo, "worktree", "remove", "--force", "--force", str(path))
    remove_tree(path)
    commit_queue.run_git(repo, "worktree", "prune")
    if made_branch:
        commit_queue.run_git(repo, "branch", "-D", branch)


def build_worktree(repo, path, branch, start) -> tuple:
    """`path` as a worktree on `branch`, made from `start` where the branch is new; -> (fresh, made_branch)."""
    if derive_key(path) in read_worktrees(repo):
        return False, False
    if os.path.lexists(path):
        raise WorkspaceRefused(f"{SAY} — refused · {pathlib.Path(path).as_posix()} exists and is no worktree")
    pathlib.Path(path).parent.mkdir(parents=True, exist_ok=True)
    made = not check_git(repo, "rev-parse", "--verify", "-q", f"refs/heads/{branch}")
    run_git(repo, "worktree", "add", "-q", *(("-b", branch, str(path), start) if made else (str(path), branch)))
    return True, made


def resolve_build_branch(repo, build) -> str:
    """The build branch, made where this node has none: from the remote's copy, else the default branch's tip, and
    from HEAD only with no remote; WorkspaceRefused where the ladder refuses or no start names a commit."""
    bb = derive_build_branch(build)
    if not check_git(repo, "rev-parse", "--verify", "-q", f"refs/heads/{bb}"):
        remote, branch, _observed, refusal = facts.resolve_remote(repo)
        if refusal:
            raise WorkspaceRefused(f"{SAY} — refused · remote · {refusal}")
        starts = []
        if remote:
            starts.append(f"refs/remotes/{remote}/{bb}")
            if branch:
                starts += [f"refs/remotes/{remote}/{branch}", f"refs/heads/{branch}"]
        elif branch:
            starts.append(f"refs/heads/{branch}")
        start = next((s for s in starts if check_git(repo, "rev-parse", "--verify", "-q", s)), "")
        if remote and not start:
            why = (f"GOV_DEFAULT_BRANCH is unset and refs/remotes/{remote}/HEAD names no branch: git remote set-head "
                   f"{remote} -a, or export GOV_DEFAULT_BRANCH=<branch>")
            if branch:
                why = f"neither refs/remotes/{remote}/{branch} nor refs/heads/{branch} names a commit"
            raise WorkspaceRefused(f"{SAY} — refused · build branch start · no {remote}/{bb}, and {why}")
        run_git(repo, "branch", bb, start or "HEAD")
    return bb


def allocate_workspace(repo, build, unit, lease, parallel, held=False) -> pathlib.Path:
    """S1, S3, S4: the workspace `build.worktree` gives `unit`, recorded; WorkspaceRefused with its line. `held`, a
    unit held by a session other than the build's driver, is per-unit whatever the key says
    (TOOL-dWellOiledMachine-41 S4)."""
    check_segment("build", build)
    check_segment("unit", unit)
    lines, why = conformance.read_policy_value("build.worktree", cwd=str(repo))
    if lines is None:
        raise WorkspaceRefused(f"{SAY} — refused · build.worktree unread · {why}")
    value = lines[0] if lines else ""
    if value not in VALUES:
        raise WorkspaceRefused(f"{SAY} — refused · build.worktree reads {value!r}, none of {', '.join(VALUES)}")
    home = read_worktree_root(repo) / "gov" / build
    bb = resolve_build_branch(repo, build)
    if held or value == "per-unit" or (value == "parallel-only" and parallel):
        path, branch = home / unit, f"gov/{build}/{unit}"
    else:
        path, branch = home / BUILD_LEAF, bb
    fresh, made = build_worktree(repo, path, branch, bb)
    primary = commit_queue.read_common_dir(repo).parent
    mine, theirs = read_hooks_path(path), read_hooks_path(primary)
    if mine != theirs:
        if fresh:
            remove_fresh_workspace(repo, path, branch, made)
        raise WorkspaceRefused(f"{SAY} — refused · core.hooksPath · {mine or 'unset'} in the workspace, "
                               f"{theirs or 'unset'} in the primary tree")
    if fresh:
        dirt = [ln for ln in run_git(path, "status", "--porcelain").splitlines() if ln.strip()]
        if dirt:
            remove_fresh_workspace(repo, path, branch, made)
            raise WorkspaceRefused(f"{SAY} — refused · fresh tree dirty · {len(dirt)} path(s)")
    write_workspace_record(repo, build, unit, path, branch, lease)
    return path


def derive_agent_scratch(workspace, agent_id) -> pathlib.Path:
    """S4: `<workspace>.scratch/<agent id>/` beside the workspace, outside its tree, made."""
    check_segment("agent id", agent_id)
    ws = pathlib.Path(workspace)
    d = ws.parent / f"{ws.name}.scratch" / agent_id
    d.mkdir(parents=True, exist_ok=True)
    return d


def check_unit_integrated(repo, build_branch, unit_branch) -> tuple:
    """S7: (0, '') where the unit tip is an ancestor of the build tip, else (1, the release refusal)."""
    if check_git(repo, "merge-base", "--is-ancestor", unit_branch, build_branch):
        return 0, ""
    rc, n, err = commit_queue.run_git(repo, "rev-list", "--count", f"{build_branch}..{unit_branch}")
    held = f"holds {n} commit(s) {build_branch} lacks" if rc == 0 else f"is not read against {build_branch}: {err}"
    return 1, f"release — refused · {unit_branch} {held}"


def check_holder_branch(repo, build_branch, unit_branch, unit) -> tuple:
    """TOOL-dWellOiledMachine-41 S6: (0, '') where no commit of `<build tip>..<unit tip>` carries a `Gov-Transition:`
    trailer or a `Pass:` naming a unit but `unit`; else (1, the `integrate — refused · holder-…` line naming the first
    such commit), so a unit branch carries only its own unit's passes and the driver alone runs transitions."""
    for c in read_commits(repo, [f"{build_branch}..{unit_branch}"], ["Pass", "Gov-Transition", "Decided"]):
        if any(c["trailers"]["Gov-Transition"]):
            return 1, f"integrate — refused · holder-transition · {c['sha'][:8]}"
        if set(derive_tokens(" ".join(c["trailers"]["Pass"]))) - {unit, "none"}:
            return 1, f"integrate — refused · holder-scope · {c['sha'][:8]}"
    return 0, ""


def read_unit_spec(repo, ref, build, unit) -> tuple:
    """(status, order) of `unit`'s spec at `ref`, the file under `builds/<build>/spec/` ending `-spec-<unit>.md`;
    (None, None) where `ref` carries none."""
    rc, names, _err = commit_queue.run_git(repo, "ls-tree", "-r", "--name-only", ref)
    want = f"builds/{build}/spec/"
    path = next((n for n in names.splitlines() if (n.startswith(want) or f"/{want}" in n)
                 and n.endswith(f"-spec-{unit}.md")), None) if rc == 0 else None
    if not path:
        return None, None
    m = STATUS_RE.search(run_git(repo, "show", f"{ref}:{path}"))
    order = ORDER_RE.search(m[2]) if m else None
    return (m[1] if m else None), (int(order[1]) if order else None)


def scan_shared_records(touched, conf) -> list:
    """The paths of `touched` that are shared records by M6 clause 3, `conf` the `.unattended.conf` text."""
    keys = {k: v.split() for k, v in CONF_RE.findall(conf)}
    shared = [s.rstrip("/") for s in keys.get("SHARED_RECORDS", [])]
    pairs = [p.split(":", 1) for p in keys.get("GENERATED_INDEXES", []) if ":" in p]
    hits = [p for p in touched if p.rsplit("/", 1)[-1] in SHARED_NAMES
            or any(p == s or p.startswith(s + "/") for s in shared)]
    hits += [i for i, g in pairs if i in touched and g in touched and i not in hits]
    return hits


def integrate_unit(repo, build, unit) -> str:
    """S7: the unit branch merged into the build branch in `_build`, in declared order; -> the build tip."""
    check_segment("build", build)
    check_segment("unit", unit)
    remote, _branch, _observed, refusal = facts.resolve_remote(repo)
    if refusal:
        raise WorkspaceRefused(f"integrate — refused · {unit} · remote · {refusal}")
    ns = f"gov/{build}/"
    if remote:
        commit_queue.run_git(repo, "fetch", "-q", remote, f"+refs/heads/{ns}*:refs/remotes/{remote}/{ns}*")
    bb = resolve_build_branch(repo, build)
    heads = run_git(repo, "for-each-ref", "--format=%(refname)", f"refs/heads/{ns}",
                    *([f"refs/remotes/{remote}/{ns}"] if remote else [])).splitlines()
    units = {}
    for ref in heads:   # each unit's local branch, else the remote's
        name = ref.rsplit("/", 1)[-1]
        if name != BUILD_LEAF and (name not in units or ref.startswith("refs/heads/")):
            units[name] = ref
    if unit not in units:
        raise WorkspaceRefused(f"integrate — refused · {unit} · no branch {ns}{unit} here or on the remote")
    mine = units[unit]
    rc, line = check_holder_branch(repo, bb, mine, unit)
    if rc:
        raise WorkspaceRefused(line)
    order = read_unit_spec(repo, mine, build, unit)[1]
    if order is None:
        raise WorkspaceRefused(f"integrate — refused · {unit} · no spec at {mine} carries its order")
    for other, ref in sorted(units.items()):
        if other == unit:
            continue
        status, o = read_unit_spec(repo, ref, build, other)
        if o is not None and o < order and status == "CLOSED" and check_unit_integrated(repo, bb, ref)[0]:
            raise WorkspaceRefused(f"integrate — refused · {unit} · {other} at order {o} holds a finished, "
                                   f"unmerged branch")
    touched = run_git(repo, "diff", "--name-only", f"{bb}...{mine}").splitlines()
    rc, conf, _err = commit_queue.run_git(repo, "show", f"{bb}:.unattended.conf")
    hits = scan_shared_records(touched, conf if rc == 0 else "")
    if hits:
        raise WorkspaceRefused(f"integrate — refused · {unit} · {hits[0]} is a shared record, which never rides a "
                               f"unit branch")
    ws = read_worktree_root(repo) / "gov" / build / BUILD_LEAF
    build_worktree(repo, ws, bb, bb)

    def run_merge():
        rc, _out, err = commit_queue.run_git(ws, "merge", "-q", "--no-ff", "--no-edit", "-m",
                                             f"merge {ns}{unit} into {bb}", mine)
        if rc:
            commit_queue.run_git(ws, "merge", "--abort")
            raise WorkspaceRefused(f"integrate — refused · {unit} · the merge failed: "
                                   f"{err.splitlines()[-1] if err else rc}")
        return run_git(ws, "rev-parse", "HEAD")

    tip = commit_queue.run_queued(repo, build, run_merge)
    import unit_holder  # noqa: E402 - here, since it imports this module
    unit_holder.read_holder_decisions(repo, build, unit)   # S5: before the driver's next transition
    return tip


def read_lease_verdict(repo, lease):
    """The verdict `unattended.sh --lease status` prints for the lease ref `lease`, `none` where the remote holds
    none; None where it is not read."""
    row = read_lease_row(repo, lease)
    return row if row in ("none", None) else row[4]


def read_lease_row(repo, lease):
    """The six TAB fields `unattended.sh --lease status` prints for the lease ref `lease`, `<tail> <fleet tag>
    <session> <status> <verdict> <epoch>`; `none` where the remote holds none; None where it is not read."""
    tail = lease[len(LEASE_NS):].split("/") if isinstance(lease, str) and lease.startswith(LEASE_NS) else []
    args = (["build", tail[0]] if len(tail) == 2 and tail[1] == "build"
            else ["unit", tail[0], tail[2]] if len(tail) == 3 and tail[1] == "unit" else None)
    if not args:
        return None
    try:
        sh = cadence.resolve_unattended_sh()
        p = subprocess.run([hosts.resolve_bash(str(sh)), str(sh), "--lease", "status", *args], cwd=str(repo),
                           stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=cadence.VERB_BOUND)
    except (LookupError, OSError, subprocess.TimeoutExpired):
        return None
    line = (p.stdout.replace("\r", "").strip().splitlines() or [""])[-1]
    if line.startswith("lease — none · "):
        return "none"
    f = line.split("\t")
    return f if p.returncode == 0 and len(f) >= 6 else None


def sweep_workspaces(repo, read_lease=read_lease_verdict) -> list:
    """S8: one `sweep —` line per candidate under `<root>/gov/`, each reaped or kept."""
    gov = read_worktree_root(repo) / "gov"
    records = read_workspace_records(repo)
    trees = read_worktrees(repo)
    lines = []
    for rec in records:   # a record whose workspace is gone goes with it
        if not os.path.lexists(str(rec.get("path", ""))):
            rec["file"].unlink(missing_ok=True)
            lines.append(f"sweep — reaped {rec['file'].as_posix()} · its workspace is gone")
    builds = sorted(d for d in gov.iterdir() if d.is_dir()) if gov.is_dir() else []
    for bdir in builds:
        entries = sorted(bdir.iterdir())
        for entry in entries:
            if not os.path.lexists(entry):   # a scratch directory reaped with its workspace above
                continue
            if entry.name.endswith(".scratch"):
                if not (bdir / entry.name[:-len(".scratch")]).exists():
                    remove_tree(entry)
                    lines.append(f"sweep — reaped {entry.as_posix()} · its workspace is gone")
                continue
            lines.append(check_sweep_entry(repo, entry, bdir.name, records, trees, read_lease))
        if not any(bdir.iterdir()):
            bdir.rmdir()
    return lines


def check_sweep_entry(repo, entry, build, records, trees, read_lease) -> str:
    """One candidate's `sweep —` line, reaping it where S8 says so."""
    key, at = derive_key(entry), entry.as_posix()
    if entry.name == BUILD_LEAF:   # its life is the build's, whatever unit records name it, or none
        verdict = read_lease(repo, f"{LEASE_NS}{build}/build")
        if verdict not in FREE_VERDICTS:
            return f"sweep — kept {at} · the build lease reads {verdict or 'unread'}"
    recs = [r for r in records if derive_key(str(r.get("path", ""))) == key and r["file"].exists()]
    verdicts = [read_lease(repo, r.get("lease")) for r in recs]
    held = [v for v in verdicts if v not in FREE_VERDICTS]
    if held:
        return f"sweep — kept {at} · its lease reads {held[0] or 'unread'}"
    why = f"its lease reads {verdicts[0]}" if recs else "no record names it"
    if key in trees:
        dirt = [ln for ln in run_git(entry, "status", "--porcelain").splitlines() if ln.strip()]
        if dirt:
            return f"sweep — kept {at} · dirty · {len(dirt)} path(s)"
        branch = trees[key]
        bb = derive_build_branch(build)
        if not branch or not check_git(repo, "merge-base", "--is-ancestor", f"refs/heads/{branch}", bb):
            return f"sweep — kept {at} · {branch or 'a detached head'} is not merged into {bb}"
        rc, _out, err = commit_queue.run_git(repo, "worktree", "remove", str(entry))
        if rc:
            return f"sweep — kept {at} · git worktree remove refused: {err.splitlines()[-1] if err else rc}"
    elif not remove_tree(entry):
        return f"sweep — kept {at} · it could not be removed"
    for r in recs:
        r["file"].unlink(missing_ok=True)
    remove_tree(entry.parent / f"{entry.name}.scratch")
    return f"sweep — reaped {at} · {why}"


# ---- the fixture (S10): a bare remote and its clones under the temp dir, one plant per case --------------------
FX_BUILD = "fx"
FX_UNITS = (("TOOL-fx-1", 1), ("TOOL-fx-2", 1), ("TOOL-fx-3", 2))
FX_ACT = "act-1f2e3d4c5b6a"


def write_fixture_file(path, text, newline="\n"):
    path = pathlib.Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline=newline)


def set_fixture_policy(clone, value):
    """`build.worktree = <value>` committed and pushed to `main`, the revision the policy kit reads."""
    write_fixture_file(clone / ".governance" / "policy.toml", f'[build]\nworktree = "{value}"\n')
    run_git(clone, "add", ".governance/policy.toml")
    run_git(clone, "commit", "-q", "--no-verify", "--allow-empty", "-m", f"policy {value}")
    run_git(clone, "push", "-q", "--no-verify", FX_REMOTE, "HEAD:refs/heads/main")


def add_fixture_clone(top, name):
    """A clone of the fixture's remote whose worktree root, its deploy answer, is `<top>/w<name>`."""
    run_git(top, "clone", "-q", "--template=", "r.git", name)
    clone = top / name
    write_fixture_file(clone / ".governance" / "deploy.toml",
                       f'[answers]\nworktree_root = "{(top / ("w" + name)).as_posix()}"\n')
    return clone


def build_workspace_fixture(top, value):
    """A bare remote whose `main` holds the policy file and three unit specs, its clone `a` with the remote's HEAD
    set, and the build branch one commit past `main`; -> the clone."""
    run_git(top, "init", "-q", "--bare", "--template=", "r.git")
    run_git(top / "r.git", "symbolic-ref", "HEAD", "refs/heads/main")
    a = add_fixture_clone(top, "a")
    run_git(a, "symbolic-ref", "HEAD", "refs/heads/main")
    for unit, order in FX_UNITS:
        write_fixture_file(a / "memory" / "builds" / FX_BUILD / "spec" / f"2026-01-01-spec-{unit}.md",
                           f"# {unit}\n\n**Status:** INPROGRESS · rev-1 · 2026-01-01 · order {order}\n")
    run_git(a, "add", "memory")
    set_fixture_policy(a, value)
    run_git(a, "remote", "set-head", FX_REMOTE, "main")
    tip = run_git(a, "commit-tree", "-p", "main", "-m", "the build's first pass", "main^{tree}")
    run_git(a, "update-ref", f"refs/heads/{derive_build_branch(FX_BUILD)}", tip)
    return a


def write_fixture_commit(clone, build, ws, rel, text, subject):
    write_fixture_file(pathlib.Path(ws) / rel, text)
    return commit_queue.enqueue_commit(clone, build, ws, [rel], subject, FX_ACT)


def write_fixture_closed(clone, ws, unit):
    """The unit's spec set CLOSED on its branch: the unit finished."""
    rel = f"memory/builds/{FX_BUILD}/spec/2026-01-01-spec-{unit}.md"
    text = (pathlib.Path(ws) / rel).read_text(encoding="utf-8").replace("INPROGRESS", "CLOSED")
    return write_fixture_commit(clone, FX_BUILD, ws, rel, text, f"{unit}: closed")


def read_fx_refusal(fn, *args):
    try:
        fn(*args)
    except WorkspaceRefused as exc:
        return str(exc)
    return ""


def run_plant_values(top):
    """AC1: each value of `build.worktree` allocates its shape, a unit branch at the build tip, each recorded."""
    a = build_workspace_fixture(top, "shared")
    root, bb = top / "wa" / "gov" / FX_BUILD, derive_build_branch(FX_BUILD)
    seen, held = [], True
    for value, units in (("shared", FX_UNITS[:2]), ("per-unit", FX_UNITS[:2]), ("parallel-only", FX_UNITS)):
        set_fixture_policy(a, value)
        for unit, order in units:
            path = allocate_workspace(a, FX_BUILD, unit, f"{LEASE_NS}{FX_BUILD}/unit/{unit}", order == 1)
            per = value == "per-unit" or (value == "parallel-only" and order == 1)
            want = root / (unit if per else BUILD_LEAF)
            branch = run_git(path, "symbolic-ref", "--short", "HEAD")
            rec = next((r for r in read_workspace_records(a) if r.get("unit") == unit), {})
            ok = derive_key(path) == derive_key(want) and branch == (f"gov/{FX_BUILD}/{unit}" if per else bb) \
                and derive_key(rec.get("path", "")) == derive_key(path)
            if per and value == "per-unit":
                base = run_git(a, "merge-base", branch, bb)
                ok = ok and base == run_git(a, "rev-parse", bb) != run_git(a, "rev-parse", "main")
            held = held and ok
            seen.append(f"{value} {unit} -> {path.name} on {branch}{'' if ok else ' WRONG'}")
    return held, "; ".join(seen)


def run_plant_workspace(top):
    """AC2: two agents get two scratch directories outside the tree; a hooks-path mismatch and a dirty fresh
    tree each refuse, the dirty one leaving no worktree."""
    a = build_workspace_fixture(top, "per-unit")
    ws = allocate_workspace(a, FX_BUILD, "TOOL-fx-1", "", False)
    s1, s2 = derive_agent_scratch(ws, "agent-a"), derive_agent_scratch(ws, "agent-b")
    apart = s1 != s2 and s1.is_dir() and s2.is_dir() and not any(
        derive_key(s).startswith(derive_key(ws) + os.sep) for s in (s1, s2))
    # `git worktree add` copies the primary's worktree config into a new tree, so the mismatch is planted in the
    # allocated workspace and the allocation asked again, as a resumed unit asks it
    run_git(a, "config", "extensions.worktreeConfig", "true")
    run_git(ws, "config", "--worktree", "core.hooksPath", (top / "hk").as_posix())
    hooks = read_fx_refusal(allocate_workspace, a, FX_BUILD, "TOOL-fx-1", "", False)
    run_git(ws, "config", "--worktree", "--unset", "core.hooksPath")
    tmp, bb = top / "t", derive_build_branch(FX_BUILD)
    run_git(a, "worktree", "add", "-q", str(tmp), bb)
    write_fixture_file(tmp / "crlf.txt", "a\r\nb\r\n", newline="")
    run_git(tmp, "-c", "core.autocrlf=false", "add", "crlf.txt")
    run_git(tmp, "commit", "-q", "--no-verify", "-m", "a CRLF blob")
    write_fixture_file(tmp / ".gitattributes", "*.txt text eol=lf\n")
    run_git(tmp, "add", ".gitattributes")
    run_git(tmp, "commit", "-q", "--no-verify", "-m", "attributes that renormalise it")
    run_git(a, "worktree", "remove", "--force", str(tmp))
    dirty = read_fx_refusal(allocate_workspace, a, FX_BUILD, "TOOL-fx-3", "", False)
    gone = top / "wa" / "gov" / FX_BUILD / "TOOL-fx-3"
    left = os.path.lexists(gone) or derive_key(gone) in read_worktrees(a)
    ok = apart and "core.hooksPath" in hooks and dirty.startswith(f"{SAY} — refused · fresh tree dirty") \
        and not left
    return ok, (f"scratch {s1.name} and {s2.name} apart and outside the tree {apart}; hooks «{hooks or 'NOT refused'}»;"
                f" dirty «{dirty or 'NOT refused'}», a worktree left {left}")


def run_plant_queue(top):
    """AC3: twenty pairs of concurrent commits in `_build`, each its own paths under a gov-act committer."""
    a = build_workspace_fixture(top, "shared")
    ws = allocate_workspace(a, FX_BUILD, "TOOL-fx-1", "", False)
    rels = [f"q/p{i}{side}.txt" for i in range(20) for side in "ab"]
    for rel in rels:
        write_fixture_file(ws / rel, rel + "\n")
    errors = []

    def run_queue_call(rel):
        try:
            return rel, commit_queue.enqueue_commit(a, FX_BUILD, ws, [rel], f"queue {rel}", FX_ACT)
        except (OSError, ValueError, TimeoutError) as exc:
            errors.append(str(exc))
            return rel, ""
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        done = list(pool.map(run_queue_call, rels))
    own = 0
    for rel, sha in done:
        if sha:
            got = run_git(a, "show", "--name-only", "--format=%cn", sha).split()
            own += got == ["gov-act", rel]
    lock = sum("index.lock" in e for e in errors)
    marker = (commit_queue.read_common_dir(a) / "push-main-active").exists()
    ok = own == len(rels) and not errors and not marker
    return ok, (f"{own} of {len(rels)} commits hold only their path under gov-act, {len(errors)} refused, "
                f"{lock} index.lock, push-main-active {'TOUCHED' if marker else 'untouched'}"
                f"{'' if not errors else ': ' + errors[0]}")


def run_plant_integrate(top):
    """AC4: an out-of-order merge, a release before the merge and a shared record each refuse."""
    a = build_workspace_fixture(top, "per-unit")
    bb = derive_build_branch(FX_BUILD)
    w1 = allocate_workspace(a, FX_BUILD, "TOOL-fx-1", "", False)
    w3 = allocate_workspace(a, FX_BUILD, "TOOL-fx-3", "", False)
    write_fixture_commit(a, FX_BUILD, w1, "one.txt", "1\n", "fx-1 work")
    write_fixture_commit(a, FX_BUILD, w3, "three.txt", "3\n", "fx-3 work")
    write_fixture_closed(a, w3, "TOOL-fx-3")
    write_fixture_closed(a, w1, "TOOL-fx-1")
    order = read_fx_refusal(integrate_unit, a, FX_BUILD, "TOOL-fx-3")
    rc, release = check_unit_integrated(a, bb, f"gov/{FX_BUILD}/TOOL-fx-1")
    integrate_unit(a, FX_BUILD, "TOOL-fx-1")
    after = check_unit_integrated(a, bb, f"gov/{FX_BUILD}/TOOL-fx-1")[0]
    integrate_unit(a, FX_BUILD, "TOOL-fx-3")
    w2 = allocate_workspace(a, FX_BUILD, "TOOL-fx-2", "", False)
    write_fixture_commit(a, FX_BUILD, w2, "memory/DECISIONS.md", "a decision\n", "fx-2 decides")
    shared = read_fx_refusal(integrate_unit, a, FX_BUILD, "TOOL-fx-2")
    ok = "TOOL-fx-1" in order and rc == 1 and release.startswith("release — refused") and after == 0 \
        and "memory/DECISIONS.md" in shared
    return ok, (f"out of order «{order or 'NOT refused'}»; before its merge «{release or 'NOT refused'}», after "
                f"exit {after}; shared «{shared or 'NOT refused'}»")


def run_plant_second_node(top):
    """AC5: clone B's unit branch is merged by A's driver from the remote; B's release passes only once B has
    fetched the build branch A pushed."""
    a = build_workspace_fixture(top, "shared")
    bb = derive_build_branch(FX_BUILD)
    run_git(a, "push", "-q", "--no-verify", FX_REMOTE, bb)
    b = add_fixture_clone(top, "b")
    unit_branch = f"gov/{FX_BUILD}/TOOL-fx-2"
    wb = top / "wb" / "gov" / FX_BUILD / "TOOL-fx-2"
    # a unit held off the build's node works per-unit whatever the key says (TOOL-dWellOiledMachine-41's call)
    run_git(b, "worktree", "add", "-q", "-b", unit_branch, str(wb), f"{FX_REMOTE}/{bb}")
    write_fixture_commit(b, FX_BUILD, wb, "two.txt", "2\n", "fx-2 work on node b")
    run_git(wb, "push", "-q", "--no-verify", FX_REMOTE, unit_branch)
    early = check_unit_integrated(b, f"{FX_REMOTE}/{bb}", unit_branch)[0]
    tip = integrate_unit(a, FX_BUILD, "TOOL-fx-2")
    run_git(a, "push", "-q", "--no-verify", FX_REMOTE, bb)
    stale = check_unit_integrated(b, f"{FX_REMOTE}/{bb}", unit_branch)[0]
    run_git(b, "fetch", "-q", FX_REMOTE)
    fetched = check_unit_integrated(b, f"{FX_REMOTE}/{bb}", unit_branch)[0]
    remote_tip = run_git(top / "r.git", "rev-parse", bb)
    ok = early == 1 and stale == 1 and fetched == 0 and remote_tip == tip
    return ok, (f"B's release before the merge exit {early}, after A pushed but before B fetched exit {stale}, "
                f"after the fetch exit {fetched}; the remote's build branch is A's merge {remote_tip == tip}")


def run_plant_sweep(top):
    """AC6: released, unrecorded and clean merged workspaces reaped; live and dirty kept; hand-made unnamed."""
    a = build_workspace_fixture(top, "per-unit")
    lease = {u: f"{LEASE_NS}{FX_BUILD}/unit/{u}" for u in ("TOOL-fx-1", "TOOL-fx-2", "TOOL-fx-4", "TOOL-fx-5")}
    ws = {u: allocate_workspace(a, FX_BUILD, u, ref, False) for u, ref in lease.items()}
    derive_agent_scratch(ws["TOOL-fx-1"], "agent-a")
    (commit_queue.read_common_dir(a) / "gov" / "workspaces" / FX_BUILD / "TOOL-fx-4.toml").unlink()
    write_fixture_file(ws["TOOL-fx-5"] / "wip.txt", "unsaved\n")
    stray = top / "wa" / "gov" / FX_BUILD / "stray"
    write_fixture_file(stray / "x.txt", "x\n")
    hand = a / ".claude" / "worktrees" / "hand"
    run_git(a, "worktree", "add", "-q", "-b", "hand", str(hand), "main")
    verdicts = {lease["TOOL-fx-1"]: "released", lease["TOOL-fx-2"]: "live", lease["TOOL-fx-5"]: "released"}
    lines = sweep_workspaces(a, lambda _repo, ref: verdicts.get(ref))
    reaped = sorted(ln.split(" · ")[0].rsplit("/", 1)[-1] for ln in lines if ln.startswith("sweep — reaped"))
    kept = sorted(ln.split(" · ")[0].rsplit("/", 1)[-1] for ln in lines if ln.startswith("sweep — kept"))
    named = any("hand" in ln for ln in lines)
    exist = {u: ws[u].exists() for u in ws}
    ok = reaped == ["TOOL-fx-1", "TOOL-fx-4", "stray"] and kept == ["TOOL-fx-2", "TOOL-fx-5"] and not named \
        and exist == {"TOOL-fx-1": False, "TOOL-fx-2": True, "TOOL-fx-4": False, "TOOL-fx-5": True} \
        and not stray.exists() and hand.exists() and not (ws["TOOL-fx-1"].parent / "TOOL-fx-1.scratch").exists()
    return ok, f"reaped {' '.join(reaped)}; kept {' '.join(kept)}; the hand-made one named {named}"


def run_plant_remote(top):
    """TOOL-dWellOiledMachine-997: a clone without the remote's HEAD and a clone with two remotes, each on a branch of
    its own, are refused and hold no build branch, the first again where `GOV_DEFAULT_BRANCH` names a branch that
    exists nowhere (TOOL-dWellOiledMachine-999 S8); a repository with no remote starts it at HEAD."""
    build_workspace_fixture(top, "per-unit")   # the remote both clones read
    bb = derive_build_branch(FX_BUILD)
    headless, two, alone = add_fixture_clone(top, "b"), add_fixture_clone(top, "c"), top / "d"
    for clone in (headless, two):
        run_git(clone, "checkout", "-q", "-b", "side")   # no branch.side.remote, so the ladder cannot use it
        run_git(clone, "commit", "-q", "--no-verify", "--allow-empty", "-m", "side work")
    run_git(headless, "remote", "set-head", FX_REMOTE, "-d")
    run_git(two, "remote", "add", "other", (top / "r.git").as_posix())
    run_git(top, "init", "-q", "--template=", "d")
    run_git(alone, "commit", "-q", "--no-verify", "--allow-empty", "-m", "one commit")
    start = read_fx_refusal(resolve_build_branch, headless, FX_BUILD)
    os.environ["GOV_DEFAULT_BRANCH"] = "nosuch"
    try:
        named = read_fx_refusal(resolve_build_branch, headless, FX_BUILD)
    finally:
        del os.environ["GOV_DEFAULT_BRANCH"]   # the calls below and the later plants read it too
    several = read_fx_refusal(resolve_build_branch, two, FX_BUILD)
    merge = read_fx_refusal(integrate_unit, two, FX_BUILD, "TOOL-fx-1")
    none = read_fx_refusal(resolve_build_branch, alone, FX_BUILD)
    made = [c.name for c in (headless, two) if check_git(c, "rev-parse", "--verify", "-q", f"refs/heads/{bb}")]
    at_head = not none and run_git(alone, "rev-parse", f"refs/heads/{bb}") == run_git(alone, "rev-parse", "HEAD")
    ok = start.startswith(f"{SAY} — refused · build branch start · no {FX_REMOTE}/{bb}, ") \
        and "GOV_DEFAULT_BRANCH" in start \
        and f"neither refs/remotes/{FX_REMOTE}/nosuch nor refs/heads/nosuch" in named and several.startswith(f"{SAY} — refused · remote · ") \
        and "GOV_REMOTE" in several and merge.startswith("integrate — refused · TOOL-fx-1 · remote · ") \
        and "GOV_REMOTE" in merge and not made and at_head
    return ok, (f"no {FX_REMOTE}/HEAD «{start or 'NOT refused'}»; GOV_DEFAULT_BRANCH=nosuch "
                f"there «{named or 'NOT refused'}»; two remotes «{several or 'NOT refused'}»; integrate "
                f"there «{merge or 'NOT refused'}»; a build branch left in {' '.join(made) or 'neither'}; no remote "
                f"starts at HEAD {at_head}{f' «{none}»' if none else ''}")


def run_plant_build_sweep(top):
    """TOOL-dWellOiledMachine-997: the `_build` an integration made, which no record names, is kept while the build
    lease reads live and reaped once it reads released."""
    a = build_workspace_fixture(top, "per-unit")
    w1 = allocate_workspace(a, FX_BUILD, "TOOL-fx-1", "", False)
    write_fixture_commit(a, FX_BUILD, w1, "one.txt", "1\n", "fx-1 work")
    write_fixture_closed(a, w1, "TOOL-fx-1")
    integrate_unit(a, FX_BUILD, "TOOL-fx-1")
    ws = w1.parent / BUILD_LEAF
    named = any(derive_key(str(r.get("path", ""))) == derive_key(ws) for r in read_workspace_records(a))
    seen = []
    for verdict in ("live", "released"):
        verdicts = {f"{LEASE_NS}{FX_BUILD}/build": verdict}
        lines = sweep_workspaces(a, lambda _repo, ref, held=verdicts: held.get(ref))
        line = next((ln for ln in lines if f"/{BUILD_LEAF} · " in ln), "no line")
        seen.append((line.replace(ws.as_posix(), BUILD_LEAF), ws.exists()))
    ok = not named and seen == [(f"sweep — kept {BUILD_LEAF} · the build lease reads live", True),
                                (f"sweep — reaped {BUILD_LEAF} · no record names it", False)]
    return ok, f"a record names _build {named}; " + "; ".join(f"«{line}», there after {left}" for line, left in seen)


def run_plant_node_root(top):
    """TOOL-dWellOiledMachine-1008: node `b` gets its override, node `a` the stated root and then the default, and
    an unregistered or a nameless node is refused."""
    repo, names = top / "a", ("GOV_NODE", "USERNAME", "USER")
    run_git(top, "init", "-q", "--template=", "a")
    stated, own = (top / "stated").as_posix(), (top / "own").as_posix()
    both = f'[answers]\nworktree_root = "{stated}"\n\n[nodes.b]\nworktree_root = "{own}"\n'
    saved, seen = {k: os.environ.get(k) for k in names}, []
    try:
        for node, text in (("b", both), ("a", both), ("a", ""), ("zz", ""), (None, "")):
            write_fixture_file(repo / ".governance" / "deploy.toml", text)
            if node is None:
                for k in names:
                    os.environ.pop(k, None)
            else:
                os.environ["GOV_NODE"] = node
            try:
                seen.append(read_worktree_root(repo).as_posix())
            except WorkspaceRefused as exc:
                seen.append(str(exc))
    finally:
        for k, v in saved.items():
            os.environ.pop(k, None)
            if v is not None:
                os.environ[k] = v
    want = [derive_key(p) for p in (own, stated, repo / ".claude" / "worktrees")]
    unread = f"{SAY} — refused · worktree root unread · "
    ok = [derive_key(p) for p in seen[:3]] == want and seen[3].startswith(unread) and "fleet.toml" in seen[3] \
        and seen[4] == unread + "no USERNAME, USER or GOV_NODE names this node"
    return ok, "; ".join(f"{who} «{got}»" for who, got in zip(
        ("b, overridden", "a, stated", "a, neither", "zz", "nameless"), seen))


PLANTS = {"values": run_plant_values, "workspace": run_plant_workspace, "queue": run_plant_queue,
          "integrate": run_plant_integrate, "second-node": run_plant_second_node, "sweep": run_plant_sweep,
          "remote": run_plant_remote, "build-sweep": run_plant_build_sweep, "node-root": run_plant_node_root}


def run_workspace_fixture(plant=None) -> int:
    """S10: each plant, or the one named, in its own short-named directory under the temp dir; 0 when each holds."""
    names = [plant] if plant else list(PLANTS)
    for name in ("GOV_REMOTE", "GOV_DEFAULT_BRANCH", *commit_queue.GIT_ENV_LEAKS):
        os.environ.pop(name, None)   # the ladder reads them in-process, and a fixture names its own remote
    os.environ.update(GIT_AUTHOR_NAME="fx", GIT_AUTHOR_EMAIL="fx@example.invalid", GIT_COMMITTER_NAME="fx",
                      GIT_COMMITTER_EMAIL="fx@example.invalid", GIT_TERMINAL_PROMPT="0",
                      GOV_NODE="a")   # a registered tag, so the plants hold for a user the fleet does not know
    root, failed = pathlib.Path(tempfile.mkdtemp(prefix="gw")), 0
    try:
        for i, name in enumerate(names):
            top = root / str(i)
            top.mkdir()
            try:
                ok, detail = PLANTS[name](top)
            except (WorkspaceRefused, OSError, ValueError, LookupError, TimeoutError,
                    subprocess.SubprocessError) as exc:
                ok, detail = False, f"the plant did not complete: {exc}"
            print(f"{'PASS' if ok else 'FAIL'} {name} — {detail}", flush=True)
            failed += not ok
    finally:
        remove_tree(root)
    print(f"{SAY}: fixture · {len(names) - failed} of {len(names)} plant(s) held")
    return 1 if failed else 0


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8")
    args = list(sys.argv[1:] if argv is None else argv)
    if args == ["--fixture"]:
        return run_workspace_fixture()
    if len(args) == 3 and args[:2] == ["--fixture", "--plant"] and args[2] in PLANTS:
        return run_workspace_fixture(args[2])
    print(f"{SAY}: usage: --fixture [--plant {'|'.join(PLANTS)}]", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main())
