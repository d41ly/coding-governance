#!/usr/bin/env python3
"""annotations — the checks over the machine annotations of tracked text (shared interface I10).

    python annotations.py check [--only <arm>[,<arm>]...] [--base <rev>]
    python annotations.py check --only resolve|budget --measure
    python annotations.py lookup (--tag <tag> | --path <path>)... [--json]
    python annotations.py index
    python annotations.py spans
    python annotations.py span-share --feature <name> --pattern <regex>
    python annotations.py --fixture --plant <case>
    python annotations.py --selftest

Each verb and arm is described in `help/annotations.md` and in its function's own docstring."""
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

# >>> kit_stamp_re -- canonical copy: kit_stamp_re.py in the gov lib dir (byte-identical; gated)
KIT_STAMP_RES = (re.compile(r"gov:kit [A-Za-z0-9_.-]+@"), re.compile(r"\bKIT_[A-Z0-9_]+_VERSION\s*="))
# <<< kit_stamp_re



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
#: the budget's two caps, PINNED by the Budget bullet of the systems round's `[design-annotations]` section
#: (TOOL-dLinkedLibrary-11 S1): a touched comment block's lines, and a note head line's UTF-8 bytes
BLOCK_MAX_LINES = 12
BANNER_RE = re.compile(r"([^\w\s])\1*")   # a banner line, one punctuation character repeated (TOOL-dLinkedLibrary-52 S24)
HEAD_MAX_BYTES = 160
REF_FAULT_RE = re.compile(r"[\s,\[\](){}<>]")
RULE_WORD_RE = re.compile(r"\b(?:MUST|NEVER)\b")
DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
#: the three policy keys, each with its values, the catalogue default first
#: one name per line, so the policy kit's reader scan binds each key to the call that reads it
GRAMMAR_KEY = "annotations.grammar"
GRAMMAR_VALUES = ("voluntary", "required", "pushed-at-read")
SCOPE_KEY = "annotations.resolve-scope"
SCOPE_VALUES = ("every-comment-ref", "notes")
LOOKUP_KEY = "annotations.lookup"
LOOKUP_VALUES = ("query-and-map", "query", "map-index")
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
        ends = {n: last for first, last in derive_comment_blocks(spans) for n in range(first, last + 1)}
        for n, said in spans:
            parsed = parse_note_line(said) if "gov:" in said else None
            if parsed is None:
                continue
            row = {"path": rel, "line": n, "word": HEAD_RE.match(said.strip()).group(1), "tags": [],
                   "definition": "", "target": "", "refs": [], "block_end": ends[n], "rule": None}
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


def read_map_root(top) -> str:
    """The codebase map's root under `top`: `.codebase-map.conf`'s MAP_ROOT, `memory/map` where unset."""
    conf, path = {"MAP_ROOT": "memory/map"}, pathlib.Path(top) / ".codebase-map.conf"
    if path.is_file():
        tree_lib.parse_conf(path.read_text(encoding="utf-8"), conf)
    return conf["MAP_ROOT"]


def lookup_annotations(root, value, tags=(), paths=()) -> tuple:
    """TOOL-dLinkedLibrary-7 S2: `(rows, installed)`, the rows matching a `tags` member or lying at or under
    a `paths` member, each with `source` `query`, `map` or `both`, sorted by path and line. `value` is
    `annotations.lookup`'s: `query` the marker query alone, fresh from the working tree; `map-index` the
    map's `generated/annotations.json` alone; `query-and-map` their union keyed by path and line.
    `installed` False where that index file is absent, and then the marker query answers every value."""
    def check_match(r):   # `.`, the toplevel, holds every row (TOOL-dLinkedLibrary-52 S50)
        return (any(t in r["tags"] for t in tags)
                or any(p == "." or r["path"] == p or r["path"].startswith(p.rstrip("/") + "/") for p in paths))

    index = pathlib.Path(root) / read_map_root(root) / "generated" / "annotations.json"
    installed = index.is_file()
    got = {}
    if not tags and not paths:
        return [], installed
    if value != "map-index" or not installed:
        got = {(r["path"], r["line"]): {**r, "source": "query"} for r in scan_annotations(root) if check_match(r)}
    if value != "query" and installed:
        for r in json.loads(index.read_text(encoding="utf-8")):
            if check_match(r):
                key = (r["path"], r["line"])
                got[key] = {**got[key], "source": "both"} if key in got else {**r, "source": "map"}
    return [got[k] for k in sorted(got)], installed


SHELL_READS_ABSENT = "shell reads — runlog not installed"


def read_command_paths(root, command) -> list:
    """S51 of TOOL-dLinkedLibrary-52: the paths the shell `command` reads, from the runlog kit's `runlog.py
    read-paths`, run as a process found by the kit's inline resolver, each word resolved against the working
    directory and kept, repo-relative, where it exists under `root`, the toplevel itself `.`. None where no
    runlog kit resolves; OSError where its verb fails."""
    from backlog import resolve_kit_dir   # noqa: E402  the kit's inline copy of the sibling resolver
    try:
        kit = resolve_kit_dir("runlog", "runlog.py", os.path.dirname(os.path.abspath(__file__)))
    except LookupError:
        return None
    p = subprocess.run([sys.executable, str(pathlib.Path(kit) / "runlog.py"), "read-paths"], input=command,
                       capture_output=True, text=True, encoding="utf-8", errors="replace")
    if p.returncode != 0:
        said = p.stderr.strip().splitlines()
        raise OSError(f"runlog.py read-paths exited {p.returncode}: {said[-1] if said else 'no message'}")
    top, out = os.path.realpath(root), []
    for word in p.stdout.splitlines():
        at = os.path.realpath(os.path.join(os.getcwd(), word))
        rel = tree_lib.derive_rel_path(at, top)
        outside = os.path.isabs(rel) or rel.split("/")[0] == ".."
        if not outside and os.path.exists(at) and rel not in out:
            out.append(rel)
    return out


