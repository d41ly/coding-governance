"""writing_practice — the writing practice's checks over records as well as units (PLAY-dOrderedCharter-29).

    python writing_practice.py check [one-subject|pinned-facts|one-door|rationale-apart|one-owner] [--explain]
    python writing_practice.py check pinned-facts --seed | --shrink | --list
    python writing_practice.py check pinned-facts <file>...
    python writing_practice.py --fixture --plant <case>

`practice.writing` in practices.toml names eight rules; this module checks five, the rest are the resolver's and
the edge leg's. Every arm reads three populations once: the UNITS, every row `instruction_units.read_unit_rows`
reads and the overlay's, the overlay's origin the repository; the RECORDS, every tracked `*.md` under the memory
root, its generated regions (`<!-- gen:` to `<!-- /gen:`) left out, each split into sections at its `##` headings,
a heading's slug the `doc` namespace's fold `tag_index.derive_heading_seg`; and the DOCUMENTS, the tracked files of
the document registry `instruction_units.read_document_registry` reads. Each arm prints
`<arm>: <n> units · <m> records · <k> documents`, refuses a zero records or documents population (exit 2), and
prints `units unarmed` while the tree holds no unit row, grading the populations it did read.

A record under `<MEMORY_ROOT>/builds/` is frozen: `one-subject` and `one-door` print a finding there as `frozen`
and never red it; `pinned-facts` holds today's in the keyed list and reds a new one wherever it sits.

`one-subject`: a unit tag on two rows, or a heading slug twice in one record or one document, is red.
`pinned-facts`: a line quoting a number before a word of FACT_UNITS carries a pin on that line. Today's unpinned
facts are the keyed list `unpinned-facts.txt` under `<MEMORY_ROOT>/project/`, a ledger population keyed by path and
fact, read and written through `positional.read_list` and `write_list` (TOOL-dWitnessedBar-18); a new fact is red,
a listed one gone from the tree red as stale until `--shrink` takes it off; `--seed` writes the list once, and
`--list` prints the population's seed, each fact of the tree as its key fields and the count. With files, resolved
by `positional.resolve_named_files`, it grades those records and unit sources alone, a file git does not track yet
too, against their own rows of the list, and counts the files that are neither (TOOL-aScopedCheck-1). A saved prompt
log, as `positional.read_prompt_logs` answers it, is not read: a listed row for one is printed as `listed log`, never
red, `--shrink` takes it off, and the count line names the logs passed over (TOOL-aScopedCheck-2).
`one-door`: `doors.toml`, one `[[door]]` row per kind of DOOR_KINDS, each writer a tracked file and each node of a
kind with a witness carrying it; a record kind's door is its row's `writer` in the memory-tree kit's
`record-kinds.toml`, read through that kit's `record_kinds.read_record_kinds` and printed, and a `[[door]]` row
naming a record kind is red, since one door is declared once. `rationale-apart`: a unit's `help` inside a registered document, and a build
record's path in the registry or a unit's text or source, are red. `one-owner`: every namespace, kind and kit unit
row names exactly one owner, a build row of the chain registry `memory/project/chain.toml` holds; a
repository unit names none. `check` with no arm runs the first four, the `writing practice (records and units)` leg; `check
one-owner` is the `one-owner` leg. Exit 0 green, 1 red, 2 a refusal.
"""
from __future__ import annotations

import argparse
import io
import os
import pathlib
import re
import shutil
import stat
import sys
import tempfile
import tomllib

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
sys.path.insert(0, str(KIT_DIR))

import instruction_units as iu  # noqa: E402
import positional  # noqa: E402
import tag_index as ti  # noqa: E402
import contextlib


# >>> remove_tree_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A TREE REMOVAL THAT NEVER SWALLOWS A READ-ONLY FILE (TOOL-dQuietDisk-9 S1). git writes its objects
# read-only, and on Windows an unlink of one raises, so `rmtree(..., ignore_errors=True)` left every
# fixture repository's objects in the temp folder. The hook clears the bit on the failing path and
# retries it once; a removal that still fails raises nothing and answers False, as `ignore_errors` did.
def remove_tree(path) -> bool:
    """`path` removed, read-only files included; True when it is gone. Never raises."""
    def set_writable(func, failed, _exc):
        try:
            os.chmod(failed, 0o700)
            func(failed)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=set_writable)
    except OSError:
        pass
    return not os.path.lexists(path)


@contextlib.contextmanager
def build_scratch_dir(prefix=None):
    """A fresh `tempfile.mkdtemp` directory for the `with` block, removed by `remove_tree` on exit."""
    made = tempfile.mkdtemp(prefix=prefix)
    try:
        yield made
    finally:
        remove_tree(made)
# <<< remove_tree_py


LEG_ARMS = ("one-subject", "pinned-facts", "one-door", "rationale-apart")
ARMS = (*LEG_ARMS, "one-owner")
FACTS_NAME = "unpinned-facts.txt"
DOORS = "doors.toml"
#: the closed set of words a quoted derived fact's number is followed by
FACT_UNITS = ("bytes", "B", "KB", "KiB", "MB", "lines", "files", "legs", "units", "rows", "specs", "records",
              "commits", "citations", "tokens", "calls", "seconds", "s")
