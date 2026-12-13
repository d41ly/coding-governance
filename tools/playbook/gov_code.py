"""gov_code — the code record's reader, `gov code` and `gov map code` (TOOL-dLinkedLibrary-14).

    python gov_code.py show|callers|tests <target>      a definition and its purpose, the calls and mentions into it, its tests
    python gov_code.py where <word> [-- <pathspec>...]  each tracked file holding the word whole, and its count
    python gov_code.py map [<kit>]                      the code namespace by kit, or one kit's definitions
    python gov_code.py --fixture --plant <case> | --selftest

A target is `<path>::<qualified name>`, a path, or a name whose qualified name is it or ends `.<name>`. Every verb
but `where` reads `code_record.derive_code_record`; on a degraded record, or a file whose `none:<ext>` the record's
`languages` cell holds, `show`, `callers` and `tests` print why and fall to `where`, one `git grep` (`scan_words`).
Exit 0 a finding, 1 `none — <target>`, 2 a refusal on standard error. The user page is `help/code.md` in gov.
"""
from __future__ import annotations

import collections
import contextlib
import io
import os
import pathlib
import re
import subprocess
import sys

KIT_DIR = pathlib.Path(os.path.abspath(__file__)).parent
if str(KIT_DIR) not in sys.path:
    sys.path.insert(0, str(KIT_DIR))

import code_enrich as ce  # noqa: E402
import code_record as cr  # noqa: E402
import extract_code as xc  # noqa: E402
import tag_index as ti  # noqa: E402
from policy_value import PolicyRefused  # noqa: E402

REFUSALS = (cr.CodeRecordError, PolicyRefused, ti.TagError, OSError)


# >>> scan_words_py -- canonical copy: scan_words.py in the gov lib dir (byte-identical; gated)
def scan_words(root, words, pathspecs):
    """`(hits, None)`, `hits` each matched word's `{path: count}` over the tracked files `pathspecs` names, every
    one when it is empty; `({}, None)` on no match, git's exit 1; `(None, <git's last stderr line>)` on any exit
    above 1, which judges nothing. `-z` splits a path from its match by NUL, never by a ':' a path may hold."""
    if not words:
        return {}, None
    got = subprocess.run(["git", "-C", str(root), "grep", "-o", "-z", "-w", "-F", "-f", "-", "--", *pathspecs],
                         input="".join(w + "\n" for w in words), capture_output=True, text=True,
                         encoding="utf-8", errors="replace")
    if got.returncode > 1:
        return None, ((got.stderr or "").strip().splitlines() or [f"exit {got.returncode}"])[-1]
    hits: dict = {}
    for line in got.stdout.splitlines():
        path, _, match = line.partition("\0")
        held = hits.setdefault(match.strip(), {})
        held[path] = held.get(path, 0) + 1
    return hits, None
# <<< scan_words_py


# ------------------------------------------------------------------------------------------ the readers

def check_target(target) -> None:
    """Refuse a target no row can name: empty, holding white space, or a key missing its path or its name."""
    path, sep, qual = target.partition("::")
    if not target or any(c.isspace() for c in target) or (sep and not (path and qual)):
        raise cr.CodeRecordError(f"{target!r} is no target: pass <path>::<qualified name>, a path, or a name")


def resolve_target(rec, target) -> tuple:
    """`(form, keys)`: the form `key`, `file` or `name`, and the definition keys `target` resolves to, a file's in
    line order, each key once."""
    rows = rec.code_row
    if "::" in target:
        return "key", [r[1] for r in rows if r[1] == target][:1]
    if target in {f[0] for f in rec.code_file}:
        return "file", list(dict.fromkeys(r[1] for r in sorted((r for r in rows if r[0] == target), key=lambda r: r[4])))
    return "name", list(dict.fromkeys(r[1] for r in rows if r[3] == target or r[3].endswith("." + target)))


def derive_floor(rec, target) -> tuple:
    """`(head, name)`: S6's floor line for `target`, "" where the record answers it, and the word `where` reads: the
    last name segment, or a path target's file name less its extension."""
    path, _, qual = target.partition("::")
    if not qual and target not in {p for p, _b in rec.inputs["entries"]}:
        path = ""
    base = path.rsplit("/", 1)[-1]
    name = qual.rsplit(".", 1)[-1] if qual else (base.rpartition(".")[0] or base) if path else target.rsplit(".", 1)[-1]
    meta = rec.code_meta
    if meta["degraded"]:
        return f"degraded — {meta['degraded']} · gov code where {name}", name
    ext = xc.ext_of(path) if path else ""
    if ext and f"none:{ext}" in meta["languages"].split(","):
        return f"not extracted for {ext} · gov code where {name}", name
    return "", name


