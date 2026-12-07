#!/usr/bin/env python3
"""annotations — the checks over the machine annotations of tracked text (shared interface I10).

    python annotations.py check [--only <arm>] [--base <rev>]
    python annotations.py index
    python annotations.py spans
    python annotations.py span-share --feature <name> --pattern <regex>
    python annotations.py defined-ids --json
    python annotations.py --fixture --plant <case>
    python annotations.py --selftest

THE GRAMMAR (TOOL-dLinkedLibrary-4 S2), one parser, `parse_note_line`, over the text of one comment line
with its marker stripped. Three head lines, each the prefix `gov` and a colon, then the word:

    note <tag>[,<tag>...] — <definition> → <target> [refs=<ref>[,<ref>...]]
    feature feature.<name>
    end <tag>

A tag fits the tag grammar's `TAG_RE` within `TAG_MAX_BYTES`, the `tag_re` block carried inline below;
an anchor carries the full tag `feature.<name>`, never a bare segment; a definition is at most 80
characters; a target is a tag, a repo path or a backticked command; a ref is an id or a repo path with
no space, comma or bracket, its edge-target form graded by the edge grammar's reader. A line opening no
head is no grammar line and parses to None. `scan_annotations` reads every tracked file outside
MEMORY_ROOT that one `git grep` finds holding a head word, through this kit's copy of the lexer
(`extract_code.py`): a comment line or a Python docstring line, never a string literal. `index` prints
its rows, the bytes the codebase map renders as `generated/annotations.json`; `defined-ids --json` the
ids a record under MEMORY_ROOT defines and their slugs, the drift report's population.

`check` runs each arm of ARMS from the repository holding the working directory, every finding line
opening `annotations: <arm>: `. `grammar`, `resolve` and `feature` (TOOL-dLinkedLibrary-4) each print
one finding per line, `<path>:<line> · <rule>`, then one summary, `<n> rows · <k> findings`, or
`unarmed: <why>` on an empty population, which exits 0; each reads its policy key once, a refused read
exiting 2 naming it and an absent policy kit reading the catalogue default, said on stderr. `grammar`,
under `annotations.grammar`: every refused line, a note whose comment block holds a MUST or NEVER line
and carries no `refs=`, and a calendar date in a note's block; under `required` also every comment
block a hunk touches since the base (`--base`, else the merge bar's compare base) that opens with no
note head line. `resolve`, under `annotations.resolve-scope`: every `refs=` id no record defines and
every `refs=` path git does not track; under `every-comment-ref` also every id in a comment line
whose slug some record anchors and no record defines, and every MEMORY_ROOT path such a line cites
that git does not track, over `scan_comment_lines`, every comment line of every profiled tracked file
outside MEMORY_ROOT, its summary `<n> comment line(s) over <f> file(s) · <k> findings` and `unarmed`
only where no such file has a profile; under `notes` over the notes alone, `unarmed` where none
exists (TOOL-dLinkedLibrary-44). `feature`: each anchor joined both ways with the reuse entries
(`reuse_entries.py`'s `read_reuse_entries`) through the join factory: an anchor no entry of its tag
names, an accepted entry's anchor string no line carries, a second anchor of one tag, and an anchor
in a file no lexer profile reads; a proposed entry whose anchor no line carries is listed, not red, and
its summary adds `<p> proposed awaiting an anchor`.
WHAT THESE DO NOT CHECK: a convention entry's anchors; that
a feature node has a dossier; a ref fitting the tag grammar with no slash, which the edge check
resolves, so a dangling root-level path spelled like a tag reads as a tag; a triple-quoted string
opening a line after a dict key's colon, which reads as a docstring.

THE SPAN (TOOL-dLinkedLibrary-17 S4), `derive_note_span`, over the definitions of HEAD's code record,
the playbook-render kit's `code_record.derive_code_record`, reached in process through the inline
resolver: a note or anchor heading a definition, blank and decorator lines passed over, spans that
definition; else a note runs to the first later `gov:end <its first tag>` inside the definition
enclosing it; else to that enclosing definition's end; else it has none. `spans` prints one JSON object
per unrefused note and anchor row, `path`, `line`, `word`, `tags`, `span` and `key`; no kit, or a
degraded record, exits 2 with one `refused` line. `span` (S5) pairs, per file, each note no definition
spans and each `gov:end` through `tree_lib.scan_family`: `unterminated`, `orphan`, `crossed`,
`mismatched`, and `nested` for a pair inside another, each `annotations: span: <path> · <verdict> ·
<message naming the line>`. WHAT IT DOES NOT CHECK: a second fault in a file after its first, a
note's tags after its first, and a span's body. `span-share` (S6) counts a feature's outside spans,
runs of pattern lines at most 3 apart in the tracked files outside MEMORY_ROOT a lexer profile reads
that the codebase-map kit's `gen_map.py --dossiers` does not attribute to the feature, and how many a
definition encloses: `hybrid loses`, exit 1, at 80% or more.

`markers` (TOOL-dLinkedLibrary-12): every `gov` marker
word of the tracked text outside MEMORY_ROOT, found by the playbook-render kit's `marker` extractor
(`record_extract.py`'s extract_marker, reached at call time through `record_find`), one trailing hyphen
stripped so a stem written as a prefix reads as its stem, graded both ways against the member registry
`marker-words.toml` beside this file: a word no row declares is red at its path and line, and so is a
row whose word no file carries. A row whose `reader` is `none` prints `unread` and does not red. The
registry is read by `read_marker_words`, which refuses a row missing a field, a duplicate word, a word
outside the tag grammar's `seg`, a kind outside the five, or a reader that is neither `none` nor a
tracked path. A reader under the tool root is spelled `{prefix}/<path under the tool root>` and is
resolved against this kit's own tool root, the parent of `tree_lib.kit_rel()`; a reader outside it is
spelled as its repository path. A row is owned where its `owner` is an id a tracked spec of this
repository defines (`gen_build_index.spec_ids`), read only on a run with a stale or an absent-reader
row. The adopter envelope (TOOL-dLinkedLibrary-48, -62): a well-formed `{prefix}/` reader this tree
does not track is refused on an owned row, naming its word, reader and owner, and on a row owned
outside this repository reads `not installed`, announced once and never red, its row still
registered; one whose rest is empty, absolute, or holds a backslash or an empty, `.` or `..` segment
is refused, and so is an untracked repository-path reader, whatever its owner. A registered word no
file carries is red only on an owned row; the rest print one count line of rows owned outside this
repository.

Exit: 0 green · 1 a refusal, or an `unarmed` population (no word found, no row read) · 2 the
playbook-render kit does not resolve, one `refused` line naming it.
WHAT IT DOES NOT CHECK: that a row's `reader` still reads its word, or that its `reads` line is true;
a word quoted under MEMORY_ROOT, which marks nothing; a file git calls tracked but the checkout lacks;
the install-prefix spelling of a reader, which `check-install-prefix.sh` bans, so a bare reader under
the tool root that resolves is read as valid here; that a `{prefix}/` reader read `not installed` on a
row owned outside this repository was not deleted or renamed, nor that it sits in a kit homed under
another directory; and a row whose `owner` is mistyped or names a unit with no spec here, which is
owned outside, so its stale word is counted there and its missing reader reads `not installed`.
"""
from __future__ import annotations

import dataclasses
import json
import os
import pathlib
import posixpath
import re
import subprocess
import sys
import tomllib

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import extract_code  # noqa: E402  this kit's copy of the lexer block: the comment half the scan reads
import history_store  # noqa: E402  the kit's scratch base, build_scratch_dir, for the selftest
import record_find  # noqa: E402  the one reach of the playbook-render kit, taken inside a call
import tree_lib  # noqa: E402  the conf parser, the memory root, the kit's location and the git reader


# >>> tag_re -- canonical copy: tag_re.py in the gov lib dir (byte-identical; gated)
TAG_MAX_BYTES = 64
SEG = r"[a-z0-9][a-z0-9-]*"
TAG_RE = re.compile(rf"{SEG}(?:\.{SEG})+")
# <<< tag_re


def read_tracked_paths(root) -> list:
    """Every path git tracks at `root`, repo-relative; OSError naming the git call where it fails."""
    out = tree_lib.read_git_output(str(root), ["ls-files", "-z"])
    return [p for p in out.decode("utf-8").split("\0") if p]


