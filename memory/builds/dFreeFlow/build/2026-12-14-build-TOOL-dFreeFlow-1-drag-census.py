# **Serves:** research TOOL-dFreeFlow-1
# **Caused-by:** TOOL-dFreeFlow-1
r"""The drag census: what slows the spec, build and review flow, measured from git history at one commit
(TOOL-dFreeFlow-1).

Usage, from a worktree root:
  . tools/lib/resolve-python.sh && PY=$(resolve_python)
  "$PY" <this file> [--at <rev>] [--since <YYYY-MM-DD>] [--unit <id>]
prints Markdown on stdout: the `at <sha>` line first, then one section per measure and `## Ranked drags`;
`--unit` prints the `at` line and that unit's rows only. Exit 0; 2 with one `census: <reason>` line on stderr
when `--at` names no commit, `--since` is no date, `--unit` names no unit of the population, or a git read fails.

Every input is a git object at the `--at` commit: the tracked paths under the memory root, the blobs, the
`.memory-tree.conf` and the commit log. The working tree is never read for data; the readers are imported
from the checkout this file sits in, so a re-run at one commit with one instrument prints the same bytes.
Committer dates order everything; a path's adding commit is the oldest commit in the log touching it.

The population is every build whose README at the commit opens with a front-matter block holding
`opened: <date>` on or after `--since`; a unit is a spec of such a build whose H1 defines an id.

WHAT IT DOES NOT SEE: a hand-back that left no revision record, no role sequence and no revision-log entry
naming a divergence; a cause worded outside CAUSE_TERMS (the cause split is lexical); a re-dispatch for a
reason other than its spec, which `spec unmoved` lumps together; a re-render's reason when neither render
carries fact keys; a spec-audit round named without `-round`, which reads as round 1; wall time a commit
date does not carry, and history a replay rewrote; and a heading inside a block's trailing lines, which puts
those lines in the next block.
"""
import argparse
import bisect
import collections
import datetime
import pathlib
import re
import sys

sys.dont_write_bytecode = True          # the census writes nothing in the worktree, a cache included
REPO = pathlib.Path(__file__).resolve().parents[4]
for _kit in ("tools/memory-tree", "tools/roles"):
    if str(REPO / _kit) not in sys.path:
        sys.path.insert(0, str(REPO / _kit))
import tree_lib  # noqa: E402
import routed_commits  # noqa: E402
import deviation_join  # noqa: E402
import design_lib  # noqa: E402
import roles_lib  # noqa: E402

CAUSE_TERMS = {
    "path": (r"\bpaths?\b", r"\brenamed\b", r"\bmoved\b"),
    "symbol": (r"\bsymbols?\b", r"\bfunctions?\b", r"\bsignatures?\b"),
    "count": (r"\bcounts?\b", r"\bfigures?\b", r"\bnumbers?\b"),
    "line": (r"\blines?\b", r"\bblobs?\b", r"\bpin(?:s|ned)?\b"),
    "files-touched": (r"files[ -]touched", r"\bwrite set\b"),
    "hook": (r"\bhooks?\b", r"scratch-guard", r"spawn-guard", r"\brefus(?:ed|es|al)\b"),
}
OPENING_DRAGS = (
    ("open-route", "an item work order cannot spawn before a build routes a unit", "the spec brief, unit 1"),
    ("open-placement", "placement costs a prompt-writer cycle", "the spec brief, unit 1"),
    ("open-return", "the harness's hand-back tool leaves no plain-text return for the framing and placement verbs",
     "the spec brief, unit 1"),
    ("open-fence", "a fenced prompt copy trips unattended check 119", "a `Decided:` trailer of `71ac11eeb`"),
    ("open-kickoff", "every commit after the README-creating one waits on a kickoff that runs only after preflight",
     "a `Decided:` trailer of `71ac11eeb`"),
)
DISPATCH_ROW = re.compile(r"^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) dispatch · item [0-9a-f]+ (\S+) ·")
HISTORY_DRAGS = (
    ("handback", "a unit hand-back", "TOOL-dFreeFlow-2"),
    ("redispatch-spec-moved", "a re-dispatch after its spec moved", "TOOL-dFreeFlow-2"),
    ("redispatch-spec-unmoved", "a re-dispatch with its spec unmoved", "none"),
    ("rerender-spec-moved", "a render after its spec moved", "TOOL-dFreeFlow-2"),
    ("rerender-spec-unmoved", "a render with its spec unmoved", "TOOL-dFreeFlow-4"),
    ("prompt-writer", "a prompt-writer cycle", "none"),
    ("audit-round", "a spec-audit round past the first", "none"),
)


