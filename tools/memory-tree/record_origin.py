#!/usr/bin/env python3
"""record_origin.py — each record's stored origin re-derived from history (TOOL-dLinkedLibrary-9).

    python <prefix>/memory-tree/record_origin.py --check              # every stored origin against history
    python <prefix>/memory-tree/record_origin.py --rank <value>...    # the values, in rank order
    python <prefix>/memory-tree/record_origin.py --of <path>...       # <path> TAB <origin> TAB <rank> per path
    python <prefix>/memory-tree/record_origin.py --fixture --plant <case>
    python <prefix>/memory-tree/record_origin.py --selftest

The record door writes a record's origin, `written`, `reconstructed@<sha8> <sources>` or `imported:<path>`,
derived at write time by `build_records.derive_record_origin` (TOOL-dLinkedLibrary-8 S2) and read back by
`tree_lib.read_header_origin` (S1). This module re-derives it from history, independently of the door, and
calls none of the door's checks.

THE POPULATION (`check_origin`, S3). The tracked records `tree_lib.read_bindings` returns; each one whose S1
reader returns an origin is graded. A record with no origin line is `unrecorded`, counted and never red.
With none graded the check prints `origin — unarmed: 0 of <n> records carry an origin line`, exit 0.

THE DERIVATION (`derive_origin`, S2). For a record at path P: its landing commit L, the commit that added P
(`tree_lib.read_adding_commits`, one call); its landing build, the build folder P sits in; its subject, the
unit ids its Serves line names; the subject's last change, the newest commit strictly before L on L's
first-parent line whose attribution, the union of its subject's ids and its `Pass:` trailer's
(`routed_commits.extract_unit_ids`), names a served id, from one `routed_commits.read_routed_commits` pass;
that commit's build, the slug of the id it names. The answer is `written` where no such commit exists or
its build is the landing build, else `not-written`. Stored `written` is green on `written`, and red with
no served id at all. A stored `reconstructed` or `imported` value is graded on its provenance alone, in
any build folder and whatever the derived answer (TOOL-dLinkedLibrary-37 S1): `reconstructed@<sha8>
<sources>` where `<sha8>` is L or an ancestor of it and each source is a blob at `<sha8>`;
`imported:<path>` where `<path>` is a blob at L's first parent and lies outside the memory root,
`MEMORY_ROOT` read as the door reads it; any other value never. One red line per record names its path,
the stored value, the derived answer and the commit and build that decided it.

THE RANK (`derive_origin_rank`, S6). The one order of the values: `written` and `unrecorded` 0,
`imported:<path>` 1, `reconstructed@<sha8> <sources>` 2, any other value refused. `--rank` prints its
values in that order, a word that opens no value continuing the `reconstructed@` value before it as a
source; `--of` reads each path's origin, `unrecorded` where it carries none.

Exit: 0 green, unarmed, or an answer · 1 a red, or a failed selftest · 2 a refusal naming it: a shallow
clone, a failed git call, a header S1 refuses, an unknown value or plant.
WHAT IT DOES NOT CHECK: whether a reconstructed record's sources support its text, since it reads
provenance and never content; a record outside the population, a codebase-map dossier among them; a record
no commit adds yet, named `uncommitted` and never graded; a subject change on a merge's second parent,
since only L's first-parent line is read; a unit a commit names in its body rather than its subject or
`Pass:` trailer.
"""
from __future__ import annotations

import os
import pathlib
import re
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
KIT = pathlib.Path(__file__).resolve().parent
if str(KIT) not in sys.path:
    sys.path.insert(0, str(KIT))
import routed_commits  # noqa: E402  the one log pass and its attribution
import tree_lib  # noqa: E402  the population, the header reader and the history readers
from design_lib import read_design_conf  # noqa: E402  the conf's one reader