def read_marker_words(root, path=None, tracked=None) -> tuple:
    """`(rows, refusals, not_installed)`: the registry's well-formed `[[marker]]` rows, one line per row
    refused, naming the row and its reader as written, and the words of the rows whose well-formed
    `{prefix}/` reader this tree does not track (TOOL-dLinkedLibrary-48 S1), each still in `rows`. A
    `{prefix}/` reader whose rest is empty, absolute, or holds a backslash or an empty, `.` or `..`
    segment is refused, and so is an untracked repository-path reader. `path` is the registry,
    `marker-words.toml` beside this file by default; `tracked` the tracked paths at `root`, read from
    git where None. An unreadable registry is one refusal."""
    path = pathlib.Path(path or pathlib.Path(os.path.abspath(__file__)).with_name("marker-words.toml"))
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        return [], [f"the registry {path.name} does not read: {exc.strerror or exc}"], []
    except tomllib.TOMLDecodeError as exc:
        return [], [f"the registry {path.name} is not TOML: {exc}"], []
    if tracked is None:
        tracked = set(read_tracked_paths(root))
    tool_root = posixpath.dirname(tree_lib.kit_rel())   # `{prefix}/` stands for it
    kinds = ("marker", "pair", "waiver", "fixture", "label")
    rows, bad, seen, missing_readers = [], [], set(), []
    for n, row in enumerate(data.get("marker") or [], 1):
        if not isinstance(row, dict):
            bad.append(f"row {n} is not a table")
            continue
        missing = [f for f in ("word", "reader", "reads", "kind", "owner")
                   if not isinstance(row.get(f), str) or not row[f].strip()]
        name = f"row {n} ({row['word']})" if isinstance(row.get("word"), str) else f"row {n}"
        if missing:
            bad.append(f"{name} lacks {', '.join(missing)}")
            continue
        word, written, why = row["word"], row["reader"], []
        if not re.fullmatch(SEG, word):   # the tag grammar's `seg`, carried inline in the `tag_re` block
            why.append("its word is outside [a-z0-9][a-z0-9-]*")
        elif word in seen:
            why.append("its word has a row already")
        seen.add(word)
        if row["kind"] not in kinds:
            why.append(f"its kind {row['kind']} is none of {', '.join(kinds)}")
        absent = False
        if written.startswith("{prefix}/"):
            rest = written[len("{prefix}/"):]
            if "\\" in rest or any(s in ("", ".", "..") for s in rest.split("/")):
                why.append(f"its reader {written} is not a path under the tool root")
            elif posixpath.join(tool_root, rest) not in tracked:
                absent = True   # a kit this install lacks, or withholds: the row stays registered
        elif written != "none" and written not in tracked:
            why.append(f"its reader {written} is neither none nor a tracked path")
        if why:
            bad.append(f"{name}: {'; '.join(why)}")
        else:
            rows.append(row)
            if absent:
                missing_readers.append(word)
    return rows, bad, missing_readers


def check_marker_words(root, conf, registry=None) -> tuple:
    """The `markers` arm: `(exit, lines)`, each line opening `annotations: markers: `."""
    say = "annotations: markers: "
    try:
        _ti, rx = record_find.load_tag_index()
    except record_find.FindError as exc:
        return 2, [f"{say}refused — {exc}"]
    try:
        memroot = tree_lib.resolve_memory_root(conf)
        tracked = read_tracked_paths(root)
    except (ValueError, OSError) as exc:
        return 1, [f"{say}refused — {exc}"]
    rows, bad, absent = read_marker_words(root, registry, set(tracked))
    out = [f"{say}registry {b}" for b in bad]
    sites = {}
    for rel in tracked:
        if rel.startswith(memroot + "/"):
            continue
        try:
            data = (pathlib.Path(root) / rel).read_bytes()
        except OSError:
            continue
        if b"gov:" not in data or b"\0" in data:
            continue
        for tag, _kind, line, _end, _text in rx.extract_marker(None, rel, data.decode("utf-8", "replace")):
            word = tag.split(".", 1)[1]
            sites.setdefault(word[:-1] if word.endswith("-") else word, (rel, line))
    if not sites:
        return 1, out + [f"{say}unarmed — no marker word in the tracked text outside {memroot}/"]
    if not rows:
        return 1, out + [f"{say}unarmed — no row read from the registry"]
    declared = {r["word"]: r for r in rows}
    for word in sorted(set(sites) - set(declared)):   # one line per word, at its first site
        out.append(f"{say}unregistered gov: word {word} at {sites[word][0]}:{sites[word][1]}")
    stale = [w for w in declared if w not in sites and w not in absent]   # an absent reader is graded below
    owned = set()
    if stale or absent:   # read once, only where a row is stale or its reader absent (TOOL-dLinkedLibrary-62 S1)
        import gen_build_index   # noqa: E402  a sibling, deliberately not at import: a green run never reads it
        owned = gen_build_index.spec_ids(str(root), tracked, {**conf, "MEMORY_ROOT": memroot})
    out += [f"{say}{w} is registered and appears nowhere" for w in stale if declared[w]["owner"] in owned]
    out += [f"{say}registry {w}: its reader {declared[w]['reader']} is untracked and its owner "
            f"{declared[w]['owner']} is a unit of this repository" for w in absent if declared[w]["owner"] in owned]
    notes = [f"{say}unread — {w}: {r['reads']}" for w, r in declared.items() if r["reader"] == "none"]
    notes += [f"{say}not installed — {w}: {declared[w]['reader']}"   # a row owned outside this repository only
              for w in absent if declared[w]["owner"] not in owned]
    outside = sum(declared[w]["owner"] not in owned for w in stale)
    if outside:
        notes.append(f"{say}{outside} row(s) owned outside this repository — appears-nowhere not graded")
    if out:
        return 1, notes + out
    return 0, notes + [f"{say}OK — {len(sites)} words outside {memroot}/, each a registered row"]


# ------------------------------------------------------------------------------ the note grammar

#: a grammar line's head: the prefix, the word, then a space or the line's end
HEAD_RE = re.compile(r"gov:(note|feature|end)(?=[ \t]|$)")
#: an anchor's text in a file no lexer profile reads, the feature arm's one look at such a file
ANCHOR_TEXT_RE = re.compile(r"gov:feature[ \t]+feature\.[a-z0-9]")
DEFINITION_MAX = 80
REF_FAULT_RE = re.compile(r"[\s,\[\](){}<>]")
RULE_WORD_RE = re.compile(r"\b(?:MUST|NEVER)\b")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
#: the two policy keys, each with its values, the catalogue default first
GRAMMAR_KEY, GRAMMAR_VALUES = "annotations.grammar", ("voluntary", "required", "pushed-at-read")
SCOPE_KEY, SCOPE_VALUES = "annotations.resolve-scope", ("every-comment-ref", "notes")
#: the conf key `--base` sets, since every arm takes `(root, conf)`
BASE_KEY = "ANNOTATIONS_BASE"
#: an anchor string of a reuse entry, the prefix the feature arm grades
ANCHOR_PREFIX = "gov" + ":feature "


@dataclasses.dataclass(frozen=True)
class Note:
    """One well-formed grammar line: `word` note, feature or end, `tags` its tags (one on an anchor or an
    end line), and a note's `definition`, `target` and `refs`."""
    word: str
    tags: tuple
    definition: str = ""
    target: str = ""
    refs: tuple = ()


@dataclasses.dataclass(frozen=True)
class NoteRefused:
    """A grammar line that breaks a rule, `rule` naming it."""
    rule: str


def derive_tag_fault(tag) -> str | None:
    """Why `tag` is no tag of the tag grammar, or None."""
    if not TAG_RE.fullmatch(tag):
        return f"the tag '{tag}' is no dotted tag of [a-z0-9-] segments"
    if len(tag.encode("utf-8")) > TAG_MAX_BYTES:
        return f"the tag '{tag}' is over {TAG_MAX_BYTES} bytes"
    return None


def parse_note_line(text):
    """S2, the one parser of a grammar line: `text` one comment line, its marker stripped, read as a
    `Note`, a `NoteRefused` naming the rule it breaks, or None where it opens no head. A block comment's
    closer at the line's end is dropped first."""
    text = re.sub(r"[ \t]*(?:-->|\*/)[ \t]*$", "", text.strip())
    m = HEAD_RE.match(text)
    if not m:
        return None
    word, rest = m.group(1), text[m.end():].strip()
    if word != "note":
        if not rest or re.search(r"\s", rest):
            return NoteRefused(f"{word} takes one tag, and its line reads '{rest}'")
        if word == "feature" and not rest.startswith("feature."):
            return NoteRefused(f"the anchor '{rest}' is a bare segment: an anchor carries the full tag feature.<name>")
        fault = derive_tag_fault(rest)
        return NoteRefused(fault) if fault else Note(word, (rest,))
    tags, dash, rest = rest.partition(" — ")
    if not dash:
        return NoteRefused("no ` — ` parts the tags from the definition")
    fault = next(filter(None, map(derive_tag_fault, tags.split(","))), None)
    if fault:
        return NoteRefused(fault)
    definition, arrow, rest = rest.rpartition(" → ")
    definition, rest = definition.strip(), rest.strip()
    if not arrow:
        return NoteRefused("no ` → ` parts the definition from the target")
    if not definition:
        return NoteRefused("the definition is empty")
    if len(definition) > DEFINITION_MAX:
        return NoteRefused(f"the definition is {len(definition)} characters, over the {DEFINITION_MAX} a note admits")
    if rest.startswith("`"):
        close = rest.find("`", 1)
        if close < 0:
            return NoteRefused("the backticked target never closes")
        target, rest = rest[:close + 1], rest[close + 1:].strip()
    else:
        target, _, rest = rest.partition(" ")
        rest = rest.strip()
    if not target:
        return NoteRefused("no target follows the arrow")
    if rest and not rest.startswith("refs="):
        return NoteRefused(f"'{rest}' follows the target, where only refs= may stand")
    refs = tuple(rest[len("refs="):].split(",")) if rest else ()
    for ref in refs:
        if not ref:
            return NoteRefused("refs= holds an empty ref, a comma with no ref beside it")
        if REF_FAULT_RE.search(ref):
            return NoteRefused(f"refs= holds the ref '{ref}', and a ref holds no space, comma or bracket")
    return Note("note", tuple(tags.split(",")), definition, target, refs)