def derive_callers(rec, key) -> list:
    """S3's lines: each `calls` edge into `key`, then each `mention` of its last name segment, apart, since a
    mention is unresolved."""
    name = key.rpartition("::")[2].rsplit(".", 1)[-1]
    calls = sorted((s.partition("::")[0], n, s) for s, t, kind, n in rec.code_edge if kind == "calls" and t == key)
    named = sorted((s.partition("::")[0], n) for s, t, kind, n in rec.code_edge if kind == "mention" and t == name)
    return [f"calls — {s} · {p}:{n}" for p, n, s in calls] + [f"mentions — {p}:{n} · {name}" for p, n in named]


def derive_callees(rec, key) -> list:
    """The keys `key` calls, sorted, each once."""
    return sorted({t for s, t, kind, _n in rec.code_edge if kind == "calls" and s == key})


def derive_tests(rec, key) -> list:
    """S4's lines: each `tests` edge into `key`."""
    got = sorted((s.partition("::")[0], n, s) for s, t, kind, n in rec.code_edge if kind == "tests" and t == key)
    return [f"tests — {p}:{n} · {s}" for p, n, s in got]


def render_code_map(rec, kit=None) -> list:
    """S8's level-1 lines: one per kit holding a code file, or, given `kit`, one per definition of that kit. A kit
    is `code_file`'s `kit` cell, the files under no kit counted as the kit `-`."""
    home = {p: k or "-" for p, _b, _l, k, _t, _s in rec.code_file}
    owner = {r[1]: home.get(r[0], "-") for r in rec.code_row}
    if kit is not None:
        into = collections.Counter((t, kind) for _s, t, kind, _n in rec.code_edge if kind in ("calls", "tests"))
        return [f"- {k} · {into[(k, 'calls')]} calls, {into[(k, 'tests')]} tests" for k, h in owner.items() if h == kit]
    files = collections.Counter(home[p] for p, _b, lang, _k, _t, why in rec.code_file if lang and not why)
    defs = collections.Counter(owner.values())
    return [f"- code.{k} — {files[k]} files · {defs[k]} definitions · gov map code.{k}" for k in sorted(set(files) | set(defs))]


# ------------------------------------------------------------------------------------------ the verbs

def render_purpose(purpose, source) -> str:
    """S8 of TOOL-dLinkedLibrary-15: a `show` line's last cell, the purpose `code_enrich.derive_purposes` gives."""
    return f"{purpose} (stale)" if source == "stale" else purpose or "purpose pending"


def print_lines(lines, target) -> int:
    print("\n".join(lines) if lines else f"none — {target}")
    return 0 if lines else 1


def print_where(root, word, pathspecs=()) -> int:
    """`where`: one `<path> · <n>` line per tracked file holding `word` whole."""
    if not word or any(c.isspace() for c in word):
        raise cr.CodeRecordError(f"{word!r} is no word: pass one word, holding no white space")
    hits, said = scan_words(root, [word], list(pathspecs))
    if hits is None:
        raise cr.CodeRecordError(f"git grep failed: {said}")
    return print_lines([f"{p} · {n}" for p, n in sorted(hits.get(word, {}).items())], word)


def print_definition(root, verb, target, ceiling=cr.CODE_RUN_CEILING) -> int:
    """`show`, `callers` or `tests` of `target`: the floor where the record cannot answer, else the verb's lines."""
    check_target(target)
    rec = cr.derive_code_record(root, "HEAD", ceiling=ceiling)
    head, name = derive_floor(rec, target)
    if head:
        print(head)
        return print_where(root, name)
    form, keys = resolve_target(rec, target)
    # TOOL-dLinkedLibrary-52 S47: a bare name resolving to no key may be defined in a language no extractor
    # reads, so where the record lists one it answers with the floor and `where`'s hits, never a false `none`
    unread = [lang[len("none:"):] for lang in rec.code_meta["languages"].split(",") if lang.startswith("none:")]
    if form == "name" and not keys and unread:
        print(f"not extracted for {', '.join(unread)} · gov code where {name}")
        return print_where(root, name)
    if verb == "show":
        first: dict = {}
        for r in rec.code_row:
            first.setdefault(r[1], r)
        said = ce.derive_purposes(root, rec, keys)
        return print_lines([f"{k} · {first[k][2]} · {first[k][0]}:{first[k][4]}-{first[k][5]} · hash {first[k][6][:8]}"
                            f" · {render_purpose(*said[k])}" for k in keys], target)
    if form == "file":
        raise cr.CodeRecordError(f"{target} is a file and {verb} reads one definition: pass <path>::<qualified name>")
    if len(keys) > 1:
        raise cr.CodeRecordError(f"{target} names {len(keys)} definitions, {', '.join(keys)}: pass one of them")
    return print_lines((derive_callers if verb == "callers" else derive_tests)(rec, keys[0]) if keys else [], target)


