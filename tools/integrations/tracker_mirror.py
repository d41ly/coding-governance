#!/usr/bin/env python3
"""tracker_mirror.py — every ask copied out to one file, for a tracker to read, and nothing read back (DEPL-dShippedRelease-22).

    python tracker_mirror.py sync  [--root <dir>]     what the cadence row `tracker-mirror` runs, once a day
    python tracker_mirror.py probe [--root <dir>]     where the mirror is, and whether it was made at HEAD
    python tracker_mirror.py --fixture [--case <case>]

`integrations.tracker` decides, read at the landed revision. Under `none` nothing is written. Under `mirror-out` the adapter row
of that name at `point.memory.ask-mirror` says where the asks go, by its `target`, which `adapters.py` grades. The one target is
`spool`, the file `tracker-mirror/asks.json` of git's common directory:

    {"sha": "<the commit it was read at>", "asks": [{"id", "home", "status", "sev", "filed", "summary", "pointer"}, ...]}

THE ASKS are the memory-tree kit's: `gen_build_index.py --asks --all --json --at <HEAD>`, so the fold is that kit's and an edit
that is not committed is not in the mirror. They are sorted by id, and `summary` is that index's excerpt. The file holds no time,
so one commit is always the same bytes.

EVERY WORKTREE OF A CLONE SHARES THE FILE. It is written whole, to a file of its own beside it that then takes its name, so the
last one to finish wins and no reader sees half of one. `sha` says which commit that was. It is outside every tree, so no commit
and no push takes it anywhere.

A READ THAT FAILED IS A DEAD PROBE, never an empty mirror: the index's failure, an answer that is not its shape, asks kept in the
`shards` layout, which it does not read, and no ask at all from a commit that holds a `BACKLOG.md`. The file then stays as it was.
No line quotes an ask, nor what the index printed, since either may hold what a person wrote.

Exit 0 mirrored, or nothing to do · 1 a dead probe, or the file could not be written or read · 2 the policy or the adapter's row
was refused, or a usage refusal.

WHAT IT DOES NOT CHECK: that anything reads the file; that a summary holds no secret; a spec whose header the index refuses at
that commit, which the index leaves out, so an ask that spec closes reads open here; and an older file left behind when the key
goes back to `none`.
"""
import argparse
import contextlib
import io
import json
import os
import pathlib
import re
import sys
import tempfile
import traceback

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).absolute().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import adapters  # noqa: E402  which puts the loop and the runtime kit on the import path
from adapters import resolve_kit_dir, run_bounded  # noqa: E402
from deploy_items import read_policy_value  # noqa: E402
from loop_witness import read_clean_env, read_git, resolve_commit  # noqa: E402

SAY = "tracker mirror"
POINT, KIND = "point.memory.ask-mirror", "tracker"
#: The one adapter there is, which `probe` asks about whatever the policy says.
MIRROR_OUT = "mirror-out"
INDEX = "gen_build_index.py"
SPOOL = "tracker-mirror/asks.json"
#: What a mirrored ask keeps of the index's row.
ASK_FIELDS = ("id", "home", "status", "sev", "filed", "summary", "pointer")
#: The seconds the index may take: it reads every backlog and every spec header of the commit.
INDEX_BOUND_S = 600


class DeadProbe(ValueError):
    """A read that gave no answer, so nothing is mirrored."""


def write_replace(path, data):
    """`data` into `path` whole, through a file of its own beside it that then takes the name. A failure removes that file and is
    raised, `path` as it was."""
    fd, tmp = tempfile.mkstemp(dir=path.parent, prefix=path.name + ".", suffix=".tmp")
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        os.replace(tmp, path)
    except BaseException:
        with contextlib.suppress(OSError):
            os.remove(tmp)
        raise


def read_head_sha(root):
    """The commit HEAD names. DeadProbe where it names none."""
    sha = resolve_commit(root, "HEAD")
    if sha is None:
        raise DeadProbe("HEAD names no commit")
    return sha


def derive_spool_path(root):
    """The spool of the clone `root` is a tree of."""
    rc, common = read_git(root, "rev-parse", "--path-format=absolute", "--git-common-dir")
    if rc or not common:
        raise DeadProbe("git names no common directory")
    return pathlib.Path(common, SPOOL)


