"""region — the marker-region factory (TOOL-dLinkedLibrary-18 S2, S7).

The canonical copy. `<prefix>/lib/` is gov-internal and ships nothing, so every Python reader of a
marker-delimited region carries the block below INLINE, byte-identical, and
`<prefix>/lib/resolve-python.test.sh`'s parity table reds a copy that drifts. Its shell twin is
`region.sh` and its JavaScript twin `region.js`, both beside this file; the memory-tree kit's
`marker-contract.test.sh` holds the three to one case table.

THE CONTRACT. A line IS a marker when, one trailing CR stripped, it equals the marker exactly, its
leading spaces included; a `labelled` call also takes the marker, one space and any text. A line that
begins with the marker and is neither is MALFORMED and refused. A pair is exactly one open and one
close, the close after the open; anything else is refused naming the marker and the rule.

    python region.py --census    # every region-parsing site outside the factory, exit 1 when any

The census is the query of the unit's spec §4 over the tracked tree of the repository the working
directory sits in: a module-level marker constant used as the argument of a string method or as an
operand of `in`, `not in` or `==` (read with `ast` for Python, a regex for JavaScript, an indented
`const` included); in Python, by behaviour, an `==` with a parameter named for a mark, an open or a
close, inside a `def` that splits text (TOOL-dLinkedLibrary-45 S2), so a parser taking its markers as
arguments is seen with no constant; and, in any tracked file, an awk marker test, an awk equality test
raising a flag, a `GEN_REGION_AWK=` assignment or a `>>> ` opener read by a regex. A hit inside this
module's twins or inside a factory block is the factory, not a site.

A hit outside the factory is EXCLUDED by the first rule of `check_exclusion` it matches
(TOOL-dLinkedLibrary-43 S2), in the order X3, X2, X4, X6, X5, and printed as `excluded X<n> — ...`,
counted beside the sites and never in them: X3 a comment; X2 a constant whose value is a `## `
heading; X4 a `>>> ` pattern a `grep -l`, `-c` or `-q` takes with no `|` or `;` between, or a Python
line reading `>>> ` and no `<<< `; X6 a `>>> ` pattern naming only stems of the parity suite's
`PARITY_ROWS` beside this file, a read of a block whose bytes the parity rows hold to its canonical; X5
a Python presence test, a comparison that is the test of an `if`, `while` or conditional expression,
an operand of `and`, `or` or `not`, or a comprehension's condition. WHAT X6 DOES NOT CHECK: the
slicing reader's own contract, which reads the block as loosely as it is written.
"""
import ast
import os
import re
import subprocess
import sys


# >>> region_py -- canonical copy: region.py in the gov lib dir (byte-identical; gated)
import collections


class RegionError(ValueError):
    """A marker region refused. `rule` is `absent`, `malformed`, `count`, `order`, `nesting`,
    `orphan`, `unclosed`, `crossed`, `mismatched` or `body`; the message names the marker and the rule, and a
    reader with a fallback for an absent region keeps it by catching the `absent` rule."""

    def __init__(self, message, rule):
        super().__init__(message)
        self.rule = rule


class Span(collections.namedtuple("Span", "family name open close depth")):
    """One span of a marker family: the family's index in the list given, its name, the 0-based
    open and close line indexes, and its depth, 1 for an outermost span."""
    __slots__ = ()


def check_marker_line(line, mark, labelled=False):
    """True when `line`, ONE trailing CR stripped, is the marker `mark`: equal to it, or, `labelled`,
    `mark`, one space and any text. One CR, never all of them: awk's `sub(/\\r$/, "")` removes one."""
    line = line[:-1] if line.endswith("\r") else line
    return line == mark or (labelled and line.startswith(mark + " "))


def scan_pair(lines, open_mark, close_mark, labelled=False):
    """`(o, c)`, the 0-based indexes of the one open and the one close marker line of `lines`, the
    close after the open; RegionError naming the marker and the rule otherwise."""
    found = {open_mark: [], close_mark: []}
    for i, line in enumerate(lines):
        hit = [m for m in found if check_marker_line(line, m, labelled)]
        if hit:
            found[hit[0]].append(i)
            continue
        bare = line[:-1] if line.endswith("\r") else line
        for m in found:
            if bare.startswith(m):
                raise RegionError("line %d: %r begins with the marker %r and is not it, so it is a "
                                  "malformed marker" % (i + 1, bare, m), "malformed")
    opens, closes = found[open_mark], found[close_mark]
    if not opens and not closes:
        raise RegionError("no %r / %r marker pair" % (open_mark, close_mark), "absent")
    if len(opens) != 1 or len(closes) != 1:
        raise RegionError("%d %r and %d %r marker line(s), where a pair is exactly one of each"
                          % (len(opens), open_mark, len(closes), close_mark), "count")
    if closes[0] < opens[0]:
        raise RegionError("the %r marker at line %d precedes its open %r at line %d"
                          % (close_mark, closes[0] + 1, open_mark, opens[0] + 1), "order")
    return opens[0], closes[0]


