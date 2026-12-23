"""positional — file:line citations held in the positional population, and the two forms that cannot drift
(PLAY-dOrderedCharter-26).

    python positional.py seed | shrink | check [<file>...] | list
    python positional.py pin <file> [--at <rev>]
    python positional.py producers [--seed | --list]
    python positional.py --selftest

A file:line citation is `<path>.<ext>:<n>[-<m>]`, `<ext>` in CODE_EXTENSIONS. Every one the tree held at
the seed is a row of unit 19's keyed list `positional-refs.txt` under `<MEMORY_ROOT>/project/`, outside
the kit (PLAY-dOrderedCharter-72), keyed by the citing path and the reference `<path>:<n>[-<m>]` and
never by the citing line; the list's `§n`, `Mn` and `check n` rows are those
`gov_tag.py --list-positional` prints. Both lists are ledger populations (TOOL-dWitnessedBar-18): each row
its key fields, the count, the sha it was seeded at and its disposition, read and written through
memory-tree's copy of the ledger factory with the arity and `verbatim` positions of the `[[ledger]]`
registration naming its home. A list no registration names reads as no rows while it holds none, and is
refused naming its population once it holds one; a writer of such a list refuses and writes nothing.
`list` prints the rows the arm holds the list to, each key's fields then the count, the population's seed;
`producers --list` prints the producer list's. New text cites one of the stable forms: a symbol, `path#symbol` as the whole text of a one-backtick span in tracked Markdown, its path's suffix
in SYMBOL_EXTENSIONS, or a blob-pinned line, `<path>@<oid>:<n>[-<m>]`.

`check` is the `positional` arm of `gov_tag.py check`, run alone: the tree against the list both ways,
as `tags.positional` says (`shrink-only`, `refuse` or `report`), every pinned line read against its
blob and every symbol citation against its file's definitions. An unresolved pin or symbol under
`<MEMORY_ROOT>/builds/` or `<MEMORY_ROOT>/archive/` is printed and never red: those records are
frozen. So is an unlisted file:line
citation in a record there when every line holding it was written, as `git blame -M` over the working
tree reads it, by a commit that does not descend from `L`, the commit that added this module
(PLAY-dOrderedCharter-47, -53): it was written on a branch that never held the check, and prints
`positional — grandfathered: <path>:<line>`. A line appended later, or not yet committed, is graded,
and a rename keeps each line's first writer. With no `L`, the module staged and not landed, every
record is graded. A rendered handoff, a Markdown file directly under a build's `prompts/` folder whose own
`gov:handoff` marker `roles_lib.extract_unfenced_marker` reads, is frozen at its spawn, so a file:line or
section citation on a line inside the fence of a block a `record:` fact line heads, nested in a `cmd:`
block or not, is a copy of the record the key names: it is no row, every verb reads the tree so, and the
check prints `positional — handed: <path>:<line> <ref> (copied from <record>)`, never red, and counts it
(TOOL-dFreeFlow-15). The source record stays graded, so the citation reds once, where an edit clears it.
A listed row whose every occurrence is now such a copy prints `positional — listed copy: <path> <ref> is
now a copy handed from <record>`, not red and not counted stale; `shrink` drops the row (TOOL-dGradedGrowth-3).
The skip does not check that the copy equals its source, nor grade a record the tree does not hold: the
card's copy (`record:card/<session id>`), or a record renamed since, is graded nowhere. A `blob:` or `cmd:`
block's own lines, and a copy outside every handed block, are graded. `seed` writes the rows
once and refuses a list already holding a file:line row; `shrink` drops the stale rows and never adds
one; `pin` rewrites a file's unlisted file:line citations to the blob-pinned line at `--at` (HEAD).
`producers` prints every hit of PRODUCER_RE over PRODUCER_PATHSPECS, the directive sources, a render's
hits carried by its `.template.` source (PLAY-dOrderedCharter-48); `--seed` writes
`positional-producers.txt`, beside the first list, once, a row keyed by path and line text per hit naming
no stable form. The arm's `producers` limb reds a hit neither kept nor naming a stable form, and a kept row
no hit carries; a hit is kept through the widen route, which records its reason.
`check <file>...` reads those files alone, a file git does not track yet too, each of its lines graded as not
yet committed, and prints for them what the whole run prints for them (TOOL-aScopedCheck-1).
A run over a named file does not see a citation in another file that this file's change breaks, a symbol renamed
here and cited there: the whole run does.
Exit 0 green, 1 red, 2 a refusal (a refused policy read, an unreadable list, a git failure, a name that is no
file git lists).
"""
from __future__ import annotations

import argparse
import ast
import json
import os
import pathlib
import re
import subprocess
import sys

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
sys.path.insert(0, str(KIT_DIR))

import tag_index as ti  # noqa: E402
from policy_value import read_policy_value  # noqa: E402

CODE_EXTENSIONS = ("py", "sh", "js", "mjs", "cjs", "ts", "toml", "json")
SYMBOL_EXTENSIONS = ("py", "sh", "js")
LIST_NAME = "positional-refs.txt"
MODES = ("shrink-only", "refuse", "report")
PATH_CHARS = "A-Za-z0-9_./-"
#: a path character, `@` or `#` may not precede a reference, so a pinned or symbol form never matches
LEAD = rf"(?<![@#{PATH_CHARS}])"
FILE_LINE_RE = re.compile(LEAD + rf"([{PATH_CHARS}]+\.(?:{'|'.join(CODE_EXTENSIONS)})):([0-9]+(?:-[0-9]+)?)")
FILE_LINE_GREP = rf"\.({'|'.join(CODE_EXTENSIONS)}):[0-9]"
PINNED_RE = re.compile(LEAD + rf"([{PATH_CHARS}]+)@([0-9a-f]{{8,40}}):([0-9]+)(?:-([0-9]+))?")
PINNED_GREP = r"@[0-9a-f]{8,40}:[0-9]"
NAME = r"[A-Za-z_][A-Za-z0-9_]*"
SYMBOL_RE = re.compile(rf"([{PATH_CHARS}]+)\.([A-Za-z0-9]+)#({NAME}(?:\.{NAME})?)")
SH_DEF_RE = re.compile(r"^\s*(?:function\s+([A-Za-z_][\w-]*)|([A-Za-z_][\w-]*)\s*\(\s*\))", re.M)
JS_DEF_RE = re.compile(r"\b(?:function\*?\s+|class\s+)([A-Za-z_$][\w$]*)|\b(?:const|let|var)\s+([A-Za-z_$][\w$]*)\s*=")
#: PLAY-dOrderedCharter-48: the directive sources a writer reads, and the spellings that tell it to cite a line
PRODUCER_RE = r"file:line|path and line|<path>:<line>"
#: `{prefix}/` is the tool root, resolved against `kit_rel`'s parent (PLAY-dOrderedCharter-72 S2)
PRODUCER_PATHSPECS = ("{prefix}/roles/agents/", "{prefix}/workflows/", "skills/",
                      "coding-governance-agents.template.md", "{prefix}/playbook/practices.toml",
                      "{prefix}/*/SKILL.template.md", "{prefix}/*/*.template.md")