def derive_ask_mirror(root):
    """`{sha, asks}`: every ask of the commit HEAD names, as the memory-tree kit's index folds it, sorted by id. DeadProbe where
    the index gave no answer. No reason quotes what the index printed."""
    sha = read_head_sha(root)
    index = resolve_kit_dir("memory-tree", INDEX, HERE) / INDEX
    status, out, _err = run_bounded([sys.executable, str(index), "--asks", "--all", "--json", "--at", sha], str(root),
                                    INDEX_BOUND_S, env=read_clean_env())
    if status != 0:
        raise DeadProbe("%s %s, so no ask was read. Run it with --asks to see why" % (
            INDEX, "was cut off after %d s" % INDEX_BOUND_S if status == "TIMEOUT" else "exited %d" % status))
    try:
        said = json.loads(out)
        mode, asks = said["mode"], [{field: ask[field] for field in ASK_FIELDS} for ask in said["asks"]]
    except (ValueError, KeyError, TypeError):   # the error itself may quote an ask
        raise DeadProbe("%s printed no ask list this program can read" % INDEX) from None
    if mode != "builds":
        raise DeadProbe("the asks are kept in the shards layout, which %s does not read" % INDEX)
    if not asks:
        rc, tree = read_git(root, "ls-tree", "-r", "--name-only", sha)
        if rc or any(path.rpartition("/")[2] == "BACKLOG.md" for path in tree.splitlines()):
            raise DeadProbe("%s read no ask, and the commit holds a BACKLOG.md" % INDEX)
    return {"sha": sha, "asks": sorted(asks, key=lambda ask: ask["id"])}


def run_sync(root):
    """`sync`: the asks into the target the policy's adapter row names -> the exit."""
    value = read_policy_value("integrations.tracker", root)
    if value == "none":
        print("%s — none, nothing mirrored" % SAY)
        return 0
    adapters.resolve_adapter(POINT, value, KIND)   # its header is graded there, and `target` with it: `spool` is the one value
    mirror, spool = derive_ask_mirror(root), derive_spool_path(root)
    spool.parent.mkdir(exist_ok=True)
    write_replace(spool, (json.dumps(mirror, ensure_ascii=False, indent=1) + "\n").encode("utf-8"))
    print("%s — %s · %d ask(s) at %s" % (SAY, value, len(mirror["asks"]), mirror["sha"]))
    return 0


def run_probe(root):
    """`probe`: the target, where it is, and the commit it was made at beside HEAD -> the exit."""
    target = adapters.resolve_adapter(POINT, MIRROR_OUT, KIND)["target"]
    head, spool = read_head_sha(root), derive_spool_path(root)
    if not spool.is_file():
        state = "not written yet"
    else:
        try:
            sha = json.loads(spool.read_text(encoding="utf-8"))["sha"]
        except (ValueError, KeyError, TypeError):
            sha = None
        if not (isinstance(sha, str) and re.fullmatch(r"[0-9a-f]{40}", sha)):
            raise DeadProbe("%s holds no mirror. The next sync writes it whole" % spool.as_posix())
        state = "made at HEAD, %s" % head if sha == head else "made at %s, and HEAD is %s" % (sha, head)
    print("%s — target %s · %s · %s" % (SAY, target, spool.as_posix(), state))
    return 0


# ------------------------------------------------------------------------------------------- the cases
FX_CONF = 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\nBACKLOG_MODE="%s"\nASK_CUTOFF="20260101"\n'
FX_BACKLOG = "memory/builds/tFix/BACKLOG.md"
FX_IDS = ("TOOL-tFix-1", "TOOL-tFix-2", "TOOL-tFix-3")
#: A word only an ask holds, so a printed line that holds it quotes one.
FX_WORD = "quoteworthy"
FX_ASKS = "# tFix — asks\n\n## Asks\n\n%s\n## Dispositions\n\n%s"
FX_ROWS = "".join("- %s · filed 2026-12-0%d · the %s ask\n" % (ask, n, FX_WORD) for n, ask in enumerate(FX_IDS, 1))
FX_SEV = "- SEV · %s · HIGH · it is one\n" % FX_IDS[1]
#: What the index asks of any tree it reads off the disk, beside the backlog.
FX_TREE = {"memory/project/stale-header-waiver.txt": "", "memory/builds/tFix/README.md":
           "---\nslug: tFix\nopened: 2026-12-01\nids: %s\nstatus: OPEN\nauthorized-by: slug\n---\n\n# tFix\n" % " ".join(FX_IDS)}
FX_POLICY = '[integrations]\ntracker = "%s"\n'