def read_region(text, open_mark, close_mark, labelled=False):
    """The lines of `text` between its one marker pair, as split on newline; RegionError otherwise."""
    lines = text.split("\n")
    o, c = scan_pair(lines, open_mark, close_mark, labelled)
    return lines[o + 1:c]


def set_region(text, open_mark, close_mark, body, labelled=False):
    """`text` with `body` written between its one marker pair, both marker lines and every byte
    outside them kept; RegionError, before any write, otherwise. `body` is the text from the open
    line's newline to the close line: `""` writes no line, and a body not ending in a newline gets one.
    A body line that begins with either marker, the prefix `scan_pair` reads as a marker or a MALFORMED
    one, is refused under the rule `body`, naming it, since the write would leave a pair no later read
    accepts."""
    lines = text.split("\n")
    o, c = scan_pair(lines, open_mark, close_mark, labelled)
    for i, line in enumerate(body.split("\n")):
        for m in (open_mark, close_mark):
            if line.startswith(m):
                raise RegionError("body line %d: %r begins with the marker %r, so the written region would "
                                  "hold a marker line" % (i + 1, line, m), "body")
    if body and not body.endswith("\n"):
        body += "\n"
    return "\n".join(lines[:o + 1]) + "\n" + body + "\n".join(lines[c:])


def scan_regions(text, open_mark, close_mark, labelled=False):
    """`[(o, c), ...]`, every pair of a repeated, non-nested region in file order; RegionError on a
    malformed marker, an open inside another, a close with none open, or an open never closed."""
    pairs, at = [], None
    for i, line in enumerate(text.split("\n")):
        bare = line[:-1] if line.endswith("\r") else line
        if check_marker_line(line, open_mark, labelled):
            if at is not None:
                raise RegionError("line %d: %r opens inside another, opened at line %d"
                                  % (i + 1, open_mark, at + 1), "nesting")
            at = i
        elif check_marker_line(line, close_mark, labelled):
            if at is None:
                raise RegionError("line %d: %r closes with none open" % (i + 1, close_mark), "orphan")
            pairs.append((at, i))
            at = None
        elif bare.startswith(open_mark) or bare.startswith(close_mark):
            raise RegionError("line %d: %r begins with a marker and is not one, so it is a malformed "
                              "marker" % (i + 1, bare), "malformed")
    if at is not None:
        raise RegionError("line %d: %r is never closed" % (at + 1, open_mark), "unclosed")
    return pairs


def scan_family(text, families):
    """`[Span, ...]` in file order: every span of the marker families given, each family
    `(open_lead, close_lead, tail)`, a marker being its lead, a name of `[A-Za-z0-9_.-]`, then `tail`
    exactly, or with `tail` None nothing or a space and any text. Spans nest by depth across every
    family; RegionError on a malformed marker, an orphan close, an unclosed open, a crossed pair and a
    close naming another name."""
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.-")
    stack, spans = [], []
    for i, line in enumerate(text.split("\n")):
        bare = line[:-1] if line.endswith("\r") else line
        for f, (open_lead, close_lead, tail) in enumerate(families):
            closing = bare.startswith(close_lead)
            if not closing and not bare.startswith(open_lead):
                continue
            rest = bare[len(close_lead if closing else open_lead):]
            n = 0
            while n < len(rest) and rest[n] in allowed:
                n += 1
            name, after = rest[:n], rest[n:]
            if tail is None:
                bad = after != "" and not after.startswith(" ")
            else:
                bad = after != tail
            if not name or bad:
                raise RegionError("line %d: %r begins with the marker %r and is not one, so it is a "
                                  "malformed marker" % (i + 1, bare, close_lead if closing else open_lead),
                                  "malformed")
            if not closing:
                stack.append((f, name, i))
            elif not stack:
                raise RegionError("line %d: %r closes with none open, an orphan close" % (i + 1, bare),
                                  "orphan")
            elif stack[-1][:2] != (f, name):
                held = [s for s in stack if s[:2] == (f, name)]
                if held:
                    raise RegionError("line %d: %r closes across %r opened at line %d, a crossed pair"
                                      % (i + 1, bare, families[stack[-1][0]][0] + stack[-1][1],
                                         stack[-1][2] + 1), "crossed")
                raise RegionError("line %d: %r closes, but the open one is %r at line %d, a close "
                                  "naming another name" % (i + 1, bare, families[stack[-1][0]][0]
                                                           + stack[-1][1], stack[-1][2] + 1),
                                  "mismatched")
            else:
                f0, name0, at = stack.pop()
                spans.append(Span(f0, name0, at, i, len(stack) + 1))
            break
    if stack:
        f, name, at = stack[-1]
        raise RegionError("line %d: %r is never closed, an unclosed open"
                          % (at + 1, families[f][0] + name), "unclosed")
    return sorted(spans, key=lambda s: s.open)