PRODUCERS_NAME = "positional-producers.txt"
#: a producer line naming a stable form, spelled as a placeholder or as a real pin, directs no line citation
STABLE_FORM_RE = re.compile(r"#<?symbol>?|@<(?:oid|sha8?)>:|" + PINNED_RE.pattern)
#: the commit blame names for a line no commit wrote yet
ZERO_SHA = "0" * 40
#: `git grep` over named files: untracked ones too, and a tracked one an ignore rule matches, which `--untracked`
#: alone passes over in silence
NAMED_FLAGS = ("--untracked", "--no-exclude-standard")


def read_positional_mode(root, sets=None) -> str:
    """`tags.positional`: `--set`'s value under the fixture, else `root`'s committed policy."""
    sets = sets or {}
    mode = sets["tags.positional"] if "tags.positional" in sets else \
        read_policy_value("tags.positional", root)[0][0]
    if mode not in MODES:
        raise ti.TagError(f"tags.positional is '{mode}', not one of {', '.join(MODES)}")
    return mode


def read_memory_root(root) -> str:
    """`root`'s `MEMORY_ROOT`, `memory` where its conf sets none: the folder whose `project/` holds both lists."""
    _tree_lib, id_grammar = ti.load_memory_tree()
    return (id_grammar.load_conf(pathlib.Path(root)).get("MEMORY_ROOT") or "memory").strip("/")


def derive_list_path(root, memory_root, name=LIST_NAME) -> pathlib.Path:
    """`name`, a list gov keeps and never ships, under `<root>/<memory_root>/project/` (PLAY-dOrderedCharter-72)."""
    return pathlib.Path(root) / memory_root / "project" / name


def load_ledger():
    """memory-tree's copy of the ledger factory, the kit this kit's descriptor requires, reached as the tag
    index reaches that kit (TOOL-dWitnessedBar-18 S5)."""
    ti.load_memory_tree()
    import legacy_ledger
    return legacy_ledger


def read_list_registration(root, path):
    """-> (the factory, the `[[ledger]]` registration whose home is `path` at `root`, or None where none
    names it, the list's population as its file stem names it). A refused registration is a refusal."""
    LL = load_ledger()
    rel = pathlib.Path(os.path.relpath(os.path.abspath(path), os.path.abspath(root))).as_posix()
    try:
        regs = LL.read_registrations(root)
    except ValueError as exc:
        raise ti.TagError(f"a [[ledger]] registration is refused: {exc}") from None
    return LL, next((r for r in regs if r.home == rel), None), pathlib.PurePosixPath(rel).stem


def read_list(root, path) -> list[str] | None:
    """The list's rows at `root`, each key's fields TAB-joined, through the factory's `read_ledger` with its
    registration's arity and `verbatim` positions; None where the file is absent. With no registration
    naming it, a list holding no row reads as none and one holding a row is refused, naming its population."""
    path = pathlib.Path(path)
    try:
        text = path.read_bytes().decode("utf-8")
    except FileNotFoundError:
        return None
    except (OSError, UnicodeDecodeError) as exc:
        raise ti.TagError(f"the list {path.as_posix()} is unreadable: {exc}") from None
    LL, reg, population = read_list_registration(root, path)
    if reg is None:
        if any(ln.strip() and not ln.lstrip().startswith("#") for ln in text.split("\n")):
            raise ti.TagError(f"{path.name} holds rows and no [[ledger]] registration names it, so the "
                              f"population {population} has no arity to read them by")
        return []
    rows, bad = LL.read_ledger(root, reg)
    if bad:
        raise ti.TagError(f"{reg.home} · population {reg.population} · {LL.render_malformed(bad[0])}")
    return ["\t".join(key) for key in rows]


def read_base_list(root, reg) -> dict:
    """The rows of `reg`'s home at the compare base the seed-laundering leg grades against, each key to
    its (count, values, ...) as the ledger factory reads them; {} where no base resolves, the base holds
    no home, its rows do not parse, or a rename read fails."""
    load_ledger()
    import ratchet
    try:
        rows, _why = ratchet.read_base_rows(root, reg, *ratchet.LL.resolve_compare_base(root))
    except ValueError:
        return {}
    return rows or {}


def write_list(root, path, rows) -> None:
    """Write `rows`, each key's fields TAB-joined, through the factory's `write_rows` to the home of the
    registration naming `path`: a row the list holds keeps its count, sha and disposition; a row the list
    lacks takes the values the compare base holds for its key, the base the seed-laundering leg grades
    against, so a row a merge dropped returns unchanged (TOOL-dHeldStamp-1); only a key the base lacks is
    written with the count 1, HEAD's sha and `seeded`, and with no readable base every new key takes
    HEAD's sha. The base is read once, and only when some key is not held. With no registration naming
    it, refused, writing nothing."""
    LL, reg, population = read_list_registration(root, path)
    if reg is None:
        raise ti.TagError(f"no [[ledger]] registration names {pathlib.Path(path).name}, so the population "
                          f"{population} has no header to write; nothing written")
    held = {}
    if pathlib.Path(path).is_file():
        held, bad = LL.read_ledger(root, reg)
        if bad:
            raise ti.TagError(f"{reg.home} · population {reg.population} · {LL.render_malformed(bad[0])}")
    keys = sorted({tuple(r.split("\t", len(reg.fields) - 1)) for r in rows})
    sha, base = None, {}
    if any(k not in held for k in keys):
        sha, why = LL.read_head_sha(root)
        if not sha:
            raise ti.TagError(f"{reg.home}: {why}, so no sha can be stamped; nothing written")
        base = read_base_list(root, reg)
    LL.write_rows(root, reg, {k: held[k][:2] if k in held else base[k][:2] if k in base
                              else (1, (sha, "seeded")) for k in keys})


def load_converter():
    """memory-tree's `convert_registry`, whose `derive_registration` reads a population's `[[ledger]]` table
    from gov's own checkout and whose `derive_converted_text` writes a home's ledger bytes."""
    load_ledger()
    import convert_registry
    return convert_registry


def read_gov_registration(population):
    """The `[[ledger]]` registration of `population` in gov's own checkout, the work tree holding the
    converter, read as `convert_registry.derive_registration` reads it; a refusal names the population."""
    cr = load_converter()
    try:
        regs = [r for r in cr.LL.read_registrations(cr.resolve_checkout()) if r.population == population]
    except (cr.Refusal, ValueError) as exc:
        raise ti.TagError(f"gov's [[ledger]] table for {population} does not read: {exc}") from None
    if len(regs) != 1:
        raise ti.TagError(f"{len(regs)} of gov's [[ledger]] tables name {population}, not one")
    return regs[0]