SAY = pathlib.Path(__file__).stem.removeprefix("record_")
RECONSTRUCTED_RE = re.compile(r"reconstructed@(?P<sha>[0-9a-f]{8}) (?P<sources>\S+(?: \S+)*)")
IMPORTED_RE = re.compile(r"imported:(?P<path>\S.*)")
UNRECORDED = "unrecorded"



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

def run_git(root, *args) -> subprocess.CompletedProcess:
    """`git -C <root> <args>` under `tree_lib.build_git_env` less `tree_lib.GIT_ENV_LEAKS`, never raising."""
    env = {k: v for k, v in tree_lib.build_git_env().items() if k not in tree_lib.GIT_ENV_LEAKS}
    return subprocess.run(["git", "--no-replace-objects", "-C", str(root), *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace", env=env, stdin=subprocess.DEVNULL)


def derive_origin_rank(value) -> int:
    """S6: the rank of one origin value, `written` and `unrecorded` 0, `imported:<path>` 1,
    `reconstructed@<sha8> <sources>` 2; ValueError naming any other value."""
    if value in ("written", UNRECORDED):
        return 0
    if IMPORTED_RE.fullmatch(value):
        return 1
    if RECONSTRUCTED_RE.fullmatch(value):
        return 2
    raise ValueError(f"{value!r} is no origin value: written, {UNRECORDED}, imported:<path> or "
                     "reconstructed@<sha8> <sources>")


def derive_id_slug(unit) -> str:
    """The build slug a unit id `<FAMILY>-<slug>-<n>` carries."""
    return unit.split("-", 1)[1].rsplit("-", 1)[0]


def derive_origin(root, record, landing, history) -> dict:
    """S2: `{derived, commit, build, why}` for `record` (`{path, ids, build, origin}`) landed by `landing`:
    `derived` `written` or `not-written`, `commit` and `build` what decided it, `why` None where the stored
    origin holds, else why it does not. `history` holds `commits` (`{sha: commit}` of the one log pass),
    `id_re`, `blobs` (the one `read_blobs_at` batch) and `memory_root`. A stored `written` is graded by
    `derived`; a `reconstructed@` or `imported:` value on its provenance alone, never reading `derived`
    (TOOL-dLinkedLibrary-37 S1). One `git merge-base --is-ancestor` per `reconstructed@` value, whatever
    the derived answer."""
    commits, served, origin = history["commits"], set(record["ids"]), record["origin"]
    at = commits[landing]
    parent, decided, named = (at["parents"] or [None])[0], None, set()
    while parent in commits:   # L's first-parent line, strictly before L
        c = commits[parent]
        named = served & set(routed_commits.extract_unit_ids(f"{c['subject']} {c['trailer']}", history["id_re"]))
        if named:
            decided = c
            break
        parent = (c["parents"] or [None])[0]
    builds = sorted({derive_id_slug(u) for u in named}) if decided else [record["build"]]
    derived = "written" if decided is None or record["build"] in builds else "not-written"
    out = {"derived": derived, "commit": (decided or at)["sha"], "build": ",".join(builds), "why": None}
    differs = "the stored value differs from the derived one"
    rec, imp = RECONSTRUCTED_RE.fullmatch(origin), IMPORTED_RE.fullmatch(origin)
    if origin == "written":
        if not served:
            out["why"] = "written with no subject to derive from"
        elif derived != "written":
            out["why"] = differs
    elif rec:   # TOOL-dLinkedLibrary-37 S1: provenance alone, whatever the derived answer
        sha8 = rec["sha"]
        got = run_git(root, "merge-base", "--is-ancestor", sha8, landing).returncode
        missing = [s for s in rec["sources"].split() if history["blobs"].get((sha8, s)) is None]
        out["why"] = (f"reconstructed@{sha8} names no commit" if got not in (0, 1)
                      else f"{sha8} is no ancestor of the landing commit {landing[:8]}" if got == 1
                      else f"{', '.join(missing)} is no file at {sha8}" if missing else None)
    elif imp:   # TOOL-dLinkedLibrary-37 S1: provenance alone, whatever the derived answer
        path, first = imp["path"].strip(), (at["parents"] or [None])[0]
        mr = history["memory_root"]
        out["why"] = (f"{path} is under the memory root {mr}/, and a gov record is never an import"
                      if path == mr or path.startswith(mr + "/")
                      else f"{path} is no file at the landing commit's first parent"
                      if first is None or history["blobs"].get((first, path)) is None else None)
    else:
        out["why"] = "a value I20 does not define"
    return out


def check_origin(root) -> tuple:
    """S3: `(lines, exit)` over the population: one red line per record whose stored origin `derive_origin`
    does not derive, one `uncommitted` line per graded record no commit adds, then the count line, or the
    `unarmed` line where no record carries an origin. Exit 2 naming a shallow clone, a failed git call or a
    header S1 refuses."""
    root = pathlib.Path(root)
    try:
        shallow = run_git(root, "rev-parse", "--is-shallow-repository")
        if shallow.returncode or shallow.stdout.strip() != "false":
            raise OSError("a shallow clone, or no repository: the history an origin is derived from is not all here")
        conf = dict(read_design_conf(root))
        memory_root = conf["MEMORY_ROOT"] = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
        listed = run_git(root, "ls-files", "-z")
        if listed.returncode:
            raise OSError(f"`git ls-files` exited {listed.returncode}: {listed.stderr.strip()}")
        bindings = tree_lib.read_bindings(str(root), [p for p in listed.stdout.split("\0") if p], conf)
        stored = {}
        for path in bindings:
            try:
                text = tree_lib.read_text(os.path.join(str(root), path))
            except (OSError, UnicodeDecodeError):
                continue
            origin = tree_lib.read_header_origin(text, path)
            if origin is not None:
                stored[path] = origin
        if not stored:
            return [f"{SAY} — unarmed: 0 of {len(bindings)} records carry an origin line"], 0
        landing = tree_lib.read_adding_commits(root, f":(glob){memory_root}/builds/**", stored)
        commits = {c["sha"]: c for c in routed_commits.read_routed_commits(
            root, ["--first-parent", *sorted(set(landing.values()))])} if landing else {}
        if any(sha not in commits for sha in landing.values()):
            raise OSError("the log pass over the landing commits did not read each of them")
        requests = []
        for path, origin in stored.items():
            rec, imp = RECONSTRUCTED_RE.fullmatch(origin), IMPORTED_RE.fullmatch(origin)
            if rec:
                requests += [(rec["sha"], s) for s in rec["sources"].split()]
            if imp and path in landing and commits[landing[path]]["parents"]:
                requests.append((commits[landing[path]]["parents"][0], imp["path"].strip()))
        history = {"commits": commits, "id_re": routed_commits.build_id_re(routed_commits.extract_families(conf)),
                   "blobs": tree_lib.read_blobs_at(root, requests), "memory_root": memory_root}
    except (OSError, ValueError, routed_commits.Refusal) as exc:
        return [f"{SAY} — refused: {exc}"], 2
    lines, red = [], 0
    build_re = re.compile(re.escape(memory_root) + r"/builds/([^/]+)/")
    for path in sorted(stored):
        if path not in landing:
            lines.append(f"{SAY} — uncommitted: {path} · no commit adds it yet, so nothing derives its origin")
            continue
        record = {"path": path, "ids": bindings[path]["ids"], "build": build_re.match(path).group(1),
                  "origin": stored[path]}
        got = derive_origin(root, record, landing[path], history)
        if got["why"]:
            red += 1
            lines.append(f"{SAY} — red: {path} · stored {stored[path]} · derived {got['derived']} · {got['why']} · "
                         f"decided by {got['commit'][:8]} ({got['build']})")
    lines.append(f"{SAY} — {len(stored)} of {len(bindings)} records carry an origin line: {red} red, "
                 f"{len(bindings) - len(stored)} {UNRECORDED}")
    return lines, 1 if red else 0


def run_rank(argv) -> tuple:
    """`--rank`: `(lines, exit)`, the values in rank order, stable; a word opening no value continues the
    `reconstructed@` value before it as one of its sources. Exit 2 naming an unknown value."""
    values = []
    for word in " ".join(argv).split():
        if word in ("written", UNRECORDED) or word.startswith(("imported:", "reconstructed@")):
            values.append(word)
        elif values and values[-1].startswith("reconstructed@"):
            values[-1] += " " + word
        else:
            return [f"{SAY} — refused: {word!r} opens no origin value"], 2
    if not values:
        return [f"{SAY} — refused: --rank takes at least one value"], 2
    try:
        return sorted(values, key=derive_origin_rank), 0
    except ValueError as exc:
        return [f"{SAY} — refused: {exc}"], 2


def run_of(base, paths) -> tuple:
    """`--of`: `(lines, exit)`, one `<path> TAB <origin> TAB <rank>` line per path read under `base`, the
    origin `unrecorded` where it carries none. Exit 2 naming an unreadable path or a header S1 refuses."""
    lines = []
    for p in paths:
        try:
            text = tree_lib.read_text(os.path.join(str(base), p))
            origin = tree_lib.read_header_origin(text, p.replace("\\", "/")) or UNRECORDED
            lines.append(f"{p}\t{origin}\t{derive_origin_rank(origin)}")
        except (OSError, UnicodeDecodeError, ValueError) as exc:
            return [f"{SAY} — refused: {p}: {exc}"], 2
    return lines, 0


# ---------------------------------------------------------------------------------- the fixture
#: case -> (the subject's unit, the file its change adds, the stored origin, `{sha8}` its commit's, or
#: None for no line; the exit expected; a line the output must hold); an `adopt-` case's file and origin are
#: None, its record the one the real program writes (`build_adopt_fixture`, TOOL-dLinkedLibrary-37 S3)
PLANTS = {
    "written-predates": ("TOOL-dOld-1", "src/a.txt", "written", 1, "stored written · derived not-written"),
    "written-same-build": ("TOOL-dNew-1", "src/a.txt", "written", 0, "1 of 1 records carry an origin line: 0 red"),
    "reconstructed-ok": ("TOOL-dOld-1", "notes.md", "reconstructed@{sha8} notes.md", 0, ": 0 red"),
    "reconstructed-unresolved": ("TOOL-dOld-1", "notes.md", "reconstructed@00000000 notes.md", 1,
                                 "reconstructed@00000000 names no commit"),
    "imported-ok": ("TOOL-dOld-1", "adr-1.md", "imported:adr-1.md", 0, ": 0 red"),
    "imported-memory": ("TOOL-dOld-1", "memory/DECISIONS.md", "imported:memory/DECISIONS.md", 1,
                        "memory/DECISIONS.md is under the memory root"),
    "reconstructed-in-landing-build": ("TOOL-dNew-1", "notes.md", "reconstructed@{sha8} notes.md", 0, ": 0 red"),
    "imported-in-landing-build": ("TOOL-dNew-1", "adr-1.md", "imported:adr-1.md", 0, ": 0 red"),
    "reconstructed-source-absent": ("TOOL-dNew-1", "notes.md", "reconstructed@{sha8} absent.md", 1,
                                    "absent.md is no file at"),
    "adopt-routing": ("TOOL-dAdoption-1", None, None, 0, ": 0 red"),
    "adopt-ruling": ("TOOL-dAdoption-1", None, None, 0, ": 0 red"),
    "unarmed": ("TOOL-dNew-1", "src/a.txt", None, 0, "origin — unarmed: 0 of 1 records carry an origin line"),
    "of": ("TOOL-dOld-1", "notes.md", "reconstructed@{sha8} notes.md", 0, "\tunrecorded\t0"),
}
FIXTURE_RECORD = "memory/builds/dNew/build/2026-01-01-build-notes.md"
FIXTURE_BARE = "memory/builds/dNew/build/2026-01-01-build-bare.md"


def build_fixture(top, plant) -> pathlib.Path:
    """The plant's repository at `top/repo`: a tree commit, the subject's change committed naming its unit,
    then the record in the scratch build `dNew`'s folder serving that unit, its origin line the plant's, landed by a
    commit naming `TOOL-dNew-1`; `of` lands a second record with no line beside it."""
    unit, source, origin, _rc, _needle = PLANTS[plant]
    root = pathlib.Path(top, "repo")

    def write_file(rel, text):
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))

    def run_commit(msg):
        for args in (("add", "-A"), ("-c", "commit.gpgsign=false", "commit", "-q", "--no-verify", "-m", msg)):
            p = run_git(root, *args)
            if p.returncode:
                raise ValueError(f"the fixture's git {args[0]} refused: {p.stderr.strip()}")

    root.mkdir(parents=True)
    if run_git(root, "init", "-q", "-b", "main").returncode:
        raise ValueError("the fixture's git init refused")
    write_file(".memory-tree.conf", 'MEMORY_ROOT="memory"\nFAMILIES="tooling:TOOL"\n')
    write_file("memory/README.md", "# memory\n")
    run_commit("chore: the tree")
    write_file(source, f"the subject {unit} changed\n")
    run_commit(f"feat: {unit} — the subject's change")
    sha8 = run_git(root, "rev-parse", "HEAD").stdout.strip()[:8]
    line = f"**Origin:** {origin.format(sha8=sha8)}\n" if origin else ""
    write_file(FIXTURE_RECORD, f"# notes\n\n**Serves:** research {unit}\n**Caused-by:** {unit}\n{line}\nthe body\n")
    if plant == "of":
        write_file(FIXTURE_BARE, f"# bare\n\n**Serves:** research {unit}\n**Caused-by:** {unit}\n\nthe body\n")
    run_commit("records: TOOL-dNew-1 — the record")
    return root