# <<< region_py


# --------------------------------------------------------------------------- the census (S7)
# The factory's own files and blocks, which are the factory and never a site; the files are the three
# twins beside this one, their paths derived from its location, never spelled.
FACTORY_EXTS = ("py", "sh", "js")
FACTORY_STEMS = ("region_py", "region_sh", "gen_region_awk", "region_js")
# The spec's two queries. The first picks the constants; its use is read by `ast` (Python) or by the
# JavaScript regexes below; the second is read line by line in every tracked file.
CONSTANT_NAME_RE = re.compile(r"^[A-Z_]*(OPEN|CLOSE|BEGIN|END|MARK)[A-Z_]*$")
SHELL_SITE_RE = re.compile(r"index\(ln, ?[oc]\) ?== ?1|^GEN_REGION_AWK=|\^# >>> |\(\?:#\|//\) >>> "
                           r"|\$0 ?== ?[A-Za-z_]\w* *\{ *[A-Za-z_]\w* *= *1\b")
STRING_METHODS = ("find", "rfind", "index", "count", "split", "startswith", "endswith", "partition",
                  "indexOf")
JS_CONSTANT_RE = re.compile(r"^\s*(?:const|let|var)\s+([A-Z_]*(?:OPEN|CLOSE|BEGIN|END|MARK)[A-Z_]*)\s*=\s*"
                            r"['\"`]((?:<!--|#).*)")
COMPARE_OPS = {ast.In: "in", ast.NotIn: "not in", ast.Eq: "=="}
# The exclusions (TOOL-dLinkedLibrary-43 S2), tried in this order, the first match winning. X6 reads the
# parity suite beside this file, whose `PARITY_ROWS` names every block held byte-identical to a canonical.
EXCLUSION_ORDER = ("X3", "X2", "X4", "X6", "X5")
EXCLUSION_WHY = {"X3": "a comment", "X2": "a heading constant", "X4": "a copy discovery or an opener test",
                 "X6": "a parity-block read", "X5": "a presence test"}
PARITY_SUITE = "resolve-python.test.sh"
# A grep or git grep with no `|` or `;` after it, so the text that follows is its argument; and its flag.
GREP_ARG_RE = re.compile(r"(?<![\w-])grep(?![\w-])([^|;]*)$")
GREP_FLAG_RE = re.compile(r"(?<![\w-])-[A-Za-z]*[lcq][A-Za-z]*(?![\w-])")
# A stem after `>>> `: letters, digits, `_`, and one parenthesized alternation read as its members.
STEM_RE = re.compile(r"[A-Za-z0-9_()|]*")
STEM_ALT_RE = re.compile(r"([A-Za-z0-9_]*)\(([A-Za-z0-9_|]*)\)([A-Za-z0-9_]*)")


def read_block_lines(text):
    """The 1-based line numbers inside a factory block of `text`, both marker lines included."""
    held = set()
    for stem in FACTORY_STEMS:
        for lead in ("# ", "// "):
            try:
                pairs = scan_regions(text, lead + ">>> " + stem, lead + "<<< " + stem, labelled=True)
            except RegionError:
                continue   # a block nobody can find exempts nothing
            for o, c in pairs:
                held.update(range(o + 1, c + 2))
    return held


