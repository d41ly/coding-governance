#!/usr/bin/env python3
"""deploy_items.py — the programs of Deploy's items; `parents` runs `item.deploy.parents` (DEPL-dShippedRelease-11).

    python deploy_items.py parents --build <slug> [--root <path>]
    python deploy_items.py --fixture --plant <case> [--value <v>]
    python deploy_items.py --selftest

`parents` exits 0 for `land`, 3 for `awaiting`, 4 for `route`, 2 on a refused read. README.md, "The Deploy items",
states the reads and what they do not check.
"""
import argparse
import pathlib
import re
import subprocess
import sys
import tempfile
from unittest import mock

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).absolute().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
from claims import resolve_remote  # noqa: E402
from loop_lib import read_memory_tree, resolve_kit_dir, resolve_memory_root, run_selftest_cases  # noqa: E402
from loop_parents import (WITHDRAWN_PHASE, check_parent_ended, derive_parent_route, read_parent_edges,  # noqa: E402
                          read_parent_move, read_parent_run, read_policy_kit, resolve_kept_tip)
from loop_witness import (FIXTURE_REMOTE, read_clean_env, read_git, remove_tree, resolve_commit,  # noqa: E402
                          run_fixture_git, write_fixture_files)

SAY = "deploy.parents"
#: The exit of each verdict word: a hold and a route are never a pass.
EXITS = {"land": 0, "awaiting": 3, "route": 4}
#: The exit of a refused read and of a kit that does not resolve.
EXIT_REFUSED = 2
#: The status word of a README's generated region, and one row of its units table, its Status cell third from the
#: right, since a title may hold a `|`.
STATUS_LINE = re.compile(r"^\*\*Build status:\*\* ([A-Z]+)\b", re.M)
UNIT_ROW = re.compile(r"^\| \[.*\]\(spec/.*\| ([^|]+?) \|[^|\n]*\|[^|\n]*\|[ \t\r]*$", re.M)
#: The terminal states a recorded move ends a parent in at Plan, each reading `withdrawn` here, and the one a
#: replacement absorbs. The build status DEFERRED is none of them: it says units wait for a build run.
PLAN_ENDS = ("deferred", "retired", "refused", "answered")
MERGED = "merged"
#: The relation keys whose holder replaces its target, and the two that replace a `merged` target alone.
REPLACING_KEYS = ("supersedes",)
MERGING_KEYS = ("patches", "amends")
#: The bounds, in seconds, on one read of the remote, one fetch of its heads and one wait declared.
READ_BOUND_S, FETCH_BOUND_S, WAIT_BOUND_S = 60, 300, 600


def read_policy_value(key, root):
    """The value `key` resolves to at the landed revision, by the policy kit's `resolve`. ValueError naming the
    key on a refusal, and where the landed file sets this key to a value its row refuses, which `resolve` answers
    from the last valid revision; LookupError where the policy kit does not resolve."""
    policy, _guard = read_policy_kit()
    try:
        hit = policy.resolve(key, str(root))
        bad = policy.read_revision(str(root))["problems"] if hit.source == "last-valid" else ()
    except policy.Refusal as e:
        raise ValueError("%s does not resolve: %s" % (key, e)) from None
    why = next((p.why for p in bad if p.key == key), None)
    if why:
        raise ValueError("%s is set to a refused value at the landed revision: %s" % (key, why))
    return hit.value


def run_remote_git(root, bound, *args):
    """A git command that asks the remote, stopped after `bound` seconds and never prompting: `(exit, stdout)`."""
    try:
        p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", errors="replace",
                           stdin=subprocess.DEVNULL, timeout=bound, env=read_clean_env(GIT_TERMINAL_PROMPT="0"))
    except subprocess.TimeoutExpired:
        return 124, ""
    return p.returncode, p.stdout


def read_advertised_tip(root):
    """`(sha, why)`: the default branch's tip as the remote advertises it now, its heads fetched first, `why`
    empty where that fetch held, so every ref read after it is current; `(None, why)` where the tip is unread.
    The remote and branch are the ladder's, the branch the remote's own `HEAD` where the ladder names none."""
    remote, branch, _observed, refusal = resolve_remote(root)
    if not remote:
        return None, refusal or "this clone has no remote"
    ref = "refs/heads/%s" % branch if branch else "HEAD"
    rc, out = run_remote_git(root, READ_BOUND_S, "ls-remote", "--", remote, ref)
    if rc != 0:
        return None, "the remote did not answer, git ls-remote exited %d" % rc
    sha = next((s for s, _tab, name in (ln.partition("\t") for ln in out.splitlines()) if name.strip() == ref), None)
    if not sha:
        return None, "the remote advertises no %s" % ref
    rc, _out = run_remote_git(root, FETCH_BOUND_S, "fetch", "--quiet", "--no-tags", "--no-write-fetch-head", "--",
                              remote, "+refs/heads/*:refs/remotes/%s/*" % remote)
    if resolve_commit(root, sha) is None:
        return None, "the advertised tip %s was not fetched, git fetch exited %d" % (sha[:8], rc)
    return sha, "the remote's other heads were not fetched, git fetch exited %d" % rc if rc else ""