FACT_RE = re.compile(r"(?<![\w.#@/-])(\d[\d,]*) ?(" + "|".join(FACT_UNITS) + r")\b")
PIN_RE = re.compile(r"\b[0-9a-f]{8,40}\b|[A-Za-z0-9_./-]+\.[A-Za-z0-9]+(?:@[0-9a-f]{8,40})?:\d+|\b(?:PINNED|DERIVED)\b")
CODE_SPAN_RE = re.compile(r"(`+).+?\1")
#: the memory plan's edge-site door kinds that are no record, each one `[[door]]` row of doors.toml; a record kind's
#: door is its row's `writer` in the memory-tree kit's record-kind registry (TOOL-dTotalRecall-18 S4)
DOOR_KINDS = ("instruction-unit", "work-order", "trailer", "act")
#: the memory-tree kit's record-kind registry, read through its own reader
RECORD_KINDS_FILE = "record-kinds.toml"
FIRST_UNIT_WRITER = "PLAY-dOrderedCharter-40"
EXPLAIN = {
    "one-subject": ("a unit tag on two unit rows; a `##` heading slug twice in one record or one registered "
                    "document, the slug the doc namespace's fold",
                    "a `#`, `###` or deeper heading; a heading inside a fence or a generated region; one subject "
                    "split across two records; one subject under two differently worded headings"),
    "pinned-facts": ("a number of one or more digits, commas allowed, followed within one space by a word of "
                     f"FACT_UNITS ({', '.join(FACT_UNITS)}), outside fences and inline code, in a record line or a "
                     "unit's text; a pin on the same line: a hex id of 8 to 40 characters, a `path:<n>` or "
                     "`path@<oid>:<n>` citation, or PINNED or DERIVED",
                     "a saved prompt log; "
                     "a fact spelled in words (\"eight legs\"), a percentage, a number inside code or a fence, a "
                     "pin on a neighbouring line, whether a pin is true, and a number that is no derived fact"),
    "one-door": ("each kind of DOOR_KINDS has one `[[door]]` row; a row's writer is a tracked file; each node its "
                 "population matches carries its witness, where the row declares one; no `[[door]]` row names a "
                 "record kind of record-kinds.toml, whose `writer` column is printed as that kind's door",
                 "whether the writer wrote a node (only its witness is read); a kind whose row declares no witness "
                 "(unobserved); a `pending` row's kind (named, never graded); whether a registry row's writer "
                 "writes its kind (the cell is printed, never run)"),
    "rationale-apart":("a unit's `help` text inside a registered document's tracked file; a build record's path "
                        "in a document registry row or in a unit's text or source",
                        "a paraphrase of a help text; an untracked registry row's file; a record path reached "
                        "through a pointer the document follows"),
    "one-owner": ("every namespace, kind and kit unit row names exactly one owner, a build row of the chain "
                  "registry; a repository unit names none",
                  "whether the owner is the right one; a build folder under memory/builds/ or a layer as an owner; "
                  "registry rows outside namespaces.toml, kinds.toml and the "
                  "unit manifests"),
}


class Refused(Exception):
    """A population or a list the arm cannot read: exit 2."""


# ------------------------------------------------------------------------------------------ the populations

def read_records(root, memory_root, files=None) -> list:
    """(path, [(line number, line)]) of every tracked `*.md` under the memory root, or of those among `files`,
    outside fences and generated regions, sorted by path."""
    tree_lib, _ = ti.load_memory_tree()
    paths = sorted(p for p in iu.run_git(root, "ls-files", "-z", "--", f"{memory_root}/*.md").split("\0") if p) \
        if files is None else [f for f in files if f.startswith(f"{memory_root}/") and f.endswith(".md")]
    out = []
    for rel in paths:
        try:
            text = (pathlib.Path(root) / rel).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        out.append((rel, derive_text_lines(tree_lib, text)))
    return out


def derive_text_lines(tree_lib, text) -> list:
    lines, gen = [], False
    for n, line in tree_lib.unfenced_lines("\n".join(text.splitlines())):
        if line is None:
            continue
        if line.lstrip().startswith("<!-- gen:"):
            gen = True
        elif line.lstrip().startswith("<!-- /gen:"):
            gen = False
        elif not gen:
            lines.append((n, line))
    return lines


def read_populations(root, files=None) -> dict:
    """The three populations and the tree's memory root, read once; `files` narrows the records to them."""
    root = pathlib.Path(root)
    memory_root = positional.read_memory_root(root)
    units, _faults = iu.read_unit_rows(root)  # a row the reader cannot read is the schema leg's red
    overlay = root / iu.OVERLAY
    if overlay.is_file():
        units += iu.parse_unit_rows(overlay.read_text(encoding="utf-8"), iu.OVERLAY, "repository")[0]
    try:
        registry = iu.read_document_registry(root)
    except iu.DocumentRefused:
        registry = []
    tree_lib, _ = ti.load_memory_tree()
    documents = []
    for row in registry:
        if row["untracked"]:
            continue
        for rel in iu.derive_tracked(root, row["resolved"]):
            text = (root / rel).read_text(encoding="utf-8", errors="replace")
            documents.append((rel, text, derive_text_lines(tree_lib, text)))
    return {"root": root, "memory_root": memory_root, "units": units,
            "records": read_records(root, memory_root, files), "documents": documents, "registry": registry,
            "files": files}