def scan_python_sites(text):
    """`(line, why, value, test)` for each use of a module-level marker constant as a string method's
    argument or an operand of `in`, `not in` or `==`: `value` the constant's string, `test` True where
    the comparison is a presence test, X5's shape."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return []
    consts = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target, value = node.targets[0], node.value
        names = target.elts if isinstance(target, ast.Tuple) else [target]
        values = value.elts if isinstance(value, ast.Tuple) else [value]
        for n, v in zip(names, values):
            if (isinstance(n, ast.Name) and CONSTANT_NAME_RE.match(n.id) and isinstance(v, ast.Constant)
                    and isinstance(v.value, str) and v.value.startswith(("<!--", "#"))):
                consts[n.id] = v.value
    if not consts:
        return []

    def read_names(node):
        items = node.elts if isinstance(node, (ast.Tuple, ast.List, ast.Set)) else [node]
        return [x.id for x in items if isinstance(x, ast.Name) and x.id in consts]

    parents = {child: node for node in ast.walk(tree) for child in ast.iter_child_nodes(node)}
    sites = []
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute)
                and node.func.attr in STRING_METHODS):
            for a in node.args:
                for name in read_names(a):
                    sites.append((node.lineno, "`%s` is the argument of `.%s()`" % (name, node.func.attr),
                                  consts[name], False))
        elif isinstance(node, ast.Compare):
            ops = [COMPARE_OPS[type(op)] for op in node.ops if type(op) in COMPARE_OPS]
            if ops:
                up = parents.get(node)
                test = ((isinstance(up, (ast.If, ast.While, ast.IfExp)) and up.test is node)
                        or isinstance(up, ast.BoolOp)
                        or (isinstance(up, ast.UnaryOp) and isinstance(up.op, ast.Not))
                        or (isinstance(up, ast.comprehension) and any(c is node for c in up.ifs)))
                for operand in [node.left, *node.comparators]:
                    for name in read_names(operand):
                        sites.append((node.lineno, "`%s` is an operand of `%s`" % (name, ops[0]),
                                      consts[name], test))
    return sites


def scan_param_sites(text):
    """`(line, why, None, False)` for each `==` comparison inside a `def` that calls `.split(...)` or
    `.splitlines()`, one of whose operands is a parameter of that `def`, or of a `def` nested in it,
    whose name contains `mark`, `open` or `close`: a parser that takes its markers as arguments."""
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return []
    defs = (ast.FunctionDef, ast.AsyncFunctionDef)
    sites = {}
    for fn in ast.walk(tree):
        if not isinstance(fn, defs) or not any(
                isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute)
                and n.func.attr in ("split", "splitlines") for n in ast.walk(fn)):
            continue
        params = {a.arg for d in ast.walk(fn) if isinstance(d, defs)
                  for a in d.args.posonlyargs + d.args.args + d.args.kwonlyargs
                  if any(w in a.arg for w in ("mark", "open", "close"))}
        for node in ast.walk(fn):
            if isinstance(node, ast.Compare) and any(isinstance(op, ast.Eq) for op in node.ops):
                for operand in [node.left, *node.comparators]:
                    if isinstance(operand, ast.Name) and operand.id in params:
                        sites[node.lineno] = ("`%s`, a parameter, is an operand of `==` in a def that "
                                              "splits text" % operand.id)
    return [(n, why, None, False) for n, why in sorted(sites.items())]


def scan_js_sites(text):
    """`(line, why, value, False)` for each use of a marker constant, its `const`, `let` or `var` at
    any indent, as a string method's argument or an operand of `===`, `==`, `!==` or `!=`."""
    lines = text.split("\n")
    consts = [m.groups() for m in (JS_CONSTANT_RE.match(ln) for ln in lines) if m]
    sites = []
    for name, value in consts:
        use = re.compile(r"\.(%s|includes|lastIndexOf|startsWith|endsWith)\(\s*%s\b|[!=]==?\s*%s\b|\b%s\s*[!=]==?"
                         % ("|".join(STRING_METHODS), name, name, name))
        for n, ln in enumerate(lines, 1):
            if use.search(ln):
                sites.append((n, "`%s` is read by a string method or an equality test" % name, value, False))
    return sites


def read_parity_stems(path):
    """The stems of the `PARITY_ROWS` table of the parity suite at `path`, each row's first `|` field;
    the empty set where the file or the table is absent, so X6 then excludes nothing."""
    try:
        with open(path, "rb") as fh:
            lines = fh.read().decode("utf-8", "replace").replace("\r\n", "\n").split("\n")
    except OSError:
        return set()
    stems, inside = set(), False
    for ln in lines:
        if ln == 'PARITY_ROWS="':
            inside = True
        elif inside and ln == '"':
            break
        elif inside and ln:
            stems.add(ln.split("|", 1)[0])
    return stems