def read_replacing_builds(slug, root, tip, keys):
    """The builds whose README at `tip` declares one of the relation `keys` over the build `slug`, sorted, by
    the memory-tree kit's `parse_relations`. ValueError where a README naming it there does not read."""
    read_memory_tree("gen_build_index.py")
    from gen_build_index import Problem, parse_front_matter, parse_relations, read_relation_rows
    memory_root = resolve_memory_root(root)
    rc, out = read_git(root, "grep", "-E", "-e", "^(%s)[ \t]*:" % "|".join(keys), tip, "--",
                       ":(top,glob)%s/builds/*/README.md" % memory_root)
    if rc > 1:
        raise ValueError("the relations of the READMEs at %s do not read, git grep exited %d" % (tip[:8], rc))
    # each line is `<tip>:<path>:<the line>`; only a README naming the slug on one is parsed
    paths = dict.fromkeys(ln.split(":")[1] for ln in out.splitlines() if slug in ln.split(":", 2)[2])
    found = []
    for path in paths:
        build = path.split("/")[-2]
        text = read_git(root, "show", "%s:%s" % (tip, path))[1]
        with tempfile.TemporaryDirectory(prefix="deploy-readme-") as scratch:
            write_fixture_files(scratch, {"README.md": text + "\n"})
            try:
                edges = parse_relations(parse_front_matter(str(pathlib.Path(scratch, "README.md")), build),
                                        read_relation_rows(), str(root))
            except Problem as e:
                raise ValueError("the README of %s at %s does not read: %s" % (build, tip[:8], e)) from None
        if any(e["key"] in keys and e["owner"] == slug for e in edges):
            found.append(build)
    return sorted(found)


def read_build_rows(text):
    """The Status word of each unit row, in table order, of the generated units region of the README `text`; `[]`
    where the region holds no row or is not there."""
    read_memory_tree("gen_build_index.py")
    from gen_build_index import UNITS_CLOSE, UNITS_OPEN
    units = re.search("^%s$(.*?)^%s$" % (re.escape(UNITS_OPEN), re.escape(UNITS_CLOSE)), text, re.M | re.S)
    return UNIT_ROW.findall(units[1]) if units else []


def read_build_status(slug, tip, root):
    """`(status, closed)` of the build `slug` from its README's generated index region at `tip`: the word of the
    `**Build status:**` line, None where there is none, and whether its units table holds a `CLOSED` row."""
    read_memory_tree("gen_build_index.py")
    from gen_build_index import MARK_CLOSE, MARK_OPEN
    text = read_git(root, "show", "%s:%s/builds/%s/README.md" % (tip, resolve_memory_root(root), slug))[1]
    index = re.search("^%s$(.*?)^%s$" % (re.escape(MARK_OPEN), re.escape(MARK_CLOSE)), text, re.M | re.S)
    status = STATUS_LINE.search(index[1]) if index else None
    return status and status[1], "CLOSED" in read_build_rows(text)


def test_parent_landed(slug, tip, root):
    """Whether the parent `slug` shipped units: its README at `tip` holds a `CLOSED` unit row, and its build
    status reads CLOSED, or DEFERRED where the policy kit's `derive_landed_builds` names it at the landed
    revision, a build run that carried a unit forward. A refusal of that reader is not landed, its reason printed.
    No run record is read here: a spec run lands one too, and ships nothing."""
    status, closed = read_build_status(slug, tip, root)
    if not closed or status != "DEFERRED":
        return closed and status == "CLOSED"
    policy, _guard = read_policy_kit()
    import check_policy
    try:
        return slug in check_policy.derive_landed_builds(str(root), [slug])
    except policy.Refusal as e:
        print("%s — %s · the landed builds do not read: %s" % (SAY, slug, e))
        return False


def test_spec_run_landing(build, root):
    """Whether the landing of `build` is a spec run's: its README at `HEAD`, the commit that lands, holds at least
    one unit row and every row reads `DEFERRED`. No row at all is no spec run. The rows are the whole read: product
    a build run committed before it deferred every unit is not seen."""
    path = "%s/builds/%s/README.md" % (resolve_memory_root(root), build)
    return set(read_build_rows(read_git(root, "show", "HEAD:%s" % path)[1])) == {"DEFERRED"}


