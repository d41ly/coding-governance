# **Serves:** log PLAY-aKeenWhetstone-3
# **Caused-by:** PLAY-aKeenWhetstone-3
"""Join the figures, commits and verdict lines of the comparison to the raw files that stand beside this file.

    python <this file>    print one line per finding and a summary; exit 0 clean, 1 on a finding

Exit 2 with a REFUSING line means nothing was graded: a file is missing, a JSON file does not parse, or the record
holds none of something this file counts. No graded commit in all three verdict files is legal, and is said.

A source is `<tag>#<path>`, or the tag alone for the two text files. A cell or a phrase with several figures, such as
5/4, names one source for each, in the same order. In prose at most three words, the unit, stand between a figure and
its source, and the plan or arm that a text source is read for is the last one named before the figure.

A commit whose file the judge's gate pattern matches opens its Change cell with the mark `gate edit:` and no other
commit does, and section 4 names each file the arms were shown. The ranking in section 3 has fixed columns and rows, and
each cell cites the place of its own row and column. The Why cell of a proven commit ends in the parts of the proof that
its verdict and its class leave owed. `proof` in the sensitivity file is counted here from the verdict files again, and
a count of proven, timed or owing commits that is written in words is refused, so that it has to cite that place.

What it does NOT see: a gate that the judge's pattern does not match, whether the rest of the sensitivity file is what
its script prints, whether a Why cell is right about the parts of the proof that were read, a measurement put in
backticks, any other measurement written in words, a digit inside a word that starts with a letter, a true figure used
for a wrong argument, a figure that a text file holds on the right line under another column, and tone.
"""
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PREFIX = "2026-12-26-build-PLAY-aKeenWhetstone-3-"
RECORD = PREFIX + "1-comparison.md"
RAW = {"replay": "3-replay.json", "pick": "4-pick.json", "trial-T": "5-trial-T.json", "trial-W": "6-trial-W.json",
       "trial-M": "7-trial-M.json", "arms": "11-arms.tsv", "score": "12-score.txt",
       "sensitivity": "15-sensitivity.json"}
PATCHES = ("8-arm-T.patch", "9-arm-W.patch", "10-arm-M.patch")
SECTIONS = ("1. The answer", "2. The five plans scored", "3. Which plans lose", "4. What the trial found in real code",
            "5. The owner's two questions", "6. The recommended plan as a build sequence",
            "7. What only the owner can decide", "8. What the trial does not show")
ANSWER_LINES = 10
PLANS = "ABCDE"
SCORES = ("Measure", *PLANS, "Source")
MEASURES = ("agent turns", "files read", "bytes read", "input tokens", "agent seconds", "output tokens", "repeat share",
            "coverage", "gross collision", "added collision", "added agent time per build", "delay from touch to look",
            "landings added", "held suite share", "own turn share", "yield", "improvements",
            "improvements counting each path once", "owner decisions", "score")
READINGS = {"as `score` prints it": "priced", "the arm's real tokens for each agent turn": "turn_tokens",
            "the arm's real tokens for each file read": "file_tokens", "without the commits that edit a gate": "no_gate",
            "the arm's yield for each session, not for each file": "session_yield",
            "real tokens for each agent turn, and no gate edits": "no_gate_turn_tokens",
            "real tokens for each file read, and no gate edits": "no_gate_file_tokens"}
RANKED = {"Plan B, by version": "B.version", "Plan D, by version": "D.version", "Plan B, by path": "B.path",
          "Plan D, by path": "D.path"}