def check_frozen(pop, path) -> bool:
    return path.startswith(pop["memory_root"] + "/builds/")


def derive_counts(arm, pop) -> list:
    lines = [f"{arm}: {len(pop['units'])} units · {len(pop['records'])} records · {len(pop['documents'])} documents"]
    files = pop["files"]
    if files is not None:  # most files of a pass are no record, so an empty population here is counted, never refused
        read = {p for p, _ls in pop["records"]} | {u.path for u in pop["units"]}
        lines.append(f"{arm}: {len(files)} named file(s) read, {sum(f not in read for f in files)} of them no record "
                     "and no unit source")
    elif not pop["records"]:
        raise Refused(f"{arm}: refused · the records population is empty: no tracked *.md under "
                      f"{pop['memory_root']}/, and an empty population is no coverage")
    elif not pop["documents"]:
        raise Refused(f"{arm}: refused · the documents population is empty: the document registry names no "
                      "tracked file, and an empty population is no coverage")
    if not pop["units"]:
        lines.append(f"{arm}: units unarmed · the tree holds no unit row ({FIRST_UNIT_WRITER} writes the first)")
    return lines


def write_finding(arm, pop, path, text, reds, lines) -> None:
    """A finding on `path`: printed as frozen under the builds folder, red elsewhere."""
    if check_frozen(pop, path):
        lines.append(f"{arm}: frozen · {text}")
    else:
        reds.append(f"{arm}: red · {text}")


# ------------------------------------------------------------------------------------------ the arms

def derive_sections(lines) -> dict:
    """{slug: [line numbers]} of the `##` headings of one file's lines."""
    out = {}
    for n, line in lines:
        if line.startswith("## "):
            seg = ti.derive_heading_seg(line[3:].strip())
            if seg:
                out.setdefault(seg, []).append(n)
    return out


def check_one_subject(pop, opts) -> tuple:
    reds, lines, seen = [], [], {}
    for u in pop["units"]:
        if u.tag:
            seen.setdefault(u.tag, []).append(f"{u.path}:{u.line}")
    for tag, where in sorted(seen.items()):
        if len(where) > 1:
            reds.append(f"one-subject: red · unit tag {tag} on two rows: {' and '.join(where)}")
    records = {p for p, _ in pop["records"]}
    files = pop["records"] + [(p, ls) for p, _t, ls in pop["documents"] if p not in records]
    for path, ls in files:
        for seg, ns in sorted(derive_sections(ls).items()):
            if len(ns) > 1:
                write_finding("one-subject", pop, path, f"{path} · heading #{seg} twice: "
                       + " and ".join(f"{path}:{n}" for n in ns), reds, lines)
    return reds, lines


def derive_facts(line) -> list:
    """The unpinned facts of one line, inline code cut: [] where a pin sits on the line."""
    text = CODE_SPAN_RE.sub(" ", line)
    facts = [m.group(0) for m in FACT_RE.finditer(text)]
    if facts and PIN_RE.search(FACT_RE.sub(" ", text)):
        return []
    return facts


def read_fact_rows(pop) -> tuple:
    """(`<path>\\t<fact>` of every unpinned fact, the saved prompt logs `positional.read_prompt_logs` answers, whose
    facts are left out: TOOL-aScopedCheck-2). A log with no roles kit to read it is a refusal."""
    try:
        logs = positional.read_prompt_logs(pop["root"], pop["memory_root"], pop["files"])
    except ti.TagError as exc:
        raise Refused(f"pinned-facts: refused · {exc}") from None
    rows = set()
    for path, ls in pop["records"]:
        for _n, line in ls if path not in logs else ():
            rows.update(f"{path}\t{f}" for f in derive_facts(line))
    for u in pop["units"]:
        if pop["files"] is not None and u.path not in pop["files"]:
            continue
        for line in (u.text or "").splitlines():
            rows.update(f"{u.path}\t{f}" for f in derive_facts(line))
    return rows, logs


def derive_facts_path(pop) -> pathlib.Path:
    return positional.derive_list_path(pop["root"], pop["memory_root"], FACTS_NAME)


def read_facts_list(pop):
    """The facts list's rows, `<path>\\t<fact>`, through `positional.read_list` (TOOL-dWitnessedBar-18 S5);
    None where absent. A list the factory refuses is a refusal."""
    try:
        return positional.read_list(pop["root"], derive_facts_path(pop))
    except ti.TagError as exc:
        raise Refused(f"pinned-facts: refused · {exc}") from None


def write_facts_list(pop, rows) -> None:
    """`rows` written through `positional.write_list`; a list it refuses is a refusal, nothing written."""
    try:
        positional.write_list(pop["root"], derive_facts_path(pop), rows)
    except ti.TagError as exc:
        raise Refused(f"pinned-facts: refused · {exc}") from None


