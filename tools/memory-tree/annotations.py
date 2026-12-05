#!/usr/bin/env python3
"""annotations — the checks over the machine annotations of tracked text (shared interface I10).

    python annotations.py check [--only <arm>]
    python annotations.py --selftest

`check` runs each arm of ARMS from the repository holding the working directory, every finding line
opening `annotations: <arm>: `. One arm today, `markers` (TOOL-dLinkedLibrary-12): every `gov` marker
word of the tracked text outside MEMORY_ROOT, found by the playbook-render kit's `marker` extractor
(`record_extract.py`'s extract_marker, reached at call time through `record_find`), one trailing hyphen
stripped so a stem written as a prefix reads as its stem, graded both ways against the member registry
`marker-words.toml` beside this file: a word no row declares is red at its path and line, and so is a
row whose word no file carries. A row whose `reader` is `none` prints `unread` and does not red. The
registry is read by `read_marker_words`, which refuses a row missing a field, a duplicate word, a word
outside the tag grammar's `seg`, a kind outside the five, or a reader that is neither `none` nor a
tracked path. A reader under the tool root is spelled `{prefix}/<path under the tool root>` and is
resolved against this kit's own tool root, the parent of `tree_lib.kit_rel()`; a reader outside it is
spelled as its repository path.

Exit: 0 green · 1 a refusal, or an `unarmed` population (no word found, no row read) · 2 the
playbook-render kit does not resolve, one `refused` line naming it.
WHAT IT DOES NOT CHECK: that a row's `reader` still reads its word, or that its `reads` line is true;
a word quoted under MEMORY_ROOT, which marks nothing; a file git calls tracked but the checkout lacks;
the install-prefix spelling of a reader, which `check-install-prefix.sh` bans, so a bare reader under
the tool root that resolves is read as valid here.
"""
from __future__ import annotations

import os
import pathlib
import posixpath
import re
import sys
import tomllib

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import history_store  # noqa: E402  the kit's scratch base, build_scratch_dir, for the selftest
import record_find  # noqa: E402  the one reach of the playbook-render kit, taken inside a call
import tree_lib  # noqa: E402  the conf parser, the memory root, the kit's location and the git reader


def read_tracked_paths(root) -> list:
    """Every path git tracks at `root`, repo-relative; OSError naming the git call where it fails."""
    out = tree_lib.read_git_output(str(root), ["ls-files", "-z"])
    return [p for p in out.decode("utf-8").split("\0") if p]


def read_marker_words(root, path=None, tracked=None) -> tuple:
    """`(rows, refusals)`: the registry's well-formed `[[marker]]` rows, and one line per row refused,
    naming the row and its reader as written. `path` is the registry, `marker-words.toml` beside this
    file by default; `tracked` the tracked paths at `root`, read from git where None. An unreadable
    registry is one refusal."""
    path = pathlib.Path(path or pathlib.Path(os.path.abspath(__file__)).with_name("marker-words.toml"))
    try:
        data = tomllib.loads(path.read_text(encoding="utf-8"))
    except OSError as exc:
        return [], [f"the registry {path.name} does not read: {exc.strerror or exc}"]
    except tomllib.TOMLDecodeError as exc:
        return [], [f"the registry {path.name} is not TOML: {exc}"]
    if tracked is None:
        tracked = set(read_tracked_paths(root))
    tool_root = posixpath.dirname(tree_lib.kit_rel())   # `{prefix}/` stands for it
    kinds = ("marker", "pair", "waiver", "fixture", "label")
    rows, bad, seen = [], [], set()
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
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]*", word):   # the tag grammar's `seg`, which this kit may not import
            why.append("its word is outside [a-z0-9][a-z0-9-]*")
        elif word in seen:
            why.append("its word has a row already")
        seen.add(word)
        if row["kind"] not in kinds:
            why.append(f"its kind {row['kind']} is none of {', '.join(kinds)}")
        reader = written
        if written.startswith("{prefix}/"):
            reader = posixpath.join(tool_root, written[len("{prefix}/"):])
        if reader != "none" and reader not in tracked:
            why.append(f"its reader {written} is neither none nor a tracked path")
        if why:
            bad.append(f"{name}: {'; '.join(why)}")
        else:
            rows.append(row)
    return rows, bad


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
    rows, bad = read_marker_words(root, registry, set(tracked))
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
    out += [f"{say}{w} is registered and appears nowhere" for w in declared if w not in sites]
    notes = [f"{say}unread — {w}: {r['reads']}" for w, r in declared.items() if r["reader"] == "none"]
    if out:
        return 1, notes + out
    return 0, notes + [f"{say}OK — {len(sites)} words outside {memroot}/, each a registered row"]