def build_adopt_fixture(top, plant) -> tuple:
    """S3: the scratch adopter `adopt_program.write_fixture` builds under `top` over `FX_TREE`, one record the
    real program writes in the adoption build's own folder, committed under a subject naming its unit:
    `adopt-routing` the routing record `decisions --rate` writes over two labels files agreeing on every
    candidate, `adopt-ruling` the ruling `gov_record.py new ruling --imported-from CLAUDE.md` writes.
    -> `(clone, the program's output)`; ValueError where the program refuses, and
    `subprocess.CalledProcessError` where git does."""
    import adopt_program  # noqa: E402  the scratch adopter, the program's runner and its labels writer
    clone, unit = adopt_program.write_fixture(top, dict(adopt_program.FX_TREE)), adopt_program.FX_UNIT
    scope = ["--build", adopt_program.FX_BUILD, "--unit", unit]
    if plant == "adopt-routing":
        me = KIT / "adopt_program.py"
        rc, said = adopt_program.run_tool(clone, me, "decisions", *scope, "--candidates")
        ids = [ln.split("\t", 1)[0] for ln in said.splitlines() if "\t" in ln]
        if rc or not ids:
            raise ValueError(f"decisions --candidates exited {rc} with {len(ids)} candidates: {said[-400:]}")
        labels = [(i, "minor") for i in ids]
        rc, said = adopt_program.run_tool(clone, me, "decisions", *scope, "--rate",
                                          adopt_program.write_labels(top / "a.md", labels),
                                          adopt_program.write_labels(top / "b.md", labels))
    else:
        fields = (("Subject", "CLAUDE.md"), ("Ruling", "import"), ("Ruled by", "owner"), ("Reason", "planted"))
        rc, said = adopt_program.run_tool(clone, KIT / "gov_record.py", "new", "ruling", *scope, "--title",
                                          "CLAUDE.md", "--caused-by", unit, "--imported-from", "CLAUDE.md",
                                          *(t for k, v in fields for t in ("--field", f"{k}={v}")))
    if rc:
        raise ValueError(f"the program exited {rc}: {said[-400:]}")
    adopt_program.run_fixture_git(clone, "commit", "-qm", f"records: {unit} — the program's record")
    return clone, said