def derive_parent_state(slug, root, tip):
    """`(state, link, detail)` of the parent `slug` at the advertised tip `tip`, the first of `absent`, `landed`,
    `superseded`, `withdrawn` and `held` that holds; `link` is the replacement's slug on `superseded`, else None.
    Only an end reads `withdrawn`: a recorded move to one, or the phase `ABORTED` whatever its halt code. A build
    status of DEFERRED is no end, so a parent carried forward falls through to `held`. ValueError on a read that is
    refused or two replacements."""
    folder = "%s/builds/%s/" % (resolve_memory_root(root), slug)
    rc, out = read_git(root, "ls-tree", "--full-tree", "--name-only", tip, "--", folder)
    if rc != 0:
        raise ValueError("the tree of the tip %s does not read, git ls-tree exited %d" % (tip[:8], rc))
    names = {ln.rpartition("/")[2] for ln in out.splitlines()}
    if "README.md" not in names:
        return "absent", None, "the tip %s holds no %sREADME.md" % (tip[:8], folder)
    if test_parent_landed(slug, tip, root):
        return "landed", None, "its units shipped, build status %s at %s" % (read_build_status(slug, tip, root)[0], tip[:8])
    _policy, guard = read_policy_kit()
    run = read_git(root, "show", "%s:%sRUN.md" % (tip, folder))[1] if "RUN.md" in names else ""
    phase = guard.read_run_fact(run, "phase") if run else None
    moved = read_parent_move(slug, root)
    links = read_replacing_builds(slug, root, tip, REPLACING_KEYS + (MERGING_KEYS if moved == MERGED else ()))
    if len(links) > 1:
        raise ValueError("%s is replaced by %s at %s, and a link moves to one build" % (slug, " and ".join(links), tip[:8]))
    if links:
        return "superseded", links[0], "by %s" % links[0]
    if moved in PLAN_ENDS:
        return "withdrawn", None, "its last recorded move is to %s" % moved
    text = read_parent_run(slug, root, tip)
    last = guard.read_run_fact(text, "phase") if text else None
    if last == WITHDRAWN_PHASE or check_parent_ended(slug, text, moved, root):
        return "withdrawn", None, "it ended, last move %s, phase %s" % (moved or "none", last or "none")
    return "held", None, "not landed at %s, phase %s" % (tip[:8], phase or "none")


def read_parent_state(slug, root):
    """`(state, link)` of the parent `slug` at the tip the remote advertises now (I7): `derive_parent_state`'s
    answer, or `held` where the remote does not answer, so a network fault never reads landed."""
    tip, _why = read_advertised_tip(root)
    return derive_parent_state(slug, root, tip)[:2] if tip else ("held", None)


def resolve_parent_chain(slug, build, root, tip):
    """The parent `slug` of `build` followed through each `superseded` link to its end: `[(slug, state,
    detail)]`. ValueError naming the cycle where a link names a build the chain already holds, `build` too."""
    chain, walked = [build, slug], []
    while True:
        state, link, detail = derive_parent_state(chain[-1], root, tip)
        walked.append((chain[-1], state, detail))
        if state != "superseded":
            return walked
        if link in chain:
            raise ValueError("a supersede cycle: %s" % " -> ".join(chain[chain.index(link):] + [link]))
        chain.append(link)


def write_parent_link(build, old, new, root):
    """The parent `old` of `build` replaced by `new` on the README's own `parents:` or `depends-on:` line, kept
    once, in the working tree and uncommitted. ValueError where no edge names `old`."""
    path = pathlib.Path(root) / resolve_memory_root(root) / "builds" / build / "README.md"
    key = next((e["key"] for e in read_parent_edges(build, root) if e["target"] == old), None)
    if key is None:
        raise ValueError("%s names no parent %s to move" % (path.as_posix(), old))
    text = path.read_bytes().decode("utf-8")
    line = re.search(r"^%s[ \t]*:([^\r\n]*)" % re.escape(key), text, re.M)
    kept = list(dict.fromkeys(new if p == old else p for p in line[1].split()))
    path.write_bytes((text[:line.start(1)] + " " + " ".join(kept) + text[line.end(1):]).encode("utf-8"))


def check_carries_unlanded(head, parent, tip, root):
    """None where `head` is proved to hold no commit of `parent`'s kept branch that `tip` lacks, else why it is
    not. The branch is read at its local ref and its remote-tracking one; a parent with neither is not proved."""
    text, why = read_parent_run(parent, root, tip), "%s has no run record naming a kept branch" % parent
    tips = set()
    if text:
        try:
            tips.add(resolve_kept_tip(parent, text, root)[1])
        except ValueError as e:
            why = str(e)
        _policy, guard = read_policy_kit()
        branch = (guard.read_run_fact(text, "run-branch") or "").strip().removeprefix("refs/heads/")
        tips.add(resolve_commit(root, "refs/remotes/%s/%s" % (resolve_remote(root)[0], branch)) if branch else None)
    tips.discard(None)
    if not tips:
        return why
    reads = [read_git(root, "rev-list", *shas, "^%s" % tip) for shas in (sorted(tips), [head])]
    if any(rc != 0 for rc, _out in reads):
        return "the commits of %s past the tip do not read" % parent
    shared = set(reads[0][1].split()) & set(reads[1][1].split())
    return "the head holds %d unlanded commit(s) of %s, %s among them" % (
        len(shared), parent, min(shared)[:8]) if shared else None


def write_parent_wait(build, parent, root):
    """The `parent-landing` wait of `build` on `parent` declared by the runtime kit's `waits.py`, on the parent's
    own mailbox prefix, where its `landed` notice is posted, to `flow.wait-ceiling` -> the line it said."""
    seconds = int(float(read_policy_value("flow.wait-ceiling", root)) * 3600)
    try:
        script = resolve_kit_dir("runtime", "waits.py", KIT) / "waits.py"
        p = subprocess.run([sys.executable, str(script), "declare", "parent-landing", parent, build, "--on",
                            "refs/gov/mail/%s/" % parent, "--seconds", str(seconds)], cwd=str(root),
                           stdin=subprocess.DEVNULL, capture_output=True, encoding="utf-8", errors="replace",
                           timeout=WAIT_BOUND_S)
    except LookupError as e:
        return "no wait declared: %s" % e
    except subprocess.TimeoutExpired:
        return "no wait declared: waits.py did not answer within %d s" % WAIT_BOUND_S
    said = (p.stdout.replace("\r", "").strip() or p.stderr.strip() or "exit %d" % p.returncode).splitlines()[-1]
    return said if p.returncode == 0 else "no wait declared: %s" % said