class CensusError(Exception):
    """A refusal the CLI prints as one `census:` line and exits 2 on."""


def read_population(sha, since):
    """Everything the census reads at `sha`, as one dict: the conf, the commits with their times, the
    population builds, their units and specs, and the texts of the tracked files under their folders."""
    try:
        conf_text = tree_lib.read_blobs_at(str(REPO), [(sha, ".memory-tree.conf")])[(sha, ".memory-tree.conf")]
    except OSError as exc:
        raise CensusError(f".memory-tree.conf at {sha[:9]} cannot be read: {exc}") from None
    if conf_text is None:
        raise CensusError(f"{sha[:9]} holds no .memory-tree.conf, so it has no families and no routed paths")
    conf = tree_lib.parse_conf(conf_text, {})
    memory_root = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
    families = routed_commits.extract_families(conf)
    if not families:
        raise CensusError(f"FAMILIES is blank in .memory-tree.conf at {sha[:9]}, so no spec can define a unit")
    entries = []
    for raw in (conf.get("ROUTED_PATHS") or "").split():
        entry = raw.replace("\\", "/")
        while entry.startswith("./"):
            entry = entry[2:]
        entries.append(entry)
    tracked = tree_lib.read_git_output(str(REPO), ("ls-tree", "-r", "-z", "--name-only", sha, "--",
                                                   f"{memory_root}/builds"))
    tracked = sorted(p for p in tracked.decode("utf-8", "replace").split("\0") if p)
    prefix = f"{memory_root}/builds/"
    readmes = [p for p in tracked if re.fullmatch(re.escape(prefix) + r"[^/]+/README\.md", p)]
    texts = tree_lib.read_blobs_at(str(REPO), [(sha, p) for p in readmes])
    builds, before, keyless = [], [], []
    for p in readmes:
        slug = p[len(prefix):].split("/", 1)[0]
        text = texts[(sha, p)] or ""
        head = re.match(r"\A---\n(.*?\n)---[ \t]*(?:\n|\Z)", text, re.S)
        opened = re.search(r"^opened:[ \t]*(\d{4}-\d{2}-\d{2})[ \t]*$", head.group(1), re.M) if head else None
        if not opened:
            keyless.append(slug)
        elif opened.group(1) < since:
            before.append(slug)
        else:
            builds.append(slug)
    members = set(builds)
    inside = [p for p in tracked if p[len(prefix):].split("/", 1)[0] in members]
    texts = tree_lib.read_blobs_at(str(REPO), [(sha, p) for p in inside])
    texts = {p: texts[(sha, p)] for p in inside}
    units, spec_re = {}, re.compile(re.escape(prefix) + r"([^/]+)/spec/.+\.md")
    for p in inside:
        m = spec_re.fullmatch(p)
        hit = m and texts[p] is not None and tree_lib.parse_spec_h1(p, texts[p], memory_root, families)
        if hit and hit[1] not in units:
            units[hit[1]] = {"build": m.group(1), "spec": p}
    commits = routed_commits.read_routed_commits(str(REPO), [sha])
    when = deviation_join.read_commit_times(commits)
    touched = collections.defaultdict(list)
    for i, c in enumerate(commits):
        for p in c["paths"]:
            if p.startswith(prefix):
                touched[p].append((when[c["sha"]], -i, c["sha"]))
    for rows in touched.values():
        rows.sort()
    return {"sha": sha, "since": since, "memory_root": memory_root, "prefix": prefix, "families": families,
            "entries": entries, "builds": builds, "before": before, "keyless": keyless, "units": units,
            "paths": inside, "texts": texts, "commits": commits, "when": when, "touched": touched}