def run_fixture(plant) -> tuple:
    """`--fixture --plant <case>`: `(lines, exit)`, the plant's repository under the system temp directory as
    `ro-<case>-*`, built by `build_adopt_fixture` for a case opening `adopt-`, else by `build_fixture`;
    `--check` run there, or `--of` over both records for `of`; the program's output, then its lines, then
    `record-origin: fixture <case> · exit <n>`."""
    if plant not in PLANTS:
        return [f"{SAY} — refused: no plant {plant!r}: the plants are {', '.join(PLANTS)}"], 2
    from deviation_join import remove_tree, set_fixture_env   # noqa: E402  the kit's fixture helpers
    top = pathlib.Path(tempfile.mkdtemp(prefix=f"ro-{plant}-"))
    try:
        with set_fixture_env():
            root, said = (build_adopt_fixture(top, plant) if plant.startswith("adopt-")
                          else (build_fixture(top, plant), ""))
            lines, rc = run_of(root, [FIXTURE_RECORD, FIXTURE_BARE]) if plant == "of" else check_origin(root)
            lines = said.splitlines() + lines
    except (ValueError, OSError, subprocess.CalledProcessError) as exc:
        lines, rc = [f"{SAY} — fixture {plant} could not be built: {exc}"], 2
    finally:
        remove_tree(top)
    return lines + [f"record-origin: fixture {plant} · exit {rc}"], rc