def derive_fixture_ledger(populations) -> str:
    """The `[[ledger]]` tables of `populations` as gov's descriptors hold them, rendered as TOML: what a
    fixture writes into its scratch tree, read from gov and never retyped, so its lists read as gov's do
    (TOOL-dWitnessedBar-18 S5)."""
    out = []
    for population in populations:
        reg = read_gov_registration(population)
        table = {"population": reg.population, "leg": reg.leg, "seed": list(reg.seed), "key": reg.key,
                 "fields": list(reg.fields), "verbatim": list(reg.verbatim), "drain": reg.drain,
                 "direction": reg.direction, "home": reg.home}
        out.append("[[ledger]]\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in table.items()) + "\n")
    return "".join(out)


def derive_fixture_list(population, rows) -> str:
    """A fixture's list in the ledger grammar: the header gov's registration of `population` renders, then
    each of `rows`, its key fields TAB-joined, with the count 1, the null SHA and `seeded`."""
    LL, reg = load_ledger(), read_gov_registration(population)
    return "".join(f"{line}\n" for line in [LL.render_header(reg), *(f"{r}\t1\t{LL.NULL_SHA}\tseeded" for r in rows)])


def print_rows(rows) -> None:
    """A seed's output: each row's key fields then the count `1`, TAB-separated (TOOL-dWitnessedBar-15)."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    for r in sorted(set(rows)):
        print(f"{r}\t1")


def check_file_line_row(row: str) -> bool:
    return bool(FILE_LINE_RE.fullmatch(row.partition("\t")[2]))


def resolve_named_files(root, names) -> tuple:
    """`names`, each read against the working directory, as a sorted tuple of repository paths: every one a file
    under `root` that git tracks, or would list as untracked. A name that is no such file, a directory or an
    ignored file is refused before anything is graded, so none reads as clean (TOOL-aScopedCheck-1 S3)."""
    top, rels = pathlib.Path(os.path.realpath(root)), {}
    for name in names:
        target = pathlib.Path(os.path.realpath(name))
        if top not in target.parents or not target.is_file():
            raise ti.TagError(f"{pathlib.Path(name).as_posix()} is no file inside {top.as_posix()}")
        rels[target.relative_to(top).as_posix()] = name
    known = set(ti.read_git(top, "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--",
                            *(f":(literal){r}" for r in rels)).split("\0")) if rels else set()
    for rel, name in rels.items():
        if rel not in known:
            raise ti.TagError(f"{pathlib.Path(name).as_posix()} is a file git does not list, so nothing reads it")
    return tuple(sorted(rels))


def read_git_grep(root, pattern, memory_root, paths=(".",), flags=(), numbered=False, files=None) -> list[tuple]:
    """(path, line), or (path, n, line) when `numbered`, for every line of a tracked text file in the
    working tree under `paths` matching ERE `pattern`, the positional list left out of its own scan. A record
    ends at a newline alone, so a Unicode break or a lone carriage return stays inside its line; one carriage
    return before the newline is the line's CRLF ending and is dropped (TOOL-dGradedGrowth-3 S2). `files`,
    paths `resolve_named_files` answered, are read in place of `paths`, untracked ones too. No path is no hit:
    git reads the exclusion alone as the whole tree."""
    if files is not None:
        paths, flags = tuple(f":(literal){f}" for f in files), (*flags, *NAMED_FLAGS)
    if not paths:
        return []
    argv = ["git", "-C", str(root), "grep", "-I", "-n", "-z", *flags, "-E", pattern, "--", *paths,
            f":!{derive_list_path('', memory_root).as_posix()}"]
    try:
        p = subprocess.run(argv, capture_output=True)
    except OSError as exc:
        raise ti.TagError(f"git grep could not run: {exc}") from None
    if p.returncode > 1:
        raise ti.TagError(f"git grep failed: {p.stderr.decode('utf-8', 'replace').strip()[:200]}")
    hits = []
    for rec in p.stdout.decode("utf-8", "replace").split("\n"):
        parts = rec.split("\0", 2)
        if len(parts) == 3:
            line = parts[2][:-1] if parts[2].endswith("\r") else parts[2]
            hits.append((parts[0], int(parts[1]), line) if numbered else (parts[0], line))
    return hits


def read_tracked_text(root, path) -> str:
    """The working copy of `path` as git counts its lines: UTF-8 with replacement, CRLF read as LF, and no
    other break translated (TOOL-dGradedGrowth-3 S3). A reader joining a file's lines with git's numbers
    reads here, since text mode turns a lone carriage return into a line git never counted."""
    return (pathlib.Path(root) / path).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")


def read_producers(root, kit_rel, memory_root, files=None) -> list[tuple[str, int, str]]:
    """(path, n, trimmed line) for every hit of PRODUCER_RE over PRODUCER_PATHSPECS, case-insensitive, its
    `{prefix}/` the parent of `kit_rel`; a render's hits are dropped where its `<stem>.template.<ext>`
    source sits beside it, which carries them. With `files`, the hits in those files alone."""
    troot = pathlib.PurePosixPath(kit_rel).parent.as_posix()
    specs = [ti.resolve_prefix_token(s, troot) for s in PRODUCER_PATHSPECS]
    hits = read_git_grep(root, PRODUCER_RE, memory_root, specs, ("-i", *(NAMED_FLAGS if files is not None else ())),
                         numbered=True)

    def check_render(path):
        head, dot, ext = path.rpartition(".")
        return bool(dot) and ".template." not in path and (pathlib.Path(root) / f"{head}.template.{ext}").is_file()
    return [(p, n, t.strip()) for p, n, t in hits if (files is None or p in files) and not check_render(p)]


def read_producer_rows(root, path) -> list[str] | None:
    """The kept producer list's rows, each `<path>\\t<line text>`, through `read_list`; None if absent."""
    return read_list(root, path)


def derive_producer_rows(hits) -> set[str]:
    """`<path>\\t<line text>` for each hit naming no stable form: the rows the kept list holds at its seed."""
    return {f"{p}\t{t}" for p, _n, t in hits if not STABLE_FORM_RE.search(t)}


def derive_named_rows(rows, files) -> list[str]:
    """The keyed list's `rows` whose path is one of `files`; every row where `files` is None."""
    return [r for r in rows or () if files is None or r.partition("\t")[0] in files]


def check_producers(root, kit_rel, mode, memory_root, files=None) -> tuple[list, list, dict]:
    """The `producers` limb: a hit neither kept nor naming a stable form is red, as is a kept row no hit
    carries; under `refuse` a kept hit is red too. `files` narrows hits and rows. -> (findings, lines, counts)."""
    say, rel = "tags: positional · producer", derive_list_path("", memory_root, PRODUCERS_NAME).as_posix()
    rows = read_producer_rows(root, derive_list_path(root, memory_root, PRODUCERS_NAME))
    kept = set(derive_named_rows(rows, files))
    hits = read_producers(root, kit_rel, memory_root, files)
    carried = {f"{p}\t{t}" for p, _n, t in hits}
    remedy = (f"re-point it to `path#symbol` or a blob-pinned line `<path>@<oid>:<n>`, or keep it in {rel} "
              f"through `ratchet.py widen positional-producers`, whose widen record holds its reason")
    findings = [f"{say} · {p}:{n} · {t} · {remedy}" for p, n, t in hits
                if f"{p}\t{t}" not in kept and not STABLE_FORM_RE.search(t)]
    unlisted = len(findings)
    findings += [f"{say} stale · {r.replace(chr(9), ' · ')} · no hit carries the row; drop it from {rel}"
                 for r in sorted(kept - carried)]
    if mode == "refuse":
        findings += [f"{say} listed · {p}:{n} · {t} · tags.positional is refuse; {remedy}"
                     for p, n, t in hits if f"{p}\t{t}" in kept]
    lines = [f"{say}s · {len(hits)} hits, {len(kept)} kept rows, {unlisted} unlisted, "
             f"{len(kept - carried)} stale{'' if rows is not None else f'; {rel} is absent, so nothing is kept'}"]
    return findings, lines, {"producers": len(hits), "producers_kept": len(kept), "producers_unlisted": unlisted,
                             "producers_stale": len(kept - carried)}


def run_producers(root, kit_rel, memory_root, seed=False, listed=False) -> int:
    """`positional.py producers`: every hit as `<path>:<n>\\t<line>`. `--list` prints the population's seed,
    each hit naming no stable form as its key fields and the count. `--seed` writes the kept list once,
    a row per such hit, and refuses a list already holding a row."""
    hits = read_producers(root, kit_rel, memory_root)
    if listed:
        print_rows(derive_producer_rows(hits))
        return 0
    if not seed:
        for p, n, t in hits:
            print(f"{p}:{n}\t{t}")
        return 0
    path = derive_list_path(root, memory_root, PRODUCERS_NAME)
    held = read_producer_rows(root, path) or []
    if held:
        rel = derive_list_path("", memory_root, PRODUCERS_NAME).as_posix()
        print(f"positional: producers seed refused · {rel} already holds {len(held)} rows; "
              "the seed runs once, and the list only ever shortens after it")
        return 1
    rows = derive_producer_rows(hits)
    write_list(root, path, rows)
    print(f"positional: producers seeded {len(rows)} rows" if rows else
          "positional: producers seeded a header and no row: the query found no hit naming no stable form")
    return 0


def derive_handed_lines(text) -> dict:
    """{line number: record path} for every line of `text` inside the fence of a block a `record:` fact line
    heads, the path the key's text after `record:` up to its last `@` (TOOL-dFreeFlow-15 S1). A block's fence
    opens on the first non-blank line after its fact line, if that line is fenced, and runs to the line before
    the next unfenced line; a block of any other key form is walked into, so a `record:` block nested in a
    `cmd:` block's content maps too. The fact grammar and the fence walker are the roles kit's own."""
    lib = ti.load_roles_lib()
    lines = [ln[:-1] if ln.endswith("\r") else ln for ln in str(text).split("\n")]
    read = sorted(n for n, ln in lib.read_unfenced_lines("\n".join(lines)) if ln is not None)
    unfenced, out = set(read), {}
    for n in read:
        fact = lib.FACT_RE.fullmatch(lines[n - 1])
        if not fact:
            continue
        k = next((i for i in range(n + 1, len(lines) + 1) if lines[i - 1].strip()), None)
        if k is None or k in unfenced:
            continue
        j = next((i - 1 for i in read if i > k), len(lines))
        key = fact.group("key")
        if key.startswith("record:"):
            out.update(dict.fromkeys(range(k, j + 1), key[len("record:"):].rpartition("@")[0]))
        else:
            out.update({k + m: p for m, p in derive_handed_lines("\n".join(lines[k:j - 1])).items()})
    return out


def read_handed_lines(root, paths, memory_root) -> dict:
    """{path: derive_handed_lines(its text)} for each of `paths` that is a Markdown file directly under a
    build's `prompts/` folder whose own `gov:handoff` marker `roles_lib.extract_unfenced_marker` reads: a
    rendered handoff (TOOL-dFreeFlow-15 S2). A path holding no handed line, or unreadable, is left out, and a
    tree whose candidates carry no marker text never loads the roles kit."""
    shape = re.compile(re.escape(memory_root) + r"/builds/[^/]+/prompts/[^/]+\.md")
    out = {}
    for path in sorted(set(paths)):
        if not shape.fullmatch(path):
            continue
        try:
            text = read_tracked_text(root, path)
        except OSError:
            continue
        if "<!-- gov:handoff " not in text or ti.load_roles_lib().extract_unfenced_marker(text) is None:
            continue
        handed = derive_handed_lines(text)
        if handed:
            out[path] = handed
    return out


def read_file_line_rows(root, memory_root, handed=None, files=None) -> set[str]:
    """`<citing path>\\t<path>:<n>[-<m>]` for every distinct file:line pair in a tracked text file, less each
    pair on a rendered handoff's handed line, which `handed`, a list, collects as (path, line, reference,
    record path) (TOOL-dFreeFlow-15 S4). `files` narrows the scan to them."""
    hits = read_git_grep(root, FILE_LINE_GREP, memory_root, numbered=True, files=files)
    copies = read_handed_lines(root, {p for p, _n, _t in hits}, memory_root)
    rows = set()
    for path, n, line in hits:
        for m in FILE_LINE_RE.finditer(line):
            ref, source = f"{m.group(1)}:{m.group(2)}", copies.get(path, {}).get(n)
            if source is None:
                rows.add(f"{path}\t{ref}")
            elif handed is not None:
                handed.append((path, n, ref, source))
    return rows


def read_section_rows(root, handed=None, files=None) -> set[str]:
    """Unit 19's `§n`, `Mn` and `check n` population, through its one predicate, both optionals passed to it."""
    from gov_tag import read_positional
    return set(read_positional(root, handed, files))


def read_symbol_defs(path: str, text: str) -> set[str]:
    """The symbols a py, sh or js file defines (S4's finder, which unit 49 S45 calls for unit 36's `parser=`
    sources). Python: module- and class-level `def`, `class` and assignment targets, a member written
    `Class.member`, the module-level assignments those `read_py_assigns` returns; shell: `name()` or
    `function name`; JavaScript: `function name`, `class name` or `const|let|var name =`."""
    suffix = path.rsplit(".", 1)[-1]
    if suffix == "py":
        try:
            body = ast.parse(text).body
        except (SyntaxError, ValueError):
            return set()
        names = set(ti.read_py_assigns(text))
        defs = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
        for node in body:
            if not isinstance(node, defs):
                continue
            names.add(node.name)
            for m in node.body if isinstance(node, ast.ClassDef) else ():
                if isinstance(m, defs):
                    names.add(f"{node.name}.{m.name}")
                targets = m.targets if isinstance(m, ast.Assign) else [m.target] if isinstance(m, ast.AnnAssign) else []
                names |= {f"{node.name}.{t.id}" for t in targets if isinstance(t, ast.Name)}
        return names
    if suffix == "sh":
        return {a or b for a, b in SH_DEF_RE.findall(text)}
    if suffix == "js":
        return {a or b for a, b in JS_DEF_RE.findall(text)}
    return set()


def read_symbol_citations(root, files=None) -> tuple[list, int]:
    """(path, line, citation, cited path, symbol) for every symbol citation in tracked Markdown: the whole
    text of a one-backtick span outside fences, read by the tag resolver's own span reader, its path's
    suffix in SYMBOL_EXTENSIONS; and how many spans of that shape it passed over at another suffix. With
    `files`, the Markdown among them is read in place of the tracked Markdown."""
    paths = ti.read_git(root, "ls-files", "-z", "--", "*.md").split("\0") if files is None else \
        [f for f in files if f.endswith(".md")]
    cites, passed = [], 0
    for path in filter(None, paths):
        try:
            text = (pathlib.Path(root) / path).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        if "#" not in text:
            continue
        for n, line in ti.scan_unfenced(text):
            for m in ti.CODE_SPAN_RE.finditer(line):
                s = SYMBOL_RE.fullmatch(m.group(2)) if m.group(1) == "`" else None
                if not s:
                    continue
                if s.group(2) not in SYMBOL_EXTENSIONS:
                    passed += 1
                    continue
                cites.append((path, n, m.group(2), f"{s.group(1)}.{s.group(2)}", s.group(3)))
    return cites, passed


def read_blob_lines(root, oids) -> dict:
    """{object name: line count, or the reason it is no blob} for each `<oid>` or `<oid>:<path>`."""
    names = sorted(set(oids))
    if not names:
        return {}
    git = ["git", "-C", str(root), "cat-file"]
    p = subprocess.run(git + ["--batch-check"], input="".join(f"{n}\n" for n in names).encode("utf-8"),
                       capture_output=True)
    if p.returncode:
        raise ti.TagError(f"git cat-file --batch-check failed: {p.stderr.decode('utf-8', 'replace').strip()[:200]}")
    found, blobs = {}, {}
    for name, rec in zip(names, p.stdout.decode("utf-8", "replace").splitlines()):
        word = rec.split()
        if len(word) == 3 and word[1] == "blob":
            blobs[name] = word[0]
        else:
            found[name] = f"names a {word[1]}, not a blob" if len(word) == 3 else f"is {word[-1]}"
    shas = sorted(set(blobs.values()))
    p = subprocess.run(git + ["--batch"], input="".join(f"{s}\n" for s in shas).encode("ascii"), capture_output=True)
    if p.returncode:
        raise ti.TagError(f"git cat-file --batch failed: {p.stderr.decode('utf-8', 'replace').strip()[:200]}")
    lines, buf, at = {}, p.stdout, 0
    for sha in shas:
        end = buf.index(b"\n", at)
        size = int(buf[at:end].split()[2])
        body = buf[end + 1:end + 1 + size]
        lines[sha] = body.count(b"\n") + (1 if body and not body.endswith(b"\n") else 0)
        at = end + 1 + size + 1
    found.update({name: lines[sha] for name, sha in blobs.items()})
    return found


def check_pins(root, memory_root, frozen, files=None) -> tuple[list, list, int]:
    """Every blob-pinned line, of `files` where given, against its object: -> (findings red, findings printed,
    pins read)."""
    pins = [(path, m) for path, line in read_git_grep(root, PINNED_GREP, memory_root, files=files)
            for m in PINNED_RE.finditer(line)]
    kinds = read_blob_lines(root, {m.group(2) for _p, m in pins})
    commits = {f"{m.group(2)}:{m.group(1)}" for _p, m in pins if kinds.get(m.group(2)) == "names a commit, not a blob"}
    kinds.update(read_blob_lines(root, commits))
    reds, printed = [], []
    for path, m in pins:
        oid, want = m.group(2), int(m.group(4) or m.group(3))
        got = kinds.get(oid)
        if got == "names a commit, not a blob":
            got = kinds.get(f"{oid}:{m.group(1)}")
            got = got if isinstance(got, int) else f"is a commit whose {m.group(1)} is no blob"
        if isinstance(got, int) and want <= got:
            continue
        why = f"holds {got} lines, not line {want}" if isinstance(got, int) else got
        line = f"{path} · {m.group(0)} · {oid} {why}; re-pin it: positional.py pin {path}"
        (printed if path.startswith(frozen) else reds).append(line)
    return reds, printed, len(pins)


def check_symbols(root, frozen, files=None) -> tuple[list, list, int, int]:
    """Every symbol citation against its file's definitions: -> (red, printed, read, passed over). A cited file
    named in `files` counts as tracked, since one commit brings both."""
    cites, passed = read_symbol_citations(root, files)
    tracked = {*filter(None, ti.read_git(root, "ls-files", "-z").split("\0")), *(files or ())} if cites else set()
    defs, reds, printed = {}, [], []
    for path, n, cite, target, symbol in cites:
        if target not in defs:
            try:
                text = (pathlib.Path(root) / target).read_text(encoding="utf-8", errors="replace") \
                    if target in tracked else None
            except OSError:
                text = None
            defs[target] = None if text is None else read_symbol_defs(target, text)
        if defs[target] is not None and symbol in defs[target]:
            continue
        why = f"{target} is not tracked" if defs[target] is None else f"{target} defines no {symbol}"
        line = f"{path}:{n} · `{cite}` · {why}"
        (printed if path.startswith(frozen) else reds).append(line)
    return reds, printed, len(cites), passed


def read_line_commits(root, path) -> dict:
    """{line number: the sha of the commit that wrote it} for `path`, from one `git blame --porcelain -M`
    over the working tree, naming no revision, so an uncommitted line reads the all-zero sha
    (PLAY-dOrderedCharter-53 S1). A failed blame of a tracked file is a refusal, never a silent grandfather; a
    file git does not track has no blame and answers {}, each line of it read as not yet committed."""
    p = subprocess.run(["git", "-C", str(root), "blame", "--porcelain", "-M", "--", path],
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode:
        if not ti.read_git(root, "ls-files", "--", f":(literal){path}"):
            return {}
        raise ti.TagError(f"git blame failed for {path}: {(p.stderr or '').strip()[:200]}")
    lines, sha, n = {}, ZERO_SHA, 0
    for rec in p.stdout.split("\n"):
        if rec.startswith("\t"):
            lines[n] = sha
            continue
        word = rec.split(" ")
        if len(word) >= 3 and re.fullmatch(r"[0-9a-f]{40}", word[0]):
            sha, n = word[0], int(word[2])
    return lines


def derive_frozen(memory_root) -> tuple:
    """The frozen record prefixes: `<MEMORY_ROOT>/builds/`, and `<MEMORY_ROOT>/archive/`, whose rotated
    indexes and legacy material no build claims and none rewrites (TOOL-aFlattenedSeed-4)."""
    return f"{memory_root}/builds/", f"{memory_root}/archive/"


def read_grandfathered(root, kit_rel, frozen, rows) -> dict:
    """{row: [(line, sha), ...]} for each unlisted file:line `row` under `frozen` whose every line holding
    its reference was written by a commit outside the set that holds the check: `L`, the oldest add of
    this module at `kit_rel`, read through `tree_lib.read_adding_commits`, and `git rev-list
    --ancestry-path L..HEAD`; the all-zero sha of an uncommitted line is inside it. Each line's commit is
    one blame per record (PLAY-dOrderedCharter-53); no `L` grandfathers nothing."""
    refs = {}
    for r in rows:
        path, _, ref = r.partition("\t")
        if path.startswith(frozen):
            refs.setdefault(path, set()).add(ref)
    if not refs:
        return {}
    tree_lib, _id_grammar = ti.load_memory_tree()
    module = f"{kit_rel}/positional.py"
    try:
        landing = tree_lib.read_adding_commits(root, module, {module}).get(module)
        if not landing:
            return {}
        held = {landing, ZERO_SHA, *tree_lib.read_git_output(
            root, ("rev-list", "--ancestry-path", f"{landing}..HEAD")).decode("utf-8").split()}
    except OSError as exc:
        raise ti.TagError(str(exc)) from None
    old = {}
    for path in sorted(refs):
        blame = read_line_commits(root, path)
        text = read_tracked_text(root, path)
        hits = {}
        for n, line in enumerate(text.split("\n"), 1):
            for m in FILE_LINE_RE.finditer(line):
                if f"{m.group(1)}:{m.group(2)}" in refs[path]:
                    hits.setdefault(f"{m.group(1)}:{m.group(2)}", []).append((n, blame.get(n, ZERO_SHA)))
        old.update({f"{path}\t{ref}": h for ref, h in sorted(hits.items()) if all(s not in held for _n, s in h)})
    return old


def read_held_rows(root, kit_rel, memory_root, listed, handed=None, files=None) -> tuple[set, dict]:
    """(the tree's rows of both reference kinds, the unlisted file:line rows `read_grandfathered`
    grandfathers): the measurement the arm holds the list to, which `list` prints less the second.
    `handed` and `files` are passed to both readers."""
    tree = read_file_line_rows(root, memory_root, handed, files) | read_section_rows(root, handed, files)
    old = read_grandfathered(root, kit_rel, derive_frozen(memory_root),
                             [r for r in sorted(tree - set(listed)) if check_file_line_row(r)])
    return tree, old


def check_positional(root, kit_rel, mode, memory_root, files=None) -> tuple[list, list, dict]:
    """The `positional` arm: the tree against the list both ways over both reference kinds, then every pin
    and every symbol citation; `files`, as `resolve_named_files` answers them, narrows each side to those
    files (TOOL-aScopedCheck-1). -> (reds, the lines it prints, its counts)."""
    say = "tags: positional · "
    rel = derive_list_path("", memory_root).as_posix()
    rows = read_list(root, derive_list_path(root, memory_root))
    if rows is None:
        folder = pathlib.PurePosixPath(rel).parent.as_posix()
        if not derive_list_path(root, memory_root).parent.is_dir():  # PLAY-dOrderedCharter-78 S5: no memory tree
            return [], [f"{say}unarmed: {folder} is absent, so no memory tree is adopted here"], {"absent": True}
        return [f"{say}the list {rel} is absent, so no positional population is read"], [], {"absent": True}
    armed = any(check_file_line_row(r) for r in rows)  # asked of the whole list, named files or none
    rows = derive_named_rows(rows, files)
    listed, handed = set(rows), []
    tree, old = read_held_rows(root, kit_rel, memory_root, listed, handed, files)
    aliases = ti.read_aliases(pathlib.Path(root) / kit_rel / "aliases.toml")
    frozen = derive_frozen(memory_root)

    def derive_remedy(row):
        path, _, ref = row.partition("\t")
        if FILE_LINE_RE.fullmatch(ref):
            return f"cite `path#symbol` or a blob-pinned line: positional.py pin {path}"
        tag = aliases.get(ref)
        return f"cite `{tag}`, the alias row's tag" if tag else "cite the tag an aliases.toml row maps it to"

    unlisted, grandfathered = sorted(tree - listed), []
    for r, hits in old.items():
        path, _, ref = r.partition("\t")
        grandfathered += [f"positional — grandfathered: {path}:{n} {ref} (written in {sha[:8]}, before the check)"
                          for n, sha in hits]
        unlisted.remove(r)
    # TOOL-dFreeFlow-15 S5: a rendered handoff's copy of a handed record is printed and never red
    copies = [f"positional — handed: {path}:{n} {ref} (copied from {source})"
              for path, n, ref, source in sorted(handed)]
    # TOOL-dGradedGrowth-3 S4: a listed row whose every occurrence is now such a copy is noted, never stale
    sources = {}
    for path, _n, ref, source in handed:
        sources.setdefault(f"{path}\t{ref}", set()).add(source)
    stale = []
    for r in sorted(listed - tree):
        if r in sources:
            copies.append(f"positional — listed copy: {r.replace(chr(9), ' ')} is now a copy handed from "
                          f"{', '.join(sorted(sources[r]))}; positional.py shrink drops the row")
        else:
            stale.append(r)
    findings = [f"{say}unlisted · {r.replace(chr(9), ' · ')} · {derive_remedy(r)}" for r in unlisted]
    findings += [f"{say}stale · {r.replace(chr(9), ' · ')} · the reference is gone from the tree; "
                 f"positional.py shrink drops the row" for r in stale]
    if mode == "refuse":
        findings += [f"{say}listed · {r.replace(chr(9), ' · ')} · tags.positional is refuse; {derive_remedy(r)}"
                     for r in sorted(tree & listed)]
    p_reds, p_printed, pins = check_pins(root, memory_root, frozen, files)
    s_reds, s_printed, symbols, passed = check_symbols(root, frozen, files)
    findings += [f"{say}pin · {x}" for x in p_reds] + [f"{say}symbol · {x}" for x in s_reds]
    # PLAY-dOrderedCharter-48: the producers limb
    w_reds, w_lines, w_counts = check_producers(root, kit_rel, mode, memory_root, files)
    findings += w_reds
    lines = w_lines + grandfathered + copies + [f"{say}pin, frozen record, printed · {x}" for x in p_printed]
    lines += [f"{say}symbol, frozen record, printed · {x}" for x in s_printed]
    held = sum(1 for r in rows if check_file_line_row(r))
    if not armed:
        lines.append(f"{say}unarmed: {rel} holds no file:line row")
    counts = {"mode": mode, "file_line_rows": held, "section_rows": len(rows) - held,
              "unlisted": len(unlisted), "grandfathered": len(grandfathered), "handed": len(handed),
              "stale": len(stale), "pins": pins,
              "pins_red": len(p_reds), "pins_printed": len(p_printed), "symbols": symbols,
              "symbols_red": len(s_reds), "symbols_printed": len(s_printed), "passed_over": passed, **w_counts}
    lines.append(f"{say}{mode} · {held} file:line and {len(rows) - held} section rows listed, "
                 f"{counts['unlisted']} unlisted, {len(grandfathered)} grandfathered, "
                 f"{counts['handed']} handed copies, {counts['stale']} stale; {pins} pins read, {len(p_reds)} red, "
                 f"{len(p_printed)} printed; {symbols} symbol citations read, {len(s_reds)} red, "
                 f"{len(s_printed)} printed, {passed} passed over at another suffix")
    if mode == "report":
        return [], [f"{say}report · {f[len(say):]}" for f in findings] + lines, counts
    return findings, lines, counts


def run_check(root, kit_rel, sets=None, files=None) -> int:
    """`positional.py check`: the arm alone, as the `tags` leg runs it inside `gov_tag.py check`; over `files`
    alone where given, as `resolve_named_files` answers them."""
    root = pathlib.Path(root)
    reds, lines, _counts = check_positional(root, kit_rel, read_positional_mode(root, sets), read_memory_root(root),
                                            files)
    if files is not None:
        print(f"tags: positional · {len(files)} named file(s) read, and no other")
    for line in lines + reds:
        print(line)
    print(f"tags: positional · {'RED' if reds else 'green'} · {len(reds)} red")
    return 1 if reds else 0


def run_seed(root, memory_root) -> int:
    """S2's one-time seed: every file:line pair in the tree, and every row `--list-positional` prints that
    the list lacks. Refused once the list holds a file:line row."""
    path = derive_list_path(root, memory_root)
    rows = read_list(root, path) or []
    held = [r for r in rows if check_file_line_row(r)]
    if held:
        print(f"positional: seed refused · {path.name} already holds {len(held)} file:line rows, "
              f"{', '.join(r.replace(chr(9), ' ') for r in held[:3])}{' …' if len(held) > 3 else ''}; "
              "the seed runs once, and `shrink` takes rows out")
        return 1
    fl = read_file_line_rows(root, memory_root)
    joined = read_section_rows(root) - set(rows)
    write_list(root, path, set(rows) | fl | joined)
    print(f"positional: seeded {len(fl)} file:line rows, and joined {len(joined)} section rows the list lacked")
    return 0


def run_list(root, kit_rel, memory_root) -> int:
    """`positional.py list`, the population's seed: each row the arm holds the list to, the tree's rows less
    the unlisted ones `read_grandfathered` grandfathers, as its key fields and the count; on a green tree,
    the list's own keys."""
    tree, old = read_held_rows(root, kit_rel, memory_root, read_list(root, derive_list_path(root, memory_root)) or [])
    print_rows(tree - set(old))
    return 0


def run_shrink(root, memory_root) -> int:
    """Drop every row whose reference is gone from the tree; the list only ever shortens."""
    path = derive_list_path(root, memory_root)
    rows = read_list(root, path)
    if rows is None:
        print(f"positional: shrink refused · {path.name} is absent", file=sys.stderr)
        return 2
    tree = read_file_line_rows(root, memory_root) | read_section_rows(root)
    keep = [r for r in rows if r in tree]
    write_list(root, path, keep)
    print(f"positional: shrink dropped {len(rows) - len(keep)} stale rows, {len(set(keep))} remain")
    return 0


def run_pin(root, memory_root, file, rev="HEAD") -> int:
    """S5: rewrite each unlisted file:line citation in `file` to `<path>@<oid>:<n>[-<m>]`, `<oid>` the
    blob at `rev`; a citation whose path is no blob at `rev` is refused and left, and a `file` outside
    the repository is refused with nothing written."""
    root = pathlib.Path(os.path.realpath(root))
    target = pathlib.Path(os.path.realpath(file))
    if root not in target.parents or not target.is_file():
        print(f"positional: pin refused · {pathlib.Path(file).as_posix()} is no file inside {root.as_posix()}")
        return 1
    rel = target.relative_to(root).as_posix()
    listed = {r.partition("\t")[2] for r in read_list(root, derive_list_path(root, memory_root)) or []
              if r.startswith(rel + "\t")}
    oids, refused, done = {}, [], []

    def read_oid(path):
        if path not in oids:  # one ask for the entry's type and id, so a tree answers nothing (deviation 558)
            q = subprocess.run(["git", "-C", str(root), "ls-tree", "--full-tree", "--abbrev=8", rev, "--", path],
                               capture_output=True, text=True, encoding="utf-8")
            entry = q.stdout.split("\t", 1)[0].split() if not q.returncode else []
            oids[path] = entry[2] if len(entry) == 3 and entry[1] == "blob" else None
        return oids[path]

    def derive_pin(m):
        ref = f"{m.group(1)}:{m.group(2)}"
        if ref in listed:
            return m.group(0)
        oid = read_oid(m.group(1))
        if not oid:
            refused.append(ref)
            return m.group(0)
        done.append(f"{ref} -> {m.group(1)}@{oid}:{m.group(2)}")
        return f"{m.group(1)}@{oid}:{m.group(2)}"
    try:
        text = target.read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        print(f"positional: pin refused · {rel} is unreadable as UTF-8: {exc}")
        return 1
    new = FILE_LINE_RE.sub(derive_pin, text)
    if new != text:
        target.write_bytes(new.encode("utf-8"))
    for d in done:
        print(f"positional: pin {rel} · {d}")
    for r in refused:
        print(f"positional: pin refused · {rel} · {r} · its path is no blob at {rev}")
    return 1 if refused else 0


# ------------------------------------------------------------------------------------------ the selftest

#: `<plant and flags>|<exit>|<a line it must print>`: each row reads `gov_tag.py --fixture --plant <row>`'s
#: run. `{code}` is the fixture's code file and `{x}` the forked-before plant's, so this file holds no
#: file:line citation and no pinned line; `{prefix}` is the tool root the fixture lays its tree out at.
SELFTEST_ROWS = """\
none|0|tags: positional · unarmed
positional-seed|0|seed: the list holds every expected row and no other
positional-seed|0|a second seed: rc=1
positional-new|1|tags: positional · unlisted · memory/guides/ALPHA.md · {code}:2 · cite `path#symbol`
positional-new|1|tags: positional · unlisted · memory/guides/ALPHA.md · BUILD-METHOD M9 · cite
positional-new|1|without the plants: rc=0
positional-new --set tags.positional=report|0|tags: positional · report · unlisted · memory/guides/ALPHA.md · BUILD-METHOD M9
positional-new --set tags.positional=report|0|tags: positional · report · unlisted · memory/guides/ALPHA.md · {code}:2
positional-stale|0|removed: rc=1, stale named
positional-stale|0|after shrink: 1 rows, rc=0
positional-stale|0|a new citation planted: shrink left 1 rows, rc=1
positional-listed|0|tags: green · 0 red
positional-listed --set tags.positional=refuse|1|tags: positional · listed · memory/guides/ALPHA.md · {code}:1
positional-symbol|1|tags: positional · symbol · memory/guides/ALPHA.md:17 · `tools/corekit/mod.py#ghost` · tools/corekit/mod.py defines no ghost
positional-symbol|1|symbol, frozen record, printed · memory/builds/x/record.md:1 · `tools/corekit/mod.py#ghost`
positional-symbol|1|8 symbol citations read, 1 red, 1 printed, 1 passed over at another suffix
positional-symbol|1|without the live ghost: rc=0
positional-pinned|1|tags: positional · pin · memory/guides/ALPHA.md · {code}@00000000:1 · 00000000 is missing
positional-pinned|1|holds 3 lines, not line 9
positional-pinned|1|pin, frozen record, printed · memory/builds/x/record.md · {code}@00000000:1
positional-pinned|1|without the live bad pins: rc=0
positional-pin|0|pin rewrote the citation to the blob at HEAD; check: rc=0
positional-pin|0|pin outside the repository: rc=1, nothing written
positional-forked-before|0|positional — grandfathered: memory/builds/x/build/record.md:1 {x}:1 (written in
positional-forked-before|0|tags: positional · unlisted · memory/builds/x/build/after.md · {x}:2
positional-forked-before|0|tags: positional · unlisted · {prefix}/notes.md · {x}:1
positional-forked-before|0|the pre-fork record: rc=0; a record after the merge: rc=1; the pre-fork record moved under tools: rc=1
positional-edited-after|1|positional — grandfathered: memory/builds/x/build/record.md:1 {x}:1 (written in
positional-edited-after|1|tags: positional · unlisted · memory/builds/x/build/record.md · {x}:3
positional-renamed-after|0|positional — grandfathered: memory/builds/x/build/moved.md:1 {x}:1 (written in
positional-uncommitted|1|positional — grandfathered: memory/builds/x/build/record.md:1 {x}:1 (written in
positional-uncommitted|1|tags: positional · unlisted · memory/builds/x/build/record.md · {x}:3
positional-spec-revbump|1|positional — grandfathered: memory/builds/x/spec/spec.md:1 {x}:1 (written in
positional-spec-revbump|1|tags: positional · unlisted · memory/builds/x/spec/spec.md · {x}:3
positional-bulk-move|1|positional — grandfathered: memory/builds/x/reviews/r1.md:9 {x}:1 (written in
positional-bulk-move|1|positional — grandfathered: memory/builds/x/reviews/r3.md:9 {x}:1 (written in
positional-bulk-move|1|tags: positional · unlisted · memory/builds/x/reviews/r2.md · {x}:6
positional-archived|0|positional — grandfathered: memory/archive/x/record.md:1 {x}:1 (written in
positional-producer-new|1|tags: positional · producer · {prefix}/roles/agents/gov-x.agent.md:3 · - cite it by file:line · re-point it
positional-producer-new|1|re-pointed to a stable form: rc=0
positional-producer-stale|0|tags: positional · producer stale · {prefix}/roles/agents/gov-x.agent.md · - cite it by file:line · no hit
positional-producer-stale|0|kept: rc=0; a second seed: rc=1; the kept line re-pointed: rc=1
positional-no-tree|0|tags: positional · unarmed: memory/project is absent
positional-absent|1|tags: positional · the list memory/project/positional-refs.txt is absent
positional-handed|1|tags: positional · unlisted · memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-brief.md · {code}:1
positional-handed|1|tags: positional · unlisted · memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-brief.md · BUILD-METHOD M9
positional-handed|1|tags: positional · unlisted · memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-2-spec-writer.md · {code}:2
positional-handed|1|tags: positional · unlisted · memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-2-spec-writer.md · {code}:3
positional-handed|1|tags: positional · unlisted · memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-fold.md · {code}:1
positional-handed|1|positional — handed: memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-2-spec-writer.md:12 BUILD-METHOD M9 (copied from memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-brief.md)
positional-handed|1|positional — handed: memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-2-spec-writer.md:12 {code}:1 (copied from memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-brief.md)
positional-handed|1|positional — handed: memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-2-spec-writer.md:25 {code}:1 (copied from memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-brief.md)
positional-handed|1|3 handed copies
positional-handed|1|the handoff's rows: {code}:2, {code}:3
positional-line-break|1|tags: positional · unlisted · memory/guides/ALPHA.md · BUILD-METHOD M1 · cite
positional-line-break|1|tags: positional · unlisted · memory/guides/ALPHA.md · HYGIENE check 2 · cite
positional-line-break|1|tags: positional · unlisted · memory/guides/BETA.md · BUILD-METHOD M3 · cite
positional-line-break|1|tags: positional · unlisted · memory/guides/BETA.md · HYGIENE check 4 · cite
positional-line-break|1|0 file:line and 0 section rows listed, 4 unlisted, 0 grandfathered, 1 handed copies
positional-line-break|1|positional — handed: memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-2-spec-writer.md:12 BUILD-METHOD M9 (copied from memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-brief.md)
positional-line-break|1|git grep counts the copy at line 12
positional-handed-listed|0|positional — listed copy: memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-2-spec-writer.md {code}:1 is now a copy handed from memory/builds/x/prompts/2026-01-01-prompt-PLAY-x-1-brief.md; positional.py shrink drops the row
positional-handed-listed|0|3 handed copies, 0 stale
positional-handed-listed|0|listed: rc=0, the note printed; after shrink: rc=0, the note absent
positional-no-roles|2|the tree without a handoff: rc=0
positional-no-roles|2|tags: refused · the positional arm reads a rendered handoff's handed blocks through the roles kit's roles_lib.py
positional-forked-return|0|positional — grandfathered: memory/builds/x/build/record.md:2 {x}:1 (written in
positional-grep-fails|2|the section reader refused: git grep failed:
positional-grep-fails|2|tags: refused · git grep failed:
positional-files|0|tags: positional · 1 named file(s) read, and no other
positional-files|0|the named run: rc=1, the red lines the whole run gives that file, 5 of 5; the second file named in 0
positional-files|0|the untracked record: rc=1, its citation unlisted
positional-files|0|the code file alone: rc=0
"""


def run_selftest() -> int:
    """The `tags positional selftest` leg: every positional plant, red and green, each row's exit and line."""
    import instruction_units as iu
    failed, runs, troot = 0, {}, iu.derive_kit_prefix()
    rows = [ti.resolve_prefix_token(r.replace("{code}", "tools/corekit/code.py").replace("{x}", "x.py"), troot)
            .split("|") for r in SELFTEST_ROWS.splitlines() if r.strip()]
    for plant, rc, want in rows:
        if plant not in runs:  # one run per plant and flags, read by each of its rows
            runs[plant] = subprocess.run([sys.executable, str(KIT_DIR / "gov_tag.py"), "--fixture", "--plant",
                                          *plant.split()], capture_output=True, text=True, encoding="utf-8",
                                         errors="replace")
        p = runs[plant]
        out = p.stdout + p.stderr
        if p.returncode == int(rc) and want in out:
            print(f"arm ok    positional plant {plant}")
            continue
        failed += 1
        print(f"arm FAIL  positional plant {plant} — wanted rc={rc} + {want}, got rc={p.returncode}")
        print("".join(f"      {ln}\n" for ln in out.splitlines()), end="")
    if failed:
        print(f"FAIL — {failed} of {len(rows)} positional plant rows failed")
        return 1
    print(f"PASS — the positional plants, {len(rows)} rows")
    return 0


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="positional.py", description="the positional population and its stable forms")
    ap.add_argument("verb", nargs="?", choices=("seed", "shrink", "pin", "check", "producers", "list"))
    ap.add_argument("file", nargs="*", help="check: the files to read alone; pin: the one file to rewrite")
    ap.add_argument("--at", default="HEAD")
    ap.add_argument("--seed", action="store_true", help="producers: write the kept list once")
    ap.add_argument("--list", action="store_true", dest="listed", help="producers: print the kept list's seed")
    ap.add_argument("--selftest", action="store_true")
    a = ap.parse_args(argv)
    if a.selftest:
        return run_selftest()
    if not a.verb:
        ap.error("a verb, or --selftest")
    if (a.seed or a.listed) and a.verb != "producers" or a.seed and a.listed:
        ap.error("--seed and --list are producers' flags, one at a time")
    if a.file and a.verb not in ("check", "pin"):
        ap.error(f"{a.verb} reads the whole tree and takes no file")
    from gov_tag import derive_kit_rel, resolve_repo_root
    from policy_value import PolicyRefused
    try:
        root = resolve_repo_root()
        kit_rel, memory_root = derive_kit_rel(root), read_memory_root(root)
        if a.verb == "pin":
            if len(a.file) != 1:
                ap.error("pin takes one <file>")
            return run_pin(root, memory_root, a.file[0], a.at)
        if a.verb == "producers":
            return run_producers(root, kit_rel, memory_root, a.seed, a.listed)
        if a.verb == "check":
            return run_check(root, kit_rel, files=resolve_named_files(root, a.file) if a.file else None)
        if a.verb == "list":
            return run_list(root, kit_rel, memory_root)
        return {"seed": run_seed, "shrink": run_shrink}[a.verb](root, memory_root)
    except PolicyRefused as exc:
        print(f"tags: refused · {exc.key} · {exc.line}", file=sys.stderr)
        return 2
    except ti.TagError as exc:
        print(f"tags: refused · {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
