"""code_enrich — a purpose for each definition of the code record, by `memory.code-enrich` (TOOL-dLinkedLibrary-15).

    python code_enrich.py write <file>                                 the slots' one writer, rows <key> TAB <hash> TAB <purpose>
    python code_enrich.py pending [--kit <kit>] [--limit <n>] [--brief]  the pending definitions, or the agent's task
    python code_enrich.py --measure | --check | --write                the pending population: measured, joined, written
    python code_enrich.py --fixture --plant <case> | --selftest

A purpose is derived first, from a Python definition's docstring or another language's header comment, then read
from the value's second source: a fresh slot of `code-purposes.tsv` (`symbol-hash-slots`, the default), a `gov:note`
whose span is the definition (`in-code-notes`), or none (`derived-only`). A slot is keyed to its definition's body
hash and goes stale when that hash moves. Exit 0 a finding, 1 a red `--check` or no pending definition, 2 a refusal
on standard error. The user page is `help/code.md` in gov.
"""
from __future__ import annotations

import ast
import contextlib
import functools
import hashlib
import io
import os
import pathlib
import re
import sqlite3
import sys

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))

import code_record as cr  # noqa: E402
import extract_code as xc  # noqa: E402
import positional  # noqa: E402
import tag_index as ti  # noqa: E402
from policy_value import PolicyRefused, read_policy_value  # noqa: E402

KEY = "memory.code-enrich"
SLOTS = "symbol-hash-slots"
POPULATION = "code-purpose-pending"
SLOT_NAME = "code-purposes.tsv"
PENDING_NAME = "code-purpose-pending.txt"
BRIEF_LIMIT = 40   # definitions in one agent's task, PINNED at rev-1 of TOOL-dLinkedLibrary-15
VERSION = hashlib.sha1(pathlib.Path(__file__).read_bytes()).hexdigest()[:12]
TABLE = """
CREATE TABLE IF NOT EXISTS code_purpose(blob TEXT NOT NULL, version TEXT NOT NULL, name TEXT NOT NULL,
                                        purpose TEXT NOT NULL, source TEXT NOT NULL, PRIMARY KEY(blob, version, name));
"""
CONTROL_RE = re.compile(r"[\x00-\x1f\x7f-\x9f  ]")
SENTENCE_RE = re.compile(r"(.+?[.!?])(?=\s|$)")
#: a comment line's opener with its repeats, and a block comment's closer: what `read_comment_lines` drops from a line
#: to ask whether the comment is all of it
OPENER_RE = re.compile(r"(?:#+|//+|/\*+|\*+(?!/))?\s*")
CLOSER_RE = re.compile(r"\s*\*+/$")
REFUSALS = (cr.CodeRecordError, PolicyRefused, ti.TagError, OSError, ValueError)


def load_text_rules():
    """memory-tree's `record_kinds`, whose `derive_purpose` holds the text rules, reached as the tag index
    reaches that kit."""
    ti.load_memory_tree()
    import record_kinds
    return record_kinds


# ------------------------------------------------------------------------------------------ the derivation

def derive_first_sentence(text) -> str:
    """`text`'s white space folded, then its first sentence, the whole of it where no sentence ends."""
    text = " ".join(text.split())
    m = SENTENCE_RE.match(text)
    return m.group(1) if m else text


@functools.lru_cache(maxsize=4)
def read_docstrings(text) -> dict:
    """`{line: docstring}` of each Python definition in `text`, by its `def` or `class` line; {} where it
    does not parse."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return {}
    out: dict = {}
    for node in ast.walk(tree):
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            out.setdefault(node.lineno, ast.get_docstring(node))
    return out


@functools.lru_cache(maxsize=8)
def read_comment_lines(path, text) -> dict:
    """`{line: text}` of `text`'s whole-line comments, `extract_code.extract_comment_spans` under the profile
    `resolve_lex_profile` gives `path`, a first-line shebang and each comment sharing its line with code left out,
    since a trailing comment is that line's own (TOOL-aForeignRunner-1); {} where no profile answers."""
    ext = xc.resolve_lex_profile(path, text)
    spans = dict(xc.extract_comment_spans(text, ext)) if ext else {}
    if text.startswith("#!"):
        spans.pop(1, None)
    lines = text.split("\n")

    def check_whole(n, said):
        """The line holds `said` and nothing else but its markers; a `//` line's text may itself end in a closer."""
        bare = OPENER_RE.sub("", lines[n - 1].strip(), count=1)
        return said in (bare, CLOSER_RE.sub("", bare))

    return {n: said for n, said in spans.items() if check_whole(n, said)}