def print_parent_routes(build, ended, root):
    """The route `deps.on-parent-withdrawn` answers `build` in deploying with, one line each: `derive_parent_route`'s,
    and where that read holds no parent of `ended` withdrawn, or refuses, the key's value and the parents."""
    try:
        lines = derive_parent_route(build, "deploying", root)
    except ValueError as e:
        lines = ["unanswered · %s" % e]
    lines = [ln for ln in lines if ln != "route none"]
    if not any(ln.startswith("route ") for ln in lines):
        lines.append("route %s · parent %s · an end the parent route does not read, so the caller records the move" % (
            read_policy_value("deps.on-parent-withdrawn", root), " ".join(ended)))
    for line in lines:
        print("%s — deps.on-parent-withdrawn · %s" % (SAY, line))


def run_deploy_parents(build, root):
    """`item.deploy.parents` for `build`: each parent's state, then one verdict as `deps.landing` says -> the
    exit `EXITS` gives it. A withdrawn parent routes under every value; a held or absent one is awaited unless
    `test-decides` proves the head free of it and the head's tree holds a green verdict. The replacing link is
    written only once every parent has read. A spec run's landing carries no product, so it lands under every value
    with no parent read. ValueError on a refused read; LookupError where a kit is missing."""
    if test_spec_run_landing(build, root):
        print("%s — land · spec run · 0 unit(s) built" % SAY)
        return EXITS["land"]
    parents = [e["target"] for e in read_parent_edges(build, root)]
    tip, why = read_advertised_tip(root) if parents else (None, "")
    landing = read_policy_value("deps.landing", root)
    chains = [resolve_parent_chain(p, build, root, tip) if tip else [(p, "held", "the advertised tip is unread: %s" % why)]
              for p in parents]
    decides = bool(tip) and landing == "test-decides"
    red = (why or check_head_verdict(root)) if decides else None
    ended, awaited = [], []
    for chain in chains:
        slug, state, detail = chain[-1]
        for old, was, said in chain[:-1]:
            print("%s — %s · %s · %s" % (SAY, old, was, said))
        if len(chain) > 1:
            write_parent_link(build, chain[0][0], slug, root)
            detail += " · link moved from %s in the working tree: commit it before the landing" % chain[0][0]
        if state == "withdrawn":
            ended.append(slug)
        elif state != "landed":
            why_held = (check_carries_unlanded("HEAD", slug, tip, root) or red) if decides else None
            if decides and not why_held:
                detail += " · admitted: the head holds none of its unlanded commits and its tree is green"
            else:
                awaited.append(slug)
                detail += " · %s" % why_held if why_held else ""
                detail += " · %s" % write_parent_wait(build, slug, root) if tip else " · no wait declared"
        print("%s — %s · %s · %s" % (SAY, slug, state, detail), flush=True)
    verdict = "route" if ended else "awaiting" if awaited else "land"
    if ended:
        print_parent_routes(build, ended, root)
    print("%s — %s · %d parent(s) (deps.landing: %s)" % (SAY, verdict, len(parents), landing))
    return EXITS[verdict]


def check_head_verdict(root):
    """None where the runner's full verdict of `HEAD`'s tree is green, else why not, by `check_tree_verdict`."""
    from loop_transition import check_tree_verdict
    return check_tree_verdict(pathlib.Path(root).absolute(), read_git(root, "rev-parse", "HEAD^{tree}")[1])


# ------------------------------------------------------------------------------------------ the plants
FX_BUILD, FX_LONE, FX_PARENT, FX_NEXT = "fixture", "fx", "tParent", "tNext"
FX_KEPT = "refs/heads/branch/tParent-run"
PLANTS = {
    "parent-landed": "the parent's README reading CLOSED pushed by another clone, so this one's tracking ref is stale",
    "parent-closed": "the parent's README reading CLOSED at the tip, no run record",
    "parent-retired": "the parent's README reading CLOSED, its one unit row WONTDO",
    "parent-rotated": "the parent's rotated RUN.LANDED record at the tip, its README reading OPEN",
    "parent-rotated-then-building": "a spec run's rotated RUN.LANDED record beside a live RUN.md reading "
                                    "phase: BUILDING, every row and the README DEFERRED",
    "parent-spec-run-landed": "a spec run's merge on the tip, phase LANDING, every row and the README DEFERRED",
    "parent-spec-run-closed": "parent-spec-run-landed, one of its two rows CLOSED",
    "parent-carried-forward": "a build run's merge on the tip, phase LANDING, one row CLOSED, one and the README DEFERRED",
    "parent-carried-unread": "parent-carried-forward, the landed conf declaring no FAMILIES",
    "parents-at-head": "two parents, one CLOSED and one of a landed spec run, every parent's state read and no verb run",
    "parents-at-head-forced": "parents-at-head, test_parent_landed forced true, which the read must red",
    "parent-branch-only": "the parent's landing committed on the local main and not pushed",
    "parent-held": "the parent's run record reading phase: BUILDING",
    "parent-withdrawn": "the parent's run record reading phase: ABORTED",
    "parent-deferred": "the parent's run record reading phase: ABORTED, every row and the README DEFERRED",
    "parent-incomplete": "parent-withdrawn, its record halted budget-exhausted",
    "parent-moved-deferred": "the parent's last recorded move to deferred",
    "parent-absent": "no folder of the parent at the tip",
    "parent-superseded": "a landed README declaring supersedes: tParent",
    "parent-merged": "the parent's last recorded move to merged, a landed README declaring patches: of its unit",
    "superseded-held": "parent-superseded, the replacement still building",
    "supersede-cycle": "each of two READMEs superseding the other",
    "spec-run-landing": "parent-held, every unit row of the landing build DEFERRED",
    "spec-run-one-closed": "spec-run-landing, one of its two rows CLOSED",
    "no-parents": "the build fx, its README naming no parent",
    "remote-gone": "parent-landed, the remote's address naming nothing",
    "decides-clear": "a held parent, the head sharing no commit of its kept branch, the head's tree green",
    "decides-carries": "decides-clear, the head holding the kept branch's commit",
    "decides-red": "decides-clear, the head's tree verdict red",
    "decides-no-branch": "decides-clear, the kept branch on no ref",
    "decides-remote-kept": "decides-carries, the kept branch on the remote alone, unfetched here",
    "loose-after-valid": "a landed policy file that was valid, then set deps.landing outside its values"}