def run_selftest() -> int:
    """Every plant against its exit and its line, then `--rank` over AC6's values and an unknown one."""
    fails = 0
    for plant, (_u, _s, _o, want, needle) in PLANTS.items():
        lines, rc = run_fixture(plant)
        ok = rc == want and any(needle in ln for ln in lines)
        fails += not ok
        print(f"{'PASS' if ok else 'FAIL'} {plant}: exit {rc}, want {want}, {needle!r} "
              f"{'printed' if any(needle in ln for ln in lines) else 'not printed'}")
        if not ok:
            print("\n".join(f"  {ln}" for ln in lines))
    ranked = run_rank(["reconstructed@abcdef12", "notes.md", "imported:adr-1.md", "written"])
    for name, got, want in (("rank order", ranked, (["written", "imported:adr-1.md", "reconstructed@abcdef12 notes.md"], 0)),
                            ("rank unknown", run_rank(["bogus"])[1], 2)):
        ok = got == want
        fails += not ok
        print(f"{'PASS' if ok else 'FAIL'} {name}: {got!r}")
    print(f"record-origin selftest: {len(PLANTS) + 2 - fails} of {len(PLANTS) + 2} passed")
    return 1 if fails else 0


def main(argv) -> int:
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    if argv == ["--check"]:
        top = run_git(".", "rev-parse", "--show-toplevel")
        if top.returncode:
            print(f"{SAY} — refused: the working directory is in no git repository")
            return 2
        lines, rc = check_origin(top.stdout.strip())
    elif argv[:1] == ["--rank"]:
        lines, rc = run_rank(argv[1:])
    elif argv[:1] == ["--of"] and len(argv) > 1:
        lines, rc = run_of(pathlib.Path.cwd(), argv[1:])
    elif len(argv) == 3 and argv[:2] == ["--fixture", "--plant"]:
        lines, rc = run_fixture(argv[2])
    elif argv == ["--selftest"]:
        check_suite_grant(os.path.basename(sys.argv[0]), "the record origin selftest leg")
        return run_selftest()
    else:
        print(__doc__.split("\n\n")[1], file=sys.stderr)
        return 2
    for line in lines:
        print(line)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
