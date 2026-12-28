# **Serves:** log PLAY-aKeenWhetstone-1
# **Caused-by:** PLAY-aKeenWhetstone-1
"""Grade the shape and the joins of the methodology record that stands beside this file.

    python <this file>               print one line per finding and a summary; exit 0 clean, 1 on a finding
    python <this file> --self-test   plant one break per finding arm in a copy held in memory; exit 0 or 1

Exit 2 with a REFUSING line means nothing was graded: a record is missing or unreadable, or the research record's
tables yield no E row or no G row.

What it does NOT check: whether a claim is true, whether a cited row is relevant to its rule, and the tone. It also
cannot see an external claim that cites no row at all.
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
RESEARCH = "2026-12-26-build-PLAY-aKeenWhetstone-1-1-research.md"
RECORD = "2026-12-26-build-PLAY-aKeenWhetstone-1-2-methodology.md"
CAP = 24576
OPENING = "This is a design record. It binds nobody until a later build ships it."
KINDS = ("opening", "section", "table", "row-id", "link", "mark", "rule-ref", "size")
RULES, STEPS, CLASSES, AUTHORITY, MEASURES, FAILURES, UNKNOWN = (
    "2. Rules the evidence supports", "3. The cycle", "4. Classes of improvement", "6. Authority",
    "8. Measures and stop rules", "9. How it can fail", "10. What is unknown")
SECTIONS = ("1. Scope", RULES, STEPS, CLASSES, "5. The proof standard", AUTHORITY,
            "7. What makes the process fast and efficient", MEASURES, FAILURES, UNKNOWN)
# section -> (columns, required first cells)
TABLES = {
    RULES: (("Id", "Rule", "Evidence"), tuple(f"R{n}" for n in range(1, 10))),
    STEPS: (("Step", "Takes in", "Hands on", "Who", "Ends when"),
            ("Notice", "Qualify", "Predict", "Change", "Prove", "Keep or drop", "Learn")),
    CLASSES: (("Class", "Signal", "Proof", "Usual gain", "Main risk"),
              ("dead code", "true duplication", "needless process spawns", "repeated reads or parses",
               "algorithmic cost", "verbose code", "stale flexibility")),
    AUTHORITY: (("Goes to the owner", "Why"),
                ("a public surface", "a gate or its threshold", "a security, data or write surface",
                 "a behaviour change")),
    MEASURES: (("Measure", "Taken by", "Switches off when"),
               ("yield per look", "share of kept changes later reverted or fixed", "cost per kept change",
                "share of candidates dropped at Prove")),
    FAILURES: (("Failure", "Caught by"),
               ("a wrong change passes green tests", "a speedup that is a cached answer or a changed timer",
                "noise read as a gain", "the process costs more than it returns",
                "it collides with a build in flight", "churn that improves nothing measured")),
    UNKNOWN: (("Unknown", "Answered by"), ()),
}
URL = re.compile(r"https?://[^\s)>\]|]+")
DEFINITION = re.compile(r"^\[(E\d+)\]:\s*(\S+)\s*$", re.M)
ROW_ID = re.compile(r"\b[EG]\d+\b")
RULE_ID = re.compile(r"\bR\d+\b")


def read_text(path):
    """Return a file's text as UTF-8 with LF line ends."""
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def parse_table(lines):
    """Return the cell rows of the pipe-table lines among `lines`, the separator row left out."""
    rows = [[cell.strip() for cell in re.split(r"(?<!\\)\|", line.strip().strip("|"))]
            for line in lines if line.lstrip().startswith("|")]
    return [row for row in rows if not all(re.fullmatch(r":?-+:?", cell) for cell in row)]


def read_research(text):
    """Return {id: (urls, mark)} for each E and G row of the research record's tables."""
    rows = {}
    for row in parse_table(text.splitlines()):
        if len(row) > 1 and re.fullmatch(r"[EG]\d+", row[0]):
            outside_links = re.sub(r"\]\([^)]*\)", "]", row[1])
            mark = re.search(r"\([^()]*\b(abstract|summary)\b[^()]*\)", outside_links) if row[0][0] == "E" else None
            rows[row[0]] = (URL.findall(row[1]), mark and mark.group(1))
    return rows


def parse_record(text):
    """Return (head, [(heading, body lines)], definitions, prose), a body holding neither blanks nor definitions."""
    definitions = DEFINITION.findall(text)
    prose = DEFINITION.sub("", text)
    head, *parts = re.split(r"^## ", prose, flags=re.M)
    sections = []
    for part in parts:
        heading, *body = part.splitlines()
        sections.append((heading.strip(), [line for line in body if line.strip() and not line.startswith("#")]))
    return head, sections, definitions, prose