def read_handoffs(pop):
    """The role handoff records of the population's units, each read at its adding commit: a `prompts/` file
    named `<date>-prompt-<unit id>-<n>-<role>.md` carrying a `gov:handoff` marker outside a fence. Each unit's
    records come ordered by `n`, ties by file name."""
    alt = "|".join(sorted(set(pop["families"])))
    name_re = re.compile(r"\d{4}-\d{2}-\d{2}-prompt-((?:" + alt + r")-(?:" + tree_lib.read_slug_class() +
                         r")-\d+)-(\d+)-[^/]+\.md")
    found = []
    for p in pop["paths"]:
        parts = p[len(pop["prefix"]):].split("/")
        m = len(parts) == 3 and parts[1] == "prompts" and name_re.fullmatch(parts[2])
        if m and m.group(1) in pop["units"] and pop["units"][m.group(1)]["build"] == parts[0]:
            rows = pop["touched"].get(p)
            found.append({"path": p, "name": parts[2][:-3], "build": parts[0], "unit": m.group(1),
                          "n": int(m.group(2)), "add": rows[0][2] if rows else pop["sha"]})
    texts = tree_lib.read_blobs_at(str(REPO), [(h["add"], h["path"]) for h in found])
    out = collections.defaultdict(list)
    for h in found:
        h["text"] = texts[(h["add"], h["path"])] or ""
        marker = roles_lib.extract_unfenced_marker(h["text"])
        if marker:
            h["role"] = marker.group("role")
            out[h["unit"]].append(h)
    for rows in out.values():
        rows.sort(key=lambda h: (h["n"], h["name"]))
    return out


def measure_line_mix(text):
    """`{lines, spec, card, rest, blocks, spec_key, card_keys}` of one text. A block runs from a level-one to
    level-three heading outside a fence to the line before the next such heading; the lines above the first
    heading are rest. Spec is the blocks headed `### input:spec`, card the blocks headed `## Card` or
    `### card:<key>`; the keys are the fact lines those blocks hold outside a fence."""
    lines = text[:-1].split("\n") if text.endswith("\n") else text.split("\n") if text else []
    heads, facts = [], {}
    for n, line in roles_lib.read_unfenced_lines("\n".join(lines)):
        if line is None:
            continue
        if re.match(r"#{1,3} ", line):
            heads.append((n, line.rstrip()))
        elif (f := roles_lib.FACT_RE.match(line.rstrip())):
            facts[n] = f.group("key")
    blocks = [(head, n, (heads[i + 1][0] if i + 1 < len(heads) else len(lines) + 1) - 1)
              for i, (n, head) in enumerate(heads)]
    mix = {"lines": len(lines), "spec": 0, "card": 0, "blocks": blocks, "spec_key": None, "card_keys": []}
    for head, lo, hi in blocks:
        keys = [facts[n] for n in sorted(facts) if lo <= n <= hi]
        if head == "### input:spec":
            mix["spec"] += hi - lo + 1
            mix["spec_key"] = mix["spec_key"] or (keys[0] if keys else None)
        elif head == "## Card" or re.fullmatch(r"### card:\S+", head):
            mix["card"] += hi - lo + 1
            mix["card_keys"] += keys if head.startswith("### card:") else []
    mix["rest"] = mix["lines"] - mix["spec"] - mix["card"]
    mix["card_keys"] = sorted(set(mix["card_keys"]))
    return mix