def check_pinned_facts(pop, opts) -> tuple:
    path = derive_facts_path(pop)
    listed = read_facts_list(pop)
    tree, logs = read_fact_rows(pop)
    if opts.seed:
        if listed:
            raise Refused(f"pinned-facts: refused · --seed · {path.name} already holds {len(listed)} rows: the seed "
                          "runs once, and --shrink takes rows out")
        write_facts_list(pop, tree)
        return [], [f"pinned-facts: seeded {path.name} with {len(tree)} rows"]
    if listed is None:
        raise Refused(f"pinned-facts: refused · {pop['memory_root']}/project/{FACTS_NAME} is absent: run `writing_practice.py check "
                      "pinned-facts --seed` once to list today's unpinned facts")
    listed = set(positional.derive_named_rows(listed, pop["files"]))
    if opts.shrink:
        keep = listed & tree
        write_facts_list(pop, keep)
        return [], [f"pinned-facts: shrink dropped {len(listed - keep)} stale rows, {len(keep)} remain"]
    reds, lines = [], []
    for row in sorted(tree - listed):
        p, _, fact = row.partition("\t")
        reds.append(f"pinned-facts: red · {p} · unpinned fact `{fact}`: pin it on its line (an id, a path:line, "
                    "PINNED or DERIVED)")
    for row in sorted(listed - tree):
        p, _, fact = row.partition("\t")
        if p in logs:
            lines.append(f"pinned-facts: listed log · {p} · `{fact}` is in a saved prompt log, which no pin check "
                         "grades: `check pinned-facts --shrink` takes it off")
            continue
        reds.append(f"pinned-facts: red · stale row {p} · `{fact}` is no unpinned fact of the tree: "
                    "`check pinned-facts --shrink` takes it off")
    lines.append(f"pinned-facts: {len(tree)} unpinned facts, {len(listed & tree)} listed, {len(logs)} saved prompt "
                 "logs passed over")
    return reds, lines


def read_doors(pop) -> list:
    path = iu.derive_kit_file(pop["root"], DOORS)
    try:
        rows = tomllib.loads(path.read_text(encoding="utf-8")).get("door") or []
    except (OSError, tomllib.TOMLDecodeError) as exc:
        raise Refused(f"one-door: refused · the door list {path.as_posix()} does not read: {exc}") from None
    return rows


def read_record_doors(root, reds, lines) -> dict:
    """`{record kind: writer}` of the memory-tree kit's record-kind registry in the tree at `root`, read through
    that kit's `record_kinds.read_record_kinds`, the kit put on the path by `load_memory_tree_path`; each row's
    writer printed as its kind's door. An absent registry prints `unarmed` and reads as no record kind; one that
    does not parse is a red."""
    iu.load_memory_tree_path()
    import record_kinds
    kit_rel = ti.resolve_prefix_token("{prefix}/memory-tree", iu.derive_kit_prefix())
    try:
        rows = record_kinds.read_record_kinds(root, kit_rel)
    except record_kinds.RecordKindsError as exc:
        reds.append(f"one-door: red · {exc}")
        return {}
    if rows is None:
        lines.append(f"one-door: unarmed · no {kit_rel}/{RECORD_KINDS_FILE}, so no record kind's door is printed")
        return {}
    doors = {r.get("name"): r.get("writer") for r in rows if isinstance(r.get("name"), str)}
    for kind, writer in doors.items():
        lines.append(f"one-door: {kind} · door {writer or '(none)'} · the writer of {RECORD_KINDS_FILE}")
    return doors


def check_one_door(pop, opts) -> tuple:
    root, reds, lines = pop["root"], [], []
    rows = read_doors(pop)
    tracked = set(p for p in iu.run_git(root, "ls-files", "-z").split("\0") if p)
    record_doors = read_record_doors(root, reds, lines)
    kinds = {}
    for row in rows:
        kinds.setdefault(row.get("kind"), []).append(row)
    for kind in DOOR_KINDS:
        if len(kinds.get(kind, ())) != 1:
            reds.append(f"one-door: red · kind {kind} has {len(kinds.get(kind, ()))} rows in {DOORS}: one door per kind")
    for kind in sorted(set(kinds) - set(DOOR_KINDS), key=str):
        if kind in record_doors:
            reds.append(f"one-door: red · kind {kind} of {DOORS} is a record kind of {RECORD_KINDS_FILE}, whose "
                        f"writer column is its door: one door per kind, declared once")
        else:
            reds.append(f"one-door: red · kind {kind} of {DOORS} is no kind of DOOR_KINDS")
    fill = lambda s: ti.resolve_prefix_token(s, iu.derive_kit_prefix()).replace(  # noqa: E731
        "{memory_root}", pop["memory_root"])
    for row in rows:
        kind = row.get("kind")
        if row.get("pending"):
            lines.append(f"one-door: pending · {kind} · its door lands with {row['pending']}")
            continue
        writer = fill(row.get("writer") or "")
        if writer not in tracked:
            reds.append(f"one-door: red · kind {kind}'s writer {writer or '(none)'} is no tracked file")
        nodes = iu.derive_tracked(root, fill(row.get("population") or "")) if row.get("population") else []
        witness = row.get("witness") or ""
        if not witness:
            lines.append(f"one-door: unobserved · {kind} · {len(nodes)} nodes, no witness to read")
            continue
        missing = [n for n in nodes if witness not in (root / n).read_text(encoding="utf-8", errors="replace")]
        for n in missing:
            write_finding("one-door", pop, n, f"{n} · a {kind} node without its writer's witness `{witness.strip()}`",
                   reds, lines)
        lines.append(f"one-door: {kind} · {len(nodes)} nodes, {len(nodes) - len(missing)} witnessed")
    return reds, lines


