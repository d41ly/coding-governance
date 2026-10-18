# **Serves:** research TOOL-aScoutedSeam-3
"""Candidate-side tables for the diff check: H1 (a per-type control table) and H2 (a sibling-convention
census, a per-role style-recipe table and a `diverges` verdict). Each table is computed outside the
model, from the tree before the diff, so the agent judges a listed candidate instead of searching for it.

    python <this> controls <tree> [<core-tree>]              the per-type control table
    python <this> census   <tree> <diff>                     where the diff's new JSON items leave their siblings
    python <this> recipes  <tree> [<core-tree>]              the repeated style recipes per role
    python <this> surface  <corpus> <d1-root>                instrument recall: which ground truth a table names
    python <this> diff-q   <d1-root> <out-dir> <arm> <results> <orient-arm>
                           arm `t1` (no table, the baseline), `h1` (controls), `h2` (diverges + census +
                           recipes), `h12` (both); each is
                           T1 with the orientation card, plus its tables.

Every table is written for the general case. A held-out set is graded with them and never read to change them.
"""
import itertools
import json
import re
import shutil
import subprocess
import sys
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import importlib.util


def load_module(name, filename):
    spec = importlib.util.spec_from_file_location(name, HERE / filename)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


system = load_module("system", "2026-10-18-build-TOOL-aScoutedSeam-1-13-system.py")
bench = system.bench
d1v2 = system.d1v2

SKIP = re.compile(r"(^|/)(node_modules|dist|build|coverage|vendor|memory|docs|help|tests?|__tests__|fixtures?)/|"
                  r"\.test\.|\.spec\.|_test\.|\.min\.|\.lock$|package-lock|pnpm-lock|\.d\.ts$")


def read_tracked(tree, *globs):
    out = bench.run_git(tree, "ls-files", "--", *globs, check=False)
    return [p for p in out.splitlines() if p and not SKIP.search(p)]


# ---- H1: the per-type control table ------------------------------------------------------------

CONTROL_DEF = re.compile(r"^\s*(?:export\s+(?:default\s+)?)?(?:async\s+)?(?:function|const|class|let)\s+"
                         r"([A-Za-z_$][\w$]*(?:Field|Picker|Input|Select|Editor|Upload|Uploader|Control|Widget))\b"
                         r"|^\s*(?:def|class)\s+([A-Za-z_]\w*(?:_field|Field|Widget|_widget))\b", re.M)
# A control is a component or a field factory, never an action on one (doUpload, toggleSelect).
VERB_LED = re.compile(r"(do|can|toggle|handle|on|set|use|get|is|has|make|render|open|close)[A-Z_]")
VALUE_TYPES = [
    ("image or media", r"image|media|photo|picture|asset|gallery|avatar|thumbnail"),
    ("file", r"file|upload|attachment|document"),
    ("link or URL", r"link|url|href"),
    ("colour", r"colou?r|swatch|palette"),
    ("date or time", r"date|time|calendar"),
    ("rich text", r"rich|markdown|wysiwyg|editor|prose"),
    ("enum or choice", r"select|enum|radio|option|choice|dropdown|combobox"),
    ("number", r"number|numeric|slider|range|stepper"),
    ("boolean", r"toggle|switch|checkbox|bool"),
]
PER_TYPE = 6


def derive_types(name, path):
    hay = (name + " " + path).lower()
    return [t for t, pat in VALUE_TYPES if re.search(pat, name.lower()) or re.search(pat, Path(path).stem.lower())] \
        or [t for t, pat in VALUE_TYPES if re.search(pat, hay)][:1]