def derive_cause_kinds(text):
    """The CAUSE_TERMS kinds `text` matches, any case, sorted; `["other"]` when it matches none."""
    kinds = sorted(k for k, terms in CAUSE_TERMS.items() if any(re.search(t, text, re.I) for t in terms))
    return kinds or ["other"]


def measure_handbacks(pop, handoffs):
    """`{unit: row}`: the revision-record, predicate-subset, role-sequence and revision-log arms, the
    hand-backs (the largest arm, a lower bound) and the cause kinds of the first and last arms' texts."""
    alt = "|".join(sorted(set(pop["families"])))
    id_re = re.compile(r"\b(?:" + alt + r")-(?:" + tree_lib.read_slug_class() + r")-\d+\b")
    rows = {u: {"record": 0, "predicate": 0, "sequence": 0, "revlog": 0, "causes": collections.Counter()}
            for u in pop["units"]}
    for p in pop["paths"]:
        parts = p[len(pop["prefix"]):].split("/")
        text = pop["texts"][p]
        if len(parts) < 3 or parts[1] != "prompts" or not p.endswith(".md") or not text:
            continue
        mix = measure_line_mix(text)
        goal = [(lo, hi) for head, lo, hi in mix["blocks"] if head == "### Goal"]
        lines = text.split("\n")
        body = "\n".join("\n".join(lines[lo:hi]) for lo, hi in goal)
        if "DIVERGENCE:" not in body:
            continue
        serves = next((m for ln in tree_lib.extract_head_lines(text).get("head", [])
                       if (m := tree_lib.BIND_RE.match(ln)) and m.group("key") == "Serves"), None)
        first = id_re.search(serves.group("rest")) if serves else None
        unit = first.group(0) if first else None
        if unit in rows:
            rows[unit]["record"] += 1
            rows[unit]["predicate"] += bool(deviation_join.DIVERGENCE.search(text))
            rows[unit]["causes"].update(derive_cause_kinds(body))
    for unit, row in rows.items():
        seq = [h["role"] for h in handoffs.get(unit, []) if h["role"] in ("gov-builder", "gov-spec-writer")]
        row["sequence"] = sum(1 for a, b in zip(seq, seq[1:]) if a == "gov-builder" and b == "gov-spec-writer")
        log = design_lib.read_rev_log(pop["texts"][pop["units"][unit]["spec"]] or "")
        for n in sorted(log):
            if n >= 2 and re.search("diverg", log[n], re.I):
                row["revlog"] += 1
                row["causes"].update(derive_cause_kinds(log[n]))
        row["handbacks"] = max(row["record"], row["sequence"], row["revlog"])
    return rows


def measure_dispatches(pop):
    """`{unit: row}`: the unit's dispatch rows over its build's `RUN.md` and rotated `RUN.*.md`, ordered by
    their time, and each row past the first split `spec moved` or `spec unmoved` by the commits touching
    the spec between the previous row's time and this one's."""
    stamps = collections.defaultdict(list)
    for p in pop["paths"]:
        parts = p[len(pop["prefix"]):].split("/")
        if len(parts) == 2 and deviation_join.RUN_FILE.match(parts[1]):
            for line in (pop["texts"][p] or "").split("\n"):
                m = DISPATCH_ROW.match(line)
                if m and m.group(2) in pop["units"] and pop["units"][m.group(2)]["build"] == parts[0]:
                    stamps[m.group(2)].append(datetime.datetime.fromisoformat(m.group(1).replace("Z", "+00:00")))
    rows = {}
    for unit in sorted(stamps):
        times = sorted(stamps[unit])
        moved = sum(1 for a, b in zip(times, times[1:]) if test_spec_moved(pop, unit, a, b))
        rows[unit] = {"dispatches": len(times), "moved": moved, "unmoved": len(times) - 1 - moved}
    return rows