# ------------------------------------------------------------------------------ the scan and the index

def read_git_text(root, *argv, ok=(0,)) -> str:
    """A git command's stdout at `root`, the caller's GIT_ variables dropped; OSError naming the command
    on an exit outside `ok`, so `git grep`'s 1, no match, is an answer where the caller passes it."""
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    p = subprocess.run(["git", "-C", str(root), *argv], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=env, stdin=subprocess.DEVNULL)
    if p.returncode not in ok:
        said = p.stderr.strip().splitlines()
        raise OSError(f"git {' '.join(argv)} exited {p.returncode}: {said[0] if said else 'no message'}")
    return p.stdout


def read_conf(root) -> dict:
    """The `.memory-tree.conf` at `root`, parsed, or `{}` where it is absent."""
    conf, path = {}, pathlib.Path(root) / ".memory-tree.conf"
    if path.is_file():
        tree_lib.parse_conf(path.read_text(encoding="utf-8"), conf)
    return conf


def read_scan(root, rev=None, memroot=None, paths=None) -> tuple:
    """`(rows, comments, unprofiled)`: the rows of `scan_annotations`, each scanned file's comment lines
    `{path: [(line, text)]}`, and `[(path, text)]` of each candidate no lexer profile reads. The
    candidates are `paths` where given, else the files one `git grep` of the three head words finds."""
    memroot = memroot or tree_lib.resolve_memory_root(read_conf(root))
    if paths is None:
        listed = read_git_text(root, "grep", "-l", "-I", "-z", "-E", r"gov:(note|feature|end)\b",
                               *([rev] if rev else []), "--", ".", f":(exclude){memroot}/", ok=(0, 1))
        paths = sorted(p.split(":", 1)[1] if rev else p for p in listed.split("\0") if p)
    rows, comments, unprofiled = [], {}, []
    for rel in paths:
        try:
            text = (read_git_text(root, "show", f"{rev}:{rel}") if rev
                    else (pathlib.Path(root) / rel).read_bytes().decode("utf-8", "replace"))
        except OSError:
            continue
        text = text.replace("\r\n", "\n")
        key = extract_code.resolve_lex_profile(rel, text)
        if key is None:
            unprofiled.append((rel, text))
            continue
        spans = comments[rel] = extract_code.extract_comment_spans(text, key)
        numbers = {n for n, _t in spans}
        for n, said in spans:
            parsed = parse_note_line(said) if "gov:" in said else None
            if parsed is None:
                continue
            end = n
            while end + 1 in numbers:
                end += 1
            row = {"path": rel, "line": n, "word": HEAD_RE.match(said.strip()).group(1), "tags": [],
                   "definition": "", "target": "", "refs": [], "block_end": end, "rule": None}
            if isinstance(parsed, NoteRefused):
                row["rule"] = parsed.rule
            else:
                row.update(tags=list(parsed.tags), definition=parsed.definition, target=parsed.target,
                           refs=list(parsed.refs))
            rows.append(row)
    return rows, comments, unprofiled


def scan_annotations(root, rev=None) -> list:
    """S3: every grammar line of the tracked text outside MEMORY_ROOT, at `rev` or in the working tree, as
    `{path, line, word, tags, definition, target, refs, block_end, rule}`: the candidates one `git grep`
    of the three head words finds, kept where the lexer has a profile for the file, by its extension or
    its shebang, each comment line holding the prefix parsed by `parse_note_line`. `block_end` is the last
    line of the contiguous comment block the line opens; `rule` a refused line's rule, else None."""
    return read_scan(root, rev)[0]


def scan_comment_lines(root):
    """TOOL-dLinkedLibrary-44 S1: `(path, line, text)` for every comment line of every tracked file outside
    MEMORY_ROOT that the lexer profiles, by its extension or its shebang, with no `gov:` narrowing: the
    per-file read of `scan_annotations`, over every tracked path rather than its `git grep`."""
    memroot = tree_lib.resolve_memory_root(read_conf(root))
    outside = [p for p in read_tracked_paths(root) if not p.startswith(memroot + "/")]
    for rel, spans in read_scan(root, memroot=memroot, paths=outside)[1].items():
        for n, text in spans:
            yield rel, n, text


def render_annotation_index(rows) -> str:
    """S5: the annotation index, one JSON object per row sorted by path and line, `[]` where none."""
    if not rows:
        return "[]\n"
    rows = sorted(rows, key=lambda r: (r["path"], r["line"]))
    return "[\n" + ",\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n]\n"


def derive_touched_blocks(root, base) -> list:
    """S6: `{path, line, block_end, headed}` for each comment block of a profiled file outside MEMORY_ROOT
    that a hunk of `git diff base` touches, `headed` where its first line opens a note head. A hunk that
    only deletes touches the two lines beside the cut."""
    memroot = tree_lib.resolve_memory_root(read_conf(root))
    diff = read_git_text(root, "-c", "core.quotepath=false", "diff", "-U0", "--no-color", "--no-ext-diff", base,
                         "--", ".", f":(exclude){memroot}/")
    touched, path = {}, None
    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@") and path:
            m = re.match(r"@@ -\S+ \+(\d+)(?:,(\d+))? @@", line)
            if m:
                start, count = int(m.group(1)), int(m.group(2) or 1)
                touched.setdefault(path, set()).update(range(start, start + count) if count else (start, start + 1))
    blocks = []
    for rel, lines in sorted(touched.items()):
        try:
            text = (pathlib.Path(root) / rel).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        except OSError:
            continue
        key = extract_code.resolve_lex_profile(rel, text)
        firsts = {}
        for n, said in extract_code.extract_comment_spans(text, key) if key else ():
            firsts.setdefault(n, said)
        runs = []
        for n in sorted(firsts):
            if runs and n == runs[-1][1] + 1:
                runs[-1][1] = n
            else:
                runs.append([n, n])
        for first, last in runs:
            if lines & set(range(first, last + 1)):
                head = HEAD_RE.match(firsts[first])
                blocks.append({"path": rel, "line": first, "block_end": last,
                               "headed": bool(head) and head.group(1) == "note"})
    return blocks


def derive_defined_ids(root, memroot=None, tracked=None) -> dict:
    """S7: `{"ids", "slugs"}`, each sorted: every id on an anchor line of a tracked file under MEMORY_ROOT
    and every spec's own H1 id, under `grammar_for(root)`, and the slug of each, the DEFINITIONS half the
    drift report's source-citation signal reads through `defined-ids --json`. ConfError where the tree's
    conf declares no usable grammar."""
    import id_grammar   # noqa: E402  this kit's one id grammar, at the call
    g = id_grammar.grammar_for(root)
    memroot = memroot or tree_lib.resolve_memory_root(read_conf(root))
    tracked = read_tracked_paths(root) if tracked is None else tracked
    anchors = [re.compile(a.pattern, a.flags | re.M) for a in g.anchors]
    anchors.append(re.compile(r"^#\s+(" + g.ID + r")\b", re.M))
    ids, slugs = set(), set()
    for rel in sorted(tracked):
        if not rel.startswith(memroot + "/"):
            continue
        try:
            text = (pathlib.Path(root) / rel).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for anchor in anchors:
            for m in anchor.finditer(text):
                if m.group(1) not in ids:
                    ids.add(m.group(1))
                    slug = derive_id_slug(m.group(1), root)
                    if slug:
                        slugs.add(slug)
    return {"ids": sorted(ids), "slugs": sorted(slugs)}


def derive_id_slug(uid, root) -> str | None:
    """The slug of `uid` under `root`'s grammar, None for an era with none; where the parser fails other
    than by refusing the id, the first and last hyphens' middle, as the drift report reads it."""
    import id_grammar   # noqa: E402
    try:
        return id_grammar.parse_id_parts(uid, root)[1]
    except ValueError:
        return None
    except Exception:
        return uid.partition("-")[2].rpartition("-")[0] or None


# ------------------------------------------------------------------------------ the three arms

def read_arm_policy(root, key, values) -> str:
    """`key` at `root`'s landed revision, one of `values`, the first its catalogue default, which holds,
    said on stderr, where no policy kit resolves, as `reuse_entries.read_owed_policy` reads its key.
    ValueError naming the key on a refused read or a value outside `values`."""
    try:
        value = tree_lib.read_policy_value(key, root)
    except LookupError as exc:
        print(f"annotations: {key}: no policy kit resolves, so its catalogue default {values[0]} holds: {exc}",
              file=sys.stderr)
        return values[0]
    if value not in values:
        raise ValueError(f"{key} reads {value!r}, outside {' | '.join(values)}")
    return value