def build_control_table(trees):
    defs = []
    for tree in trees:
        for path in read_tracked(tree, "*.tsx", "*.ts", "*.jsx", "*.js", "*.vue", "*.py"):
            try:
                text = (Path(tree) / path).read_text(encoding="utf-8", errors="replace")
            except OSError:
                continue
            for m in CONTROL_DEF.finditer(text):
                name = m.group(1) or m.group(2)
                if not VERB_LED.match(name):
                    defs.append((name, path, tree))
    names = sorted({d[0] for d in defs})
    refs = Counter()
    for tree in trees:
        for chunk in [names[i:i + 200] for i in range(0, len(names), 200)]:
            args = ["grep", "-o", "-h", "-w", "-F"] + [x for n in chunk for x in ("-e", n)]
            refs.update(bench.run_git(tree, *args, check=False).split())
    rows = defaultdict(list)
    seen = set()
    for name, path, tree in defs:
        if (name, path) in seen:
            continue
        seen.add((name, path))
        for t in derive_types(name, path):
            rows[t].append((refs[name], name, path, "core" if tree != trees[0] else ""))
    lines = []
    for t, _ in VALUE_TYPES:
        best = sorted(rows.get(t, []), key=lambda r: (-r[0], r[1]))[:PER_TYPE]
        if best:
            lines.append(f"- {t}: " + " · ".join(
                f"`{p}::{n}`{' (host core)' if c else ''} refs {k}" for k, n, p, c in best))
    return "\n".join(lines) or "(no typed control found)"


# ---- H2a: the sibling-convention census ---------------------------------------------------------

CONTENT_KEYS = {"css", "label", "slug", "icon", "text", "title", "description", "copy", "body", "alt", "help",
                "placeholder", "name", "id", "href", "src", "url", "content"}
MIN_SIBLINGS, MAJORITY, MINORITY, CENSUS_CAP = 5, 0.6, 0.1, 40


def derive_post_file(tree, diff_text, path):
    """The file as the diff leaves it: the pre-diff copy patched in a scratch directory."""
    with tempfile.TemporaryDirectory() as tmp:
        dest = Path(tmp) / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        src = Path(tree) / path
        if src.exists():
            shutil.copyfile(src, dest)
        patch = Path(tmp) / "x.diff"
        patch.write_text(diff_text, encoding="utf-8", newline="\n")
        r = subprocess.run(["git", "apply", "--include=" + path, "--whitespace=nowarn", str(patch)],
                           cwd=tmp, capture_output=True, text=True)
        if r.returncode != 0 or not dest.exists():
            return None
        return dest.read_text(encoding="utf-8", errors="replace")


def derive_item_key(item, i):
    for k in ("slug", "id", "name", "key", "route_slug", "path"):
        if isinstance(item.get(k), (str, int)):
            return f"{k}={item[k]}"
    return f"#{i}"


def scan_collections(node, path=""):
    """(json-path, {key: item}) for every list or map of five or more objects."""
    if isinstance(node, list):
        objs = [x for x in node if isinstance(x, dict)]
        if len(objs) >= MIN_SIBLINGS:
            yield path or "$", {derive_item_key(x, i): x for i, x in enumerate(objs)}
        for i, x in enumerate(node):
            yield from scan_collections(x, f"{path}[]")
    elif isinstance(node, dict):
        objs = {k: v for k, v in node.items() if isinstance(v, dict)}
        if len(objs) >= MIN_SIBLINGS and len(objs) >= 0.8 * len(node):
            yield path or "$", objs
        for k, v in node.items():
            yield from scan_collections(v, f"{path}.{k}")


def scan_leaves(node, path=""):
    """(generalized path, value) for every scalar choice; a node-typed object names its type in the path."""
    if isinstance(node, dict):
        tag = node.get("node") or node.get("type") or node.get("component")
        here = f"{path}>{tag}" if isinstance(tag, str) and path.endswith("[]") else path
        for k, v in node.items():
            if k in CONTENT_KEYS:
                continue
            yield from scan_leaves(v, f"{here}.{k}" if here else k)
    elif isinstance(node, list):
        for x in node:
            yield from scan_leaves(x, f"{path}[]")
    elif not (isinstance(node, str) and len(node) > 40):
        yield path, json.dumps(node)