def test_spec_moved(pop, unit, after, upto):
    """True when a commit touching the unit's spec has a committer time after `after` and at or before `upto`."""
    times = [t for t, _i, _s in pop["touched"].get(pop["units"][unit]["spec"], [])]
    return bisect.bisect_right(times, upto) > bisect.bisect_right(times, after)


def measure_renders(pop, handoffs):
    """`{unit: row}`: the unit's `gov-builder` renders in sequence order, each with its line mix, and each
    render past the first split by whether the spec moved between the two renders' adding commits; a
    `spec unmoved` pair whose card keys differ, both carrying a spec and a card key, is also `card moved`."""
    rows = {}
    for unit in sorted(handoffs):
        renders = [h for h in handoffs[unit] if h["role"] == "gov-builder"]
        if not renders:
            continue
        row = {"renders": [], "moved": 0, "unmoved": 0, "card": 0, "keyed": 0}
        for i, h in enumerate(renders):
            mix = measure_line_mix(h["text"])
            row["renders"].append({"name": h["name"], **{k: mix[k] for k in ("lines", "spec", "card", "rest")}})
            if i:
                prev, prev_mix = renders[i - 1], measure_line_mix(renders[i - 1]["text"])
                if test_spec_moved(pop, unit, pop["when"][prev["add"]], pop["when"][h["add"]]):
                    row["moved"] += 1
                else:
                    row["unmoved"] += 1
                    keyed = all(m["spec_key"] and m["card_keys"] for m in (mix, prev_mix))
                    row["keyed"] += keyed
                    row["card"] += bool(keyed and mix["card_keys"] != prev_mix["card_keys"])
        rows[unit] = row
    return rows


def measure_prompt_writers(handoffs):
    """`{unit: Counter}` of the unit's `gov-prompt-writer` cycles by destination, the role of its next role
    handoff record or `none`, and `spawns`, the count of its other role handoff records."""
    rows = {}
    for unit in sorted(handoffs):
        seq = handoffs[unit]
        tally = collections.Counter()
        for i, h in enumerate(seq):
            if h["role"] == "gov-prompt-writer":
                tally[seq[i + 1]["role"] if i + 1 < len(seq) else "none"] += 1
            else:
                tally["spawns"] += 1
        rows[unit] = tally
    return rows


def measure_audit_rounds(pop):
    """`{build: [rounds]}`: each `reviews/` record whose `**Serves:**` kind is `spec-audit`, its round the
    number after `-round` in its file name, else 1."""
    rows = collections.defaultdict(list)
    for p in pop["paths"]:
        parts = p[len(pop["prefix"]):].split("/")
        text = pop["texts"][p]
        if len(parts) < 3 or parts[1] != "reviews" or not text:
            continue
        serves = next((m for ln in tree_lib.extract_head_lines(text).get("head", [])
                       if (m := tree_lib.BIND_RE.match(ln)) and m.group("key") == "Serves"), None)
        if serves and serves.group("rest").split()[0] == "spec-audit":
            m = re.search(r"-round(\d+)", parts[-1])
            rows[parts[0]].append(int(m.group(1)) if m else 1)
    return {b: sorted(r) for b, r in sorted(rows.items())}