def check_record(text, rows):
    """Return the findings of one methodology text against the research rows, each a (kind, detail) pair."""
    head, sections, definitions, prose = parse_record(text)
    found = []
    if OPENING not in [line.strip("> ") for line in head.splitlines()]:
        found.append(("opening", "the sentence that binds nobody is not above the first section"))

    names = [name for name, _ in sections]
    found += [("section", f"missing: {name}") for name in SECTIONS if name not in names]
    found += [("section", f"extra or renamed: {name}") for name in names if name not in SECTIONS]
    if sorted(names) == sorted(SECTIONS) and names != list(SECTIONS):
        found.append(("section", "out of order"))
    if len(set(names)) != len(names):
        found.append(("section", "a heading stands twice"))
    found += [("section", f"empty body: {name}") for name, body in sections if not body]

    bodies = dict(sections)
    tables = {}
    for name, (columns, required) in TABLES.items():
        header, *cells = parse_table(bodies.get(name, [])) or [[]]
        tables[name] = cells
        if header != list(columns):
            found.append(("table", f"{name}: columns are {header}, not {list(columns)}"))
        if not cells:
            found.append(("table", f"{name}: no rows"))
        first = [row[0] for row in cells]
        found += [("table", f"{name}: no row for {want}") for want in required if want not in first]
        found += [("table", f"{name}: a cell is empty or missing in row {row[0] or '(unnamed)'}")
                  for row in cells if len(row) != len(columns) or not all(row)]

    found += [("row-id", f"rule {row[0]} cites no row") for row in tables[RULES] if not ROW_ID.search(row[-1])]
    cited = set(ROW_ID.findall(prose))
    found += [("row-id", f"{rid} has no research row")
              for rid in sorted(cited | {rid for rid, _ in definitions}) if rid not in rows]
    found += [("row-id", f"{hit.group()} is written bare")
              for hit in re.finditer(r"(?<!\[)\bE\d+\b|\bE\d+\b(?!\])", prose)]

    known = {url for urls, _ in rows.values() for url in urls}
    found += [("link", f"not in the research record: {url}") for url in URL.findall(text) if url not in known]
    found += [("link", f"the definition of {rid} is not in its own row: {url}")
              for rid, url in definitions if url not in rows.get(rid, ((), None))[0]]
    defined = {rid for rid, _ in definitions}
    found += [("link", f"{rid} is cited and has no definition")
              for rid in sorted(cited) if rid[0] == "E" and rid not in defined]

    for hit in re.finditer(r"\[(E\d+)\]", prose):
        mark = rows.get(hit.group(1), ((), None))[1]
        if mark and not prose.startswith(f" ({mark})", hit.end()):
            line = prose[prose.rfind("\n", 0, hit.start()) + 1:hit.end()]
            found.append(("mark", f"[{hit.group(1)}] is not followed by ({mark}), after: {line[-60:]}"))

    rules = {row[0] for row in tables[RULES]}
    for row in tables[FAILURES]:
        named = RULE_ID.findall(row[-1])
        if not named:
            found.append(("rule-ref", f"no rule is named for: {row[0]}"))
        found += [("rule-ref", f"{rid} is not a rule of section 2") for rid in named if rid not in rules]

    size = len(text.encode("utf-8"))
    if size > CAP:
        found.append(("size", f"{size} bytes, over {CAP}"))
    return found


def measure_record(text):
    """Return the counts of what a run graded, as one line."""
    _, sections, definitions, prose = parse_record(text)
    bodies = dict(sections)
    rules, classes = (len(parse_table(bodies.get(name, []))[1:]) for name in (RULES, CLASSES))
    return (f"{len(sections)} sections · {rules} rules · {len(ROW_ID.findall(prose))} row citations · "
            f"{len(definitions)} links · {classes} classes · {len(text.encode('utf-8'))} bytes")