def derive_source_purpose(lang, text, line, path="") -> tuple:
    """S1: one definition's candidate for `derive_purpose`, `(text or None, source, what was found)`: for
    `python` the first sentence of the docstring of the definition at `line`, else of the contiguous block of
    whole-line comments ending on the line above it, read from `extract_comment_spans` (TOOL-dLinkedLibrary-52 S48), so a
    `#` line inside a string is no header."""
    if lang == "python":
        doc = read_docstrings(text).get(line)
        return (derive_first_sentence(doc) if doc else None), "docstring", "a docstring" if doc else "no docstring"
    spans, block, n = read_comment_lines(path, text), [], line - 1
    while n in spans:
        block.append(spans[n])
        n -= 1
    said = " ".join(reversed(block)).strip()
    return (derive_first_sentence(said) if said else None), "header", "a header comment" if said else "no header comment"


def derive_name(qual) -> str:
    """The name the repeat rule compares: a qualified name's last segment less any `#<n>` overload suffix."""
    return qual.rsplit(".", 1)[-1].partition("#")[0]


def remove_unheld_purpose_rows(con, root, tree) -> None:
    """Drop the cached purposes of every blob no worktree's HEAD holds, `tree` read first."""
    trees, _tops = ti.read_worktree_trees(root)
    loose = {b for (b,) in con.execute("SELECT DISTINCT blob FROM code_purpose")}
    for held in sorted(trees, key=lambda t: (t != tree, t)):
        if not loose:
            break
        loose -= {rec.split("\t", 1)[0].split()[-1] for rec in
                  ti.read_git(root, "ls-tree", "-r", "-z", "--full-tree", held).split("\0") if rec}
    con.executemany("DELETE FROM code_purpose WHERE blob=?", [(b,) for b in sorted(loose)])


def derive_blob_purposes(root, record, paths) -> dict:
    """`{(path, qualified name): (purpose, source)}` of the definitions in `paths`, derived by S1's rules and
    cached per blob in the node's index, `("", "")` where neither a docstring nor a header gives one."""
    files = {f[0]: (f[1], f[2]) for f in record.code_file}
    by_path: dict = {}
    for r in record.code_row:
        if r[0] in paths and r[0] in files:
            by_path.setdefault(r[0], []).append(r)
    blobs = {files[p][0] for p in by_path}
    con = ti.load_index(root)
    try:
        con.executescript(TABLE)
        held = {(b, n): (p, s) for b, n, p, s in
                con.execute("SELECT blob, name, purpose, source FROM code_purpose WHERE version=?", (VERSION,))
                if b in blobs}
        missing = sorted({files[p][0] for p, rows in by_path.items() for r in rows if (files[p][0], r[3]) not in held})
        if missing:
            got = xc.read_blob_batch(root, missing)
            if got is None:
                raise cr.CodeRecordError("git cat-file --batch failed, so no purpose derives")
            rk, fresh = load_text_rules(), []
            for path, rows in by_path.items():
                blob, lang = files[path]
                if blob not in got or all((blob, r[3]) in held for r in rows):
                    continue
                text = got[blob].decode("utf-8", "replace")
                for r in rows:
                    found, _why = rk.derive_purpose(derive_name(r[3]), [derive_source_purpose(lang, text, r[4], path)])
                    held[(blob, r[3])] = found or ("", "")
                    fresh.append((blob, VERSION, r[3], *held[(blob, r[3])]))
            try:
                with con:
                    con.execute("BEGIN IMMEDIATE")
                    con.executemany("INSERT OR REPLACE INTO code_purpose VALUES (?,?,?,?,?)", fresh)
                    remove_unheld_purpose_rows(con, root, record.tree)
            except sqlite3.OperationalError as exc:
                raise cr.CodeRecordError(f"the index is locked or unwritable: {exc}") from None
    finally:
        con.close()
    return {(p, r[3]): held.get((files[p][0], r[3]), ("", "")) for p, rows in by_path.items() for r in rows}


# ------------------------------------------------------------------------------------------ the second sources

def read_enrich_value(root) -> str:
    """S2: `memory.code-enrich` at `root`, the first line the policy reader returns."""
    lines, _why = read_policy_value(KEY, root)
    return lines[0].strip() if lines else ""


def derive_slot_path(root) -> pathlib.Path:
    return positional.derive_list_path(root, positional.read_memory_root(root), SLOT_NAME)


def derive_pending_path(root) -> pathlib.Path:
    return positional.derive_list_path(root, positional.read_memory_root(root), PENDING_NAME)


def read_slots(root) -> dict:
    """S3: `{key: (hash, purpose)}` of the slot file, {} where it is absent."""
    path = derive_slot_path(root)
    try:
        text = path.read_bytes().decode("utf-8")
    except FileNotFoundError:
        return {}
    except (OSError, UnicodeDecodeError) as exc:
        raise cr.CodeRecordError(f"the slots {path.name} do not read: {exc}") from None
    out = {}
    for line in text.split("\n"):
        key, _t, rest = line.rstrip("\r").partition("\t")
        if key.strip():
            out[key] = tuple(rest.split("\t", 1) + [""])[:2]
    return out