def measure_waits(pop):
    """`{unit: row}`: whole minutes from the spec's adding commit to the unit's first pass, or the reason it
    is counted apart, `no first pass` or `first pass before spec`."""
    first = deviation_join.read_first_passes(pop["commits"], set(pop["units"]), pop["entries"], pop["when"])
    rows = {}
    for unit in sorted(pop["units"]):
        added = pop["touched"].get(pop["units"][unit]["spec"])
        if unit not in first or not added:
            rows[unit] = {"apart": "no first pass"}
            continue
        seconds = (pop["when"][first[unit]] - added[0][0]).total_seconds()
        if seconds < 0:
            rows[unit] = {"apart": "first pass before spec"}
        else:
            rows[unit] = {"minutes": int(seconds // 60), "spec": added[0][2], "pass": first[unit]}
    return rows


def derive_ranking(m):
    """The ranked drags: `(key, count, one occurrence, source)`, by count descending, then by key."""
    counts = {
        "handback": sum(r["handbacks"] for r in m["handbacks"].values()),
        "redispatch-spec-moved": sum(r["moved"] for r in m["dispatches"].values()),
        "redispatch-spec-unmoved": sum(r["unmoved"] for r in m["dispatches"].values()),
        "rerender-spec-moved": sum(r["moved"] for r in m["renders"].values()),
        "rerender-spec-unmoved": sum(r["unmoved"] for r in m["renders"].values()),
        "prompt-writer": sum(v for t in m["writers"].values() for k, v in t.items() if k != "spawns"),
        "audit-round": sum(1 for r in m["audits"].values() for n in r if n > 1),
    }
    rows = [(k, counts[k], what, f"history; home {home}") for k, what, home in HISTORY_DRAGS]
    orienter = sum(t["gov-orienter"] for t in m["writers"].values())
    rows += [(k, orienter if k == "open-placement" else 1, what,
              f"{src}; counted from history" if k == "open-placement" else f"{src}; this run alone")
             for k, what, src in OPENING_DRAGS]
    return sorted(rows, key=lambda r: (-r[1], r[0]))


def render_report(pop, m, unit=None):
    """The census as Markdown lines: the whole report, or the `at` line and one unit's rows."""
    out = [f"at {pop['sha']}"]
    hb, ds, rd, pw, wt = m["handbacks"], m["dispatches"], m["renders"], m["writers"], m["waits"]

    def render_handback_line(rows):
        s = {k: sum(r[k] for r in rows) for k in ("record", "predicate", "sequence", "revlog", "handbacks")}
        return (f"revision record {s['record']}, of which the join's predicate matches {s['predicate']} · "
                f"role sequence {s['sequence']} · revision log {s['revlog']} · hand-backs {s['handbacks']}")

    def render_causes_line(rows):
        c = collections.Counter()
        for r in rows:
            c.update(r["causes"])
        return ", ".join(f"{k} {c[k]}" for k in sorted(c)) or "none"

    def render_rows(rows):
        renders = sum(len(r["renders"]) for r in rows)
        return (f"{renders} builder renders over {len(rows)} units · "
                f"{sum(1 for r in rows if len(r['renders']) > 1)} units rendered more than once · "
                f"{sum(r['moved'] + r['unmoved'] for r in rows)} renders past the first: "
                f"spec moved {sum(r['moved'] for r in rows)}, spec unmoved {sum(r['unmoved'] for r in rows)}, "
                f"of which card moved {sum(r['card'] for r in rows)} of the "
                f"{sum(r['keyed'] for r in rows)} pairs whose two renders carry a spec and a card key · DERIVED")

    def render_dispatch_line(rows):
        return (f"{sum(r['dispatches'] for r in rows)} dispatches over {len(rows)} units · "
                f"{sum(r['moved'] + r['unmoved'] for r in rows)} re-dispatches: "
                f"spec moved {sum(r['moved'] for r in rows)}, spec unmoved {sum(r['unmoved'] for r in rows)} · DERIVED")

    def render_writer_line(rows):
        c = collections.Counter()
        for t in rows:
            c.update(t)
        dest = ", ".join(f"{k} {c[k]}" for k in sorted(c) if k != "spawns") or "—"
        return f"{sum(v for k, v in c.items() if k != 'spawns')} cycles against {c['spawns']} role spawns · by destination: {dest}"

    if unit is not None:
        u = pop["units"][unit]
        out.append(f"unit {unit} · build {u['build']} · spec {u['spec']}")
        out.append(f"hand-backs: {render_handback_line([hb[unit]])}")
        out.append(f"causes: {render_causes_line([hb[unit]])}")
        out.append(f"dispatches: {render_dispatch_line([ds[unit]] if unit in ds else [])}")
        out.append(f"renders: {render_rows([rd[unit]] if unit in rd else [])}")
        for r in (rd[unit]["renders"] if unit in rd else []):
            out.append(f"render {r['name']}: {r['lines']} lines: {r['spec']} spec, {r['card']} card, {r['rest']} rest")
        out.append(f"prompt-writer: {render_writer_line([pw[unit]] if unit in pw else [])}")
        w = wt[unit]
        out.append(f"wait: {w['minutes']} minutes, spec {w['spec'][:9]} to first pass {w['pass'][:9]}"
                   if "minutes" in w else f"wait: counted apart, {w['apart']}")
        return out

    by_build = collections.defaultdict(list)
    for u in sorted(pop["units"]):
        by_build[pop["units"][u]["build"]].append(u)
    out += ["", f"since {pop['since']} · builds {len(pop['builds'])} · units {len(pop['units'])} · "
                f"builds opened before since {len(pop['before'])} · READMEs without opened {len(pop['keyless'])}"]

    out += ["", "## Hand-backs", "", render_handback_line(list(hb.values())),
            f"units with a hand-back: {sum(1 for r in hb.values() if r['handbacks'])}", "",
            "| build | units | revision record | predicate | role sequence | revision log | hand-backs |",
            "|---|---|---|---|---|---|---|"]
    for b in sorted(by_build):
        rows = [hb[u] for u in by_build[b]]
        if any(r["handbacks"] for r in rows):
            out.append(f"| {b} | {len(rows)} | " + " | ".join(str(sum(r[k] for r in rows)) for k in
                       ("record", "predicate", "sequence", "revlog", "handbacks")) + " |")
    c = collections.Counter()
    for r in hb.values():
        c.update(r["causes"])
    out += ["", "### Causes, lexical", "", "| kind | count |", "|---|---|"]
    out += [f"| {k} | {c[k]} |" for k in sorted(c)]

    out += ["", "## Re-dispatches", "", render_dispatch_line(list(ds.values())), "",
            "| build | dispatches | spec moved | spec unmoved |", "|---|---|---|---|"]
    for b in sorted(by_build):
        rows = [ds[u] for u in by_build[b] if u in ds]
        if rows and any(r["moved"] + r["unmoved"] for r in rows):
            out.append(f"| {b} | {sum(r['dispatches'] for r in rows)} | {sum(r['moved'] for r in rows)} | "
                       f"{sum(r['unmoved'] for r in rows)} |")

    out += ["", "## Renders", "", render_rows(list(rd.values())), "",
            "| build | renders | units | past the first | spec moved | spec unmoved | card moved |",
            "|---|---|---|---|---|---|---|"]
    for b in sorted(by_build):
        rows = [rd[u] for u in by_build[b] if u in rd]
        if rows:
            out.append(f"| {b} | {sum(len(r['renders']) for r in rows)} | {len(rows)} | "
                       f"{sum(r['moved'] + r['unmoved'] for r in rows)} | {sum(r['moved'] for r in rows)} | "
                       f"{sum(r['unmoved'] for r in rows)} | {sum(r['card'] for r in rows)} |")
    every = [r for row in rd.values() for r in row["renders"]]
    out += ["", "### Line mix", "",
            f"lines {sum(r['lines'] for r in every)}: spec {sum(r['spec'] for r in every)}, "
            f"card {sum(r['card'] for r in every)}, rest {sum(r['rest'] for r in every)}", "",
            "| largest render | lines | spec | card | rest |", "|---|---|---|---|---|"]
    for r in sorted(every, key=lambda r: (-r["lines"], r["name"]))[:10]:
        out.append(f"| {r['name']} | {r['lines']} | {r['spec']} | {r['card']} | {r['rest']} |")

    out += ["", "## Prompt-writer cycles", "", render_writer_line(list(pw.values())), "",
            "| build | cycles | role spawns |", "|---|---|---|"]
    for b in sorted(by_build):
        rows = [pw[u] for u in by_build[b] if u in pw]
        cycles = sum(v for t in rows for k, v in t.items() if k != "spawns")
        if cycles:
            out.append(f"| {b} | {cycles} | {sum(t['spawns'] for t in rows)} |")

    au = m["audits"]
    out += ["", "## Spec-audit rounds", "",
            f"{sum(len(r) for r in au.values())} spec-audit records over {len(au)} builds · "
            f"rounds past the first {sum(1 for r in au.values() for n in r if n > 1)}", "",
            "| build | records | rounds past the first | highest round |", "|---|---|---|---|"]
    for b, r in au.items():
        out.append(f"| {b} | {len(r)} | {sum(1 for n in r if n > 1)} | {max(r)} |")

    waited = {u: w for u, w in wt.items() if "minutes" in w}
    apart = collections.Counter(w["apart"] for w in wt.values() if "apart" in w)
    mins = sorted(w["minutes"] for w in waited.values())
    out += ["", "## Waits, spec to first pass", "",
            f"units {len(waited)} · median minutes {mins[len(mins) // 2] if mins else 0} · "
            f"counted apart: " + (", ".join(f"{k} {apart[k]}" for k in sorted(apart)) or "none"), "",
            "| build | units | median minutes | longest minutes |", "|---|---|---|---|"]
    for b in sorted(by_build):
        bm = sorted(waited[u]["minutes"] for u in by_build[b] if u in waited)
        if bm:
            out.append(f"| {b} | {len(bm)} | {bm[len(bm) // 2]} | {bm[-1]} |")
    out.append("")
    out.append("The wait and the line mix are reported and not ranked: they are the symptoms the counted drags cause.")

    out += ["", "## Ranked drags", "", "| rank | key | count | one occurrence | source |", "|---|---|---|---|---|"]
    out += [f"| {i} | {k} | {n} | {what} | {src} |" for i, (k, n, what, src) in enumerate(m["ranking"], 1)]
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(prog="census", description="the drag census of the spec, build and review flow")
    ap.add_argument("--at", default="HEAD", help="the commit every input is read at (default HEAD)")
    ap.add_argument("--since", default="2026-09-01", help="the earliest `opened:` date of a population build")
    ap.add_argument("--unit", help="print only the `at` line and this unit's rows")
    args = ap.parse_args(argv)
    try:
        try:
            datetime.date.fromisoformat(args.since)
            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", args.since):
                raise ValueError(args.since)
        except ValueError:
            raise CensusError(f"--since {args.since} is not a YYYY-MM-DD date") from None
        try:
            sha = tree_lib.read_git_output(str(REPO), ("rev-parse", "--verify", "--quiet",
                                                       f"{args.at}^{{commit}}")).decode("ascii").strip()
        except OSError:
            raise CensusError(f"--at {args.at} names no commit") from None
        pop = read_population(sha, args.since)
        if args.unit is not None and args.unit not in pop["units"]:
            raise CensusError(f"--unit {args.unit} is no unit of a build opened on or after {args.since} at {sha[:9]}")
        handoffs = read_handoffs(pop)
        m = {"handbacks": measure_handbacks(pop, handoffs), "dispatches": measure_dispatches(pop),
             "renders": measure_renders(pop, handoffs), "writers": measure_prompt_writers(handoffs),
             "audits": measure_audit_rounds(pop), "waits": measure_waits(pop)}
        m["ranking"] = derive_ranking(m)
    except (CensusError, OSError, LookupError, ValueError, routed_commits.Refusal) as exc:
        sys.stderr.write(f"census: {exc}\n")
        return 2
    sys.stdout.buffer.write(("\n".join(render_report(pop, m, args.unit)) + "\n").encode("utf-8"))
    sys.stdout.flush()
    return 0


if __name__ == "__main__":
    sys.exit(main())