def build_plants(text):
    """Return (kind, name, words its finding must hold, the broken text) for each plant."""
    def build_break(pattern, new):
        """Replace the first match of a line-anchored pattern."""
        return re.sub(pattern, new, text, count=1, flags=re.M)
    swap = r"(^## 5\. [\s\S]*?)(^## 6\. [\s\S]*?)(?=^## 7\. )"
    unknown_rows = r"(?<=^\| Unknown \| Answered by \|\n\|---\|---\|\n)(\|.*\n)+"
    e4_url = re.search(r"^\[E4\]: (\S+)", text, re.M)
    return [
        ("opening", "sentence removed", "binds nobody", build_break("^" + re.escape(OPENING) + "$", "")),
        ("section", "heading renamed", "extra or renamed", build_break(r"^## 7\. .*$", "## 7. Speed")),
        ("section", "heading removed", "missing", build_break(r"^## 7\. .*\n", "")),
        ("section", "heading repeated", "stands twice", build_break(r"^(## 7\. .*\n)", r"\1\nText.\n\n\1")),
        ("section", "two sections swapped", "out of order", build_break(swap, r"\2\1")),
        ("section", "body emptied", "empty body", build_break(r"(^## 7\. .*\n)[\s\S]*?(?=^## 8\. )", r"\1\n")),
        ("table", "class with an empty proof", "in row dead code",
         build_break(r"^(\| dead code \|[^|]*\|)[^|]*\|", r"\1 |")),
        ("table", "class removed", "no row for verbose code", build_break(r"^\| verbose code \|.*\n", "")),
        ("table", "required rule removed", "no row for R8", build_break(r"^\| R8 \|.*\n", "")),
        ("table", "step removed", "no row for Predict", build_break(r"^\| Predict \|.*\n", "")),
        ("table", "column renamed", "columns are", build_break(r"^\| Class \| Signal \|", "| Class | Hint |")),
        ("table", "all rows removed", "no rows", build_break(unknown_rows, "")),
        ("row-id", "rule without a row", "rule R7 cites no row",
         build_break(r"^(\| R7 \|[^|]*\|).*$", r"\1 experience |")),
        ("row-id", "unknown E row", "E99 has no research row", build_break(r"\[E4\](?!:)", "[E99]")),
        ("row-id", "unknown G row", "G99 has no research row", build_break(r"\bG9\b", "G99")),
        ("row-id", "bare E id", "E4 is written bare", build_break(r"\[E4\](?!:)", "E4")),
        ("link", "foreign address", "not in the research record",
         build_break(r"^(## 7\. .*\n)", r"\1\nSee https://example.com/foreign for more.\n")),
        ("link", "address of another row", "E3 is not in its own row",
         build_break(r"^\[E3\]: .*$", f"[E3]: {e4_url.group(1)}" if e4_url else "[E3]: none")),
        ("link", "definition removed", "E3 is cited and has no definition", build_break(r"^\[E3\]: .*\n", "")),
        ("mark", "mark removed", "[E6] is not followed by (summary)", build_break(r"\[E6\] \(summary\)", "[E6]")),
        ("rule-ref", "failure without a rule", "no rule is named for: noise",
         build_break(r"^(\| noise read as a gain \|).*$", r"\1 care |")),
        ("rule-ref", "unknown rule", "R99 is not a rule",
         build_break(r"^(\| noise read as a gain \|).*$", r"\1 R99 |")),
        ("size", "text past the cap", f"over {CAP}", text + "x" * CAP),
    ]


def run_self_test(text, rows):
    """Print one line per plant and a count; return 0 when the clean text is clean and each plant is caught."""
    clean = check_record(text, rows)
    if clean:
        print(f"methodology-check: self-test FAILED · the unplanted record has {len(clean)} findings")
        return 1
    plants = build_plants(text)
    failed = [f"no plant for {kind}" for kind in KINDS if kind not in {plant[0] for plant in plants}]
    for kind, name, words, broken in plants:
        if broken == text:
            verdict = "FAILED, the plant changed nothing"
        elif not any(kind == got and words in detail for got, detail in check_record(broken, rows)):
            verdict = "FAILED, its finding did not appear"
        else:
            verdict = "caught"
        if verdict != "caught":
            failed.append(name)
        print(f"methodology-check: plant {kind} · {name} · {verdict}")
    print(f"methodology-check: self-test {'FAILED · ' + '; '.join(failed) if failed else 'ok'} · "
          f"{len(plants)} plants over {len(KINDS)} kinds")
    return 1 if failed else 0


def main():
    """Grade the record, or run the self-test, and return the exit status."""
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="grade the methodology record beside this file")
    parser.add_argument("--self-test", action="store_true", help="prove each finding on a planted break")
    args = parser.parse_args()
    try:
        rows = read_research(read_text(os.path.join(HERE, RESEARCH)))
        text = read_text(os.path.join(HERE, RECORD))
    except (OSError, UnicodeDecodeError) as err:
        print(f"methodology-check: REFUSING · a record cannot be read: {err}")
        return 2
    if {rid[0] for rid in rows} != {"E", "G"}:
        print("methodology-check: REFUSING · the research tables yield no E row or no G row")
        return 2
    if args.self_test:
        return run_self_test(text, rows)
    found = check_record(text, rows)
    for kind, detail in found:
        print(f"methodology-check: {kind} · {detail}")
    print(f"methodology-check: {len(found)} findings · graded {measure_record(text)}")
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