def check_rationale_apart(pop, opts) -> tuple:
    reds, builds = [], pop["memory_root"] + "/builds/"
    for u in pop["units"]:
        help_ = (u.help or "").strip()
        for path, text, _ls in pop["documents"]:
            if help_ and help_ in text:
                reds.append(f"rationale-apart: red · unit {u.tag}'s help is rendered in {path}")
        if builds in (u.text or "") + (u.source or ""):
            reds.append(f"rationale-apart: red · unit {u.tag} loads a build record path ({builds})")
    for row in pop["registry"]:
        for key in ("resolved", "source"):
            if str(row.get(key, "")).startswith(builds):
                reds.append(f"rationale-apart: red · document row {row.get('tag')} names the record path "
                            f"{row[key]} in the registry")
    return reds, []


def check_one_owner(pop, opts) -> tuple:
    """Every owner a build row of the chain registry holds, read through `tag_index.read_chain_registry`, the
    one owner set the tags check grades too: never a `memory/builds/` folder nor a layer, whose registry header
    admits no layer owner (PLAY-dOrderedCharter-49 S43, S57). With no registry file every owner is unarmed."""
    root, reds = pop["root"], []
    chain = pathlib.Path(root, pop["memory_root"], ti.CHAIN_REGISTRY)
    try:
        builds = {r["slug"] for r in ti.read_chain_registry(chain)}
    except ti.TagError as exc:
        raise Refused(f"one-owner: refused · {exc}") from None
    if not chain.is_file():
        return [], [f"one-owner: unarmed · no chain registry at {pop['memory_root']}/{ti.CHAIN_REGISTRY}, so no owner "
                    f"is graded"]

    def check_names(where, owner):
        names = re.split(r"[\s,]+", owner.strip()) if isinstance(owner, str) else [str(o) for o in owner or []]
        names = [n for n in names if n]
        if len(names) != 1:
            reds.append(f"one-owner: red · {where} names {len(names)} owners ({', '.join(names) or 'none'}): one")
        elif names[0] not in builds:
            reds.append(f"one-owner: red · {where} names {names[0]}, which no build row of the chain registry holds")

    rows = 0
    for name, table in (("namespaces.toml", "namespace"), ("kinds.toml", "kind")):
        try:
            data = tomllib.loads(iu.derive_kit_file(root, name).read_text(encoding="utf-8"))
        except (OSError, tomllib.TOMLDecodeError) as exc:
            raise Refused(f"one-owner: refused · {name} does not read: {exc}") from None
        for i, row in enumerate(data.get(table) or [], 1):
            if "owner" in row:
                rows += 1
                check_names(f"{name} row {i} ({row.get('ns') or row.get('tag')})", row["owner"])
    for u in pop["units"]:
        where = f"unit {u.tag} ({u.path}:{u.line})"
        if u.origin == "repository":
            if u.owner:
                reds.append(f"one-owner: red · {where} is the repository's own and names the owner {u.owner}: none")
        elif u.owner is None:
            reds.append(f"one-owner: red · {where}, origin {u.origin}, names no owner: one")
        else:
            check_names(where, u.owner)
    return reds, [f"one-owner: {rows} registry rows, {len(pop['units'])} unit rows"]


CHECKS = {"one-subject": check_one_subject, "pinned-facts": check_pinned_facts, "one-door": check_one_door,
          "rationale-apart": check_rationale_apart, "one-owner": check_one_owner}


def run_arm(arm, pop, opts) -> int:
    if opts.explain:
        reads, unread = EXPLAIN[arm]
        frozen = ("a new fact under {}/builds/ is red as anywhere, today's held by the list" if arm == "pinned-facts"
                  else "a finding under {}/builds/ is printed, never red")
        print(f"{arm}: reads · {reads}\n{arm}: does not read · {unread}\n"
              f"{arm}: frozen · {frozen.format(pop['memory_root'])}")
    try:
        print("\n".join(derive_counts(arm, pop)))
        reds, more = CHECKS[arm](pop, opts)
    except Refused as exc:
        print(exc)
        return 2
    for line in more + reds:
        print(line)
    print(f"{arm}: {'RED' if reds else 'green'} · {len(reds)} red")
    return 1 if reds else 0