def build_census(tree, diff_text):
    files = sorted({m.group(1) for m in re.finditer(r"^\+\+\+ b/(\S+\.json)$", diff_text, re.M)
                    if not d1v2.SKIP_PATH.search(m.group(1))})
    out = []
    for path in files:
        pre_p = Path(tree) / path
        try:
            pre = json.loads(pre_p.read_text(encoding="utf-8")) if pre_p.exists() else None
            post = json.loads(derive_post_file(tree, diff_text, path) or "null")
        except (json.JSONDecodeError, OSError):
            continue
        if post is None:
            continue
        pre_cols = dict(scan_collections(pre)) if pre is not None else {}
        for cpath, items in scan_collections(post):
            before = pre_cols.get(cpath, {})
            fresh = {k: v for k, v in items.items() if before.get(k) != v}
            siblings = [v for k, v in items.items() if k not in fresh]
            if not fresh or len(siblings) < MIN_SIBLINGS:
                continue
            dist = defaultdict(Counter)
            for s in siblings:
                for lp, val in set(scan_leaves(s)):
                    dist[lp][val] += 1
            for key, item in fresh.items():
                old = dict(set(scan_leaves(before[key]))) if key in before else {}
                for lp, val in sorted(set(scan_leaves(item))):
                    if old.get(lp) == val:
                        continue
                    c = dist.get(lp)
                    if not c:
                        continue
                    top, n = c.most_common(1)[0]
                    m = len(siblings)
                    if top != val and n / m >= MAJORITY and c[val] / m <= MINORITY:
                        out.append((n / m, f"- `{path}` {cpath} · {key} · `{lp}` = {val} · siblings: "
                                           f"{top} {n} of {m}" + (f", {val} {c[val]}" if c[val] else "")))
    out.sort(key=lambda r: -r[0])
    return "\n".join(r[1] for r in out[:CENSUS_CAP]) or "(no new or changed JSON item departs from its siblings)"


# ---- H2b: the per-role style-recipe table --------------------------------------------------------

RULE = re.compile(r"([^{}]+)\{([^{}]*)\}")
ROLES = [("eyebrow or label", r"eyebrow|kicker|overline|label|lbl|tag(?!line)"),
         ("heading", r"\bh[1-4]\b|title|heading|headline"),
         ("card", r"card|tile|panel"),
         ("button", r"btn|button|cta"),
         ("chip or badge", r"chip|badge|pill"),
         ("section or container", r"section|container|wrap|shell")]
STYLE_PROPS = {"font-size", "font-weight", "letter-spacing", "text-transform", "line-height", "font-family",
               "border-radius", "padding", "background", "background-color", "color", "border", "box-shadow",
               "max-width", "margin-inline", "gap"}
RECIPE_MIN = 4


def read_css_texts(trees):
    for tree in trees:
        for path in read_tracked(tree, "*.css", "*.scss"):
            try:
                yield path, (Path(tree) / path).read_text(encoding="utf-8", errors="replace")
            except OSError:
                pass
        for path in read_tracked(tree, "*.json"):
            p = Path(tree) / path
            if p.stat().st_size > 20_000_000:
                continue
            try:
                doc = json.loads(p.read_text(encoding="utf-8"))
            except (json.JSONDecodeError, OSError, UnicodeDecodeError):
                continue
            stack = [doc]
            while stack:
                n = stack.pop()
                if isinstance(n, dict):
                    stack.extend(n.values())
                elif isinstance(n, list):
                    stack.extend(n)
                elif isinstance(n, str) and "{" in n and ":" in n and ";" in n:
                    yield path, n


def parse_decl(d):
    k, _, v = d.partition(":")
    return k.strip().lower(), re.sub(r"\s+", " ", v.replace("!important", "")).strip().lower()


COMMENT = re.compile(r"/\*.*?\*/", re.S)
RECIPE_CAP, GROW = 12, 0.8