def print_map(root, kit=None, ceiling=cr.CODE_RUN_CEILING) -> int:
    """`map [<kit>]`: `render_code_map`'s lines, `none — <kit>` for a kit holding no definition."""
    rec = cr.derive_code_record(root, "HEAD", ceiling=ceiling)
    if rec.code_meta["degraded"]:
        raise cr.CodeRecordError(f"the record is degraded, {rec.code_meta['degraded']}: gov code where <word> reads the tree")
    return print_lines(render_code_map(rec, kit), kit or "the code namespace")


# ------------------------------------------------------------------------------------------ the plants

#: S9's scratch repository: `a.py`, `b.py` calling `f` and mentioning `h`, a test, a Go file and the kit `kx/`
PLANT_FILES = {
    "a.py": "def f():\n    return 1\n\n\nclass Base:\n    def g(self):\n        return 2\n\n    def h(self):\n        return 3\n",
    "b.py": "from a import f\n\n\ndef main(obj):\n    f()\n    return obj.h()\n",
    "test_a.py": "from a import f\n\n\ndef test_f():\n    f()\n",
    "x.go": "package x\n\nfunc Run() {\n}\n",
    "kx/kit.toml": 'id = "kx"\n',
    "kx/k.py": "def k():\n    return 1\n",
}


def run_verb(fn, *args) -> tuple:
    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        try:
            rc = fn(*args)
        except REFUSALS as exc:
            rc = 2
            print(f"refused · {exc}")
    return rc, out.getvalue().splitlines()


def check_show(root) -> list:
    rc, key = run_verb(print_definition, root, "show", "a.py::Base.g")
    rc2, bare = run_verb(print_definition, root, "show", "g")
    rc3, file = run_verb(print_definition, root, "show", "a.py")
    want = re.compile(r"a\.py::Base\.g · function · a\.py:\d+-\d+ · hash [0-9a-f]{8} · purpose pending")
    return [("key", rc == 0 and len(key) == 1 and bool(want.fullmatch(key[0])), key),
            ("bare method name", rc2 == 0 and bare == key, bare),
            ("file in line order", rc3 == 0 and [ln.split(" · ")[0] for ln in file]
             == ["a.py::f", "a.py::Base", "a.py::Base.g", "a.py::Base.h"], file)]


def check_callers(root) -> list:
    from gov_tag import write_commit
    rc, f = run_verb(print_definition, root, "callers", "f")
    rc2, h = run_verb(print_definition, root, "callers", "h")
    rc3, _ = run_verb(print_definition, root, "callers", "a.py")
    callees = derive_callees(cr.derive_code_record(root), "b.py::main")
    write_commit(root, {"c.py": "def f():\n    return 0\n"}, "a second f")
    rc4, two = run_verb(print_definition, root, "callers", "f")
    return [("calls", rc == 0 and any(ln.startswith("calls — b.py::main · ") for ln in f)
             and any(ln.startswith("calls — test_a.py::test_f · ") for ln in f) and not any("mentions" in ln for ln in f), f),
            ("a mention is no call", rc2 == 0 and len(h) == 1 and bool(re.fullmatch(r"mentions — b\.py:\d+ · h", h[0])), h),
            ("a file target refuses", rc3 == 2, rc3),
            ("callees", callees == ["a.py::f"], callees),
            ("an ambiguous name refuses", rc4 == 2 and "a.py::f" in two[0] and "c.py::f" in two[0], two)]


def check_tests(root) -> list:
    rc, f = run_verb(print_definition, root, "tests", "f")
    rc2, g = run_verb(print_definition, root, "tests", "Base.g")
    rc3, s = run_verb(print_definition, root, "show", "Base.g")
    return [("tested", rc == 0 and len(f) == 1 and bool(re.fullmatch(r"tests — test_a\.py:\d+ · test_a\.py::test_f", f[0])), f),
            ("untested", rc2 == 1 and g == ["none — Base.g"], g),
            ("dotted name", rc3 == 0 and len(s) == 1 and s[0].startswith("a.py::Base.g · function · "), s)]