def render_lookup_row(r) -> str:
    """One lookup row as text: `<path> · line <line> · <tags> · <definition> → <target>[ · refs <refs>] · <source>`."""
    refs = f" · refs {','.join(r['refs'])}" if r["refs"] else ""
    return (f"{r['path']} · line {r['line']} · {','.join(r['tags'])} · {r['definition']} → {r['target']}{refs}"
            f" · {r['source']}")


def derive_touched_blocks(root, base) -> list:
    """S6: `{path, line, block_end, headed}` for each comment block of a profiled file outside MEMORY_ROOT
    that a hunk of `git diff base` touches, `headed` where its first line opens a note head. A hunk touches
    a block where it adds or rewrites one of its comment lines, a `+` line no KIT_STAMP_RES shape matches,
    or only cuts, between two lines of the block (TOOL-dLinkedLibrary-107 S1)."""
    memroot = tree_lib.resolve_memory_root(read_conf(root))
    diff = read_git_text(root, "-c", "core.quotepath=false", "diff", "-U0", "--no-color", "--no-ext-diff", base,
                         "--", ".", f":(exclude){memroot}/")
    added, cuts, path, at = {}, {}, None, 0
    for line in diff.splitlines():
        if line.startswith("+++ "):
            path = line[6:] if line.startswith("+++ b/") else None
        elif line.startswith("@@") and path:
            m = re.match(r"@@ -\S+ \+(\d+)(?:,(\d+))? @@", line)
            if m:
                at, count = int(m.group(1)), int(m.group(2) or 1)
                if not count:
                    cuts.setdefault(path, set()).add(at)
        elif line.startswith("+") and path:
            if not any(p.search(line[1:]) for p in KIT_STAMP_RES):
                added.setdefault(path, set()).add(at)
            at += 1
    blocks = []
    for rel in sorted(set(added) | set(cuts)):
        lines, cut = added.get(rel, set()), cuts.get(rel, set())
        try:
            text = (pathlib.Path(root) / rel).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        except OSError:
            continue
        key = extract_code.resolve_lex_profile(rel, text)
        firsts = {}
        for n, said in extract_code.extract_comment_spans(text, key) if key else ():
            firsts.setdefault(n, said)
        for first, last in derive_comment_blocks(list(firsts.items())):
            if lines & set(range(first, last + 1)) or any(first <= c < last for c in cut):
                head = HEAD_RE.match(firsts[first])
                blocks.append({"path": rel, "line": first, "block_end": last,
                               "headed": bool(head) and head.group(1) == "note"})
    return blocks


def derive_comment_blocks(spans) -> list:
    """TOOL-dLinkedLibrary-11 S2: `[(first, last)]`, the runs of consecutive line numbers in
    `extract_comment_spans`' output `spans`, in line order, a line yielded twice counted once."""
    runs = []
    for n in sorted({n for n, _t in spans}):
        if runs and n == runs[-1][1] + 1:
            runs[-1][1] = n
        else:
            runs.append([n, n])
    return [(first, last) for first, last in runs]


def derive_block_anchor(texts, at) -> str:
    """TOOL-dLinkedLibrary-11 S2: the key of block `at` of one file, `texts` its blocks' first comment
    lines in file order: `derive_pin_hash` of `texts[at]`, then `#<n>` where an earlier block's first line
    hashes the same, `<n>` its ordinal counted from 2. It holds no line number, so a moved block keeps it."""
    import design_lib   # noqa: E402  the one pin normaliser, this kit's
    pin = design_lib.derive_pin_hash(texts[at])
    n = 1 + sum(design_lib.derive_pin_hash(t) == pin for t in texts[:at])
    return pin if n == 1 else f"{pin}#{n}"


def derive_long_blocks(root) -> dict:
    """TOOL-dLinkedLibrary-11 S3: `{(path, anchor): lines}` for every comment block of `scan_comment_lines`
    longer than BLOCK_MAX_LINES, touched or not, keyed by `derive_block_anchor`: the `untouched-long-blocks`
    population the `budget` arm compares and its `--measure` prints. A block's anchor line is its first
    comment line holding text, no KIT_STAMP_RES shape and no banner, else its first (TOOL-dLinkedLibrary-107 S3,
    TOOL-dLinkedLibrary-52 S24), so a version mint or a banner inserted above re-keys no row and no row keys
    to the empty line's hash. A banner is a line of one repeated punctuation character, `BANNER_RE`."""
    by_path, out = {}, {}
    for rel, n, text in scan_comment_lines(root):
        by_path.setdefault(rel, {}).setdefault(n, text)
    for rel, firsts in by_path.items():
        blocks = derive_comment_blocks(list(firsts.items()))
        texts = [next((firsts[n] for n in range(first, last + 1)
                       if firsts[n].strip() and not BANNER_RE.fullmatch(firsts[n].strip())
                       and not any(p.search(firsts[n]) for p in KIT_STAMP_RES)), firsts[first])
                 for first, last in blocks]
        for at, (first, last) in enumerate(blocks):
            if last - first + 1 > BLOCK_MAX_LINES:
                out[(rel, derive_block_anchor(texts, at))] = last - first + 1
    return out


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


def resolve_arm_base(root, conf) -> tuple:
    """`(base, why)` an arm grading a change compares against (TOOL-dLinkedLibrary-11 S1): the conf's
    ANNOTATIONS_BASE, which `--base` sets, else the merge bar's compare base, `resolve_compare_base`;
    `base` None where neither resolves, `why` saying why."""
    if conf.get(BASE_KEY):
        return conf[BASE_KEY], ""
    import coverage_join   # noqa: E402  the merge bar's compare base, this kit's
    return coverage_join.resolve_compare_base(root)