def build_recipe_table(trees):
    """The declaration triples the site repeats most, whatever their selectors are called: a site's label
    recipe often sits under structural selectors (`svg + span`, `div:has(+ h2)`) that never name the role."""
    rules, holders = [], defaultdict(list)
    for path, text in read_css_texts(trees):
        for m in RULE.finditer(COMMENT.sub("", text)):
            sel = m.group(1).strip()
            decls = {parse_decl(d) for d in m.group(2).split(";") if ":" in d}
            decls = {d for d in decls if d[0] in STYLE_PROPS}
            if len(decls) < 3:
                continue
            rules.append((decls, [r for r, pat in ROLES if re.search(pat, sel.lower())], f"{path} `{sel[:50]}`"))
            for combo in itertools.combinations(sorted(decls), 3):
                holders[combo].append(len(rules) - 1)
    lines, used = [], []
    for combo, ids in sorted(holders.items(), key=lambda kv: -len(kv[1])):
        if len(ids) < RECIPE_MIN or len(lines) >= RECIPE_CAP:
            break
        # Grow the triple to the recipe it belongs to: every declaration most of its rules also carry.
        common = Counter(d for i in ids for d in rules[i][0])
        recipe = sorted(d for d, k in common.items() if k >= GROW * len(ids))
        if any(len(set(recipe) & u) >= 0.6 * len(recipe) for u in used):
            continue
        used.append(set(recipe))
        tags = Counter(t for i in ids for t in rules[i][1])
        tag = ", ".join(r for r, _ in tags.most_common(2))
        lines.append(f"- `{'; '.join(f'{k}:{v}' for k, v in recipe)}` ×{len(ids)}"
                     + (f" · selectors name: {tag}" if tag else "") + f" · e.g. {rules[ids[0]][2]}")
    return "\n".join(lines) or "(no style recipe repeats)"


# ---- the arm prompts -----------------------------------------------------------------------------

H1_BLOCK = (
    "TYPED CONTROLS. The tree's existing controls, field factories and primitives by value type, generated "
    "from the tree before the diff and ranked by references:\n{table}\nFor every unit that adds a field, "
    "prop, input or setting whose value has a type (image or media, file, link, colour, date, rich text, "
    "enum, number, boolean), name that type in its row and set `nearest` to the control from this table "
    "for it, or say why none applies. A generic control (plain text, a bare string, a hand-rolled input) "
    "for a typed value is `duplicate` when a listed control is reachable from the new code, else "
    "`should-extend` through the repo's sanctioned sharing route.")

H2_BLOCK = (
    "CONVENTIONS. Computed from the tree before the diff, outside the model:\n"
    "(1) Where the diff's new or changed JSON items depart from the clear majority of their siblings:\n"
    "{census}\n"
    "(2) The style recipes the site repeats most: three declarations that recur together, with the role "
    "where a selector names one (many do not: a label recipe can sit under `svg + span`):\n"
    "{recipes}\n"
    "For EACH departure in (1), add a row whose unit is that item and path. Its verdict is `diverges` "
    "unless the request or the diff's own spec asks for the difference, in which case it is `new` with the "
    "quote. For every element the diff adds that plays a visual role - a label or eyebrow, heading, card, "
    "button, chip or section - find how sibling instances render that same role (the recipe in (2) they "
    "apply, the primitive and variant they use), and compare; a mismatch nothing asked for is `diverges`.")

VERDICT_OLD = "`new` (genuinely new capability) or `not-a-unit` (a lister artefact);"
VERDICT_NEW = ("`new` (genuinely new capability), `diverges` (the unit departs from the convention its "
               "siblings or the site's recipe for its role follow, and nothing asked for the difference) or "
               "`not-a-unit` (a lister artefact);")
SEAMS_OLD = "seams: one entry per `duplicate` or `should-extend` row"
SEAMS_NEW = "seams: one entry per `duplicate`, `should-extend` or `diverges` row"
BIND_OLD = "binding (MUST for duplicate, SHOULD for should-extend)"
BIND_NEW = ("binding (MUST for duplicate, SHOULD for should-extend or diverges; a diverges seam's path and "
            "symbol name the convention or recipe it departs from)")


def set_once(text, old, new):
    if text.count(old) != 1:
        raise SystemExit(f"prompt drift: expected one {old[:40]!r}, found {text.count(old)}")
    return text.replace(old, new)