def run_check(root, arm, opts) -> int:
    listed = getattr(opts, "list", False)
    if (opts.seed or opts.shrink or listed) and arm != "pinned-facts" or opts.seed + opts.shrink + listed > 1:
        print("writing-practice: --seed, --shrink and --list are pinned-facts' alone, one at a time", file=sys.stderr)
        return 2
    files = getattr(opts, "files", None) or None
    if files and (arm != "pinned-facts" or opts.seed or opts.shrink or listed):
        print("writing-practice: files are read by `check pinned-facts <file>...` alone, with no other arm and no "
              "--seed, --shrink or --list", file=sys.stderr)
        return 2
    try:
        files = positional.resolve_named_files(root, files) if files else None
    except ti.TagError as exc:
        print(f"writing-practice: refused · {exc}", file=sys.stderr)
        return 2
    pop = read_populations(root, files)
    if listed:  # the `unpinned-facts` population's seed (TOOL-dWitnessedBar-18 S4): the arm's own measurement
        try:
            positional.print_rows(read_fact_rows(pop)[0])
        except Refused as exc:
            print(exc, file=sys.stderr)
            return 2
        return 0
    rcs = [run_arm(a, pop, opts) for a in ((arm,) if arm else LEG_ARMS)]
    return 2 if 2 in rcs else max(rcs)


# ------------------------------------------------------------------------------------------ the fixture

FX_DOORS = "".join(
    f'[[door]]\nkind = "{k}"\npopulation = "{p}"\nwriter = "{w}"\nwitness = "{x}"\n\n' for k, p, w, x in (
        ("instruction-unit", "{prefix}/*/instructions.toml", "{prefix}/playbook/instructions_edit.py", ""),
        ("work-order", "{memory_root}/orders/*.md", "{prefix}/roles/handoff.py", "<!-- gov:handoff "))
) + "".join(f'[[door]]\nkind = "{k}"\npending = "dFx"\n\n' for k in ("trailer", "act"))
#: the fixture's record-kind registry: one record kind, whose writer is its door (TOOL-dTotalRecall-18 S4)
FX_RECORD_KINDS = ('[[record-kind]]\nname = "deviation"\ntag = "record.deviation"\n'
                   'writer = "build_records.py new deviation"\n')
FX_UNITS = ('[[unit]]\ntag = "unit.fx-one"\nlevel = 3\ntype = "directive"\nscope = ["reader.every"]\n'
            'text = "MUST read the fixture first."\nowner = "dFx"\nhelp = "the fixture rationale, never loaded"\n')