def check_grammar(root, conf) -> tuple:
    """S6, the `grammar` arm: `(exit, lines)`. Every refused line; a note whose block holds a MUST or NEVER
    line and carries no `refs=`; a date in a note's block. Under `required`, also each comment block a
    hunk touches since the base that opens with no note head; `pushed-at-read` reads as `voluntary`."""
    say = "annotations: grammar: "
    try:
        value = read_arm_policy(root, GRAMMAR_KEY, GRAMMAR_VALUES)
        memroot = tree_lib.resolve_memory_root(conf)
        rows, comments, _u = read_scan(root, memroot=memroot)
    except (ValueError, OSError) as exc:
        return 2, [f"{say}refused — {exc}"]
    out = []
    for r in rows:
        if r["rule"]:
            out.append(f"{say}{r['path']}:{r['line']} · {r['rule']}")
            continue
        if r["word"] != "note":
            continue
        block = [(n, said) for n, said in comments[r["path"]] if r["line"] <= n <= r["block_end"]]
        if not r["refs"] and any(RULE_WORD_RE.search(said) for _n, said in block):
            out.append(f"{say}{r['path']}:{r['line']} · its block holds a MUST or NEVER line, so the note carries refs=")
        out += [f"{say}{r['path']}:{n} · its block holds the date {d.group(0)}, which moves to the record refs= names"
                for n, said in block if (d := DATE_RE.search(said))]
    touched = []
    if value == "required":
        base, why = conf.get(BASE_KEY), ""
        if not base:
            import coverage_join   # noqa: E402  the merge bar's compare base, this kit's
            base, why = coverage_join.resolve_compare_base(root)
        if not base:
            return 2, [f"{say}refused — {GRAMMAR_KEY} is required and no compare base resolves: {why}; pass --base <rev>"]
        try:
            touched = derive_touched_blocks(root, base)
        except OSError as exc:
            return 2, [f"{say}refused — {exc}"]
        out += [f"{say}{b['path']}:{b['line']} · a comment block a hunk touches since {base[:12]} opens with no "
                "note head line" for b in touched if not b["headed"]]
    n = len(rows) + len(touched)
    if not n:
        return 0, [f"{say}unarmed: no grammar line in the tracked text outside {memroot}/"
                   + (", and no comment block touched since the base" if value == "required" else "")]
    return (1 if out else 0), out + [f"{say}{n} rows · {len(out)} findings"]


def check_resolve(root, conf) -> tuple:
    """S7, the `resolve` arm: `(exit, lines)`. Every `refs=` id no record defines and every `refs=` path git
    does not track; under `every-comment-ref`, also each id in a comment line whose slug some record
    anchors and no record defines, and each MEMORY_ROOT path such a line cites that git does not track,
    over `scan_comment_lines`' population, every profiled tracked file outside MEMORY_ROOT
    (TOOL-dLinkedLibrary-44 S2). Under `notes` the population is the notes `scan_annotations` finds. A
    ref fitting the tag grammar with no slash is a tag, the edge check's to resolve."""
    say = "annotations: resolve: "
    import id_grammar   # noqa: E402
    try:
        scope = read_arm_policy(root, SCOPE_KEY, SCOPE_VALUES)
        memroot = tree_lib.resolve_memory_root(conf)
        tracked = set(read_tracked_paths(root))
        outside = None if scope == "notes" else sorted(p for p in tracked if not p.startswith(memroot + "/"))
        rows, comments, _u = read_scan(root, memroot=memroot, paths=outside)
        defined = derive_defined_ids(root, memroot, tracked)
        g = id_grammar.grammar_for(root)
    except (ValueError, OSError, id_grammar.ConfError) as exc:
        return 2, [f"{say}refused — {exc}"]
    ids, slugs, id_whole = set(defined["ids"]), set(defined["slugs"]), re.compile(g.ID)
    known = tracked | {rel.rsplit("/", i)[0] for rel in tracked for i in range(1, rel.count("/") + 1)}
    out, seen, population = [], set(), 0

    def add_finding(rel, n, target, rule):
        if (rel, n, target) not in seen:
            seen.add((rel, n, target))
            out.append(f"{say}{rel}:{n} · {rule}")

    for r in rows:
        if r["word"] != "note" or r["rule"]:
            continue
        for ref in r["refs"]:
            population += 1
            bare = re.split(r"[@#]", ref, maxsplit=1)[0]
            if id_whole.fullmatch(bare):
                if bare not in ids:
                    add_finding(r["path"], r["line"], bare, f"refs= names {bare}, which no record defines")
            elif bare.rstrip("/") not in known and ("/" in bare or not TAG_RE.fullmatch(bare)):
                add_finding(r["path"], r["line"], bare, f"refs= names {bare}, which git does not track")
    if scope == "notes":   # TOOL-dLinkedLibrary-44 S3: unarmed only where no note exists
        if not any(r["word"] == "note" and not r["rule"] for r in rows):
            return 0, [f"{say}unarmed: no note in the tracked text outside {memroot}/"]
        return (1 if out else 0), out + [f"{say}{population} rows · {len(out)} findings"]
    if not comments:   # S3: unarmed only where no tracked file outside the memory root has a profile
        return 0, [f"{say}unarmed: no tracked file outside {memroot}/ has a lexer profile"]
    cited_path = re.compile(rf"(?<![\w./-]){re.escape(memroot)}/[\w./-]*")
    for rel, spans in comments.items():
        for n, said in spans:
            for m in g.ID_RE.finditer(said):
                if m.group(0) not in ids and derive_id_slug(m.group(0), root) in slugs:
                    add_finding(rel, n, m.group(0), f"cites {m.group(0)}, whose slug a record anchors and which no record defines")
            for m in cited_path.finditer(said):
                cited = m.group(0).rstrip(".,:;")
                if cited.rstrip("/") not in known:
                    add_finding(rel, n, cited, f"cites {cited}, which git does not track")
    lines = sum(map(len, comments.values()))
    return (1 if out else 0), out + [f"{say}{lines} comment line(s) over {len(comments)} file(s) · {len(out)} findings"]


def check_feature_anchors(root, conf) -> tuple:
    """S8, the `feature` arm: `(exit, lines)`. Each anchor row joined both ways with the reuse entries
    through `compute_coverage`: an anchor no entry whose `reuse.tag` is its tag names among its anchors,
    in any state; an accepted entry's anchor string opening the anchor head that no row of its tag
    carries; a second row for one tag; an anchor in a file no lexer profile reads. A proposed entry in
    that state is listed, `proposed <name> · anchor ... not yet in the tree`, and counted on the summary
    line, never red (TOOL-dLinkedLibrary-39). Held whatever `annotations.grammar` says. A convention
    entry's anchors are not graded."""
    say = "annotations: feature: "
    import coverage_join   # noqa: E402  the join factory, this kit's
    import reuse_entries   # noqa: E402  the reuse entries' one reader, this kit's
    try:
        memroot = tree_lib.resolve_memory_root(conf)
        rows, _c, unprofiled = read_scan(root, memroot=memroot)
        entries = [e for e in reuse_entries.read_reuse_entries(root, {**conf, "MEMORY_ROOT": memroot})
                   if not str(e["reuse"].get("tag", "")).startswith("convention.")]
    except (ValueError, OSError) as exc:
        return 2, [f"{say}refused — {exc}"]
    anchors = [r for r in rows if r["word"] == "feature" and not r["rule"]]
    loose = [(rel, n) for rel, text in unprofiled for n, line in enumerate(text.split("\n"), 1)
             if ANCHOR_TEXT_RE.search(line)]
    population = len(anchors) + len(entries) + len(loose)
    if not population:
        return 0, [f"{say}unarmed: no anchor line outside {memroot}/ and no reuse entry"]

    def derive_claims(entry, of_own_tag):
        said = [str(a)[len(ANCHOR_PREFIX):].strip() for a in entry["reuse"].get("anchors") or []
                if str(a).startswith(ANCHOR_PREFIX)]
        return tuple(t for t in said if t == entry["reuse"].get("tag")) if of_own_tag else tuple(said)

    def read_anchor_line(entry, tag):
        text = (pathlib.Path(root) / entry["path"]).read_text(encoding="utf-8", errors="replace")
        return next((n for n, ln in enumerate(text.splitlines(), 1) if ANCHOR_PREFIX + tag in ln), 1)

    out, first = [], {}
    inventory = {"feature": sorted({r["tags"][0] for r in anchors})}
    named = coverage_join.compute_coverage(inventory, {e["path"]: {"feature": derive_claims(e, True)} for e in entries}, {})
    for r in anchors:
        tag = r["tags"][0]
        if tag in first:
            out.append(f"{say}{r['path']}:{r['line']} · a second anchor of {tag}, the first at {first[tag]}")
        else:
            first[tag] = f"{r['path']}:{r['line']}"
            if tag in named.unclaimed.get("feature", ()):
                out.append(f"{say}{r['path']}:{r['line']} · the anchor {tag} is named in the anchors of no reuse "
                           f"entry whose reuse.tag is {tag}")
    live = {e["path"]: {"feature": derive_claims(e, False)} for e in entries if e["state"] in ("accepted", "proposed")}
    waiting = []   # TOOL-dLinkedLibrary-39 S1: a proposal is listed and counted, never red
    for stale in coverage_join.compute_coverage(inventory, live, {}).stale_claims.get("feature", ()):
        rel, _s, tag = stale.partition(": ")
        entry = next(e for e in entries if e["path"] == rel)
        if entry["state"] == "proposed":
            waiting.append(f"{say}{rel}:0 · proposed {entry['name']} · anchor {ANCHOR_PREFIX}{tag} not yet in the tree")
            continue
        out.append(f"{say}{rel}:{read_anchor_line(entry, tag)} · its {entry['state']} anchor {ANCHOR_PREFIX}{tag} is carried "
                   "by no line")
    out += [f"{say}{rel}:{n} · an anchor in a file no lexer profile reads" for rel, n in loose]
    return (1 if out else 0), out + waiting + [f"{say}{population} rows · {len(out)} findings · {len(waiting)} proposed "
                                               "awaiting an anchor"]