def write_slots(root, slots) -> None:
    """The slot file, one row per key sorted, through a sibling temporary file and `os.replace`."""
    path = derive_slot_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    positional.load_ledger()._write_atomic(path, "".join(f"{k}\t{h}\t{p}\n" for k, (h, p) in sorted(slots.items())))


def read_note_purposes(root) -> dict:
    """S2 under `in-code-notes`: `{key: definition}` of each `gov:note` whose span `read_span_rows` keys to a
    definition, the first by line where two notes span one key."""
    ti.load_memory_tree()
    import annotations
    try:
        rows = annotations.scan_annotations(root)
        spans = annotations.read_span_rows(root, rows)
    except (LookupError, ValueError) as exc:
        raise cr.CodeRecordError(f"a note's span does not read: {exc}") from None
    said = {(r["path"], r["line"]): r["definition"] for r in rows}
    out: dict = {}
    for s in sorted(spans, key=lambda s: (s["path"], s["line"])):
        if s["word"] == "note" and s["key"]:
            out.setdefault(s["key"], said.get((s["path"], s["line"])))
    return out


def derive_purposes(root, record, keys) -> dict:
    """`{key: (purpose, source)}` for each of `keys` the record holds: derived first, then the value's second
    source. `source` is `docstring`, `header`, `note`, `slot`, or `stale` for a stale slot's text; `("", "")`
    where no purpose holds. The value is read once."""
    value = read_enrich_value(root)
    rows: dict = {}
    for r in record.code_row:
        rows.setdefault(r[1], r)
    want = [rows[k] for k in dict.fromkeys(keys) if k in rows]
    derived = derive_blob_purposes(root, record, {r[0] for r in want})
    out = {r[1]: derived.get((r[0], r[3]), ("", "")) for r in want}
    left = [r for r in want if not out[r[1]][0]]
    if left and value == SLOTS:
        slots = read_slots(root)
        for r in left:
            if r[1] in slots and slots[r[1]][1]:
                out[r[1]] = (slots[r[1]][1], "slot" if slots[r[1]][0] == r[6] else "stale")
    elif left and value == "in-code-notes":
        notes = read_note_purposes(root)
        for r in left:
            if notes.get(r[1]):
                out[r[1]] = (notes[r[1]], "note")
    return out


def read_live_record(root):
    """HEAD's record; a degraded one is a refusal, since its text holds no row."""
    rec = cr.derive_code_record(root, "HEAD")
    if rec.code_meta["degraded"]:
        raise cr.CodeRecordError(f"the code record is degraded, {rec.code_meta['degraded']}, so no definition is read")
    return rec


def measure_pending(root, record) -> list:
    """S6: `[(key, reason)]`, sorted, of each definition with no purpose, `reason` `stale` where a stale slot
    holds its text and `none` otherwise."""
    got = derive_purposes(root, record, [r[1] for r in record.code_row])
    return sorted((k, "stale" if s == "stale" else "none") for k, (p, s) in got.items() if not p or s == "stale")


# ------------------------------------------------------------------------------------------ the verbs

def check_slot_row(rk, row, key, digest, purpose, slots) -> str:
    """S4: why one input row is refused, "" where it is accepted."""
    if row is None:
        return f"{key} is no definition of HEAD's code record"
    if digest != row[6]:
        return f"the hash {digest} is not {key}'s, {row[6]}"
    if not purpose:
        return "the purpose is empty"
    if CONTROL_RE.search(purpose):
        return "the purpose carries a control character"
    if "`" in purpose:
        return "the purpose carries a backtick"
    if rk.derive_purpose_cut(purpose) != purpose:
        return (f"the purpose is not as derive_purpose_cut returns it: one line within {rk.PURPOSE_BYTES} bytes, "
                f"cut at a word, with no trailing punctuation")
    if rk.check_repeats_name(purpose, derive_name(row[3])):
        return "the purpose only repeats the name"
    if key in slots and slots[key][0] == row[6]:
        return f"{key} already holds a fresh slot"
    return ""