FX_HELP = "the fixture rationale, never loaded"
FX_FILES = {
    ".memory-tree.conf": 'MEMORY_ROOT="memory"\n',
    "AGENTS.md": "# Charter\n\n## Rules\n\n- [fx] Read the fixture first.\n\n## Tools\n\n- none\n",
    "{prefix}/playbook/documents.toml": ('[[document]]\ntag = "doc.charter"\npath = "AGENTS.md"\nlevel = 0\n'
                                      'direction = "the fixture charter"\nsource = "AGENTS.md"\n'),
    "{prefix}/playbook/doors.toml": FX_DOORS,
    "{prefix}/playbook/namespaces.toml": '[[namespace]]\nns = "doc"\nowner = "dFx"\n',
    "{prefix}/playbook/kinds.toml": '[[kind]]\ntag = "kind.fx"\nowner = "dFx"\n',
    "{prefix}/playbook/layers.toml": '[[layer]]\ntag = "layer.instruction"\n',
    "{prefix}/playbook/instructions_edit.py": "# the fixture writer\n",
    "{prefix}/roles/handoff.py": "# the fixture writer\n",
    "{prefix}/memory-tree/build_records.py": "# the fixture writer\n",
    "{prefix}/memory-tree/" + RECORD_KINDS_FILE: FX_RECORD_KINDS,
    "{prefix}/fx/kit.toml": 'id = "fx-kit"\n',
    "{prefix}/fx/instructions.toml": FX_UNITS,
    "memory/guides/ALPHA.md": "# Alpha\n\n## Scope\n\nThe alpha guide.\n\n## Steps\n\n- read it\n",
    "memory/builds/dFx/README.md": "# dFx\n\n## Goal\n\nThe fixture build.\n",
    "memory/orders/2026-01-01-order.md": "<!-- gov:handoff role=gov-builder -->\n## Role\n",
    "memory/project/unpinned-facts.txt": "",
    "memory/project/chain.toml": '[[build]]\nslug = "dFx"\n',
}
FACT = "the bar runs 142 legs"
#: plant -> (the arm it runs, None for every arm, the files it writes over the base, or a callable of the root)
PLANTS = {
    "none": (None, {}),
    "empty-records": (None, {"memory/guides/ALPHA.md": None, "memory/builds/dFx/README.md": None,
                             "memory/orders/2026-01-01-order.md": None}),
    "duplicate-heading": ("one-subject", {"memory/guides/BETA.md": "# Beta\n\n## Scope\n\na\n\n## Scope\n\nb\n"}),
    "duplicate-heading-frozen": ("one-subject", {"memory/builds/dFx/build/x.md": "# X\n\n## Scope\n\na\n\n## Scope\n"}),
    "duplicate-tag": ("one-subject", {"{prefix}/fx/instructions.toml": FX_UNITS + "\n" + FX_UNITS.replace(
        "MUST read the fixture first.", "MUST read it twice.")}),
    "unpinned-fact": ("pinned-facts", {"memory/guides/BETA.md": f"# Beta\n\n{FACT}\n"}),
    "pinned-fact": ("pinned-facts", {"memory/guides/BETA.md": f"# Beta\n\n{FACT} (PINNED, 2026-10-23)\n"}),
    "pinned-fact-oid": ("pinned-facts", "oid"),
    "fenced-fact": ("pinned-facts", {"memory/guides/BETA.md": f"# Beta\n\n```\n{FACT}\n```\n"}),
    "facts-stale": ("pinned-facts", {"memory/project/unpinned-facts.txt": "memory/guides/ALPHA.md\t9 files\n"}),
    "facts-no-list": ("pinned-facts", {"memory/project/unpinned-facts.txt": None}),
    "facts-seed-twice": ("pinned-facts", "seed-twice"),
    "named-files": ("pinned-facts", "named"),
    "log-fact": ("pinned-facts", "log"),
    "door-unlisted": ("one-door", {"memory/orders/2026-01-02-order.md": "## Role\n\nwritten by hand\n"}),
    "door-twice": ("one-door", {"{prefix}/playbook/doors.toml": FX_DOORS + '[[door]]\nkind = "act"\npending = "dFy"\n'}),
    "door-untracked-writer": ("one-door", {"{prefix}/playbook/doors.toml": FX_DOORS.replace(
        "{prefix}/roles/handoff.py", "{prefix}/roles/absent.py")}),
    # TOOL-dTotalRecall-18 S4: a record kind's door declared a second time, here beside the registry's writer
    "door-in-registry": ("one-door", {"{prefix}/playbook/doors.toml": FX_DOORS + (
        '[[door]]\nkind = "deviation"\npopulation = "{memory_root}/builds/*/build/*-deviation-*.md"\n'
        'writer = "{prefix}/memory-tree/build_records.py"\nwitness = ""\n')}),
    "help-rendered": ("rationale-apart", {"AGENTS.md": FX_FILES["AGENTS.md"] + f"\n{FX_HELP}\n"}),
    "record-loaded": ("rationale-apart", {"{prefix}/playbook/documents.toml": FX_FILES["{prefix}/playbook/documents.toml"]
                      + '\n[[document]]\ntag = "doc.fx-record"\npath = "{memory_root}/builds/dFx/README.md"\n'
                        'level = 3\ndirection = "a record loaded"\nsource = "AGENTS.md"\nh1 = "dFx"\n'}),
    # PLAY-dOrderedCharter-49 S43: dFy is a build folder no chain registry row holds, and a layer is no owner
    "owner-faults": ("one-owner", {
        "{prefix}/playbook/namespaces.toml": ('[[namespace]]\nns = "doc"\nowner = "dFx dFy"\n\n'
                                              '[[namespace]]\nns = "fx"\nowner = "dFy"\n'),
        "{prefix}/playbook/kinds.toml": '[[kind]]\ntag = "kind.fx"\nowner = "layer.instruction"\n',
        "memory/builds/dFy/README.md": "# dFy\n\n## Goal\n\nA build folder with no chain row.\n",
        "{prefix}/fx/instructions.toml": FX_UNITS.replace('owner = "dFx"\n', ""),
        ".governance/instructions.toml": FX_UNITS.replace("unit.fx-one", "unit.fx-repo")}),
}


FX_FACTS = "memory/project/unpinned-facts.txt"
FX_REGISTRY = "{prefix}/govkit/registry.toml"


def derive_fixture_files(files) -> dict:
    """`files` with each path's `{prefix}` the tool root this install lays its kits under, and a planted facts
    list written in the ledger grammar its registration renders (TOOL-dWitnessedBar-18 S5)."""
    out = {ti.resolve_prefix_token(k, iu.derive_kit_prefix()): v for k, v in files.items()}
    if out.get(FX_FACTS):
        out[FX_FACTS] = positional.derive_fixture_list("unpinned-facts", [r for r in out[FX_FACTS].split("\n") if r])
    return out


def write_fixture(root, files) -> None:
    import gov_tag
    gov_tag.run_git(root, "init", "-q", "-b", "main")
    gov_tag.write_commit(root, derive_fixture_files({**FX_FILES, FX_REGISTRY: positional.derive_fixture_ledger(
        ["unpinned-facts"])}), "the fixture")
    if callable(files) or isinstance(files, str):
        return
    gov_tag.write_files(root, derive_fixture_files(files))
    gov_tag.run_git(root, "add", "-A")
    gov_tag.run_git(root, "commit", "-q", "--allow-empty", "-m", "the plant")