def check_ledger_rows(root, population, measured, say) -> tuple:
    """TOOL-dLinkedLibrary-11 S4: `(refusal, held, lines)` of `measured`, `{key: count}`, against the home
    of the `[[ledger]]` table registering `population`, through `compare_counts` under shrink-only.
    `held` the measured keys whose row holds their count; `lines` one red line per compare finding, in
    the wording of the ratchet's both-ways leg, and, where an absent or unarmed home declares no row,
    one naming the seed command; `refusal` the one line where a registration is refused or a row
    malformed, else None. A population no table registers holds no key and prints nothing."""
    import legacy_ledger as LL   # noqa: E402  the ledger factory, this kit's copy
    try:
        reg = next((r for r in LL.read_registrations(root) if r.population == population), None)
        state = LL.read_home_state(pathlib.Path(root, reg.home)) if reg else "absent"
        declared, bad = LL.read_ledger(root, reg) if state == "armed" else ({}, [])
    except (ValueError, OSError, UnicodeDecodeError) as exc:
        return f"{say}refused — {population}: {exc}", set(), []
    if bad:
        return f"{say}refused — {population} · {reg.home} {LL.render_malformed(bad[0])}", set(), []
    if reg is None:
        return None, set(), []
    found = LL.compare_counts(measured, {k: r[0] for k, r in declared.items()}, "shrink-only")
    lines = [f"{say}{population} · {name} · {chr(9).join(key)} · measured {have}, declared {want}"
             for name, key, have, want in found]
    if found and state != "armed":
        try:
            kit = pathlib.Path(os.path.relpath(os.path.dirname(os.path.abspath(__file__)), root)).as_posix()
        except ValueError:   # another drive on Windows
            kit = pathlib.Path(os.path.dirname(os.path.abspath(__file__))).as_posix()
        lines.append(f"{say}{population} · its home {reg.home} is {state}, so it declares no row: seed it with "
                     f"`python {kit}/legacy_ledger.py seed --population {population}`")
    return None, set(measured) - {key for _n, key, _h, _w in found}, lines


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
        base, why = resolve_arm_base(root, conf)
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


def derive_resolve_sites(root, conf, scope) -> tuple:
    """TOOL-dLinkedLibrary-11 S3: `(findings, sites, said)`, the `resolve` arm's population under `scope`:
    `findings` one `(path, line, target, rule)` per finding, deduplicated per line and target; `sites`
    `{(path, target): count}`, its count the distinct comment lines in the path citing the target, the
    `annotation-resolve-legacy` population; `said` the summary's count text, or None where the
    population is unarmed. ValueError, OSError or the id grammar's ConfError where a read is refused. The
    defined ids are `corpus_ids.walk`'s `defs`, as `gotchas.py#load_defined_ids` reads them, and an id a
    comment line cites in the `missing:` form is no citation (TOOL-dLinkedLibrary-52 S21)."""
    import corpus_ids   # noqa: E402  the one defined-id walk, this kit's
    import id_grammar   # noqa: E402
    memroot = tree_lib.resolve_memory_root(conf)
    tracked = set(read_tracked_paths(root))
    outside = None if scope == "notes" else sorted(p for p in tracked if not p.startswith(memroot + "/"))
    rows, comments, _u = read_scan(root, memroot=memroot, paths=outside)
    try:
        ids = set(corpus_ids.walk(str(root), corpus_ids.load_conf(str(root)))["defs"])
    except corpus_ids.Problem as exc:
        raise ValueError(str(exc)) from None
    g = id_grammar.grammar_for(root)
    slugs, id_whole = {s for i in ids if (s := derive_id_slug(i, root))}, re.compile(g.ID)
    known = tracked | {rel.rsplit("/", i)[0] for rel in tracked for i in range(1, rel.count("/") + 1)}
    out, seen, population, sites = [], set(), 0, {}

    def add_finding(rel, n, target, rule):
        if (rel, n, target) not in seen:
            seen.add((rel, n, target))
            out.append((rel, n, target, rule))
            sites[(rel, target)] = sites.get((rel, target), 0) + 1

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
            return [], {}, None
        return out, sites, f"{population} rows"
    if not comments:   # S3: unarmed only where no tracked file outside the memory root has a profile
        return [], {}, None
    cited_path = re.compile(rf"(?<![\w./-]){re.escape(memroot)}/[\w./-]*")
    for rel, spans in comments.items():
        for n, said in spans:
            _marked, said = tree_lib.scan_missing_citations(said, g.ID_RE)
            for m in g.ID_RE.finditer(said):
                if m.group(0) not in ids and derive_id_slug(m.group(0), root) in slugs:
                    add_finding(rel, n, m.group(0), f"cites {m.group(0)}, whose slug a record anchors and which no record defines")
            for m in cited_path.finditer(said):
                cited = m.group(0).rstrip(".,:;")
                if cited.rstrip("/") not in known:
                    add_finding(rel, n, cited, f"cites {cited}, which git does not track")
    lines = sum(map(len, comments.values()))
    return out, sites, f"{lines} comment line(s) over {len(comments)} file(s)"