def render_arm(case, units, card, arm, trees, diff_text):
    q = system.render_diff_question(case, units, "t1", card)
    head, tail = q.split("\n\nFOR EACH LISTED UNIT", 1)
    extra = []
    if arm in ("h1", "h12"):
        extra.append(H1_BLOCK.format(table=build_control_table(trees)))
    if arm in ("h2", "h12"):
        extra.append(H2_BLOCK.format(census=build_census(trees[0], diff_text), recipes=build_recipe_table(trees)))
        tail = set_once(set_once(set_once(tail, VERDICT_OLD, VERDICT_NEW), SEAMS_OLD, SEAMS_NEW), BIND_OLD, BIND_NEW)
    return head + "".join("\n\n" + e for e in extra) + "\n\nFOR EACH LISTED UNIT" + tail


def run_diff_questions(d1_root, out_dir, arm, results, orient_arm):
    cases = bench.read_json(Path(d1_root) / "d1.cases.json")
    cores = {}
    for corpus, root in system.CORE_SOURCES + EXTRA_CORE_SOURCES:
        if Path(corpus).exists():
            cores.update({r["id"]: (Path(root) / r["short"] / "incms").as_posix()
                          for r in bench.read_json(corpus) if r.get("core_point_sha")})
    res = bench.read_json(results).get(orient_arm, {})
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for short, c in cases.items():
        core = c.get("core_tree") or cores.get(c["id"])
        c = dict(c, core_tree=core)
        diff = Path(c["diff"]).read_text(encoding="utf-8", errors="replace")
        units = d1v2.extract_units(diff)
        card = system.render_card((res.get(c["id"]) or {}).get("seams"))
        trees = [c["tree"]] + ([core] if core else [])
        q = render_arm(c, units, card, arm, trees, diff)
        (out / f"{c['id']}.txt").write_text(q, encoding="utf-8")
        print(f"{c['id']:<40} units {len(units):>4} bytes {len(q):>7}")


# The visual held-out set (frozen at 5047b50a9) keeps its host core trees under rsv/.
EXTRA_CORE_SOURCES = [(HERE / "2026-10-19-build-TOOL-aScoutedSeam-3-4-visual-held-out-cases.json", system.TEMP / "rsv")]


def run_surface(corpus, d1_root):
    """Instrument recall: for each case, which ground-truth items any table names, by path or symbol.
    It reads the tables only, never an agent's reply, so it bounds what an arm could have been handed."""
    cases = {c["id"]: c for c in bench.read_json(Path(d1_root) / "d1.cases.json").values()}
    cores = {}
    for src, root in system.CORE_SOURCES + EXTRA_CORE_SOURCES:
        if Path(src).exists():
            cores.update({r["id"]: (Path(root) / r["short"] / "incms").as_posix()
                          for r in bench.read_json(src) if r.get("core_point_sha")})
    total = hit_cases = 0
    for r in bench.read_json(corpus):
        c = cases.get(r["id"])
        if not c or not r.get("ground_truth"):
            continue
        core = c.get("core_tree") or cores.get(r["id"])
        trees = [c["tree"]] + ([core] if core else [])
        diff = Path(c["diff"]).read_text(encoding="utf-8", errors="replace")
        text = "\n".join([build_control_table(trees), build_census(trees[0], diff), build_recipe_table(trees)])
        marks = []
        for gt in r["ground_truth"]:
            token = re.split(r"[ /(<\[=]", gt["symbol"].strip("<`\""))[0].strip('"`')
            marks.append("P" if gt["path"] in text or (len(token) > 3 and token in text) else ".")
        total += 1
        hit_cases += marks[0] == "P"
        print(f"{r['id']:<44} {''.join(marks)}")
    print(f"# primary surfaced by a table: {hit_cases}/{total}")


def main(argv):
    verb, rest = (argv[0], argv[1:]) if argv else ("", [])
    if verb == "controls" and rest:
        print(build_control_table(rest))
    elif verb == "census" and len(rest) == 2:
        print(build_census(rest[0], Path(rest[1]).read_text(encoding="utf-8", errors="replace")))
    elif verb == "recipes" and rest:
        print(build_recipe_table(rest))
    elif verb == "surface" and len(rest) == 2:
        run_surface(*rest)
    elif verb == "diff-q" and len(rest) == 5:
        run_diff_questions(*rest)
    else:
        print(__doc__, file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