def check_where(root) -> list:
    rc, f = run_verb(print_where, root, "f")
    rc2, one = run_verb(print_where, root, "f", ["b.py"])
    rc3, part = run_verb(print_where, root, "Ru")
    rc4, bad = run_verb(print_where, root, "f", [":(nonsense)x"])
    return [("whole words", rc == 0 and f == ["a.py · 1", "b.py · 2", "test_a.py · 2"], f),
            ("pathspec", rc2 == 0 and one == ["b.py · 2"], one),
            ("a part of a word is no match", rc3 == 1 and part == ["none — Ru"], part),
            ("a git failure refuses", rc4 == 2, bad)]


def check_floor(root) -> list:
    rc, low = run_verb(print_definition, root, "callers", "f", 0.0)
    rc2, go = run_verb(print_definition, root, "show", "x.go::Run")
    rc3, bare = run_verb(print_definition, root, "show", "Run")   # TOOL-dLinkedLibrary-52 AC21
    return [("degraded", rc == 0 and low == ["degraded — time ceiling · gov code where f", "a.py · 1", "b.py · 2",
                                             "test_a.py · 2"], low),
            ("not extracted", rc2 == 0 and go == ["not extracted for go · gov code where Run", "x.go · 1"], go),
            ("a bare name in an unextracted language", rc3 == 0
             and bare == ["not extracted for go · gov code where Run", "x.go · 1"], bare)]


def check_map(root) -> list:
    rc, top = run_verb(print_map, root)
    held = {m[1]: (int(m[2]), int(m[3])) for m in (re.fullmatch(
        r"- code\.(\S+) — (\d+) files · (\d+) definitions · gov map code\.(\S+)", ln) for ln in top) if m and m[1] == m[4]}
    rc2, kx = run_verb(print_map, root, "kx")
    rc3, loose = run_verb(print_map, root, "-")
    return [("kits", rc == 0 and len(held) == len(top) and held.get("kx") == (1, 1) and held.get("-") == (3, 6), top),
            ("one kit", rc2 == 0 and len(kx) == held.get("kx", (0, -1))[1] and kx[0].startswith("- kx/k.py::k · "), kx),
            ("no kit", rc3 == 0 and len(loose) == held.get("-", (0, -1))[1]
             and "- a.py::f · 2 calls, 1 tests" in loose, loose)]


PLANTS = {"show": check_show, "callers": check_callers, "tests": check_tests, "where": check_where,
          "floor": check_floor, "map": check_map}


def run_plant(case) -> int:
    """One plant over its own scratch repository: an `arm` line per check, exit 1 on any failure."""
    from gov_tag import build_scratch_dir, run_git, write_commit
    with build_scratch_dir("gc-") as top:
        root = pathlib.Path(top) / "r"
        root.mkdir()
        run_git(root, "init", "-q", "-b", "main")
        run_git(root, "config", "core.autocrlf", "false")
        write_commit(root, PLANT_FILES, "plant")
        got = PLANTS[case](root)
    for name, held, shown in got:
        print(f"arm {'ok  ' if held else 'FAIL'}  gov-code {case} {name}" + ("" if held else f" — {shown}"[:900]))
    return 0 if all(held for _n, held, _s in got) else 1


def run_selftest() -> int:
    failed = [case for case in PLANTS if run_plant(case)]
    print(f"FAIL — gov-code plants {', '.join(failed)}" if failed else "PASS — the code reader's plants")
    return 1 if failed else 0


def main(argv=None) -> int:
    args = sys.argv[1:] if argv is None else list(argv)
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")
    verb, rest = (args[0], args[1:]) if args else ("", [])
    try:
        if args == ["--selftest"]:
            return run_selftest()
        if args[:2] == ["--fixture", "--plant"] and len(args) == 3 and args[2] in PLANTS:
            return run_plant(args[2])
        root = pathlib.Path(ti.read_git(os.getcwd(), "rev-parse", "--show-toplevel").strip())
        if verb in ("show", "callers", "tests") and len(rest) == 1:
            return print_definition(root, verb, rest[0])
        if verb == "where" and rest and (len(rest) == 1 or rest[1] == "--"):
            return print_where(root, rest[0], rest[2:])
        if verb == "map" and len(rest) <= 1:
            return print_map(root, rest[0] if rest else None)
        raise cr.CodeRecordError("usage: gov_code.py show|callers|tests <target> | where <word> [-- <pathspec>...] | "
                                 f"map [<kit>] | --fixture --plant {'|'.join(PLANTS)} | --selftest")
    except REFUSALS as exc:
        print(f"gov-code: refused · {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