def check_resolve(root, conf) -> tuple:
    """S7, the `resolve` arm: `(exit, lines)`. Every `refs=` id no record defines and every `refs=` path git
    does not track; under `every-comment-ref`, also each id in a comment line whose slug some record
    anchors and no record defines, and each MEMORY_ROOT path such a line cites that git does not track,
    over `scan_comment_lines`' population, every profiled tracked file outside MEMORY_ROOT
    (TOOL-dLinkedLibrary-44 S2). Under `notes` the population is the notes `scan_annotations` finds. A
    ref fitting the tag grammar with no slash is a tag, the edge check's to resolve. Under
    `every-comment-ref` the sites of `derive_resolve_sites` are compared with `annotation-resolve-legacy`
    through `check_ledger_rows` (TOOL-dLinkedLibrary-11 S4): a finding whose site a row holds prints
    `legacy` and is not red; under `notes` the legacy is not graded."""
    say = "annotations: resolve: "
    import id_grammar   # noqa: E402
    try:
        scope = read_arm_policy(root, SCOPE_KEY, SCOPE_VALUES)
        memroot = tree_lib.resolve_memory_root(conf)
        findings, sites, said = derive_resolve_sites(root, conf, scope)
    except (ValueError, OSError, id_grammar.ConfError) as exc:
        return 2, [f"{say}refused — {exc}"]
    if scope == "notes":
        lead = [f"{say}annotation-resolve-legacy · not graded under notes"]
        if said is None:
            return 0, lead + [f"{say}unarmed: no note in the tracked text outside {memroot}/"]
        out = [f"{say}{rel}:{n} · {rule}" for rel, n, _t, rule in findings]
        return (1 if out else 0), lead + out + [f"{say}{said} · {len(out)} findings"]
    if said is None:
        return 0, [f"{say}unarmed: no tracked file outside {memroot}/ has a lexer profile"]
    refusal, held, red = check_ledger_rows(root, "annotation-resolve-legacy", sites, say)
    if refusal:
        return 2, [refusal]
    legacy = [f"{say}{rel}:{n} · legacy · {rule}" for rel, n, target, rule in findings if (rel, target) in held]
    out = [f"{say}{rel}:{n} · {rule}" for rel, n, target, rule in findings if (rel, target) not in held] + red
    return (1 if out else 0), legacy + out + [f"{say}{said} · {len(out)} findings · {len(legacy)} legacy"]


def check_block_budget(root, conf) -> tuple:
    """TOOL-dLinkedLibrary-11 S1, the `budget` arm: `(exit, lines)`. Each comment block a hunk touches since
    the base, `resolve_arm_base`'s, longer than BLOCK_MAX_LINES lines is red, naming its line count, and
    each note head line longer than HEAD_MAX_BYTES UTF-8 bytes, naming its byte count, touched or not.
    Every block over the cap, touched or not, `derive_long_blocks`, is compared with
    `untouched-long-blocks` through `check_ledger_rows` (S4): a block a row holds prints `legacy` and is
    not red, and the cap grades a touched block whether or not it is a row. No base refuses, exit 2."""
    say = "annotations: budget: "
    base, why = resolve_arm_base(root, conf)
    if not base:
        return 2, [f"{say}refused — no compare base resolves: {why}; pass --base <rev>"]
    try:
        memroot = tree_lib.resolve_memory_root(conf)
        touched = derive_touched_blocks(root, base)
        rows, comments, _u = read_scan(root, memroot=memroot)
        long = derive_long_blocks(root)
    except (ValueError, OSError) as exc:
        return 2, [f"{say}refused — {exc}"]
    out = [f"{say}{b['path']}:{b['line']} · a comment block a hunk touches since {base[:12]} is {n} lines, over the "
           f"{BLOCK_MAX_LINES} a block admits" for b in touched if (n := b["block_end"] - b["line"] + 1) > BLOCK_MAX_LINES]
    for r in rows:
        said = next((t for n, t in comments[r["path"]] if n == r["line"] and "gov:" in t), "") if r["word"] == "note" else ""
        if len(said.encode("utf-8")) > HEAD_MAX_BYTES:
            out.append(f"{say}{r['path']}:{r['line']} · a note head line is {len(said.encode('utf-8'))} bytes, over the "
                       f"{HEAD_MAX_BYTES} a head line admits")
    refusal, held, red = check_ledger_rows(root, "untouched-long-blocks", long, say)
    if refusal:
        return 2, [refusal]
    legacy = [f"{say}{rel} · legacy · block {anchor} · {long[(rel, anchor)]} lines" for rel, anchor in sorted(held)]
    out += red
    return (1 if out else 0), legacy + out + [f"{say}{len(touched)} touched blocks · {len(long)} long blocks · "
                                              f"{len(out)} findings · {len(legacy)} legacy"]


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

    def derive_claims(entry):   # the entry's anchors naming its own `reuse.tag`
        said = [str(a)[len(ANCHOR_PREFIX):].strip() for a in entry["reuse"].get("anchors") or []
                if str(a).startswith(ANCHOR_PREFIX)]
        return tuple(t for t in said if t == entry["reuse"].get("tag"))

    def read_anchor_line(entry, tag):
        text = (pathlib.Path(root) / entry["path"]).read_text(encoding="utf-8", errors="replace")
        return next((n for n, ln in enumerate(text.splitlines(), 1) if ANCHOR_PREFIX + tag in ln), 1)

    out, first = [], {}
    inventory = {"feature": sorted({r["tags"][0] for r in anchors})}
    named = coverage_join.compute_coverage(inventory, {e["path"]: {"feature": derive_claims(e)} for e in entries}, {})
    for r in anchors:
        tag = r["tags"][0]
        if tag in first:
            out.append(f"{say}{r['path']}:{r['line']} · a second anchor of {tag}, the first at {first[tag]}")
        else:
            first[tag] = f"{r['path']}:{r['line']}"
            if tag in named.unclaimed.get("feature", ()):
                out.append(f"{say}{r['path']}:{r['line']} · the anchor {tag} is named in the anchors of no reuse "
                           f"entry whose reuse.tag is {tag}")
    waiting = []   # TOOL-dLinkedLibrary-39 S1: a proposal is listed and counted, never red
    for entry, tag in derive_unanchored(root, conf, anchors, entries):
        rel = entry["path"]
        if entry["state"] == "proposed":
            waiting.append(f"{say}{rel}:0 · proposed {entry['name']} · anchor {ANCHOR_PREFIX}{tag} not yet in the tree")
            continue
        out.append(f"{say}{rel}:{read_anchor_line(entry, tag)} · its {entry['state']} anchor {ANCHOR_PREFIX}{tag} is carried "
                   "by no line")
    out += [f"{say}{rel}:{n} · an anchor in a file no lexer profile reads" for rel, n in loose]
    return (1 if out else 0), out + waiting + [f"{say}{population} rows · {len(out)} findings · {len(waiting)} proposed "
                                               "awaiting an anchor"]