def run_write(root, file) -> int:
    """S4, `write <file>`: every row accepted and written, or none written and each refusal named."""
    value = read_enrich_value(root)
    if value != SLOTS:
        raise cr.CodeRecordError(f"{KEY} is {value}, which reads no slot, so write writes none")
    rec, rk = read_live_record(root), load_text_rules()
    try:
        text = pathlib.Path(file).read_bytes().decode("utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise cr.CodeRecordError(f"{file} does not read: {exc}") from None
    parsed: list = []
    for line in text.split("\n"):
        line = line[:-1] if line.endswith("\r") else line
        if not line.strip():
            continue
        if "\t" not in line and parsed:
            parsed[-1][4] = parsed[-1][4] or "the purpose runs onto a second line, and a purpose is one line"
            parsed[-1][0] += "\\n" + line
            continue
        parts = line.split("\t")
        parsed.append([line, *parts, ""] if len(parts) == 3 else [line, "", "", "", "not one <key> TAB <hash> TAB <purpose> row"])
    rows: dict = {}
    for r in rec.code_row:
        rows.setdefault(r[1], r)
    slots, accepted, refused = read_slots(root), {}, []
    for shown, key, digest, purpose, why in parsed:
        why = why or check_slot_row(rk, rows.get(key), key, digest, purpose, slots) or (
            "the key is given twice" if key in accepted else "")
        if why:
            refused.append(f"code-enrich: refused · {shown.replace(chr(9), ' · ')} · {why}")
        else:
            accepted[key] = (digest, purpose)
    if refused:
        print("\n".join(refused + [f"code-enrich: {len(refused)} rows refused, nothing written"]), file=sys.stderr)
        return 2
    if accepted:
        write_slots(root, {**slots, **accepted})
    print(f"code-enrich: {len(accepted)} slots written to {derive_slot_path(root).name}")
    return 0


def render_pending_brief(lines) -> list:
    """S5: the agent's task over `lines`, each `<key> · <hash> · <path>:<line>-<end_line>`: the definitions,
    the text rules and the answer format S4 reads."""
    rk = load_text_rules()
    return [f"Write one purpose for each of these {len(lines)} definitions of the code record ({KEY} = {SLOTS}).",
            "Read each one's range in the tree; each line below is <key> · <hash> · <path>:<line>-<end_line>.",
            "", *lines, "",
            f"The rules: one line of at most {rk.PURPOSE_BYTES} UTF-8 bytes saying what the definition is for, cut at a "
            "word, with no control character, no backtick, no trailing comma, semicolon, colon or dash, and never "
            "only the definition's name.",
            "The answer: one row per definition and nothing else, <key> TAB <hash> TAB <purpose>, the key and the "
            "hash copied as given.",
            f"The caller saves the rows to a file under its scratch and runs: python "
            f"{(KIT_DIR / 'code_enrich.py').as_posix()} write <file>"]


def run_pending(root, kit=None, limit=BRIEF_LIMIT, brief=False) -> int:
    """S5, `pending`: up to `limit` pending definitions of `kit`, `-` the files under none; under `--brief`
    the agent's task, refused under a value other than the default."""
    if brief:
        value = read_enrich_value(root)
        if value != SLOTS:
            raise cr.CodeRecordError(f"{KEY} is {value}, which reads no slot, so no agent is asked for a purpose")
    rec = read_live_record(root)
    home = {f[0]: f[3] or "-" for f in rec.code_file}
    rows: dict = {}
    for r in rec.code_row:
        rows.setdefault(r[1], r)
    picked = [rows[k] for k, _w in measure_pending(root, rec) if kit is None or home.get(rows[k][0], "-") == kit][:limit]
    lines = [f"{r[1]} · {r[6]} · {r[0]}:{r[4]}-{r[5]}" for r in picked]
    if not lines:
        print("none — no pending definition")
        return 1
    print("\n".join(render_pending_brief(lines) if brief else lines))
    return 0


def run_measure(root) -> int:
    """S6's seed, `--measure`: `<key> TAB <reason> TAB 1` per pending definition."""
    positional.print_rows([f"{k}\t{w}" for k, w in measure_pending(root, read_live_record(root))])
    return 0


def run_check(root) -> int:
    """S7, `--check`: red on an orphan slot and on each finding of the factory's compare between `--measure`
    and the population."""
    rec = read_live_record(root)
    measured = {(k, w): 1 for k, w in measure_pending(root, rec)}
    held = positional.read_list(root, derive_pending_path(root)) or []
    declared = {tuple(r.split("\t", 1)): 1 for r in held}
    keys = {r[1] for r in rec.code_row}
    out = [f"code-enrich: orphan slot · {k} · no definition of HEAD's record holds it" for k in sorted(read_slots(root))
           if k not in keys]
    out += [f"code-enrich: {what} · {k[0]} · {k[1]}"
            for what, k, _h, _w in positional.load_ledger().compare_counts(measured, declared, "declared-set")]
    print("\n".join(out + [f"code-enrich: {len(measured)} pending · {len(declared)} declared · {len(out)} findings"
                           + ("" if not out else " · code_enrich.py --write renders both")]))
    return 1 if out else 0


def run_population_write(root) -> int:
    """S7, `--write`: the population written from `--measure`'s rows, and the slot file less its orphans."""
    rec = read_live_record(root)
    pending, path = measure_pending(root, rec), derive_pending_path(root)
    path.parent.mkdir(parents=True, exist_ok=True)
    positional.write_list(root, path, [f"{k}\t{w}" for k, w in pending])
    keys, slots = {r[1] for r in rec.code_row}, read_slots(root)
    kept = {k: v for k, v in slots.items() if k in keys}
    if len(kept) != len(slots):
        write_slots(root, kept)
    print(f"code-enrich: {path.name} · {len(pending)} pending · {len(slots) - len(kept)} orphan slots dropped")
    return 0


# ------------------------------------------------------------------------------------------ the plants

#: S9's scratch repository: `f` under a docstring and `g` with none; `hello` under a header comment and `bare`
#: under a comment that only repeats its name
PLANT_FILES = {
    ".governance/policy.toml": "# unset\n",
    "a.py": 'def f():\n    """Return one for the fixture. A second sentence."""\n    return 1\n\n\ndef g():\n    return 2\n',
    "s.sh": "#!/bin/bash\n# Print the greeting the fixture checks.\nhello() {\n  echo hi\n}\n\n# bare\nbare() {\n  echo bye\n}\n",
}


def run_verb(fn, *args) -> tuple:
    """`(exit, lines)` of one verb run in process, standard output and error together."""
    out = io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
        try:
            rc = fn(*args)
        except REFUSALS as exc:
            rc = 2
            print(f"refused · {exc}")
    return rc, out.getvalue().splitlines()


def read_code_row(root, key):
    return next(r for r in read_live_record(root).code_row if r[1] == key)


def run_slot_write(root, rows) -> tuple:
    """`write` over `rows`, saved beside the scratch repository."""
    file = pathlib.Path(root).parent / "rows.tsv"
    file.write_bytes("".join(r + "\n" for r in rows).encode("utf-8"))
    return run_verb(run_write, root, file)


def read_show_line(root, target) -> str:
    import gov_code
    rc, lines = gov_code.run_verb(gov_code.print_definition, root, "show", target)
    return lines[0] if rc == 0 and len(lines) == 1 else f"exit {rc}: {lines}"


def check_derive(root) -> list:
    rec = read_live_record(root)
    got = derive_purposes(root, rec, [r[1] for r in rec.code_row])
    rc, measured = run_verb(run_measure, root)
    return [("docstring", got.get("a.py::f") == ("Return one for the fixture.", "docstring"), got),
            ("header", got.get("s.sh::hello") == ("Print the greeting the fixture checks.", "header"), got),
            ("pending", rc == 0 and measured == ["a.py::g\tnone\t1", "s.sh::bare\tnone\t1"], measured)]


def check_slot(root) -> list:
    from gov_tag import write_commit
    g, bare = read_code_row(root, "a.py::g"), read_code_row(root, "s.sh::bare")
    rc, said = run_slot_write(root, [f"a.py::g\t{g[6]}\tReturn two for the fixture", f"s.sh::bare\t{bare[6]}\tSay bye"])
    fresh = read_show_line(root, "a.py::g")
    write_commit(root, {"a.py": PLANT_FILES["a.py"].replace("return 2", "return 3")}, "g's body")
    stale, other, f = read_show_line(root, "a.py::g"), read_show_line(root, "s.sh::bare"), read_show_line(root, "a.py::f")
    rc2, measured = run_verb(run_measure, root)
    return [("written", rc == 0, said),
            ("fresh", fresh.endswith(f" · hash {g[6][:8]} · Return two for the fixture"), fresh),
            ("stale", stale.endswith(" · Return two for the fixture (stale)"), stale),
            ("measured stale", rc2 == 0 and "a.py::g\tstale\t1" in measured, measured),
            ("another definition's slot", other.endswith(" · Say bye"), other),
            ("a docstring", f.endswith(" · Return one for the fixture."), f)]


def check_join(root) -> list:
    from gov_tag import write_commit
    g = read_code_row(root, "a.py::g")
    run_slot_write(root, [f"a.py::g\t{g[6]}\tReturn two for the fixture"])
    rc0, _ = run_verb(run_population_write, root)
    rc1, green = run_verb(run_check, root)
    write_commit(root, {"a.py": PLANT_FILES["a.py"].split("\n\n\ndef g")[0] + "\n"}, "g deleted")
    rc2, orphan = run_verb(run_check, root)
    run_verb(run_population_write, root)
    rc7, dropped = run_verb(run_check, root)
    write_commit(root, {"a.py": PLANT_FILES["a.py"]}, "g back")
    run_verb(run_population_write, root)
    path = derive_pending_path(root)
    path.write_bytes(b"".join(ln + b"\n" for ln in path.read_bytes().split(b"\n") if ln and not ln.startswith(b"a.py::g\t")))
    rc3, undeclared = run_verb(run_check, root)
    run_verb(run_population_write, root)
    write_commit(root, {"a.py": PLANT_FILES["a.py"].replace("def g():\n", 'def g():\n    """Return two."""\n')}, "g's doc")
    rc4, unmeasured = run_verb(run_check, root)
    rc5, _ = run_verb(run_population_write, root)
    rc6, after = run_verb(run_check, root)
    return [("green", rc0 == 0 and rc1 == 0, green),
            ("orphan", rc2 == 1 and any("orphan slot · a.py::g" in ln for ln in orphan), orphan),
            ("orphan dropped", rc7 == 0 and "a.py::g" not in read_slots(root), dropped),
            ("undeclared site", rc3 == 1 and any("undeclared site · a.py::g · none" in ln for ln in undeclared), undeclared),
            ("unmeasured row", rc4 == 1 and any("unmeasured row · a.py::g · none" in ln for ln in unmeasured), unmeasured),
            ("written", rc5 == 0 and rc6 == 0, after)]


def check_values(root) -> list:
    from gov_tag import write_commit
    g = read_code_row(root, "a.py::g")
    run_slot_write(root, [f"a.py::g\t{g[6]}\tReturn two from the slot"])
    noted = PLANT_FILES["a.py"].replace("\n\n\ndef g", "\n\n\n# gov:note fixture.enrich — the note gives g its purpose → a.py\ndef g")
    write_commit(root, {".governance/policy.toml": '[memory]\ncode-enrich = "in-code-notes"\n', "a.py": noted}, "notes")
    note = derive_purposes(root, read_live_record(root), ["a.py::g"])
    rc, refused = run_slot_write(root, [f"s.sh::bare\t{read_code_row(root, 's.sh::bare')[6]}\tSay bye"])
    write_commit(root, {".governance/policy.toml": '[memory]\ncode-enrich = "derived-only"\n'}, "derived only")
    none = derive_purposes(root, read_live_record(root), ["a.py::g"])
    rc2, measured = run_verb(run_measure, root)
    return [("a note", note == {"a.py::g": ("the note gives g its purpose", "note")}, note),
            ("write refuses", rc == 2 and "in-code-notes" in " ".join(refused), refused),
            ("derived-only", none == {"a.py::g": ("", "")}, none),
            ("pending", rc2 == 0 and "a.py::g\tnone\t1" in measured, measured)]


def check_refuse(root) -> list:
    g, bare = read_code_row(root, "a.py::g"), read_code_row(root, "s.sh::bare")
    run_slot_write(root, [f"s.sh::bare\t{bare[6]}\tSay bye"])
    before = derive_slot_path(root).read_bytes()
    over = "x" * 60 + " " + "y" * (load_text_rules().PURPOSE_BYTES - 60)
    rc, said = run_slot_write(root, [f"a.py::nope\t{g[6]}\tA purpose for nothing",
                                     f"a.py::g\t{'0' * 12}\tA purpose under the wrong hash",
                                     f"a.py::g\t{g[6]}\tA purpose on one line\nthat runs onto a second",
                                     f"a.py::g\t{g[6]}\t{over}", f"a.py::g\t{g[6]}\tg"])
    want = ("is no definition", "is not a.py::g's", "runs onto a second line", "derive_purpose_cut", "only repeats")
    held = [w for w in want if any(w in ln for ln in said if ln.startswith("code-enrich: refused · "))]
    return [("five refused", rc == 2 and len(over.encode("utf-8")) == load_text_rules().PURPOSE_BYTES + 1
             and held == list(want), said),
            ("unchanged", derive_slot_path(root).read_bytes() == before, before)]


def check_brief(root) -> list:
    from gov_tag import write_commit
    rc, task = run_verb(run_pending, root, None, 2, True)
    picked = [ln for ln in task if re.fullmatch(r"\S+::\S+ · [0-9a-f]{12} · \S+:\d+-\d+", ln)]
    rc2, none = run_verb(run_pending, root, "kx", 2, True)
    write_commit(root, {".governance/policy.toml": '[memory]\ncode-enrich = "derived-only"\n'}, "derived only")
    rc3, refused = run_verb(run_pending, root, None, 2, True)
    return [("two definitions", rc == 0 and len(picked) == 2, task),
            ("the answer format", any("<key> TAB <hash> TAB <purpose>" in ln for ln in task), task),
            ("another kit", rc2 == 1, none),
            ("derived-only refuses", rc3 == 2 and "derived-only" in " ".join(refused), refused)]


def check_heredoc(root) -> list:
    """AC22 (TOOL-dLinkedLibrary-52 S48): a `#` line inside a heredoc above a function is no purpose, and nor is
    a `//` line inside a template string directly above one, the row a line scan reads as a header. The shell
    profile of `extract_comment_spans` excludes neither a heredoc body nor a string spanning lines, so the
    heredoc row holds by the terminator line between, and the string row is the template literal's. Nor is a comment
    trailing code on the line above (TOOL-aForeignRunner-1), alone or beneath a header, while a block comment is one."""
    from gov_tag import write_commit
    write_commit(root, {"h.sh": "#!/bin/bash\ncat <<EOF\n# Not a purpose, a heredoc line.\nEOF\nsaid() {\n  echo x\n}\n",
                        "h.js": "const s = `\n// Not a purpose, a string line.`;\nfunction quoted() {\n  return s;\n}\n",
                        "t.sh": "#!/bin/bash\n# The first of the pair.\nA=1   # Not a purpose, the line above's.\nunder() {\n  echo x\n}\n",
                        "t.js": "/**\n * Print the pair\n * the fixture checks. */\nfunction blocked() {\n  return 1;\n}\n"
                                "let b = 2; /* Not a purpose. */\nfunction trailed() {\n  return b;\n}\n"},
                 "heredoc")
    rec = read_live_record(root)
    got = derive_purposes(root, rec, ["h.sh::said", "h.js::quoted", "s.sh::hello", "t.sh::under", "t.js::blocked",
                                      "t.js::trailed"])
    return [("a heredoc line", got.get("h.sh::said") == ("", ""), got),
            ("a string line", got.get("h.js::quoted") == ("", ""), got),
            ("a header still reads", got.get("s.sh::hello") == ("Print the greeting the fixture checks.", "header"), got),
            ("a trailing comment", got.get("t.sh::under") == ("", "") and got.get("t.js::trailed") == ("", ""), got),
            ("a block comment", got.get("t.js::blocked") == ("Print the pair the fixture checks.", "header"), got)]


def check_held(root) -> list:
    """AC1-AC4 (TOOL-dHeldStamp-1): a row the working list lacks, as a `merge=ours` merge leaves it, is
    re-rendered with the values the compare base holds for its key; a key the base lacks takes HEAD's sha, a
    held row keeps its own, and with no base or no list at it every new key takes HEAD's sha. Main's tip is
    staged as `fx/main` beneath a commit dropping the row, which gives the base a merge commit gives. The
    environment the remote ladder reads is cleared for the plant's duration, since its verbs run in process.
    TOOL-dHeldStamp-2: the `main's row` and `held row` rows stage a count and a disposition the fallback
    never writes, so a carry that keeps only the sha reds, and `unparsable base` stages a base list whose
    `bare` row has the count `x`, so a key the working list lacks takes the count 1, HEAD's sha and `seeded`."""
    from gov_tag import run_git, write_commit
    saved = {k: v for k, v in os.environ.items() if k in ("GOV_REMOTE", "GOV_DEFAULT_BRANCH") or k.startswith("GIT_")}
    for k in saved:
        del os.environ[k]
    try:
        path = derive_pending_path(root)

        def read_rows():
            """`{key: (count, sha, disposition)}` of the list's rows."""
            return {ln.split("\t")[0]: tuple(ln.split("\t")[2:]) for ln in path.read_bytes().decode("utf-8").split("\n")
                    if ln and not ln.startswith("#")}

        def write_rows(drop, tails=None):
            """The list less `drop`'s row, and each key of `tails` given that `(count, sha, disposition)`."""
            lines = path.read_bytes().decode("utf-8").split("\n")
            fields = [ln.split("\t") for ln in lines if ln and ln.split("\t")[0] != drop]
            for f in fields:
                if tails and f[0] in tails:
                    f[2:5] = tails[f[0]]
            path.write_bytes("".join("\t".join(f) + "\n" for f in fields).encode("utf-8"))

        c0 = run_git(root, "rev-parse", "HEAD").strip()
        rc1, said1 = run_verb(run_population_write, root)
        first = read_rows()
        with_h = PLANT_FILES["a.py"] + "\n\ndef h():\n    return 4\n"
        m1 = write_commit(root, {"a.py": with_h}, "h on main")
        run_verb(run_population_write, root)
        write_rows(None, {"a.py::h": ("2", m1, "widened:x")})
        c2 = write_commit(root, {}, "the list written again")
        run_git(root, "remote", "add", "fx", "../no-remote")
        run_git(root, "update-ref", "refs/remotes/fx/main", c2)
        write_rows("a.py::h", {"a.py::g": ("3", m1, "keep:y")})
        c3 = write_commit(root, {"a.py": with_h + "\n\ndef k():\n    return 5\n"}, "the branch's list kept")
        rc5, said5 = run_verb(run_population_write, root)
        fifth = read_rows()
        write_rows("a.py::h")
        run_git(root, "update-ref", "refs/remotes/fx/main", c0)
        rc6, said6 = run_verb(run_population_write, root)
        sixth = read_rows()
        write_rows(None, {"a.py::h": ("2", c3, "widened:x"), "s.sh::bare": ("x", c0, "seeded")})
        c4 = write_commit(root, {}, "a list that does not parse")
        run_git(root, "update-ref", "refs/remotes/fx/main", c4)
        write_rows("a.py::h", {"s.sh::bare": ("1", c0, "seeded")})
        rc8, said8 = run_verb(run_population_write, root)
        eighth = read_rows()
    finally:
        os.environ.update(saved)
    at_c0, at_c3, at_c4 = ("1", c0, "seeded"), ("1", c3, "seeded"), ("1", c4, "seeded")
    return [("no base", rc1 == 0 and first.get("a.py::g") == at_c0 and first.get("s.sh::bare") == at_c0,
             (said1, first)),
            ("main's row", rc5 == 0 and fifth.get("a.py::h") == ("2", m1, "widened:x"), (said5, fifth, m1, c3)),
            ("new key", rc5 == 0 and fifth.get("a.py::k") == at_c3, (said5, fifth, c3)),
            ("held row", fifth.get("a.py::g") == ("3", m1, "keep:y") and fifth.get("s.sh::bare") == at_c0,
             (fifth, m1, c0)),
            ("no home", rc6 == 0 and sixth.get("a.py::h") == at_c3, (said6, sixth, c3)),
            ("unparsable base", rc8 == 0 and eighth.get("a.py::h") == at_c4, (said8, eighth, c4))]


PLANTS = {"derive": check_derive, "slot": check_slot, "join": check_join, "values": check_values,
          "refuse": check_refuse, "brief": check_brief, "heredoc": check_heredoc, "held": check_held}


def run_plant(case) -> int:
    """One plant over its own scratch repository: an `arm` line per check, exit 1 on any failure."""
    from gov_tag import build_scratch_dir, run_git, write_commit
    with build_scratch_dir("ce-") as top:
        root = pathlib.Path(top) / "r"
        root.mkdir()
        run_git(root, "init", "-q", "-b", "main")
        run_git(root, "config", "core.autocrlf", "false")
        write_commit(root, {**PLANT_FILES, "kit.toml": positional.derive_fixture_ledger([POPULATION])}, "plant")
        got = PLANTS[case](root)
    for name, held, shown in got:
        print(f"arm {'ok  ' if held else 'FAIL'}  code-enrich {case} {name}" + ("" if held else f" — {shown}"[:900]))
    return 0 if all(held for _n, held, _s in got) else 1


def run_selftest() -> int:
    failed = [case for case in PLANTS if run_plant(case)]
    print(f"FAIL — code-enrich plants {', '.join(failed)}" if failed else "PASS — the code purposes' plants")
    return 1 if failed else 0


def read_pending_args(args) -> tuple:
    """`pending`'s `(kit, limit, brief)`; ValueError on any other argument."""
    opts, brief, rest = {"--kit": None, "--limit": str(BRIEF_LIMIT)}, "--brief" in args, [a for a in args if a != "--brief"]
    while rest:
        flag, eq, value = rest.pop(0).partition("=")
        if flag not in opts or not (eq or rest):
            raise ValueError(f"pending takes --kit <kit>, --limit <n> and --brief, not {flag}")
        opts[flag] = value if eq else rest.pop(0)
    if not opts["--limit"].isdigit() or int(opts["--limit"]) < 1:
        raise ValueError(f"--limit takes a positive count, not {opts['--limit']}")
    return opts["--kit"], int(opts["--limit"]), brief


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else list(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")
    try:
        if args == ["--selftest"]:
            return run_selftest()
        if args[:2] == ["--fixture", "--plant"] and len(args) == 3 and args[2] in PLANTS:
            return run_plant(args[2])
        root = pathlib.Path(ti.read_git(os.getcwd(), "rev-parse", "--show-toplevel").strip())
        verbs = {"--measure": run_measure, "--check": run_check, "--write": run_population_write}
        if len(args) == 1 and args[0] in verbs:
            return verbs[args[0]](root)
        if args[:1] == ["write"] and len(args) == 2:
            return run_write(root, args[1])
        if args[:1] == ["pending"]:
            return run_pending(root, *read_pending_args(args[1:]))
        raise ValueError("usage: code_enrich.py write <file> | pending [--kit <kit>] [--limit <n>] [--brief] | "
                         f"--measure | --check | --write | --fixture --plant {'|'.join(PLANTS)} | --selftest")
    except REFUSALS as exc:
        print(f"code-enrich: refused · {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