class Bench:
    """One case's scratch repository, on `main` with no remote, so its landed revision is its own branch."""

    def __init__(self, top):
        """The repository, with three asks and the key at `mirror-out`."""
        from loop_witness import run_fixture_git
        self.root, self.missed, self.git = pathlib.Path(top, "p"), 0, run_fixture_git
        self.root.mkdir()
        self.spool = self.root / ".git" / SPOOL
        self.git(self.root, "init", "-q", "--template=", "-b", "main")
        self.write_commit({".memory-tree.conf": FX_CONF % "builds", FX_BACKLOG: FX_ASKS % (FX_ROWS, FX_SEV),
                           ".governance/policy.toml": FX_POLICY % MIRROR_OUT, **FX_TREE})

    def write_commit(self, files):
        """`files` written and committed."""
        from loop_witness import write_fixture_files
        write_fixture_files(self.root, files)
        self.git(self.root, "add", "-A")
        self.git(self.root, "commit", "-q", "-m", "a change")

    def check(self, text, got, want=True):
        """One observation: `held`, or `MISSED` with what was read."""
        held = got == want
        self.missed += not held
        print("  %s · %s" % ("held" if held else "MISSED", text) + ("" if held else " · got %r, not %r" % (got, want)))

    def run(self, verb, code, said, root=None):
        """One verb: its exit, its whole output, which is `said`, and no word of an ask in it."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            got = main([verb, "--root", str(root or self.root)])
        self.check("%s exits %d · %s" % (verb, code, said), (got, out.getvalue()), (code, "%s — %s\n" % (SAY, said)))
        self.check("no line of it quotes an ask", FX_WORD in out.getvalue(), False)

    def read_mirror(self):
        """The spool read back."""
        return json.loads(self.spool.read_text(encoding="utf-8"))

    def derive_head(self, root=None):
        """The commit a tree of the clone is at."""
        return self.git(root or self.root, "rev-parse", "HEAD")


def check_none(b):
    """AC1: the default, set and unset, writes nothing."""
    b.write_commit({".governance/policy.toml": FX_POLICY % "none"})
    b.run("sync", 0, "none, nothing mirrored")
    b.write_commit({".governance/policy.toml": ""})
    b.run("sync", 0, "none, nothing mirrored")
    b.check("no spool and no folder for one", b.spool.parent.exists(), False)


def check_mirror(b):
    """AC2, AC3 and AC9: every ask as the index folds it, the same bytes twice, one change for one disposition, the tree clean."""
    from loop_witness import read_fixture_git
    index = resolve_kit_dir("memory-tree", INDEX, HERE) / INDEX
    _rc, out, _err = run_bounded([sys.executable, str(index), "--asks", "--all", "--json"], str(b.root), INDEX_BOUND_S,
                                 env=read_clean_env())
    b.run("sync", 0, "mirror-out · 3 ask(s) at %s" % b.derive_head())
    first, before = b.spool.read_bytes(), b.read_mirror()
    b.check("each row is the index's, in id order", before, {"sha": b.derive_head(), "asks": [
        {field: ask[field] for field in ASK_FIELDS} for ask in sorted(json.loads(out)["asks"], key=lambda ask: ask["id"])]})
    b.check("each keeps these fields and no other", {tuple(ask) for ask in before["asks"]},
            {("id", "home", "status", "sev", "filed", "summary", "pointer")})
    b.check("the three asks, each with its text", [(ask["id"], FX_WORD in ask["summary"]) for ask in before["asks"]],
            [(ask, True) for ask in FX_IDS])
    b.run("sync", 0, "mirror-out · 3 ask(s) at %s" % b.derive_head())
    b.check("a second run writes the same bytes", b.spool.read_bytes() == first)
    b.check("it is alone in its folder", [p.name for p in b.spool.parent.iterdir()], [b.spool.name])
    b.check("the tree is clean", read_fixture_git(b.root, "status", "--porcelain"), (0, ""))
    from loop_witness import write_fixture_files
    write_fixture_files(b.root, {FX_BACKLOG: FX_ASKS % (FX_ROWS, FX_SEV + "- WONTDO · %s · no longer owed\n" % FX_IDS[0])})
    b.run("sync", 0, "mirror-out · 3 ask(s) at %s" % b.derive_head())
    b.check("an edit that is not committed is not mirrored", b.spool.read_bytes() == first)
    b.git(b.root, "commit", "-q", "-a", "-m", "one ask closed")
    b.run("sync", 0, "mirror-out · 3 ask(s) at %s" % b.derive_head())
    after = b.read_mirror()
    b.check("one disposition moves its ask and the commit", (after["sha"] != before["sha"], [
        (old["id"], old["status"], new["status"]) for old, new in zip(before["asks"], after["asks"]) if old != new]),
        (True, [(FX_IDS[0], "OPEN", "WONTDO")]))


def check_shared(b):
    """The one file of two worktrees: the last to finish wins, whole, and `sha` says which it was."""
    other = b.root.parent / "w"
    b.git(b.root, "worktree", "add", "-q", "--detach", str(other), "HEAD")
    b.write_commit({FX_BACKLOG: FX_ASKS % (FX_ROWS.splitlines(keepends=True)[0], "")})
    b.run("sync", 0, "mirror-out · 1 ask(s) at %s" % b.derive_head())
    b.run("sync", 0, "mirror-out · 3 ask(s) at %s" % b.derive_head(other), other)
    b.check("the file is the last run's whole", (b.read_mirror()["sha"], len(b.read_mirror()["asks"])), (b.derive_head(other), 3))
    b.run("probe", 0, "target spool · %s · made at %s, and HEAD is %s" % (
        b.spool.resolve().as_posix(), b.derive_head(other), b.derive_head()))


def check_dead(b):
    """AC4: no answer is no mirror, and what stood stays."""
    from unittest import mock
    b.run("sync", 0, "mirror-out · 3 ask(s) at %s" % b.derive_head())
    stood, stub = b.spool.read_bytes(), b.root.parent / "stub"
    stub.mkdir()
    for body, why in (("import sys\nprint(%r, file=sys.stderr)\nprint(%r)\nsys.exit(1)\n" % (FX_WORD, FX_WORD),
                       "exited 1, so no ask was read. Run it with --asks to see why"),
                      ("print(%r)\n" % FX_WORD, "printed no ask list this program can read"),
                      ("print('{\"mode\": \"builds\", \"asks\": [{\"%s\": 1}]}')\n" % FX_WORD,
                       "printed no ask list this program can read")):
        (stub / INDEX).write_text(body, encoding="utf-8")
        with mock.patch.dict(globals(), {"resolve_kit_dir": lambda *_asked: stub}):
            b.run("sync", 1, "sync · dead probe · %s %s" % (INDEX, why))
    (stub / INDEX).write_text("import time\ntime.sleep(60)\n", encoding="utf-8")
    with mock.patch.dict(globals(), {"resolve_kit_dir": lambda *_asked: stub, "INDEX_BOUND_S": 1}):
        b.run("sync", 1, "sync · dead probe · %s was cut off after 1 s, so no ask was read. Run it with --asks to see why" % INDEX)
    with mock.patch.dict(globals(), {"resolve_kit_dir": mock.Mock(side_effect=LookupError("no such kit"))}):
        b.run("sync", 2, "sync · refused · no such kit")
    b.write_commit({FX_BACKLOG: FX_ASKS % ("", "")})
    b.run("sync", 1, "sync · dead probe · %s read no ask, and the commit holds a BACKLOG.md" % INDEX)
    b.write_commit({".memory-tree.conf": FX_CONF % "shards"})
    b.run("sync", 1, "sync · dead probe · the asks are kept in the shards layout, which %s does not read" % INDEX)
    b.check("the mirror that stood keeps its bytes", b.spool.read_bytes() == stood)


def check_target(b):
    """AC5: a target nobody knows is refused by both verbs, and nothing is written."""
    from unittest import mock
    b.run("probe", 0, "target spool · %s · not written yet" % b.spool.resolve().as_posix())
    text = adapters.POINTS_FILE.read_text(encoding="utf-8")
    planted = b.root.parent / "points.toml"
    planted.write_text(text.replace('target = "spool"', 'target = "http://x"'), encoding="utf-8")
    b.check("the registry holds the one target", text.count('target = "spool"'), 1)
    with mock.patch.object(adapters, "POINTS_FILE", planted):
        for verb in ("probe", "sync"):
            b.run(verb, 2, "%s · refused · the tracker adapter mirror-out is refused: target 'http://x' is none of spool" % verb)
    b.check("nothing is written", b.spool.parent.exists(), False)
    b.write_commit({".governance/policy.toml": FX_POLICY % "both-ways"})
    b.run("sync", 2, "sync · refused · integrations.tracker is set to a refused value at the landed revision: "
                     "\"both-ways\" is not one of [\"none\", \"mirror-out\"]")


def check_nowhere(b):
    """A folder of no repository, and one with no commit yet."""
    from loop_witness import run_fixture_git
    top = b.root.parent
    for verb in ("sync", "probe"):
        b.run(verb, 2, "%s · refused · %s is in no git repository" % (verb, top), top)
    empty = top / "e"
    empty.mkdir()
    run_fixture_git(empty, "init", "-q", "--template=", "-b", "main")
    b.run("probe", 1, "probe · dead probe · HEAD names no commit", empty)


def check_write(b):
    """A file that cannot be written keeps what stood, and one that holds no mirror says so."""
    from unittest import mock
    b.run("sync", 0, "mirror-out · 3 ask(s) at %s" % b.derive_head())
    b.run("probe", 0, "target spool · %s · made at HEAD, %s" % (b.spool.resolve().as_posix(), b.derive_head()))
    stood = b.spool.read_bytes()
    with mock.patch.object(os, "replace", side_effect=PermissionError(13, "Permission denied")):
        b.run("sync", 1, "sync · not written · Permission denied")
    b.check("the file that stood is there alone", ([p.name for p in b.spool.parent.iterdir()], b.spool.read_bytes() == stood),
            ([b.spool.name], True))
    b.spool.write_text('{"sha": "%s"}' % FX_WORD, encoding="utf-8")
    b.run("probe", 1, "probe · dead probe · %s holds no mirror. The next sync writes it whole" % b.spool.resolve().as_posix())


CASES = {"none": ("the default, set and unset", check_none),
         "mirror": ("the asks as the index folds them, twice, and after one is closed", check_mirror),
         "shared": ("two worktrees of a clone at two commits", check_shared),
         "dead": ("an index that fails, one that answers nonsense, an emptied backlog and the shards layout", check_dead),
         "target": ("a planted target and a refused value", check_target),
         "nowhere": ("no repository, and one with no commit", check_nowhere),
         "write": ("a file that cannot be written, and one that holds no mirror", check_write)}


def run_case(case):
    """The case over a scratch repository of its own -> 0 held, 1 missed; one that raises is a miss, its trace printed."""
    from loop_witness import remove_tree
    from unittest import mock
    text, check = CASES[case]
    env = {key: value for key, value in os.environ.items() if not key.startswith(("GIT_", "GOV_"))}
    top, missed = pathlib.Path(tempfile.mkdtemp(prefix="tm-")).resolve(), 1
    print("%s: fixture · %s · %s" % (SAY, case, text), flush=True)
    try:
        with mock.patch.dict(os.environ, env, clear=True):
            b = Bench(top)
            check(b)
            missed = b.missed
    except Exception:   # one broken case must not hide the ones after it
        traceback.print_exc(file=sys.stdout)
    finally:
        remove_tree(top)
    print("%s: fixture · %s · %s" % (SAY, case, "MISSED" if missed else "held"), flush=True)
    return 1 if missed else 0


def run_fixture(argv):
    """`--fixture`: one case or every one -> 0 where each held, else 1."""
    ap = argparse.ArgumentParser(prog="tracker_mirror.py --fixture", description="Run the cases over scratch repositories.")
    ap.add_argument("--case", choices=list(CASES))
    case = ap.parse_args(argv).case
    names = [case] if case else list(CASES)
    missed = [name for name in names if run_case(name)]
    print("%s: fixture · %d case(s) · %d missed%s" % (SAY, len(names), len(missed), "".join(" " + name for name in missed)))
    return 1 if missed else 0


# ------------------------------------------------------------------------------------------- the command line
def main(argv):
    """The command line -> the exit."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):   # a case runs a verb under a captured stream
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    if argv[:1] == ["--fixture"]:
        return run_fixture(argv[1:])
    ap = argparse.ArgumentParser(prog="tracker_mirror.py", description="Copy every ask out to one file for a tracker to read.")
    sub = ap.add_subparsers(dest="verb", required=True)
    for verb, text in (("sync", "write the mirror where integrations.tracker asks for one"),
                       ("probe", "say where the mirror is and whether it was made at HEAD")):
        sub.add_parser(verb, help=text).add_argument("--root", default=".")
    args = ap.parse_args(argv)
    try:
        rc, top = read_git(args.root, "rev-parse", "--show-toplevel")
        if rc:
            raise ValueError("%s is in no git repository" % args.root)
        return (run_sync if args.verb == "sync" else run_probe)(pathlib.Path(top))
    except DeadProbe as e:
        code, why = 1, "dead probe · %s" % e
    except OSError as e:
        code, why = 1, "not written · %s" % e.strerror
    except (LookupError, ValueError) as e:
        code, why = 2, "refused · %s" % e
    print("%s — %s · %s" % (SAY, args.verb, why))
    return code


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