def derive_unanchored(root, conf, anchors=None, entries=None) -> list:
    """`[(entry, tag)]`, each accepted or proposed reuse entry whose `gov:feature` anchor of `tag` no scanned
    line carries (TOOL-dLinkedLibrary-64 S2): the one answer `check_feature_anchors` lists and reds by, and
    `reuse_entries.py accept` refuses by. `anchors` and `entries`, the feature rows and the non-convention
    entries a caller already read, skip the scan; else one scan of the tree's anchors. ValueError or OSError
    where the scan or the entries do not read."""
    import coverage_join   # noqa: E402  the join factory, this kit's
    if anchors is None or entries is None:
        import reuse_entries   # noqa: E402  the reuse entries' one reader, this kit's
        memroot = tree_lib.resolve_memory_root(conf)
        rows, _c, _u = read_scan(root, memroot=memroot)
        anchors = [r for r in rows if r["word"] == "feature" and not r["rule"]]
        entries = [e for e in reuse_entries.read_reuse_entries(root, {**conf, "MEMORY_ROOT": memroot})
                   if not str(e["reuse"].get("tag", "")).startswith("convention.")]
    inventory = {"feature": sorted({r["tags"][0] for r in anchors})}
    live = {e["path"]: {"feature": tuple(str(a)[len(ANCHOR_PREFIX):].strip() for a in e["reuse"].get("anchors") or []
                                         if str(a).startswith(ANCHOR_PREFIX))}
            for e in entries if e["state"] in ("accepted", "proposed")}
    out = []
    for stale in coverage_join.compute_coverage(inventory, live, {}).stale_claims.get("feature", ()):
        rel, _s, tag = stale.partition(": ")
        out.append((next(e for e in entries if e["path"] == rel), tag))
    return out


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
        "feature": check_feature_anchors, "span": check_note_spans, "budget": check_block_budget}