#: The plants whose parent landed a run: whether its base specs every roster unit, which with an open ask there
#: tells a build run from a spec run, then the status of each unit the run left.
RUN_PLANTS = {"parent-spec-run-landed": (False, ("DEFERRED", "DEFERRED")),
              "parent-spec-run-closed": (False, ("CLOSED", "DEFERRED")),
              "parent-carried-forward": (True, ("CLOSED", "DEFERRED")),
              "parent-carried-unread": (True, ("CLOSED", "DEFERRED")),
              "parents-at-head": (False, ("DEFERRED", "DEFERRED")),
              "parents-at-head-forced": (False, ("DEFERRED", "DEFERRED"))}
#: The status of each unit of the landing build, where a plant sets them, and of the parent, whose README reads
#: DEFERRED in each.
LANDING_ROWS = {"spec-run-landing": ("DEFERRED", "DEFERRED"), "spec-run-one-closed": ("CLOSED", "DEFERRED")}
DEFERRED_PARENTS = ("parent-deferred", "parent-rotated-then-building")
#: The plants whose parent's run record reads `ABORTED`.
ABORTED_PLANTS = ("parent-withdrawn", "parent-deferred", "parent-incomplete")
#: The plants naming two parents, `FX_NEXT` the one that landed a run.
HEAD_PLANTS = ("parents-at-head", "parents-at-head-forced")


def render_fixture_readme(slug, relation="", status="OPEN", units=()):
    """One build README: front matter, `relation` as one more line of it, the authored roster, and the generated
    region, its status line `status` and a row per word of `units`, one of `status` where none is given."""
    units = units or (status,)
    roster = "".join("| %d | `TOOL-%s-%d` |\n" % (n, slug, n) for n in range(1, len(units) + 1))
    rows = "".join("| [TOOL-%s-%d — a unit](spec/2026-01-01-spec-TOOL-%s-%d.md) | %d | 1 | %s | rev-1 | 2026-01-01 |\n" % (
        slug, n, slug, n, n, word) for n, word in enumerate(units, 1))
    return ("---\nslug: %s\nnode: a\nopened: 2026-01-01\nstreams: tooling\nroster: none\nids: none\n%s---\n# %s\n\n"
            "<!-- roster:units -->\n| # | Unit |\n|---|---|\n%s<!-- /roster:units -->\n\n<!-- gen:build-index -->\n"
            "**Build status:** %s · %d unit(s)\n\n<!-- gen:build-units -->\n"
            "| Unit | Order | Tier | Status | Rev | Last change |\n|---|---|---|---|---|---|\n%s"
            "<!-- /gen:build-units -->\n<!-- /gen:build-index -->\n" % (
                slug, relation and relation + "\n", slug, roster, status, len(units), rows))


def render_fixture_run(slug, phase, base=None):
    """One run-state file of `slug` in `phase`, its `base:` fact where one is given."""
    return "# %s\n\n## Run facts\nphase: %s\nrun-branch: %s\n%s" % (
        slug, phase, FX_KEPT, "base: %s\n" % base if base else "")


def render_fixture_specs(slug, units):
    """`{path: text}`: one spec of `slug` per status word of `units`."""
    return {"memory/builds/%s/spec/2026-01-01-spec-TOOL-%s-%d.md" % (slug, slug, n):
            "# TOOL-%s-%d — a unit\n\n**Status:** %s · rev-1 · 2026-01-01 · node a · Tier-1 · base 0123abcd\n" % (slug, n, word)
            for n, word in enumerate(units, 1)}


def write_fixture_commit(repo, files, subject):
    """`files` written under `repo` and committed as `subject` -> the commit."""
    write_fixture_files(repo, files)
    run_fixture_git(repo, "add", "-A")
    run_fixture_git(repo, "commit", "-q", "--allow-empty", "-m", subject)
    return run_fixture_git(repo, "rev-parse", "HEAD")