# ------------------------------------------------------------------------------ the span (TOOL-dLinkedLibrary-17)

#: S5: the pairing family, each lead carrying its space so the tag is the factory's name
SPAN_FAMILY = [("gov:note ", "gov:end ", None)]
#: S5: the factory's rule words the span arm prints as another verdict
SPAN_VERDICTS = {"unclosed": "unterminated"}
#: S6: two matching lines at most this many lines apart join one span, and the share that loses the hybrid
SPAN_GAP, SPAN_LOSES = 3, 80


def read_code_rows(root) -> dict:
    """`{path: [code_row, ...]}` of HEAD's code record, the playbook-render kit's `derive_code_record`
    reached in process through the inline resolver (section 8 F5 (a)), each row `(path, key, kind, name,
    line, end_line, hash)`. LookupError naming the kit where it does not resolve, and the record where it
    is degraded or does not derive."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        kit = resolve_kit_dir("playbook", "code_record.py", os.path.dirname(os.path.abspath(__file__)))
    except LookupError as exc:
        raise LookupError(f"a note's span reads the playbook-render kit's code record, and {exc}") from None
    if str(kit) not in sys.path:
        sys.path.append(str(kit))
    import code_record   # noqa: E402
    try:
        record = code_record.derive_code_record(str(root))
        rows = record.code_row if not record.degraded else None
    except (RuntimeError, OSError) as exc:
        raise LookupError(f"HEAD's code record does not derive: {exc}") from None
    if rows is None:
        raise LookupError(f"HEAD's code record is degraded ({record.degraded}), so no definition's extent is read")
    out = {}
    for row in rows:
        out.setdefault(row[0], []).append(row)
    return out


def derive_note_span(row, file_rows, code_rows, lines):
    """S4: `(line, end_line, key)` of one `gov:note` or `gov:feature` row with no `rule`, or None.
    `file_rows` are its file's scan rows, `code_rows` that file's `code_row` rows and `lines` its text.
    (1) The first line after `block_end` that is neither blank nor a decorator line is a definition's
    `line`: that definition. (2) A note: the first later `gov:end <its first tag>` before the `end_line`
    of the innermost definition enclosing it, key None. (3) That enclosing definition's `end_line`, its
    key. (4) None. An anchor takes case 1 alone."""
    n = row["block_end"]   # the 0-based index of the line after the block
    while n < len(lines) and (not lines[n].strip() or lines[n].lstrip().startswith("@")):
        n += 1
    heads = [c for c in code_rows if c[4] == n + 1]
    if heads:
        head = min(heads, key=lambda c: -c[5])
        return head[4], head[5], head[1]
    if row["word"] != "note":
        return None
    enclosing = [c for c in code_rows if c[4] < row["line"] <= c[5]]
    inner = max(enclosing, key=lambda c: (c[4], -c[5])) if enclosing else None
    limit = inner[5] if inner else float("inf")
    end = next((r["line"] for r in sorted(file_rows, key=lambda r: r["line"])
                if r["word"] == "end" and not r["rule"] and r["tags"][:1] == row["tags"][:1]
                and row["line"] < r["line"] < limit), None)
    if end is not None:
        return row["line"], end, None
    return (row["line"], inner[5], inner[1]) if inner else None


def read_file_lines(root, rel) -> list:
    """The working-tree text of `rel` at `root`, LF-folded and split, `[]` where it does not read."""
    try:
        return (pathlib.Path(root) / rel).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n").split("\n")
    except OSError:
        return []


def read_span_rows(root, rows=None) -> list:
    """S4's `spans` rows: one per `scan_annotations` row whose word is `note` or `feature` and whose `rule`
    is none, `{path, line, word, tags, span, key}`, `span` `[line, end_line]` or None. HEAD's code record is
    read only where such a row exists; LookupError as `read_code_rows` raises it."""
    rows = scan_annotations(root) if rows is None else rows
    picked = [r for r in rows if r["word"] in ("note", "feature") and not r["rule"]]
    code = read_code_rows(root) if picked else {}
    by_path, out = {}, []
    for r in rows:
        by_path.setdefault(r["path"], []).append(r)
    for r in picked:
        span = derive_note_span(r, by_path[r["path"]], code.get(r["path"], []), read_file_lines(root, r["path"]))
        out.append({"path": r["path"], "line": r["line"], "word": r["word"], "tags": r["tags"],
                    "span": list(span[:2]) if span else None, "key": span[2] if span else None})
    return out


def check_note_spans(root, conf) -> tuple:
    """S5, the `span` arm: `(exit, lines)`. Its population is each unrefused `gov:note` no definition spans
    (S4's cases 2 and 4) and each unrefused `gov:end` row. Per file, the pairing text holds the file's line
    count of empty lines, each population note's line reading `gov:note <first tag>` and each end line
    `gov:end <tag>`, read by `tree_lib.scan_family`: its RegionError is the file's refusal, `unclosed`
    printed `unterminated`, and a span it returns at depth 2 or more is refused as `nested`.
    WHAT IT DOES NOT CHECK: a second fault in a file after its first, since the walk raises at the first;
    a note's tags after its first; a span's body, which no reader takes."""
    say = "annotations: span: "
    try:
        memroot = tree_lib.resolve_memory_root(conf)
        rows = [r for r in read_scan(root, memroot=memroot)[0] if not r["rule"]]
        spans = read_span_rows(root, rows) if any(r["word"] == "note" for r in rows) else []
    except (ValueError, OSError, LookupError) as exc:
        return 2, [f"{say}refused — {exc}"]
    keyed = {(s["path"], s["line"]): s for s in spans}
    population = [r for r in rows if r["word"] == "end" or (r["word"] == "note" and keyed[(r["path"], r["line"])]["key"] is None)]
    if not population:
        return 0, [f"{say}unarmed: no gov:end line and no note outside a definition"]
    out, by_path = [], {}
    for r in population:
        by_path.setdefault(r["path"], []).append(r)
    for rel, held in sorted(by_path.items()):
        text = [""] * max(len(read_file_lines(root, rel)), max(r["line"] for r in held))
        for r in held:
            text[r["line"] - 1] = f"gov:{r['word']} {r['tags'][0]}"
        try:
            walked = tree_lib.scan_family("\n".join(text), SPAN_FAMILY)
        except tree_lib.RegionError as exc:
            out.append(f"{say}{rel} · {SPAN_VERDICTS.get(exc.rule, exc.rule)} · {exc}")
            continue
        out += [f"{say}{rel} · nested · line {s.open + 1}: 'gov:note {s.name}' opens inside another note's span and "
                f"closes at line {s.close + 1}, a pair inside another" for s in walked if s.depth >= 2]
    return (1 if out else 0), out + [f"{say}{len(population)} rows · {len(out)} findings"]


def derive_span_share(root, feature, pattern) -> tuple:
    """S6: `(spans, inside)` of `feature`'s outside spans: the tracked files outside MEMORY_ROOT a lexer
    profile reads, whose text matches `pattern` and which `gen_map.py --dossiers` does not list in the
    feature's `paths`; a span a run of matching lines, two at most SPAN_GAP lines apart joining one run;
    inside where one `code_row`'s `line` to `end_line` encloses it. LookupError naming the codebase-map kit,
    the verb, the feature or the record where one does not read."""
    from backlog import resolve_kit_dir   # noqa: E402
    try:
        kit = resolve_kit_dir("codebase-map", "gen_map.py", os.path.dirname(os.path.abspath(__file__)))
    except LookupError as exc:
        raise LookupError(f"span-share reads the codebase-map kit's gen_map.py --dossiers, and {exc}") from None
    p = subprocess.run([sys.executable, str(kit / "gen_map.py"), "--dossiers"], cwd=str(root), capture_output=True,
                       stdin=subprocess.DEVNULL, env={**os.environ, "CODEBASE_MAP_ROOT": str(root)})
    said = p.stdout.decode("utf-8", "replace")
    if p.returncode != 0:
        why = p.stderr.decode("utf-8", "replace").strip().splitlines()
        raise LookupError(f"gen_map.py --dossiers exited {p.returncode}: {why[-1] if why else 'no message'}")
    mine = next((d for d in map(json.loads, said.splitlines()) if d["feature"] == feature), None)
    if mine is None:
        raise LookupError(f"gen_map.py --dossiers prints no dossier of the feature {feature}")
    match, attributed = re.compile(pattern), set(mine["paths"])
    memroot = tree_lib.resolve_memory_root(read_conf(root))
    found = {}
    for rel in read_tracked_paths(root):
        if rel in attributed or rel.startswith(memroot + "/"):
            continue
        lines = read_file_lines(root, rel)
        if not any(match.search(ln) for ln in lines) or extract_code.resolve_lex_profile(rel, "\n".join(lines)) is None:
            continue
        runs = []
        for n, ln in enumerate(lines, 1):
            if match.search(ln):
                if runs and n - runs[-1][1] <= SPAN_GAP:
                    runs[-1][1] = n
                else:
                    runs.append([n, n])
        found[rel] = runs
    if not found:
        return 0, 0
    code = read_code_rows(root)
    spans = [(rel, a, b) for rel, runs in found.items() for a, b in runs]
    inside = sum(any(c[4] <= a and b <= c[5] for c in code.get(rel, ())) for rel, a, b in spans)
    return len(spans), inside


def print_span_share(root, feature, pattern) -> int:
    """`span-share`: the one verdict line, exit 0 `hybrid holds`, 1 `hybrid loses` at SPAN_LOSES% or more,
    2 with a `refused` line where a reader does not read or no span is found."""
    try:
        n, k = derive_span_share(root, feature, pattern)
    except (LookupError, re.error, ValueError, OSError) as exc:
        print(f"annotations: span-share: refused — {exc}")
        return 2
    if not n:
        print(f"annotations: span-share: refused — no tracked file outside the memory root matches {pattern} "
              f"outside the feature {feature}, so there is no share to measure")
        return 2
    share = k * 100 // n
    loses = share >= SPAN_LOSES
    print(f"span-share · feature {feature} · {n} spans · {k} inside a derivable definition ({share}%) · gap {SPAN_GAP} · "
          f"hybrid {'loses' if loses else 'holds'}")
    return 1 if loses else 0


ARMS = {"markers": check_marker_words, "grammar": check_grammar, "resolve": check_resolve,
        "feature": check_feature_anchors, "span": check_note_spans}


def build_scratch_tree(base, name, files) -> str:
    """A scratch repository `base/name` holding `files` (`{rel: text}`), every file added to its index."""
    root = pathlib.Path(base) / name
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))
    tree_lib.read_git_output(str(root), ["init", "-q"])
    tree_lib.read_git_output(str(root), ["add", "-A"])
    return str(root)


def run_selftest() -> int:
    """The arm over scratch trees: a planted unregistered word, a registered word no file carries, a
    malformed row each way, an untracked reader in each spelling, a `{prefix}/` reader climbing out of
    the tool root, a stale row owned here and one owned outside, a `{prefix}/` reader gone from a row
    owned here (`reader-gone`) and from one owned outside (`reader-gone-elsewhere`), an adopter holding
    this kit alone with and without a planted word, a word quoted under the memory root, and an empty
    population, each case beside the clean tree it breaks. The clean tree's reader is spelled
    `{prefix}/`, so a reader read unresolved on a row owned outside this repository prints
    `not installed`. A wanted line opening `!` holds where no printed line holds the rest. The plants
    are composed here, so this file carries none."""
    mark, reg = "gov" + ":", "marker-words.toml"
    row = ('[[marker]]\nword = "{0}"\nreader = "{1}"\nreads = "a probe"\nkind = "{2}"\n'
           'owner = "TOOL-dLinkedLibrary-12"\n')
    tool_root = posixpath.dirname(tree_lib.kit_rel())
    reader, spelled = posixpath.join(tool_root, "probe/reader.sh"), "{prefix}/probe/reader.sh"
    quote, plant = "memory/rec.md", "src/planted.py"
    clean = {reader: f"# {mark}alpha-word\n", quote: f"quotes {mark}planted-word\n",
             reg: row.format("alpha-word", spelled, "marker")}
    # TOOL-dLinkedLibrary-48 S5: an owned stale row needs a scratch spec defining its owner, and the
    # adopter holding memory-tree alone reads the shipped registry over a stub at its one reader.
    owner = "TOOL-dLinkedLibrary-12"
    stale = row.format("alpha-word", spelled, "marker") + row.format("never-written", "none", "marker")
    spec, spec_text = "memory/builds/dLinkedLibrary/spec/s.md", f"# {owner} — a scratch spec\n"
    families, outside = {"FAMILIES": "tooling:TOOL"}, "row(s) owned outside this repository"
    shipped = pathlib.Path(os.path.abspath(__file__)).with_name(reg).read_text(encoding="utf-8")
    adopter = {reg: shipped, reader: "nothing\n", "src/kit.sh": f"# {mark}kit\n",
               posixpath.join(tree_lib.kit_rel(), "check-memory-hygiene.test.sh"): "# a stub\n"}
    grammar_words = (f"x = 1\n# {mark}note layer.memory — a note → layer.memory\n# {mark}feature feature.alpha\n"
                     f"# {mark}end layer.memory\n")
    cases = [  # (name, files over `clean`, conf, exit, the line or lines the check must print)
        ("clean", {}, {}, 0, "markers: OK"),
        ("bare-reader", {reg: row.format("alpha-word", reader, "marker")}, {}, 0, "markers: OK"),
        ("quoted-word-counted", {}, {"MEMORY_ROOT": "records"}, 1,
         f"unregistered gov: word planted-word at {quote}:{1}"),   # joined at run time: no path:line here
        ("planted-word", {plant: f"x = 1\n# {mark}planted-word\n"}, {}, 1,
         f"unregistered gov: word planted-word at {plant}:{2}"),
        ("stem", {"src/stem.sh": f"sed '/{mark}alpha-word-/d'\n"}, {}, 0, "markers: OK"),
        ("never-written", {reg: stale, spec: spec_text}, families, 1,
         "never-written is registered and appears nowhere"),
        ("never-written-elsewhere", {reg: stale.replace(owner, "TOOL-dLinkedLibrary-48"), spec: spec_text},
         families, 0, outside),
        ("untracked-bare-reader", {reg: row.format("alpha-word", "src/gone.sh", "marker")},
         {}, 1, "row 1 (alpha-word): its reader src/gone.sh is neither none nor a tracked path"),
        ("untracked-prefix-reader", {reg: row.format("alpha-word", "{prefix}/probe/gone.sh", "marker")},
         {}, 0, "not installed — alpha-word: {prefix}/probe/gone.sh"),
        ("escaping-prefix-reader", {reg: row.format("alpha-word", "{prefix}/probe/../../src/x.sh", "marker")},
         {}, 1, "row 1 (alpha-word): its reader {prefix}/probe/../../src/x.sh is not a path under the tool root"),
        ("reader-gone", {reg: row.format("alpha-word", "{prefix}/probe/gone.sh", "marker"), spec: spec_text},
         families, 1, ("registry alpha-word: its reader {prefix}/probe/gone.sh is untracked and its owner "
                       f"{owner} is a unit of this repository", "!not installed — alpha-word")),
        ("reader-gone-elsewhere", {reg: row.format("alpha-word", "{prefix}/probe/gone.sh", "marker")
                                   .replace(owner, "TOOL-dLinkedLibrary-48"), spec: spec_text},
         families, 0, "not installed — alpha-word: {prefix}/probe/gone.sh"),
        ("adopter-memory-tree-only", adopter, {}, 0, ("not installed — fixed-verifiers:", outside)),
        ("adopter-planted-word", {**adopter, plant: f"x = 1\n# {mark}planted-word\n"}, {}, 1,
         f"unregistered gov: word planted-word at {plant}:{2}"),
        ("other-kind", {reg: row.format("alpha-word", spelled, "other")},
         {}, 1, "row 1 (alpha-word): its kind other is none of"),
        ("duplicate", {reg: row.format("alpha-word", spelled, "marker") + row.format("alpha-word", "none", "marker")},
         {}, 1, "row 2 (alpha-word): its word has a row already"),
        ("missing-field", {reg: '[[marker]]\nword = "alpha-word"\nreader = "none"\n'},
         {}, 1, "row 1 (alpha-word) lacks reads, kind, owner"),
        ("unarmed", {reader: "nothing\n"}, {}, 1, "markers: unarmed — no marker word"),
        # TOOL-dLinkedLibrary-4 AC14: the three grammar words planted over the shipped registry, then its
        # `end` row deleted
        ("grammar-words", {**adopter, plant: grammar_words}, {}, 0, "!unregistered gov: word"),
        ("grammar-words-no-end", {**adopter, plant: grammar_words, reg: re.sub(
            r'\[\[marker\]\]\nword = "end"\n(?:[^\[\n][^\n]*\n)*\n?', "", shipped)}, {}, 1,
         "unregistered gov: word end"),
    ]
    failed = []
    with history_store.build_scratch_dir(prefix="annotations-") as base:
        for name, over, conf, want_code, want in cases:
            root = build_scratch_tree(base, name, {**clean, **over})
            code, lines = check_marker_words(root, conf, pathlib.Path(root) / reg)
            if not check_wants(code, lines, want_code, want):
                failed.append(f"annotations: selftest: {name}: exit {code}, wanted {want_code} and `{want}`: {lines}")
        plants = derive_plants()
        for plant, variants in plants.items():
            for (label, code, lines), variant in zip(run_plant(base, plant), variants):
                if not check_wants(code, lines, variant[5], variant[6]):
                    failed.append(f"annotations: selftest: {plant} · {label}: exit {code}, wanted {variant[5]} and "
                                  f"`{variant[6]}`: {lines}")
    count = len(cases) + sum(map(len, plants.values()))
    print("\n".join(failed) or f"annotations: selftest: OK — {count} cases")
    return 1 if failed else 0


def check_wants(code, lines, want_code, want) -> bool:
    """Whether a case's `(code, lines)` holds its wanted exit and each wanted line; a want opening `!`
    holds where no line has the rest."""
    wants = want if isinstance(want, tuple) else (want,)
    return code == want_code and all((not any(w[1:] in ln for ln in lines)) if w.startswith("!")
                                     else any(w in ln for ln in lines) for w in wants)


#: the plants' conf and the one spec they share, which defines TOOL-dAlpha-1 and so anchors the slug dAlpha
FX_CONF = 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n'
FX_SPEC = "memory/builds/dAlpha/spec/2026-01-01-spec-TOOL-dAlpha-1.md"


def derive_map_files(feature) -> dict | None:
    """The codebase-map tree the share plant plants at the default map root: a foundation and one dossier of
    `feature` claiming and globbing nothing, each `[claims]` table holding exactly the inventory ids the
    repository holding this kit claims in its own `FOUNDATION.md`, since only an adopter's extractors name
    them. None where that foundation does not read."""
    try:
        host = pathlib.Path(read_git_text(os.path.dirname(os.path.abspath(__file__)), "rev-parse", "--show-toplevel").strip())
        conf = {"MAP_ROOT": "memory/map"}
        if (host / ".codebase-map.conf").is_file():
            tree_lib.parse_conf((host / ".codebase-map.conf").read_text(encoding="utf-8"), conf)
        text = (host / conf["MAP_ROOT"] / "FOUNDATION.md").read_text(encoding="utf-8").replace("\r\n", "\n")
        ids = list(tomllib.loads(re.search(r"^```toml[ \t]*$(.*?)^```", text, re.M | re.S).group(1))["claims"])
    except (OSError, AttributeError, KeyError, tomllib.TOMLDecodeError):
        return None

    def render_dossier(name):
        claims = "".join(f"{i} = []\n" for i in ids)
        return (f'# {name}\n\n```toml\nfeature = "{name}"\ntitle = "the {name} fixture"\nstatus = "shipped"\n'
                f'streams = ["fixture"]\ndecisions = []\n\n[claims]\n{claims}\n[paths]\nglobs = []\n```\n')
    return {"memory/map/FOUNDATION.md": render_dossier("foundation"),
            f"memory/map/features/{feature}.md": render_dossier(feature)}


def derive_plants() -> dict:
    """The plants of TOOL-dLinkedLibrary-4's section 6, each `[(variant, files, policy, then, arm, exit,
    wants)]`: `policy` a `(key, value)` planted in `.governance/policy.toml` or None, `then` files a second
    commit writes over the first, the base `required` grades against, and `arm` an ARMS name or `scan`.
    Composed here, so this file carries no grammar line."""
    g = "gov" + ":"

    def render_note(tags, definition="a fixture note", refs=""):
        return f"# {g}note {tags} — {definition} → layer.memory" + (f" refs={refs}" if refs else "")

    grammar = "\n".join([
        f"# {g}note Bad_Tag — a bad tag → layer.memory", "x = 1",
        f"# {g}note layer.memory — no arrow here layer.memory", "x = 2",
        render_note("layer.memory", "d" * 81), "x = 3",
        f"# {g}feature alpha", "x = 4",
        render_note("layer.memory"), "# callers MUST hold the lock", "x = 5",
        render_note("layer.memory"), "# measured on 2026-01-02", "x = 6",
        render_note("layer.memory,practice.land", refs="TOOL-dAlpha-1"), "# callers MUST hold the lock", "x = 7",
        f"# {g}feature feature.alpha", "x = 8",
        f"# {g}end layer.memory", ""])
    site = "{}:{}".format
    bad = (tuple(site("src/g.py", n) + " ·" for n in (1, 3, 5, 7, 9, 13))
           + tuple("!" + site("src/g.py", n) + " ·" for n in (15, 16, 18, 20, 12)))
    scan = (f'"""A module.\n\n{g}note layer.memory — a docstring note → layer.memory\n"""\n'
            f"{render_note('layer.memory', 'a comment note')}\n"
            f'TEXT = "{render_note("layer.memory", "inside a string")}"\n')
    shebang = f"#!/usr/bin/env bash\n{render_note('layer.memory', 'a shebang note')}\necho ok\n"
    block, edited = "x = 1\n# a plain block\n# its second line\n", "x = 1\n# a plain block, edited\n# its second line\n"
    scope = f"{render_note('layer.memory')}\nx = 1\n# see TOOL-dAlpha-7 and TOOL-zFix-3\n"

    def build_part(tag, anchors, name="x"):
        return (f'[[unit]]\ntag = "unit.reuse.{name}"\nlevel = 3\ntype = "directive"\ntext = "MUST reuse it"\n\n'
                f'[unit.reuse]\ntag = "{tag}"\nanchors = {json.dumps(anchors)}\n')

    anchor, entry = f"# {g}feature feature.alpha\n", build_part("feature.alpha", [f"{g}feature feature.alpha"])
    features = "memory/map/features/"
    # TOOL-dLinkedLibrary-39 AC1, AC2: one part `alpha.1` with no anchor row, proposed then accepted
    import reuse_entries   # noqa: E402  the proposal record's one writer, this kit's
    part = build_part("feature.alpha", [f"{g}feature feature.alpha"], "alpha.1")
    proposal = "memory/builds/dAlpha/build/2026-01-01-build-TOOL-dAlpha-1-reuse-proposal-alpha-1.md"
    proposed = reuse_entries.render_proposal_record("TOOL-dAlpha-1", "alpha.1", features + "alpha.1.reuse.toml", part,
                                                    "true")
    # TOOL-dLinkedLibrary-17 S7: the span plants, each printing its spans (`spans`, the verb run in the plant's
    # repository) or the span arm's verdict, and the share plant over a planted map
    alpha, beta = f"# {g}note feature.alpha — a fixture span → layer.memory", f"# {g}note feature.beta — an inner span → layer.memory"
    end_a, end_b = f"# {g}end feature.alpha", f"# {g}end feature.beta"
    pair = "\n".join([alpha, "x = 1", end_a, ""])
    spanned = {
        "span-definition": "\n".join(["x = 1", alpha, "", "@staticmethod", "def alpha():", "    return 1", "", "y = 2", ""]),
        "span-inside": "\n".join(["def outer():", "    x = 1", "    " + alpha.lstrip(), "    y = 2", "    return x + y", ""]),
        "span-end": "\n".join([alpha, "x = 1", "y = 2", end_a, ""]),
    }
    verdict = {
        "span-unterminated": ("\n".join([alpha, "x = 1", ""]), "unterminated · line 1:"),
        "span-orphan": ("\n".join(["x = 1", end_a, ""]), "orphan · line 2:"),
        "span-mismatched": ("\n".join([alpha, "x = 1", end_b, ""]), "mismatched · line 3:"),
        "span-nested": ("\n".join([alpha, "x = 1", beta, "y = 2", end_b, end_a, ""]), "nested · line 3:"),
        "span-crossed": ("\n".join([alpha, "x = 1", beta, "y = 2", end_a, end_b, ""]), "crossed · line 5:"),
    }
    shared = "\n".join(["def alpha_one():", '    return "alpha_lib"', "", "", "def alpha_two():",
                        '    x = "alpha_lib"', "    return x", ""])
    planted_map = derive_map_files("alpha")
    loses = ((1, "hybrid loses"), (0, "· 2 inside a derivable definition (66%) · gap 3 · hybrid holds")) if planted_map \
        else ((2, "span-share: refused"), (2, "span-share: refused"))
    span_plants = {
        "span-definition": [("decorated", {"src/s.py": spanned["span-definition"]}, None, None, "spans", 0,
                             ("line 2 · note · span [5, 6] · key src/s.py::alpha",))],
        "span-inside": [("enclosed", {"src/s.py": spanned["span-inside"]}, None, None, "spans", 0,
                         ("line 3 · note · span [3, 5] · key src/s.py::outer",))],
        "span-end": [("to-end", {"src/s.py": spanned["span-end"]}, None, None, "spans", 0,
                      ("line 1 · note · span [1, 4] · key None",)),
                     ("paired", {"src/s.py": spanned["span-end"]}, None, None, "span", 0, "span: 2 rows · 0 findings")],
        **{name: [("refused", {"src/s.py": text}, None, None, "span", 1, f"span: src/s.py · {want}")]
           for name, (text, want) in verdict.items()},
        "span-refused": [("span", {"src/s.py": pair + f"y = 2\n# {g}end\n"}, None, None, "span", 0,
                          "span: 2 rows · 0 findings"),
                         ("grammar", {"src/s.py": pair + f"y = 2\n# {g}end\n"}, None, None, "grammar", 1,
                          site("src/s.py", 5) + " · end takes one tag")],
        "span-none": [("none", {"src/a.py": "x = 1\n"}, None, None, "span", 0, "span: unarmed:")],
        "span-share-loses": [("loses", {"src/a.py": shared, **(planted_map or {})}, None, None, "span-share", *loses[0]),
                             ("holds", {"src/a.py": shared, "src/b.py": 'NAME = "alpha_lib"\n', **(planted_map or {})},
                              None, None, "span-share", *loses[1])],
    }
    return {
        **span_plants,
        "note-grammar": [("bad-lines", {"src/g.py": grammar}, None, None, "grammar", 1, bad)],
        "scan-sources": [("three-sources", {"src/s.py": scan, "bin/tool": shebang}, None, None, "scan", 0,
                          (site("src/s.py", 3) + " · note", site("src/s.py", 5) + " · note", "bin/tool:2 · note",
                           "!" + site("src/s.py", 6)))],
        "grammar-values": [
            (value, {"src/b.py": block}, (GRAMMAR_KEY, value), {"src/b.py": edited}, "grammar", code, want)
            for value, code, want in (("voluntary", 0, "grammar: unarmed"), ("pushed-at-read", 0, "grammar: unarmed"),
                                      ("required", 1, site("src/b.py", 2) + " · a comment block a hunk touches"))],
        "refs-dangling-id": [
            ("dangling", {"src/a.py": render_note("layer.memory", refs="TOOL-dAlpha-2") + "\n"}, None, None, "resolve", 1,
             site("src/a.py", 1) + " · refs= names TOOL-dAlpha-2, which no record defines"),
            ("defined", {"src/a.py": render_note("layer.memory", refs="TOOL-dAlpha-1") + "\n"}, None, None, "resolve", 0,
             "· 0 findings")],
        "refs-dangling-path": [
            ("dangling", {"src/a.py": render_note("layer.memory", refs="memory/nope.md") + "\n"}, None, None, "resolve", 1,
             site("src/a.py", 1) + " · refs= names memory/nope.md, which git does not track"),
            ("defined", {"src/a.py": render_note("layer.memory", refs=FX_SPEC) + "\n"}, None, None, "resolve", 0,
             "· 0 findings")],
        "scope-values": [   # a note exists under `notes`, so a count prints (TOOL-dLinkedLibrary-44 S3)
            ("notes", {"src/a.py": scope}, (SCOPE_KEY, "notes"), None, "resolve", 0, ("resolve: 0 rows · 0 findings", "!TOOL-")),
            ("every-comment-ref", {"src/a.py": scope}, None, None, "resolve", 1,
             (site("src/a.py", 3) + " · cites TOOL-dAlpha-7", "!TOOL-zFix-3"))],
        # TOOL-dLinkedLibrary-44 AC1, AC2: no `gov:` line anywhere, one plain comment citing an undefined id
        "comment-ref-no-note": [
            ("every-comment-ref", {"src/a.py": "x = 1\n# see TOOL-dAlpha-7\n"}, None, None, "resolve", 1,
             (site("src/a.py", 2) + " · cites TOOL-dAlpha-7", "1 comment line(s) over 2 file(s) · 1 findings")),
            ("notes", {"src/a.py": "x = 1\n# see TOOL-dAlpha-7\n"}, (SCOPE_KEY, "notes"), None, "resolve", 0,
             ("resolve: unarmed:", "!TOOL-"))],
        "feature-no-entry": [("no-entry", {"src/a.py": anchor}, None, None, "feature", 1,
                              site("src/a.py", 1)
                              + " · the anchor feature.alpha is named in the anchors of no reuse entry")],
        "entry-no-anchor": [("no-anchor", {features + "alpha.reuse.toml": entry}, None, None, "feature", 1,
                             f"{features}alpha.reuse.toml:")],
        "feature-twice": [("twice", {"src/a.py": anchor, "src/b.py": anchor, features + "alpha.reuse.toml": entry},
                           None, None, "feature", 1, site("src/b.py", 1) + " · a second anchor of feature.alpha")],
        "feature-no-pack": [("no-pack", {"notes.txt": anchor.lstrip("# "), features + "alpha.reuse.toml": entry},
                             None, None, "feature", 1, "notes.txt:1 · an anchor in a file no lexer profile reads")],
        "feature-joined": [("joined", {"src/a.py": anchor, features + "alpha.1.reuse.toml": entry,
                                       features + "alpha.2.reuse.toml": entry,
                                       "memory/map/conventions/one-reader.reuse.toml":
                                           build_part("convention.one-reader", ["src/a.py"])},
                            None, None, "feature", 0, "feature: 3 rows · 0 findings")],
        "proposed-unanchored": [("proposed", {proposal: proposed}, None, None, "feature", 0,
                                 (site(proposal, 0) + f" · proposed alpha.1 · anchor {g}feature feature.alpha not yet in the tree",
                                  "· 0 findings · 1 proposed awaiting an anchor"))],
        "accepted-unanchored": [("accepted", {features + "alpha.1.reuse.toml": part}, None, None, "feature", 1,
                                 (f"{features}alpha.1.reuse.toml:", "its accepted anchor",
                                  "· 1 findings · 0 proposed awaiting an anchor"))],
    }


def write_scratch_commit(root, message) -> str:
    """Every change at the scratch repository `root` committed, hooks skipped; the new HEAD's sha."""
    read_git_text(root, "add", "-A")
    read_git_text(root, "-c", "user.name=annotations", "-c", "user.email=annotations@fixture.invalid",
                  "-c", "commit.gpgsign=false", "commit", "-q", "--no-verify", "-m", message)
    return read_git_text(root, "rev-parse", "HEAD").strip()


def run_plant(base, plant) -> list:
    """`[(variant, exit, lines)]`: each variant of `plant` over its own scratch repository under `base`,
    built by `build_scratch_tree` with the shared conf and spec, its policy file planted, then committed,
    since `read_policy_value` reads the landed revision; a `then` commit after it, the first its base."""
    out = []
    for label, files, policy, then, arm, _code, _want in derive_plants()[plant]:
        planted = {".memory-tree.conf": FX_CONF, FX_SPEC: "# TOOL-dAlpha-1 — a fixture unit\n", **files}
        if policy:
            planted[".governance/policy.toml"] = f'{policy[0]} = "{policy[1]}"\n'
        root = build_scratch_tree(base, f"{plant}-{label}", planted)
        first = write_scratch_commit(root, "the plant")
        for rel, text in (then or {}).items():
            (pathlib.Path(root) / rel).write_bytes(text.encode("utf-8"))
        if then:
            write_scratch_commit(root, "the plant, touched")
        if arm == "scan":
            code, lines = 0, [f"annotations: scan: {r['path']}:{r['line']} · {r['word']}" for r in scan_annotations(root)]
        elif arm in ("spans", "span-share"):   # the verb itself, run in the plant's repository (AC7)
            argv = ["spans"] if arm == "spans" else ["span-share", "--feature", "alpha", "--pattern", "alpha_lib"]
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            p = subprocess.run([sys.executable, os.path.abspath(__file__), *argv], cwd=root, capture_output=True,
                               text=True, encoding="utf-8", errors="replace", env=env, stdin=subprocess.DEVNULL)
            lines = p.stdout.splitlines() + p.stderr.splitlines()
            if arm == "spans" and p.returncode == 0:
                lines = [f"annotations: spans: {r['path']} · line {r['line']} · {r['word']} · span {r['span']} · key {r['key']}"
                         for r in map(json.loads, lines)]
            code = p.returncode
        else:
            code, lines = ARMS[arm](root, {**read_conf(root), BASE_KEY: first})
        out.append((label, code, lines))
    return out


def run_fixture(plant) -> int:
    """`--fixture --plant <case>`: each variant of one plant, its exit and its lines; the highest exit."""
    with history_store.build_scratch_dir(prefix="annotations-") as base:
        results = run_plant(base, plant)
    for label, code, lines in results:
        print(f"annotations: fixture: {plant} · {label} · exit {code}")
        print("\n".join(lines))
    return max(code for _l, code, _x in results)


def write_stdout_bytes(text) -> None:
    """`text` to stdout as UTF-8 bytes with LF endings, so a printed index is the rendered file's bytes."""
    sys.stdout.flush()
    sys.stdout.buffer.write(text.encode("utf-8"))
    sys.stdout.buffer.flush()


def main(argv) -> int:
    if argv == ["--selftest"]:
        return run_selftest()
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"] and argv[2] in derive_plants():
        return run_fixture(argv[2])
    verb, rest, only, base = (argv[0] if argv else ""), argv[1:], None, None
    ok = ((verb in ("index", "spans") and not rest) or (verb == "defined-ids" and rest == ["--json"])
          or verb == "check" or (verb == "span-share" and len(rest) == 4 and rest[0::2] == ["--feature", "--pattern"]))
    while verb == "check" and rest and ok:
        if len(rest) >= 2 and rest[0] == "--only" and rest[1] in ARMS:
            only, rest = rest[1], rest[2:]
        elif len(rest) >= 2 and rest[0] == "--base":
            base, rest = rest[1], rest[2:]
        else:
            ok = False
    if not ok:
        print(f"usage: annotations.py check [--only {'|'.join(ARMS)}] [--base <rev>] | index | spans"
              " | span-share --feature <name> --pattern <regex> | defined-ids --json"
              f" | --fixture --plant {'|'.join(derive_plants())} | --selftest", file=sys.stderr)
        return 2
    try:
        root = tree_lib.read_git_output(os.getcwd(), ["rev-parse", "--show-toplevel"]).decode("utf-8").strip()
    except OSError as exc:
        print(f"annotations: refused — no repository holds {os.getcwd()}: {exc}")
        return 2
    if verb == "span-share":
        return print_span_share(root, rest[1], rest[3])
    if verb == "spans":
        try:
            rows = read_span_rows(root)
        except (LookupError, ValueError, OSError) as exc:
            print(f"annotations: spans: refused — {exc}")
            return 2
        write_stdout_bytes("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows))
        return 0
    conf = read_conf(root)
    if verb in ("index", "defined-ids"):
        import id_grammar   # noqa: E402
        try:
            write_stdout_bytes(render_annotation_index(scan_annotations(root)) if verb == "index"
                               else json.dumps(derive_defined_ids(root)) + "\n")
        except (OSError, ValueError, id_grammar.ConfError) as exc:
            print(f"annotations: {verb}: refused — {exc}", file=sys.stderr)
            return 2
        return 0
    if base:
        conf[BASE_KEY] = base
    code = 0
    for name, arm in ARMS.items():
        if only in (None, name):
            arm_code, lines = arm(root, conf)
            print("\n".join(lines))
            code = max(code, arm_code)
    return code


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