def check_exclusion(rel, line, value, test, stems):
    """`(rule, why)` for the first exclusion of `EXCLUSION_ORDER` a hit on `line` of the file `rel`
    matches, or None where the hit is a site. `value` is a Python or JavaScript hit's constant, `test`
    whether a Python hit is a presence test, and `stems` the parity stems X6 reads."""
    opens = [m.end() for m in re.finditer(">>> ", line)]
    for rule in EXCLUSION_ORDER:
        if rule == "X3":
            hit = line.lstrip().startswith(("#", "//"))
        elif rule == "X2":
            hit = value is not None and value.startswith("## ")
        elif rule == "X4":
            greps = [GREP_ARG_RE.search(line[:at - 4]) for at in opens]
            hit = ((opens and all(g and GREP_FLAG_RE.search(g.group(1)) for g in greps))
                   or (rel.endswith(".py") and opens and "<<< " not in line))
        elif rule == "X6":
            named = []
            for at in opens:
                stem = STEM_RE.match(line, at).group(0)
                alt = STEM_ALT_RE.fullmatch(stem)
                named += [alt.group(1) + m + alt.group(3) for m in alt.group(2).split("|")] if alt else [stem]
            hit = bool(named) and all(s in stems for s in named)
        else:
            hit = test
        if hit:
            return rule, EXCLUSION_WHY[rule]
    return None


def scan_census(root):
    """`(sites, excluded)` over the tracked `tools/` and `skills/` files of the repository at `root`
    outside the factory, each sorted: `sites` every region-parsing `(path, line, why)`, `excluded` every
    `(path, line, rule, why)` hit an exclusion took. The tools root is the parent of this file's
    directory, wherever the kits are installed, and the parity suite X6 reads sits beside this file. OSError where
    that directory is outside `root`, whose files it then cannot name."""
    from rel_path import derive_rel_path   # here: rel_path.py imports this module's block
    lib = os.path.dirname(os.path.abspath(__file__))
    here = derive_rel_path(lib, root)
    if os.path.isabs(here) or here.split("/")[0] == "..":
        raise OSError("this module's directory %s sits outside the repository %s" % (here, root))
    factory = {"%s/region.%s" % (here, ext) for ext in FACTORY_EXTS}
    stems = read_parity_stems(os.path.join(lib, PARITY_SUITE))
    out = subprocess.run(["git", "-C", root, "ls-files", "-z", "--", os.path.dirname(here) or ".", "skills"],
                         capture_output=True, check=True).stdout.decode("utf-8", "replace")
    sites, excluded = set(), set()
    for rel in sorted(p for p in out.split("\0") if p):
        if rel in factory:
            continue
        try:
            with open(os.path.join(root, rel), "rb") as fh:
                text = fh.read().decode("utf-8", "replace").replace("\r\n", "\n")
        except OSError:
            continue
        lines = text.split("\n")
        found = [(n, "a marker read by an awk test, an assignment or a regex: %s" % m.group(0).strip(), None, False)
                 for n, ln in enumerate(lines, 1) for m in [SHELL_SITE_RE.search(ln)] if m]
        if rel.endswith(".py"):
            found += scan_python_sites(text) + scan_param_sites(text)
        elif rel.endswith(".js"):
            found += scan_js_sites(text)
        if found:
            held = read_block_lines(text)
            for n, why, value, test in found:
                if n in held:
                    continue
                rule = check_exclusion(rel, lines[n - 1], value, test, stems)
                if rule:
                    excluded.add((rel, n, rule[0], "%s: %s" % (rule[1], why)))
                else:
                    sites.add((rel, n, why))
    return sorted(sites), sorted(excluded)


def main(argv):
    if argv != ["--census"]:
        print("usage: python region.py --census", file=sys.stderr)
        return 2
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")   # a path or the dash on any console
    try:
        root = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True,
                              encoding="utf-8",
                              check=True).stdout.strip()
        sites, excluded = scan_census(root)
    except (OSError, subprocess.CalledProcessError) as e:
        print("region census: no tracked tree to read here: %s" % e, file=sys.stderr)
        return 2
    for rel, n, why in sites:
        print("%s:%d — %s" % (rel, n, why))
    for rel, n, rule, why in excluded:
        print("excluded %s — %s:%d — %s" % (rule, rel, n, why))
    counts = " · ".join("%s %d" % (r, sum(1 for e in excluded if e[2] == r)) for r in sorted(EXCLUSION_ORDER))
    print("region census — %d site(s) outside the factory · excluded %s" % (len(sites), counts))
    return 1 if sites else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