def write_parent_run(repo, slug, units):
    """A run of the build `slug` landed by a merge on `repo`'s main and pushed, as a run lands: its record in
    `LANDING` naming the base it forked from, its specs and README carrying the status words `units`."""
    base = run_fixture_git(repo, "rev-parse", "HEAD")
    folder = "memory/builds/%s/" % slug
    run_fixture_git(repo, "checkout", "-q", "-b", "run")
    write_fixture_commit(repo, {folder + "README.md": render_fixture_readme(slug, "", "DEFERRED", units),
                                folder + "RUN.md": render_fixture_run(slug, "LANDING", base),
                                **render_fixture_specs(slug, units)}, "the parent's run")
    run_fixture_git(repo, "checkout", "-q", "main")
    run_fixture_git(repo, "merge", "-q", "--no-ff", "-m", "land the parent's run", "run")
    run_fixture_git(repo, "push", "-q", FIXTURE_REMOTE, "main")


def write_deploy_plant(top, case, value):
    """The plant `case` at `top`, a bare remote and the clones `a` and `b` -> `(the clone a, the build)`. `value`
    is the landed policy file's `deps.landing`; the head of `a` is a run branch of the build."""
    a, b, builds = top / "a", top / "b", "memory/builds/"
    build = FX_LONE if case == "no-parents" else FX_BUILD
    decides = case.startswith("decides-")
    phase = WITHDRAWN_PHASE if case in ABORTED_PLANTS else "BUILDING"
    run_fixture_git(top, "init", "-q", "--bare", "--template=", "-b", "main", "hub.git")
    run_fixture_git(top, "init", "-q", "--template=", "-b", "main", "a")
    parents = [FX_PARENT, FX_NEXT] if case in HEAD_PLANTS else [] if build == FX_LONE else [FX_PARENT]
    families = "" if case == "parent-carried-unread" else 'FAMILIES="tooling:TOOL"\n'
    files = {".memory-tree.conf": "MEMORY_ROOT=memory\n" + families,
             builds + build + "/README.md": render_fixture_readme(
                 build, "parents: " + " ".join(parents) if parents else "",
                 "DEFERRED" if case in LANDING_ROWS else "OPEN", LANDING_ROWS.get(case, ()))}
    if case != "parent-absent":
        files[builds + FX_PARENT + "/README.md"] = render_fixture_readme(
            FX_PARENT, "supersedes: " + FX_NEXT if case == "supersede-cycle" else "",
            "CLOSED" if case in ("parent-closed", "parent-retired", *HEAD_PLANTS)
            else "DEFERRED" if case in DEFERRED_PARENTS else "OPEN",
            ("WONTDO",) if case == "parent-retired" else ())
    if case in ("parent-rotated", "parent-rotated-then-building"):
        files[builds + FX_PARENT + "/RUN.LANDED.0123abcd.md"] = render_fixture_run(FX_PARENT, "LANDED")
    if case not in ("parent-absent", "parent-closed", "parent-rotated"):
        files[builds + FX_PARENT + "/RUN.md"] = render_fixture_run(FX_PARENT, phase) + (
            "halt-code: budget-exhausted\n" if case == "parent-incomplete" else "")
    if case in RUN_PLANTS:  # the base of the run the parent lands below, its ask open under either kind
        specced, units = RUN_PLANTS[case]
        runner = parents[-1]
        files[builds + runner + "/README.md"] = render_fixture_readme(runner, "", "OPEN", ("OPEN",) * len(units))
        files[builds + runner + "/BACKLOG.md"] = "# %s backlog\n\n- TOOL-%s-9 · filed 2026-01-01 · build every roster unit\n" % (
            runner, runner)
        files.update(render_fixture_specs(runner, ("OPEN",) * len(units)) if specced else {})
    if case in ("parent-superseded", "superseded-held", "parent-merged", "supersede-cycle"):
        files[builds + FX_NEXT + "/README.md"] = render_fixture_readme(
            FX_NEXT, "patches: TOOL-tParent-1" if case == "parent-merged" else "supersedes: " + FX_PARENT,
            "CLOSED" if case in ("parent-superseded", "parent-merged") else "OPEN")
    if case == "loose-after-valid":
        write_fixture_commit(a, {".governance/policy.toml": '[deps]\nlanding = "test-decides"\n'}, "a valid policy file")
    if value is not None:
        files[".governance/policy.toml"] = '[deps]\nlanding = "%s"\n' % value
    write_fixture_commit(a, files, "fixture")
    if case in ("parent-moved-deferred", "parent-merged"):
        write_fixture_commit(a, {}, "the parent's end\n\nGov-Transition: planning -> %s · build=%s · item=item.plan.exit · "
                             "sha=0123abcd" % ("deferred" if case == "parent-moved-deferred" else MERGED, FX_PARENT))
    run_fixture_git(a, "remote", "add", FIXTURE_REMOTE, (top / "hub.git").as_posix())
    run_fixture_git(a, "push", "-q", FIXTURE_REMOTE, "main")
    run_fixture_git(a, "remote", "set-head", FIXTURE_REMOTE, "main")
    run_fixture_git(top, "clone", "-q", "--template=", "-o", FIXTURE_REMOTE, "hub.git", "b")
    landed = {builds + FX_PARENT + "/README.md": render_fixture_readme(FX_PARENT, "", "CLOSED")}
    if case == "parent-branch-only":
        write_fixture_commit(a, landed, "the parent's landing, unpushed")
    if case in ("parent-landed", "remote-gone"):
        write_fixture_commit(b, landed, "the parent's landing")
        run_fixture_git(b, "push", "-q", FIXTURE_REMOTE, "main")
    if case in RUN_PLANTS:
        write_parent_run(b, runner, units)
    if case == "remote-gone":
        run_fixture_git(a, "remote", "set-url", FIXTURE_REMOTE, (top / "gone.git").as_posix())
    kept = "HEAD"
    if decides:
        run_fixture_git(b, "checkout", "-q", "-b", "kept")
        kept = write_fixture_commit(b, {"kept.txt": "the parent's work\n"}, "the parent's work")
        if case == "decides-remote-kept":
            run_fixture_git(b, "push", "-q", FIXTURE_REMOTE, "kept:" + FX_KEPT)
        run_fixture_git(a, "fetch", "-q", (top / "b").as_posix(), "kept")
        if case not in ("decides-no-branch", "decides-remote-kept"):
            run_fixture_git(a, "update-ref", FX_KEPT, kept)
    carries = case in ("decides-carries", "decides-remote-kept")
    run_fixture_git(a, "checkout", "-q", "-b", "branch/%s-run" % build, kept if carries else "HEAD")
    write_fixture_commit(a, {"own.txt": "the build's own work\n"}, "the build's own work")
    if decides:
        from loop_transition import VERDICT_DIR
        tree = run_fixture_git(a, "rev-parse", "HEAD^{tree}")
        write_fixture_files(a / ".git" / VERDICT_DIR, {
            tree: "tree\t%s\nverdict\t%s\n" % (tree, "RED" if case == "decides-red" else "GREEN")})
    return a, build