COMMITS = ("Arm", "Commit", "File", "Class", "Change", "Before", "After", "Verdict", "Why")
NUMBER = r"(?<![\w.:#-])-?\d+(?:,\d{3})*(?:\.\d+)?%?(?![\w:-])"
CITED = re.compile(rf"({NUMBER}(?:(?:/| of ){NUMBER})*)(?: [a-z]+){{0,3}} \((`[^`]+`(?:,? `[^`]+`)*)\)")
GATE_MARK = "gate edit:"  # opens the Change cell of a commit whose file the judge's gate pattern matches
SIZE_CLASSES = ("dead code", "true duplication", "verbose code", "stale flexibility")  # the methodology asks no timing
WORD = "(?:one|two|three|four|five|six|seven|eight|nine|ten)"
TALLY = re.compile(rf"\b(?:the|all) ten\b|\b{WORD}(?: of (?:the|those|them))?(?: \w+){{0,2}} (?:proven|timed|owe)\b", re.I)
COUNTED = re.compile(rf"({NUMBER}) (processes|opens|code lines?|s)\b")
VERDICT = re.compile(r"plan [A-E] .* · (?:LOSES|stands)|\s+L\d+ · (?:not )?met · ")


class Refused(Exception):
    """Nothing can be graded; the text says why."""


def read_text(name):
    """Return the text of a file beside this one, its line ends made LF."""
    try:
        with open(os.path.join(HERE, name), encoding="utf-8") as handle:
            return handle.read()
    except OSError as err:
        raise Refused(f"{name} cannot be read: {err.strerror}") from None


def read_raw():
    """Return {tag: value} of the raw files without their two binding lines: JSON parsed, the others as text."""
    raw = {}
    for tag, name in RAW.items():
        body = read_text(PREFIX + name).split("\n", 2)[-1]
        try:
            raw[tag] = json.loads(body) if name.endswith(".json") else body
        except ValueError as err:
            raise Refused(f"{PREFIX + name} does not parse: {err}") from None
    for name in PATCHES:
        read_text(PREFIX + name)
    return raw