ARMS = {"markers": check_marker_words}   # TOOL-dLinkedLibrary-4 and -17 add theirs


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
    malformed row each way, an untracked reader in each spelling, a word quoted under the memory root,
    and an empty population, each case beside the clean tree it breaks. The clean tree's reader is
    spelled `{prefix}/`, so a reader read unresolved reds it. The plants are composed here, so this
    file carries none."""
    mark, reg = "gov" + ":", "marker-words.toml"
    row = ('[[marker]]\nword = "{0}"\nreader = "{1}"\nreads = "a probe"\nkind = "{2}"\n'
           'owner = "TOOL-dLinkedLibrary-12"\n')
    tool_root = posixpath.dirname(tree_lib.kit_rel())
    reader, spelled = posixpath.join(tool_root, "probe/reader.sh"), "{prefix}/probe/reader.sh"
    quote, plant = "memory/rec.md", "src/planted.py"
    clean = {reader: f"# {mark}alpha-word\n", quote: f"quotes {mark}planted-word\n",
             reg: row.format("alpha-word", spelled, "marker")}
    cases = [  # (name, files over `clean`, conf, exit, the line the check must print)
        ("clean", {}, {}, 0, "markers: OK"),
        ("bare-reader", {reg: row.format("alpha-word", reader, "marker")}, {}, 0, "markers: OK"),
        ("quoted-word-counted", {}, {"MEMORY_ROOT": "records"}, 1,
         f"unregistered gov: word planted-word at {quote}:{1}"),   # joined at run time: no path:line here
        ("planted-word", {plant: f"x = 1\n# {mark}planted-word\n"}, {}, 1,
         f"unregistered gov: word planted-word at {plant}:{2}"),
        ("stem", {"src/stem.sh": f"sed '/{mark}alpha-word-/d'\n"}, {}, 0, "markers: OK"),
        ("never-written", {reg: row.format("alpha-word", spelled, "marker")
                                + row.format("never-written", "none", "marker")},
         {}, 1, "never-written is registered and appears nowhere"),
        ("untracked-bare-reader", {reg: row.format("alpha-word", "src/gone.sh", "marker")},
         {}, 1, "row 1 (alpha-word): its reader src/gone.sh is neither none nor a tracked path"),
        ("untracked-prefix-reader", {reg: row.format("alpha-word", "{prefix}/probe/gone.sh", "marker")},
         {}, 1, "row 1 (alpha-word): its reader {prefix}/probe/gone.sh is neither none nor a tracked path"),
        ("other-kind", {reg: row.format("alpha-word", spelled, "other")},
         {}, 1, "row 1 (alpha-word): its kind other is none of"),
        ("duplicate", {reg: row.format("alpha-word", spelled, "marker") + row.format("alpha-word", "none", "marker")},
         {}, 1, "row 2 (alpha-word): its word has a row already"),
        ("missing-field", {reg: '[[marker]]\nword = "alpha-word"\nreader = "none"\n'},
         {}, 1, "row 1 (alpha-word) lacks reads, kind, owner"),
        ("unarmed", {reader: "nothing\n"}, {}, 1, "markers: unarmed — no marker word"),
    ]
    failed = []
    with history_store.build_scratch_dir(prefix="annotations-") as base:
        for name, over, conf, want_code, want in cases:
            root = build_scratch_tree(base, name, {**clean, **over})
            code, lines = check_marker_words(root, conf, pathlib.Path(root) / reg)
            if code != want_code or not any(want in ln for ln in lines):
                failed.append(f"annotations: selftest: {name}: exit {code}, wanted {want_code} and `{want}`: {lines}")
    print("\n".join(failed) or f"annotations: selftest: OK — {len(cases)} cases")
    return 1 if failed else 0


def main(argv) -> int:
    if argv == ["--selftest"]:
        return run_selftest()
    only = argv[2] if len(argv) == 3 and argv[1] == "--only" else None
    if not argv or argv[0] != "check" or (len(argv) > 1 and only not in ARMS):
        print(f"usage: annotations.py check [--only {'|'.join(ARMS)}] | --selftest", file=sys.stderr)
        return 2
    try:
        root = tree_lib.read_git_output(os.getcwd(), ["rev-parse", "--show-toplevel"]).decode("utf-8").strip()
    except OSError as exc:
        print(f"annotations: refused — no repository holds {os.getcwd()}: {exc}")
        return 2
    conf, conf_path = {}, pathlib.Path(root) / ".memory-tree.conf"
    if conf_path.is_file():
        tree_lib.parse_conf(conf_path.read_text(encoding="utf-8"), conf)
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