def run_plant(root, plant) -> int:
    import gov_tag
    arm, files = PLANTS[plant]
    opts = argparse.Namespace(explain=False, seed=False, shrink=False)

    def run_named(*names):
        """(the arm's exit over `names`, or over the whole tree with none, its lines), the output echoed."""
        with contextlib.redirect_stdout(io.StringIO()) as out:
            rc = run_check(root, arm, argparse.Namespace(**vars(opts), files=[root / n for n in names]))
        print(out.getvalue(), end="")
        return rc, out.getvalue().split("\n")
    if files == "oid":
        oid = gov_tag.run_git(root, "rev-parse", "HEAD").strip()
        gov_tag.write_commit(root, {"memory/guides/BETA.md": f"# Beta\n\n{FACT} at {oid}\n"}, "the plant")
    if files == "log":  # TOOL-aScopedCheck-2: one figure in a saved prompt log, the files beside it, a spec and a record
        texts = {**gov_tag.derive_handoff_files(FACT), "memory/builds/x/spec/s.md": f"{FACT}\n",
                 "memory/builds/x/build/r.md": f"{FACT}\n"}
        gov_tag.write_commit(root, texts, "the plant")
        rc, lines = run_named()
        red = sorted(ln.split(" · ")[1] for ln in lines if ln.startswith("pinned-facts: red · "))
        only = red == sorted(set(texts) - {gov_tag.LOG_PATH})
        counted = any(ln.endswith(", 1 saved prompt logs passed over") for ln in lines)
        print(f"writing-practice: plant {plant} · rc={rc}, the red files {'are' if only else 'are NOT'} the {len(texts) - 1} "
              f"beside the log, the log {'counted' if counted else 'NOT counted'} as passed over")
        return 0 if rc == 1 and only and counted else 1
    if files == "seed-twice":
        gov_tag.write_commit(root, {FX_FACTS: None,
                                    "memory/guides/BETA.md": f"# Beta\n\n{FACT}\n"}, "no list, one fact")
        print(f"writing-practice: plant {plant} · the first --seed")
        first = run_check(root, arm, argparse.Namespace(explain=False, seed=True, shrink=False))
        print(f"writing-practice: plant {plant} · the first --seed exited {first}; the second")
        return run_check(root, arm, argparse.Namespace(explain=False, seed=True, shrink=False))
    if files == "named":  # TOOL-aScopedCheck-1: a run over named files prints for them what the whole arm does
        first, second, fresh = (f"memory/guides/{n}.md" for n in ("BETA", "GAMMA", "NEW"))
        gov_tag.write_commit(root, {
            first: f"# Beta\n\n{FACT}\n", second: f"# Gamma\n\n{FACT}\n",
            FX_FACTS: positional.derive_fixture_list("unpinned-facts", [f"{p}\t9 files" for p in (first, second)])},
            "an unpinned figure and a stale row for each of two records")
        gov_tag.write_files(root, {fresh: f"# New\n\n{FACT}\n"})
        whole = [ln for ln in run_named()[1] if first in ln]
        rc1, lines = run_named(first)
        got, other = [ln for ln in lines if first in ln], sum(second in ln for ln in lines)
        print(f"writing-practice: plant {plant} · the named run: rc={rc1}, its lines "
              f"{'are' if got == whole else 'DIFFER from'} the whole arm's, {len(got)} of {len(whole)}; the second "
              f"record named in {other}")
        rc2, lines = run_named(fresh)
        read = any(ln.startswith("pinned-facts: red") and fresh in ln for ln in lines)
        print(f"writing-practice: plant {plant} · the untracked record: rc={rc2}, its figure "
              f"{'red' if read else 'NOT red'}")
        return 0 if (rc1, rc2, other, len(got)) == (1, 1, 0, 2) and got == whole and read else 1
    if arm:
        return run_check(root, arm, opts)
    pop = read_populations(root)
    rcs = [run_arm(a, pop, opts) for a in ARMS]
    print(f"writing-practice: plant {plant} · every arm exited {' '.join(map(str, rcs))}")
    return rcs[0] if len(set(rcs)) == 1 else 1


def run_fixture(plant) -> int:
    if plant not in PLANTS:
        print(f"writing-practice: no plant '{plant}': one of {', '.join(PLANTS)}", file=sys.stderr)
        return 2
    ti.load_memory_tree()
    from deviation_join import set_env_aside
    from tree_lib import GIT_ENV_LEAKS
    top = pathlib.Path(tempfile.mkdtemp(prefix="wp"))
    try:
        with set_env_aside(GIT_ENV_LEAKS):
            write_fixture(top, PLANTS[plant][1])
            return run_plant(top, plant)
    finally:
        remove_tree(top)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="writing_practice.py")
    ap.add_argument("verb", nargs="?", choices=("check",))
    ap.add_argument("arm", nargs="?", choices=ARMS)
    ap.add_argument("files", nargs="*", metavar="file", help="pinned-facts: the files to read alone")
    ap.add_argument("--explain", action="store_true")
    ap.add_argument("--seed", action="store_true")
    ap.add_argument("--shrink", action="store_true")
    ap.add_argument("--list", action="store_true", help="pinned-facts: print the facts list's seed")
    ap.add_argument("--fixture", action="store_true")
    ap.add_argument("--plant", default="none")
    ap.add_argument("--root", default=None)
    a = ap.parse_args(argv)
    if a.fixture:
        return run_fixture(a.plant)
    if a.verb != "check":
        ap.print_usage(sys.stderr)
        return 2
    root = pathlib.Path(a.root or iu.run_git(pathlib.Path.cwd(), "rev-parse", "--show-toplevel").strip())
    return run_check(root, a.arm, a)


if __name__ == "__main__":
    sys.exit(main())