def read_tables(lines):
    """Return the pipe tables among `lines`, each a list of rows of cells, the separator row left out."""
    tables, last = [], None
    for number, line in enumerate(lines):
        if line.startswith("|"):
            if last != number - 1:
                tables.append([])
            last = number
            row = [cell.strip() for cell in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", cell) for cell in row):
                tables[-1].append(row)
    return tables


def parse_number(text):
    """Return a printed number, a percentage as its share."""
    value = float(text.strip("%").replace(",", ""))
    return value / 100 if text.endswith("%") else value


def derive_value(raw, source, letter=None):
    """Return the raw values `source` names: one JSON value in a list, or the numbers on the text lines of `letter`."""
    tag, _, path = source.partition("#")
    if tag not in raw or isinstance(raw[tag], str) == bool(path):
        raise LookupError(f"{source} names no raw file, or a path where there is none")
    value = raw[tag]
    if isinstance(value, str):
        lines = [line for line in value.splitlines() if letter and re.search(rf"\b{letter}\b", line)]
        if not lines:
            raise LookupError(f"{source} has no line for {letter or 'an unnamed plan or arm'}")
        return [parse_number(hit) for line in lines for hit in re.findall(NUMBER, line)] or [None]
    while path:
        # a command is a key and holds dots itself, so the longest key that fits is taken
        keys = value if isinstance(value, dict) else map(str, range(len(value))) if isinstance(value, list) else ()
        key = max((k for k in keys if path == k or path.startswith(k + ".")), key=len, default=None)
        if key is None:
            raise LookupError(f"{source} resolves to nothing at {path}")
        value, path = value[key if isinstance(value, dict) else int(key)], path[len(key) + 1:]
    return [value]


def check_figure(printed, values):
    """Say whether a printed figure is one of `values`, rounded to the places it shows."""
    if printed == "none":
        return values == [None]
    scale, digits = (100 if printed.endswith("%") else 1), printed.strip("%").replace(",", "")
    room = 0.5 * 10 ** -len(digits.partition(".")[2]) + 1e-9
    return any(isinstance(v, (int, float)) and abs(v * scale - float(digits)) <= room for v in values)


def check_figures(raw, printed, sources, letter, place):
    """Return the findings of a list of figures against the sources that answer them one for one."""
    if len(printed) != len(sources):
        return [("source", f"{place}: {len(printed)} figure(s) and {len(sources)} source(s)")]
    found = []
    for figure, source in zip(printed, sources):
        try:
            values = derive_value(raw, source, letter)
        except LookupError as err:
            found.append(("source", f"{place}: {err.args[0]}"))
            continue
        if not check_figure(figure, values):
            found.append(("figure", f"{place}: {figure} is not what {source} holds"))
    return found


def check_scores(raw, table):
    """Return (findings, measures, cells) of the table that scores the plans."""
    header, *rows = table
    names, found, cells = [row[0] for row in rows], [], 0
    found += [("measure", f"columns are {header}")] if header != list(SCORES) else []
    found += [("measure", f"missing: {name}") for name in MEASURES if name not in names]
    found += [("measure", f"extra: {name}") for name in names if name not in MEASURES]
    if not found and names != list(MEASURES):
        found.append(("measure", "a row stands twice or out of order"))
    for row in rows:
        if len(row) != len(SCORES):
            found.append(("measure", f"{row[0]}: {len(row)} cells"))
            continue
        for plan, cell in zip(PLANS, row[1:-1]):
            sources = [s.replace("{p}", plan).replace("{a}", raw["replay"]["params"]["arm"][plan])
                       for s in re.findall(r"`([^`]+)`", row[-1])]
            found += check_figures(raw, ["none"] if cell == "none" else re.findall(NUMBER, cell), sources, plan,
                                   f"{row[0]}, plan {plan}")
            cells += 1
    return found, len(rows), cells


def check_ranking(table):
    """Return the findings of the ranking's shape: its columns, its rows, and the place that each cell cites."""
    header, *rows = table or [[]]
    found = [("measure", f"the ranking's columns are {header}")] if header != ["Reading", *RANKED] else []
    if [row[0] for row in rows] != list(READINGS) or any(len(row) != len(RANKED) + 1 for row in rows):
        found.append(("measure", f"the ranking's rows are {[row[0] for row in rows]}"))
    for name, *cells in rows:
        for (column, place), cell in zip(RANKED.items(), cells):
            source = f"`sensitivity#{READINGS.get(name)}.{place}`"
            if not re.fullmatch(rf"{NUMBER} \({re.escape(source)}\)", cell):
                found.append(("source", f"the ranking, {name}, {column}: the cell is not a figure from {source}"))
    return found


def derive_owed(entry):
    """Return the parts of the proof that a proven commit still owes, as its Why cell names them."""
    kind, timing = entry["trailers"]["Class"], []
    if kind not in SIZE_CLASSES and entry["speed"] is None:
        timing = ["timing"]
    elif kind == "algorithmic cost":
        timing = ["timing at another input size"]  # the judge times one command, at the one size of the tree
    return [*timing, "suites"]  # no held suite ran for any commit


def derive_proof(raw):
    """Return the counts of proven commits that the record quotes, from the verdict files."""
    proven = [entry for arm in "TWM" for entry in raw[f"trial-{arm}"]["commits"] if entry["proven"]]
    gate = raw["pick"]["params"]["gate"]
    return {"proven": len(proven),
            "gate_edits": sum(any(re.search(gate, path) for path in entry["files"]) for entry in proven),
            "less_work": sum("proven-less-work" in entry["verdicts"] for entry in proven),
            "never_timed": sum(entry["speed"] is None for entry in proven),
            "timing_owed": sum(derive_owed(entry) != ["suites"] for entry in proven)}


def check_counts(entry, before, after):
    """Return what is wrong with a row's Before and After figures, set against its own entry."""
    old, new = COUNTED.findall(before), COUNTED.findall(after)
    pairs = {(kind, row["old"][0], row["new"][0]) for counts in (entry["work"] or {}).values()
             for kind, row in (("processes", counts["spawn"]), ("opens", counts["open"]))}
    speed, size = entry["speed"] or {}, entry["size"] or {}
    single = {"s": [speed.get("median"), *speed.get("interval", [])],
              "code line": [size.get("code_lines")], "code lines": [size.get("code_lines")]}
    if len(re.findall(r"\d+(?:[.,]\d+)*", before + " " + after)) != len(old) + len(new) or not new:
        return ["a figure has no unit this file knows, or there is none"]
    paired = [hit for hit in new if hit[1] not in single]
    if [kind for _, kind in old] != [kind for _, kind in paired]:
        return ["Before and After do not count the same things"]
    wrong = [f"{b} to {a} {kind}" for (b, kind), (a, _) in zip(old, paired)
             if (kind, parse_number(b), parse_number(a)) not in pairs]
    return wrong + [f"{a} {kind}" for a, kind in new if kind in single and not check_figure(a, single[kind])]


def check_commits(raw, table, body):
    """Return (findings, rows) of the table of graded commits and of the section `body` it stands in."""
    graded = [(arm, entry) for arm in "TWM" for entry in raw[f"trial-{arm}"]["commits"]]
    header, *rows = table or [list(COMMITS)]
    found = [("commit", f"columns are {header}")] if header != list(COMMITS) else []
    seen, proven = [], []
    for row in rows:
        cells = dict(zip(COMMITS, row))
        sha = cells.get("Commit", "").strip("`")
        entry = next((e for arm, e in graded if len(sha) > 6 and e["sha"].startswith(sha) and arm == cells["Arm"]), None)
        if len(row) != len(COMMITS) or entry is None:
            found.append(("commit", f"no graded commit: {' | '.join(row[:2])}"))
            continue
        seen.append(entry["sha"])
        proven.append(entry["proven"])
        if cells["Verdict"].replace("`", "").split(", ") != entry["verdicts"]:
            found.append(("commit", f"{sha}: the verdict is {entry['verdicts']}"))
        if [cells["File"].strip("`")] != entry["files"]:
            found.append(("commit", f"{sha}: the file is {entry['files']}"))
        if any(re.search(raw["pick"]["params"]["gate"], path) for path in entry["files"]) != cells["Change"].startswith(GATE_MARK):
            found.append(("commit", f"{sha}: the mark `{GATE_MARK}` and the judge's gate pattern do not agree"))
        owed = "owed: " + ", ".join(derive_owed(entry))
        if entry["proven"] and cells["Why"].split("; ")[-1] != owed:
            found.append(("commit", f"{sha}: the Why cell does not end in `{owed}`"))
        found += [("commit", f"{sha}: not in its entry: {why}")
                  for why in check_counts(entry, cells["Before"], cells["After"])]
    found += [("commit", f"arm {arm}, {entry['sha'][:10]} stands {seen.count(entry['sha'])} times")
              for arm, entry in graded if seen.count(entry["sha"]) != 1]
    if proven != sorted(proven, reverse=True):
        found.append(("commit", "the proven ones do not stand first"))
    found += [("commit", f"a file shown to the arms is not named: {subject['path']}")
              for subject in raw["pick"]["subjects"] if f"`{subject['path']}`" not in body]
    return found, len(rows)


def check_verdicts(raw, lines):
    """Return (findings, lines) of the quoted verdicts, which have to stand in the order of `score`."""
    found, start = [], 0
    wanted = [line for line in raw["score"].splitlines() if VERDICT.match(line)]
    for line in wanted:
        if line in lines[start:]:
            start = lines.index(line, start) + 1
        else:
            found.append(("verdict", f"not quoted as it stands: {line.strip()}"))
    return found, len(wanted)


def check_prose(raw, text, place):
    """Return (findings, figures) of one paragraph, list item or cell."""
    found, figures = [], 0
    for hit in CITED.finditer(text):
        printed, sources = re.findall(NUMBER, hit[1]), re.findall(r"`([^`]+)`", hit[2])
        letters = "TWM" if sources[0] == "arms" else PLANS
        named = re.findall(rf"\b(?:[Pp]lan|[Aa]rm) ([{letters}])\b", text[:hit.start()])
        found += check_figures(raw, printed, sources, named[-1] if named else None, f"{place}, {hit[1]}")
        figures += len(printed)
    rest = CITED.sub("", text)
    for source in re.findall(r"`([a-zA-Z-]+#[^`]*)`", rest):
        try:
            derive_value(raw, source)
        except LookupError as err:
            found.append(("source", f"{place}: {err.args[0]}"))
    rest = re.sub(r"`[^`]*`|\[[^\]]*\]\([^)]*\)|^\s*\d+\.\s", " ", rest)
    found += [("uncited", f"{place}: {token}") for token in re.findall(r"[^\s()]*\d[^\s()]*", rest)
              if not re.match(r"[\W_]*[A-Za-z]", token)]
    return found + [("uncited", f"{place}: a count in words: {hit[0]}") for hit in TALLY.finditer(rest)], figures


def parse_sections(text):
    """Return (head lines, [(heading, body lines)])."""
    head, *parts = re.split(r"^## ", text, flags=re.M)
    return head.splitlines(), [(part.splitlines()[0].strip(), part.splitlines()[1:]) for part in parts]


def scan_prose(lines):
    """Yield each paragraph and list item of `lines` as one line, fences, headings and tables left out."""
    fenced, held = False, []
    for line in [*lines, ""]:
        fence = line.startswith("```")
        fenced ^= fence
        skipped = fence or fenced or not line.strip() or line.startswith(("#", "|"))
        if held and (skipped or re.match(r"\s*(?:-|\d+\.) ", line)):
            yield " ".join(held)
            held = []
        if not skipped:
            held.append(line.strip())


def check_record(text, raw):
    """Return (findings, {population: count}) of the comparison's text against the raw files."""
    head, sections = parse_sections(text)
    names, bodies = [name for name, _ in sections], dict(sections)
    found = [("section", f"missing: {name}") for name in SECTIONS if name not in names]
    found += [("section", f"extra or renamed: {name}") for name in names if name not in SECTIONS]
    if not found and names != list(SECTIONS):
        found.append(("section", "a heading stands twice or out of order"))
    found += [("section", f"empty: {name}") for name, body in sections if not any(line.strip() for line in body)]
    if sum(1 for line in bodies.get(SECTIONS[0], []) if line.strip()) > ANSWER_LINES:
        found.append(("section", f"{SECTIONS[0]} is over {ANSWER_LINES} lines"))

    scores, commits = (next(iter(read_tables(bodies.get(SECTIONS[n], []))), []) for n in (1, 3))
    if not scores:
        raise Refused(f"no table under {SECTIONS[1]}")
    more, measures, cells = check_scores(raw, scores)
    found += more
    more, rows = check_commits(raw, commits, "\n".join(bodies.get(SECTIONS[3], [])))
    found += more
    more, quoted = check_verdicts(raw, bodies.get(SECTIONS[2], []))
    found += more + check_ranking(next(iter(read_tables(bodies.get(SECTIONS[2], []))), []))
    if raw["sensitivity"].get("proof") != (proof := derive_proof(raw)):
        found.append(("figure", f"sensitivity#proof is not what the verdict files give: {proof}"))

    figures = 0
    for name, body in [("the head", head), *sections]:
        texts = list(scan_prose(body))
        for table in read_tables(body):
            if table != scores:
                skip = ("Before", "After") if table == commits else ()
                texts += [cell for row in table for column, cell in zip(table[0], row) if column not in skip]
        for chunk in texts:
            more, count = check_prose(raw, chunk, name)
            found += more
            figures += count
    return found, {"sections": len(sections), "measures": measures, "table cells": cells, "prose figures": figures,
                   "commits": rows, "verdict lines": quoted}


def main():
    """Print the findings and the summary, and return the exit status."""
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        raw = read_raw()
        found, graded = check_record(read_text(RECORD), raw)
        none_graded = not any(raw[f"trial-{arm}"]["commits"] for arm in "TWM")
        empty = [name for name, count in graded.items() if not count and not (name == "commits" and none_graded)]
        if empty:
            raise Refused(f"{RECORD} holds no {', no '.join(empty)}")
    except Refused as err:
        print(f"comparison-check: REFUSING · {err}")
        return 2
    for kind, detail in found:
        print(f"comparison-check: {kind} · {detail}")
    print(f"comparison-check: {len(found)} finding(s) · " + " · ".join(f"{n} {name}" for name, n in graded.items())
          + (" · no arm made a commit that was graded" if none_graded else ""))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