def build_scratch_tree(base, name, files) -> str:
    """A scratch repository `base/name` holding `files` (`{rel: text}`), every file added to its index."""
    root = pathlib.Path(base) / name
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(text.encode("utf-8"))
    tree_lib.read_git_output(str(root), ["init", "-q", "-b", "main"])   # never the machine's init.defaultBranch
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
            # FOREIGN_PREFIX_PROBE (TOOL-aRepatriatedFork-52 S1): the case above ran the subject, and a probe stops here.
            if os.environ.get("FOREIGN_PREFIX_PROBE") == "1":
                print("foreign-prefix-probe: stopped after 1 arm")
                print("\n".join(failed) or "annotations: selftest: OK — 1 cases")
                return 1 if failed else 0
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
        text = (host / read_map_root(host) / "FOUNDATION.md").read_text(encoding="utf-8").replace("\r\n", "\n")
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
    commit writes over the first, a None text deleting its file, the base `required` and `budget` grade
    against, and `arm` an ARMS name, `scan`, or `carry`, the budget arm once the renames are carried.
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
    # TOOL-dLinkedLibrary-11 S7: the budget and legacy plants, each tree holding the shipped `kit.toml`'s two
    # tables and the homes its case seeds, a row stamped as the seed stamps it
    import design_lib   # noqa: E402  the one pin normaliser, which keys a block
    import legacy_ledger as LL   # noqa: E402  the header a home opens with
    try:
        shipped = tomllib.loads(pathlib.Path(os.path.abspath(__file__)).with_name("kit.toml").read_text(encoding="utf-8"))
    except (OSError, tomllib.TOMLDecodeError):
        shipped = {}
    tables = [t for t in shipped.get("ledger", []) if t.get("population") in ("annotation-resolve-legacy",
                                                                                 "untouched-long-blocks")]

    def render_ledgers(cites=(), blocks=()):
        files = {"kit.toml": "".join("[[ledger]]\n" + "".join(f"{k} = {json.dumps(v)}\n" for k, v in t.items()) + "\n"
                                     for t in tables)}
        for t in tables:
            reg = LL.Registration(t["population"], (), t["key"], tuple(t["fields"]), t["drain"], t["direction"],
                                  t["home"], t["leg"])
            rows = cites if reg.population == "annotation-resolve-legacy" else blocks
            files[reg.home] = LL.render_header(reg) + "\n" + "".join(
                "\t".join([*key, str(n), "abcdef12", "seeded"]) + "\n" for key, n in rows)
        return files

    def render_block(n, at=2, edited=False):
        lines = ["# the block opens"] + [f"# its line {i}" + (", edited" if edited and i == 3 else "") for i in range(2, n + 1)]
        return "x = 1\n" * (at - 1) + "\n".join(lines) + "\ny = 2\n"

    def render_head(size):
        said = f"{g}note layer.memory — a long head → layer.memory refs="
        return f"# {said}{'x' * (size - len(said.encode('utf-8')))}\nx = 1\n"

    def render_header(version=None, code=True, edited=False):   # TOOL-dLinkedLibrary-107 S4: a header at line 1
        stamp = [f'KIT_ALPHA_VERSION = "{version}"  # {g}kit alpha@{version}', "#"] if version else []
        lines = stamp + ["# the header opens"]
        while len(lines) <= BLOCK_MAX_LINES:   # the fourth line reads `row` where edited
            lines.append(f"# its {'row' if edited and len(lines) == 3 else 'line'} {len(lines) + 1}")
        return "\n".join(lines) + ("\nx = 1" if code else "") + "\ny = 2\n"

    pin, blocked = design_lib.derive_pin_hash("the block opens"), "a comment block a hunk touches"
    held = (((("src/b.py", pin), BLOCK_MAX_LINES + 1),))
    header = ((("src/k.py", design_lib.derive_pin_hash("the header opens")), BLOCK_MAX_LINES + 1),)
    cite, cited = "x = 1\n# see TOOL-dAlpha-7\n", ((("src/a.py", "TOOL-dAlpha-7"), 1),)
    twice = render_block(BLOCK_MAX_LINES + 1) + render_block(BLOCK_MAX_LINES + 1)
    renamed = {"src/b.py": None, "src/c.py": render_block(BLOCK_MAX_LINES + 1)}
    budget_plants = {
        "budget-touched": [
            ("over", {"src/b.py": render_block(BLOCK_MAX_LINES + 1), **render_ledgers()}, None,
             {"src/b.py": render_block(BLOCK_MAX_LINES + 1, edited=True)}, "budget", 1,
             (site("src/b.py", 2) + f" · {blocked}", f"is {BLOCK_MAX_LINES + 1} lines", "undeclared site")),
            ("at-cap", {"src/b.py": render_block(BLOCK_MAX_LINES), **render_ledgers()}, None,
             {"src/b.py": render_block(BLOCK_MAX_LINES, edited=True)}, "budget", 0, ("· 0 findings", "!" + blocked)),
            ("header-mint", {"src/k.py": render_header("1.0"), **render_ledgers(blocks=header)}, None,
             {"src/k.py": render_header("1.1")}, "budget", 0,
             ("· 0 findings", f"src/k.py · legacy · block {header[0][0][1]} · {BLOCK_MAX_LINES + 1} lines", "!" + blocked)),
            ("header-code", {"src/k.py": render_header(), **render_ledgers(blocks=header)}, None,
             {"src/k.py": render_header(code=False)}, "budget", 0, ("· 0 findings", "!" + blocked)),
            ("header-edit", {"src/k.py": render_header("1.0"), **render_ledgers(blocks=header)}, None,
             {"src/k.py": render_header("1.1", edited=True)}, "budget", 1, site("src/k.py", 1) + f" · {blocked}")],
        "budget-head": [
            ("over", {"src/h.py": render_head(HEAD_MAX_BYTES + 1), **render_ledgers()}, None, None, "budget", 1,
             site("src/h.py", 1) + f" · a note head line is {HEAD_MAX_BYTES + 1} bytes"),
            ("at-cap", {"src/h.py": render_head(HEAD_MAX_BYTES), **render_ledgers()}, None, None, "budget", 0,
             ("· 0 findings", "!bytes, over"))],
        "anchor-moves": [
            ("moved", {"src/b.py": twice, **render_ledgers(blocks=(*held, (("src/b.py", pin + "#2"), BLOCK_MAX_LINES + 1)))},
             None, {"src/b.py": "w = 0\nv = 0\n" + twice}, "budget", 0,
             (f"src/b.py · legacy · block {pin} · {BLOCK_MAX_LINES + 1} lines",
              f"src/b.py · legacy · block {pin}#2 · {BLOCK_MAX_LINES + 1} lines", "· 0 findings · 2 legacy"))],
        "legacy-held": [
            ("every-comment-ref", {"src/a.py": cite, **render_ledgers(cites=cited)}, None, None, "resolve", 0,
             (site("src/a.py", 2) + " · legacy · cites TOOL-dAlpha-7", "· 0 findings · 1 legacy")),
            ("notes", {"src/a.py": cite, **render_ledgers(cites=cited)}, (SCOPE_KEY, "notes"), None, "resolve", 0,
             "annotation-resolve-legacy · not graded under notes")],
        "legacy-gained": [
            ("second-file", {"src/a.py": cite, "src/b.py": cite, **render_ledgers(cites=cited)}, None, None, "resolve", 1,
             ("annotation-resolve-legacy · undeclared site · src/b.py\tTOOL-dAlpha-7",
              site("src/a.py", 2) + " · legacy"))],
        "legacy-drained": [
            ("resolves", {"src/a.py": cite, FX_SPEC.replace("TOOL-dAlpha-1", "TOOL-dAlpha-7"): "# TOOL-dAlpha-7 — a unit\n",
                          **render_ledgers(cites=cited)}, None, None, "resolve", 1,
             "annotation-resolve-legacy · unmeasured row · src/a.py\tTOOL-dAlpha-7")],
        "blocks-held": [
            ("untouched", {"src/b.py": render_block(BLOCK_MAX_LINES + 1), **render_ledgers(blocks=held)}, None, None,
             "budget", 0, (f"src/b.py · legacy · block {pin} · {BLOCK_MAX_LINES + 1} lines", "· 0 findings · 1 legacy"))],
        # TOOL-dLinkedLibrary-52 AC12: a `# ----` banner line added directly above the block keys no new row
        "banner-insert": [
            ("banner", {"src/b.py": "x = 1\n# ----\n" + render_block(BLOCK_MAX_LINES + 1).split("\n", 1)[1],
                        **render_ledgers(blocks=(((("src/b.py", pin), BLOCK_MAX_LINES + 2),)))}, None, None, "budget", 0,
             (f"src/b.py · legacy · block {pin} · {BLOCK_MAX_LINES + 2} lines", "· 0 findings · 1 legacy"))],
        "blocks-touched": [
            ("touched", {"src/b.py": render_block(BLOCK_MAX_LINES + 1), **render_ledgers(blocks=held)}, None,
             {"src/b.py": render_block(BLOCK_MAX_LINES + 1, edited=True)}, "budget", 1,
             (site("src/b.py", 2) + f" · {blocked}", f"is {BLOCK_MAX_LINES + 1} lines", "!undeclared site"))],
        "legacy-renamed": [
            ("uncarried", {"src/b.py": render_block(BLOCK_MAX_LINES + 1), **render_ledgers(blocks=held)}, None, renamed,
             "budget", 1, (f"untouched-long-blocks · undeclared site · src/c.py\t{pin}",
                           f"untouched-long-blocks · unmeasured row · src/b.py\t{pin}")),
            ("carried", {"src/b.py": render_block(BLOCK_MAX_LINES + 1), **render_ledgers(blocks=held)}, None, renamed,
             "carry", 0, (f"src/c.py · legacy · block {pin} · {BLOCK_MAX_LINES + 1} lines", "· 0 findings · 1 legacy"))],
    }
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
    # TOOL-dLinkedLibrary-7 AC2: one finding per arm, each named by the text only that arm prints, and the
    # leg's arm set; AC3: a note the index holds, one added since its render and one the index alone holds
    arm_files = {"markers": {"src/m.py": f"x = 1\n# {g}planted-word\n"},
                 "grammar": {"src/g.py": f"# {g}note Bad_Tag — a bad tag → layer.memory\nx = 1\n"},
                 "resolve": {"src/r.py": render_note("layer.memory", refs="TOOL-dAlpha-2") + "\ndef alpha():\n    return 1\n"},
                 "feature": {"src/f.py": anchor + "def beta():\n    return 2\n"},
                 "span": {"src/s.py": f"{beta}\nx = 1\n"},
                 "budget": {"src/b.py": render_block(BLOCK_MAX_LINES + 1)}}
    arm_said = {"markers": "unregistered gov: word planted-word", "grammar": "the tag 'Bad_Tag'",
                "resolve": "refs= names TOOL-dAlpha-2", "feature": "the anchors of no reuse entry",
                "span": "span: src/s.py · unterminated", "budget": blocked}
    touch = {"src/b.py": render_block(BLOCK_MAX_LINES + 1, edited=True)}
    leg_set = [n for n in ARMS if n != "budget"]

    def build_arm_variant(label, left, arm):
        files = {rel: text for name, part in arm_files.items() if name not in left for rel, text in part.items()}
        return (label, files, None, None if "budget" in left else touch, arm, 1,
                tuple(("!" if name in left else "") + said for name, said in arm_said.items()))

    noted = render_note("feature.alpha", "an indexed note")
    index_row = {"path": "src/a.py", "line": 1, "word": "note", "tags": ["feature.alpha"],
                 "definition": "an indexed note", "target": "layer.memory", "refs": [], "block_end": 1, "rule": None}
    index = {"memory/map/generated/annotations.json": render_annotation_index(
        [index_row, {**index_row, "path": "src/gone.py", "definition": "a note the index alone holds"}])}
    looked = {"src/a.py": noted + "\nx = 1\n" + render_note("feature.alpha", "a note added since the render") + "\n"}
    both, query, mapped = "src/a.py · line 1 · feature.alpha · an indexed note", "src/a.py · line 3", "src/gone.py · line 1"
    lookup_plants = {
        "leg-all-arms": [build_arm_variant("all", (), "check"),
                         *(build_arm_variant(f"less-{n}", (n,), "check") for n in ARMS),
                         build_arm_variant("leg-set", ("budget",), "check:" + ",".join(leg_set))],
        "lookup-values": [
            ("query-and-map", {**looked, **index}, (LOOKUP_KEY, "query-and-map"), None, "lookup", 0,
             (both + " → layer.memory · both", query + " · feature.alpha · a note added since the render → layer.memory · query",
              mapped + " · feature.alpha · a note the index alone holds → layer.memory · map")),
            ("query", {**looked, **index}, (LOOKUP_KEY, "query"), None, "lookup", 0,
             (both + " → layer.memory · query", query, "!" + mapped)),
            ("map-index", {**looked, **index}, (LOOKUP_KEY, "map-index"), None, "lookup", 0,
             (both + " → layer.memory · map", mapped, "!" + query)),
            ("map-index-absent", looked, (LOOKUP_KEY, "map-index"), None, "lookup", 0,
             ("map: not installed — the marker query answers", both + " → layer.memory · query", query))],
    }
    return {
        **span_plants,
        **budget_plants,
        **lookup_plants,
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
        # TOOL-dLinkedLibrary-52 AC11: the defined set is corpus_ids', so an id a backlog row alone defines
        # resolves, and a comment's `missing:` citation is no finding
        "defined-set": [
            ("backlog-row", {"src/a.py": "x = 1\n# see TOOL-dAlpha-9\n",
                             "memory/builds/dAlpha/BACKLOG.md": "# dAlpha — asks\n\n## Asks\n\n"
                                                                "- TOOL-dAlpha-9 · filed 2026-01-01 · a backlog row\n"},
             None, None, "resolve", 0, ("· 0 findings", "!cites TOOL-dAlpha-9")),
            ("missing-form", {"src/a.py": "x = 1\n# see missing:TOOL-dAlpha-8\n"}, None, None, "resolve", 0,
             ("· 0 findings", "!cites TOOL-dAlpha-8")),
            ("undefined", {"src/a.py": "x = 1\n# see TOOL-dAlpha-8\n"}, None, None, "resolve", 1,
             site("src/a.py", 2) + " · cites TOOL-dAlpha-8")],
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
        for rel, text in (then or {}).items():   # a None text deletes, so a delete and an add read as a rename
            if text is None:
                (pathlib.Path(root) / rel).unlink()
            else:
                (pathlib.Path(root) / rel).write_bytes(text.encode("utf-8"))
        if then:
            write_scratch_commit(root, "the plant, touched")
        if arm == "carry":   # TOOL-dLinkedLibrary-11 AC5: gov's `carry` verb's two calls, then the budget arm
            import legacy_ledger as LL   # noqa: E402
            reg = next(r for r in LL.read_registrations(root) if r.population == "untouched-long-blocks")
            LL.write_rows(root, reg, LL.carry_renames(root, reg, first)[0])
            arm = "budget"
        if arm == "scan":
            code, lines = 0, [f"annotations: scan: {r['path']}:{r['line']} · {r['word']}" for r in scan_annotations(root)]
        elif arm in ("spans", "span-share", "lookup"):   # the verb itself, run in the plant's repository (AC7)
            argv = {"spans": ["spans"], "span-share": ["span-share", "--feature", "alpha", "--pattern", "alpha_lib"],
                    "lookup": ["lookup", "--tag", "feature.alpha"]}[arm]
            env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
            p = subprocess.run([sys.executable, os.path.abspath(__file__), *argv], cwd=root, capture_output=True,
                               text=True, encoding="utf-8", errors="replace", env=env, stdin=subprocess.DEVNULL)
            lines = p.stdout.splitlines() + p.stderr.splitlines()
            if arm == "spans" and p.returncode == 0:
                lines = [f"annotations: spans: {r['path']} · line {r['line']} · {r['word']} · span {r['span']} · key {r['key']}"
                         for r in map(json.loads, lines)]
            code = p.returncode
        elif arm.partition(":")[0] == "check":   # TOOL-dLinkedLibrary-7 S2: every arm, or the set, as `main` runs them
            names, code, lines = arm.partition(":")[2].split(",") if ":" in arm else list(ARMS), 0, []
            for name in (n for n in ARMS if n in names):
                arm_code, arm_lines = ARMS[name](root, {**read_conf(root), BASE_KEY: first})
                code, lines = max(code, arm_code), lines + arm_lines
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
        check_suite_grant(os.path.basename(sys.argv[0]), "the annotations selftest leg")
        return run_selftest()
    if len(argv) == 3 and argv[:2] == ["--fixture", "--plant"] and argv[2] in derive_plants():
        return run_fixture(argv[2])
    verb, rest, only, base, measure = (argv[0] if argv else ""), argv[1:], None, None, False
    tags, paths, as_json, command = [], [], False, None
    ok = ((verb in ("index", "spans") and not rest) or (verb == "lookup" and rest)
          or verb == "check" or (verb == "span-share" and len(rest) == 4 and rest[0::2] == ["--feature", "--pattern"]))
    while verb == "check" and rest and ok:
        if len(rest) >= 2 and rest[0] == "--only" and only is None:   # TOOL-dLinkedLibrary-7 S1: an arm set
            only, rest = rest[1].split(","), rest[2:]
            ok = all(name in ARMS for name in only)
        elif len(rest) >= 2 and rest[0] == "--base":
            base, rest = rest[1], rest[2:]
        elif rest[0] == "--measure" and not measure:
            measure, rest = True, rest[1:]
        else:
            ok = False
    while verb == "lookup" and rest and ok:   # TOOL-dLinkedLibrary-7 S2
        if len(rest) >= 2 and rest[0] in ("--tag", "--path"):
            (tags if rest[0] == "--tag" else paths).append(rest[1])
            rest = rest[2:]
        elif rest[0] == "--json" and not as_json:
            as_json, rest = True, rest[1:]
        elif len(rest) >= 2 and rest[0] == "--command" and command is None:   # TOOL-dLinkedLibrary-52 S51
            command, rest = rest[1], rest[2:]
        else:
            ok = False
    if (not ok or (measure and only not in (["resolve"], ["budget"]))   # S3: a measure is one arm's population
            or (verb == "lookup" and not tags + paths and command is None)):
        print(f"usage: annotations.py check [--only <arm>[,<arm>]...] [--base <rev>] [--measure, with --only "
              "resolve|budget] | lookup (--tag <tag> | --path <path> | --command <shell command>)... [--json]"
              " | index | spans"
              f" | span-share --feature <name> --pattern <regex> | --fixture --plant {'|'.join(derive_plants())}"
              f" | --selftest; an <arm> is {'|'.join(ARMS)}", file=sys.stderr)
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
    if verb == "index":
        try:
            write_stdout_bytes(render_annotation_index(scan_annotations(root)))
        except (OSError, ValueError) as exc:
            print(f"annotations: {verb}: refused — {exc}", file=sys.stderr)
            return 2
        return 0
    if measure:   # TOOL-dLinkedLibrary-11 S3: one TAB row per key, its fields then its count, for the seed
        import id_grammar   # noqa: E402
        try:
            sites = (derive_resolve_sites(root, conf, "every-comment-ref")[1] if only == ["resolve"]
                     else derive_long_blocks(root))
        except (OSError, ValueError, id_grammar.ConfError) as exc:
            print(f"annotations: {only[0]}: refused — {exc}", file=sys.stderr)
            return 2
        write_stdout_bytes("".join("\t".join([*key, str(n)]) + "\n" for key, n in sorted(sites.items())))
        return 0
    if verb == "lookup":
        try:
            if command is not None:
                read = read_command_paths(root, command)
                if read is None:
                    print(SHELL_READS_ABSENT, file=sys.stderr)
                paths += read or []
            value = read_arm_policy(root, LOOKUP_KEY, LOOKUP_VALUES)
            rows, installed = lookup_annotations(root, value, tags, paths)
        except (OSError, ValueError) as exc:
            print(f"annotations: lookup: refused — {exc}", file=sys.stderr)
            return 2
        if value != "query" and not installed:
            print("annotations lookup · map: not installed — the marker query answers", file=sys.stderr)
        write_stdout_bytes(json.dumps(rows, ensure_ascii=False) + "\n" if as_json
                           else "".join(render_lookup_row(r) + "\n" for r in rows))
        return 0
    if base:
        conf[BASE_KEY] = base
    code = 0
    for name, arm in ARMS.items():
        if only is None or name in only:
            arm_code, lines = arm(root, conf)
            print("\n".join(lines))
            code = max(code, arm_code)
    return code


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