def check_parents_at_head(build, root):
    """`read_parent_state` over every parent `build`'s README names, a line each -> 1 where one reads `landed`
    beside a build status of DEFERRED that `derive_landed_builds` does not name, or no parent was read, else 0."""
    parents = [e["target"] for e in read_parent_edges(build, root)]
    tip, _why = read_advertised_tip(root)
    read_policy_kit()
    import check_policy
    carried = check_policy.derive_landed_builds(str(root), parents)
    bad = []
    for slug in parents:
        state, status = read_parent_state(slug, root)[0], read_build_status(slug, tip, root)[0]
        if state == "landed" and status == "DEFERRED" and slug not in carried:
            bad.append(slug)
        print("deploy: fixture · %s · %s · build status %s%s" % (
            slug, state, status, " · no landed build run carried it" if slug in bad else ""))
    return 1 if bad or not parents else 0


def run_fixture(case, value):
    """The plant `case` built, `read_parent_state`'s answer printed, then the verb run over it -> its exit, and
    the build's parent line as the verb left it. A plant of `HEAD_PLANTS` runs `check_parents_at_head` alone."""
    top = pathlib.Path(tempfile.mkdtemp(prefix="dp-"))
    try:
        repo, build = write_deploy_plant(top, case, value)
        print("deploy: fixture · plant %s · %s" % (case, PLANTS[case]))
        if case in HEAD_PLANTS:
            forced = {"test_parent_landed": lambda slug, tip, root: True} if case == "parents-at-head-forced" else {}
            with mock.patch.dict(globals(), forced):
                return check_parents_at_head(build, repo)
        if build != FX_LONE:
            print("deploy: fixture · state %s · link %s" % tuple(x or "none" for x in read_parent_state(FX_PARENT, repo)))
        rc = main(["parents", "--build", build, "--root", str(repo)])
        readme = (repo / "memory/builds" / build / "README.md").read_text(encoding="utf-8")
        print("deploy: fixture · %s" % next((ln for ln in readme.splitlines() if ln.startswith("parents:")), "parents: none"))
        return rc
    finally:
        remove_tree(top)


def run_selftest():
    """Every plant's owed exit and lines through `run_selftest_cases`, a case per line a criterion names."""
    hold, decides = "hold-until-parent-lands", "test-decides"
    verdict = "%s — %%s · 1 parent(s) (deps.landing: %%s)" % SAY
    state = "deploy: fixture · state "
    owed = [("parent-landed", None, 0, state + "landed", ""), ("parent-landed", None, 0, verdict % ("land", hold), ""),
            ("parent-closed", None, 0, state + "landed", ""), ("parent-branch-only", None, 3, state + "held", ""),
            ("parent-retired", None, 3, state + "held", ""), ("parent-rotated", None, 3, state + "held", ""),
            ("parent-rotated-then-building", None, 3, state + "held", ""),
            ("parent-rotated-then-building", None, 3, "%s — %s · held" % (SAY, FX_PARENT), "phase BUILDING"),
            ("parent-spec-run-landed", None, 3, state + "held", ""), ("parent-spec-run-closed", None, 3, state + "held", ""),
            ("parent-carried-forward", None, 0, state + "landed", ""),
            ("parent-carried-unread", None, 3, "%s — %s · the landed builds do not read: " % (SAY, FX_PARENT), "FAMILIES"),
            ("parents-at-head", None, 0, "deploy: fixture · %s · landed · " % FX_PARENT, "CLOSED"),
            ("parents-at-head", None, 0, "deploy: fixture · %s · held · " % FX_NEXT, "DEFERRED"),
            ("parents-at-head-forced", None, 1, "deploy: fixture · %s · landed · " % FX_NEXT, "no landed build run"),
            ("parent-held", None, 3, verdict % ("awaiting", hold), ""), ("parent-withdrawn", None, 4, state + "withdrawn", ""),
            ("parent-withdrawn", hold, 4, "%s — deps.on-parent-withdrawn · route replan" % SAY, "deploying → planning"),
            ("parent-withdrawn", decides, 4, "%s — deps.on-parent-withdrawn · route replan" % SAY, "deploying → planning"),
            ("parent-deferred", None, 4, state + "withdrawn", ""),
            ("parent-deferred", None, 4, "%s — %s · withdrawn" % (SAY, FX_PARENT), "phase ABORTED"),
            ("parent-incomplete", None, 4, state + "withdrawn", ""),
            ("parent-moved-deferred", None, 4, state + "withdrawn", ""),
            ("parent-moved-deferred", None, 4, "%s — deps.on-parent-withdrawn · route replan" % SAY, FX_PARENT),
            ("spec-run-landing", None, 0, "%s — land · spec run · 0 unit(s) built" % SAY, ""),
            ("spec-run-landing", None, 0, state + "held", ""),
            ("spec-run-landing", decides, 0, "%s — land · spec run · 0 unit(s) built" % SAY, ""),
            ("spec-run-one-closed", None, 3, verdict % ("awaiting", hold), ""),
            ("parent-absent", None, 3, state + "absent", ""),
            ("parent-superseded", None, 0, state + "superseded · link " + FX_NEXT, ""),
            ("parent-superseded", None, 0, "deploy: fixture · parents: " + FX_NEXT, ""),
            ("parent-merged", None, 0, state + "superseded · link " + FX_NEXT, ""),
            ("superseded-held", None, 3, "%s — %s · held" % (SAY, FX_NEXT), "link moved from " + FX_PARENT),
            ("supersede-cycle", None, 2, "%s — refused · " % SAY, "%s -> %s -> %s" % (FX_PARENT, FX_NEXT, FX_PARENT)),
            ("supersede-cycle", None, 2, "deploy: fixture · parents: " + FX_PARENT, ""),
            ("no-parents", None, 0, "%s — land · 0 parent(s)" % SAY, ""),
            ("remote-gone", None, 3, "%s — %s · held" % (SAY, FX_PARENT), "the remote did not answer"),
            ("remote-gone", decides, 3, verdict % ("awaiting", decides), ""),
            ("decides-clear", decides, 0, verdict % ("land", decides), ""),
            ("decides-clear", None, 3, verdict % ("awaiting", hold), ""),
            ("decides-carries", decides, 3, "%s — %s · held" % (SAY, FX_PARENT), "unlanded commit(s)"),
            ("decides-red", decides, 3, "%s — %s · held" % (SAY, FX_PARENT), "not GREEN"),
            ("decides-no-branch", decides, 3, "%s — %s · held" % (SAY, FX_PARENT), "no kept branch"),
            ("decides-remote-kept", decides, 3, "%s — %s · held" % (SAY, FX_PARENT), "unlanded commit(s)"),
            ("parent-held", "loose", 2, "%s — refused · " % SAY, "deps.landing"),
            ("loose-after-valid", "loose", 2, "%s — refused · " % SAY, "deps.landing")]
    cases = [("%s %s" % (plant, value or "unset"), ["--fixture", "--plant", plant] + (["--value", value] if value else []),
              rc, opening, needle) for plant, value, rc, opening, needle in owed]
    return run_selftest_cases(main, cases, "deploy: selftest")


def main(argv):
    """The command line: the verb `parents`, one plant under `--fixture`, or `--selftest` -> the exit."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    ap = argparse.ArgumentParser(prog="deploy_items.py", description=__doc__.split("\n\n")[0])
    ap.add_argument("--selftest", action="store_true", help="run every plant's case")
    ap.add_argument("--fixture", action="store_true", help="run parents over a scratch repository")
    ap.add_argument("--plant", choices=list(PLANTS))
    ap.add_argument("--value", help="the scratch policy file's deps.landing; none commits no file")
    sub = ap.add_subparsers(dest="verb")
    pp = sub.add_parser("parents", help="hold, route or admit a build's landing by its parents' states")
    pp.add_argument("--build", required=True)
    pp.add_argument("--root", default=".")
    args = ap.parse_args(argv)
    if args.selftest:
        if args.fixture or args.verb:
            ap.error("--selftest takes no verb and no --fixture")
        return run_selftest()
    if args.fixture != bool(args.plant) or (args.fixture and args.verb):
        ap.error("--fixture takes --plant <case> and no verb")
    if args.fixture:
        return run_fixture(args.plant, args.value)
    if args.verb != "parents":
        ap.error("the verb parents, or --fixture --plant <case>, or --selftest")
    try:
        return run_deploy_parents(args.build, pathlib.Path(args.root))
    except LookupError as e:
        print("%s — unarmed · %s" % (SAY, e))
    except ValueError as e:
        print("%s — refused · %s" % (SAY, e))
    return EXIT_REFUSED


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
