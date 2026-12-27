# **Serves:** research TOOL-dIndexedDesign-7
# **Caused-by:** TOOL-dIndexedDesign-7
r"""The spec format, measured by section, and the trial of the structured fields (TOOL-dIndexedDesign-7 S1, S2, S7).

Usage, from a worktree root:
  python <this file> measure            # the four measurements, one recommendation per section tag, the trial
  python <this file> trial              # the trial's verdict alone
  python <this file> --fixture <case>   # findings, divergence, recommend or trial, over planted corpora
`measure` and `trial` read the commit HEAD names and print it first; they write nothing. Exit 0; 1 where a
fixture case reads otherwise; 2 with one `spec-measure: <reason>` line on a usage error or an empty population.

THE RULES are section 4 of the unit's spec, and each reader is the one the product uses: `replay_scorer.py` for a
finding and its section, `design_lib.py` for a section, a revision and a revision-log entry, and
`check-spec-tokens.py` for the field sub-heads. A section is named by its tag, so Tier-1's fifth is Acceptance.
A finding's number maps through the pinned blob of the spec its record names, else through that spec at the
measured commit, else through the Tier-2 canon, and that last count is printed. A finding naming several sections
counts under the FIRST one its address names, which is how the scorer keys it, so an early section draws from a
later one; the count of such findings is printed, and so is each recommendation that would differ were every
section named counted.

WHAT COUNTS AS A REVISION is one step of the header's `rev-<N>`: a commit moving it by two counts two, and an edit
moving no number counts none. A unit's first build commit is the oldest non-merge commit that changes a path
outside the memory root and names the unit in its `Pass:` trailer, or, where it carries no such trailer, at the head
of its subject, `build(<slug>): <id> —` (TOOL-dIndexedDesign-38 S31). A unit with no such commit is set apart, and so is one whose spec file first appears after it.

WHAT IT DOES NOT SEE: a divergence no revision recorded, or one a revision-log entry names no section for, which
counts as `untagged`; a revision whose entry cites another document's section, which counts as this spec's; the
severity of a finding; a finding a record's prose holds and its appendix does not; and why a section draws more.
Commits are ordered by date, so two lines of work that ran at once are read as one after the other.
"""
import collections
import importlib.util
import pathlib
import re
import statistics
import subprocess
import sys

sys.dont_write_bytecode = True          # the instrument writes nothing in the worktree, a cache included
REPO = pathlib.Path(__file__).resolve().parents[4]
UNIT = "TOOL-dIndexedDesign-7"
UID = re.compile(r"(?<![A-Za-z0-9-])[A-Z][A-Za-z0-9]*-[A-Za-z][A-Za-z0-9]*-[0-9]+(?![A-Za-z0-9-])")
SUBJECT_HEAD = re.compile(r"build\([^)]*\): (" + UID.pattern + r") — ")
SPEC_NAME = re.compile(r"[A-Za-z0-9._-]+-spec-[A-Za-z0-9._-]+\.md")
#: section 4's thresholds, the writer's own and the weakest tier of bound, printed beside every result
STRUCTURE_FACTOR, TRIM_BYTES = 2, 0.05
TRIAL_FLOOR, TRIAL_BYTES = 8, 1.25


class Refusal(Exception):
    """Nothing to measure, or an input that did not read."""


def load_tool(name):
    """The one tracked module `name` under the tool root, loaded by path."""
    hits = [p for p in REPO.glob(f"tools/**/{name}") if "fixtures" not in p.parts]
    if len(hits) != 1:
        raise Refusal(f"{len(hits)} files are named {name}")
    sys.path.insert(0, str(hits[0].parent))
    spec = importlib.util.spec_from_file_location(hits[0].stem.replace("-", "_"), hits[0])
    mod = importlib.util.module_from_spec(spec)
    sys.modules.setdefault(spec.name, mod)
    spec.loader.exec_module(mod)
    return mod


design = load_tool("design_lib.py")
scorer = load_tool("replay_scorer.py")
checker = load_tool("check-spec-tokens.py")
TAGS = list(design.SPEC_SECTION_TAGS.values())


def read_git(*args, stdin=None):
    r = subprocess.run(["git", "-C", str(REPO), *args], input=stdin, capture_output=True, check=False)
    if r.returncode:
        raise Refusal(f"git {args[0]} exited {r.returncode}: {r.stderr.decode('utf-8', 'replace').strip()[:200]}")
    return r.stdout


def read_objects(names):
    """`{name: text}` for each object name git resolves to a blob, by one `cat-file --batch`."""
    names, out = list(dict.fromkeys(names)), {}
    data, at = read_git("cat-file", "--batch", stdin="".join(n + "\n" for n in names).encode("utf-8")), 0
    for name in names:
        eol = data.index(b"\n", at)
        head = data[at:eol].split(b" ")
        at = eol + 1
        if len(head) == 3 and head[2].isdigit():
            if head[1] == b"blob":
                out[name] = data[at:at + int(head[2])].decode("utf-8", "replace").replace("\r\n", "\n")
            at += int(head[2]) + 1
    return out


def read_header(text):
    """`(status, tier, rev, header line)` of a spec's status header, None in each place it does not hold."""
    line = checker.STATUS_HEAD.search(checker.render_unfenced(text))
    if not line:
        return None, None, None, ""
    found = [re.search(p, line[0]) for p in (r"^\*\*Status:\*\*\s*([A-Z]+)", r"\bTier-([12])\b", r"\brev-([0-9]+)")]
    return found[0] and found[0][1], found[1] and int(found[1][1]), found[2] and int(found[2][1]), line[0]


def read_uid(text):
    m = checker.SPEC_UID.search(text)
    return m[1] if m else None


def read_log(raw):
    """`[(sha, date, units named, whether it changes a path outside the memory root)]`, oldest first."""
    out = []
    for rec in raw.split("\x1e")[1:]:
        sha, date, subject, passes, names = rec.split("\x1f", 4)
        paths = [p for p in names.replace("\n", "\0").split("\0") if p]
        out.append((sha, date, derive_named_units(subject, passes), any(not p.startswith("memory/") for p in paths)))
    return out


def derive_named_units(subject, passes):
    """The units a commit names, each a whole token: its `Pass:` trailer's, where it carries one, else the one its
    subject opens with after `build(<slug>): `."""
    if passes.strip():
        return set(UID.findall(passes))
    return {m[1]} if (m := SUBJECT_HEAD.match(subject)) else set()


def read_corpus():
    """The tracked corpus at HEAD: its specs, its spec-audit records, the pinned blobs those name, the commit log,
    and the revisions of every spec whose unit has a build commit, by one `read_spec_revisions` batch."""
    commit = read_git("rev-parse", "HEAD").decode().strip()
    paths = [p for p in read_git("ls-tree", "-r", "-z", "--name-only", commit, "--", "memory/builds").decode("utf-8").split("\0") if p]
    in_spec = re.compile(r"memory/builds/[^/]+/spec/.*\.md")
    named = read_git("grep", "-lzE", r"^\*\*Serves:\*\* spec-audit", commit, "--", "memory/builds").decode("utf-8").split("\0")
    records = [n.split(":", 1)[1] for n in named if n.endswith(".md")]
    held = read_objects(f"{commit}:{p}" for p in paths if in_spec.fullmatch(p) or p in set(records))
    specs = {p: held[f"{commit}:{p}"] for p in paths if in_spec.fullmatch(p)}
    texts = {p: held[f"{commit}:{p}"] for p in records}
    pins = {h for t in texts.values() for _p, h in scorer.extract_subject_pins(t)}
    log = read_log(read_git("log", "--no-merges", "--date-order", "--reverse", "--name-only",
                            "--format=%x1e%H%x1f%cs%x1f%s%x1f%(trailers:key=Pass,valueonly,separator=%x2c)%x1f",
                            commit).decode("utf-8", "replace"))
    corpus = {"commit": commit, "specs": specs, "records": texts, "blobs": read_objects(sorted(pins)), "log": log}
    built = derive_first_builds(log)
    inside = design.build_spec_file_re("memory")
    corpus["revisions"] = design.read_spec_revisions(
        REPO, [p for p, t in specs.items() if read_uid(t) in built and inside.fullmatch(p)])
    return corpus


def derive_first_builds(log):
    """`{unit: (place in the log, date)}` of each unit's first build commit."""
    out = {}
    for n, (_sha, date, units, code) in enumerate(log):
        for uid in units if code else ():
            out.setdefault(uid, (n, date))
    return out


def measure_findings(corpus):
    """M1 over the records whose first binding is a `spec-audit` one: `tags` counts each finding under the first section
    it names, `every` under each one, and `by_spec` each spec's confirmed findings, whatever section each lands in."""
    names = {pathlib.PurePosixPath(p).name: p for p in corpus["specs"]}
    out = {"tags": collections.Counter(), "unread": [], "read": 0, "untagged": 0, "canon": 0,
           "several": 0, "every": collections.Counter(), "by_spec": collections.Counter()}
    for path, text in sorted(corpus["records"].items()):
        first = next((x for x in checker.render_unfenced(text).split("\n") if x.startswith("**Serves:**")), "")
        if not first.startswith(scorer.SPEC_SERVES_PREFIX):
            continue
        subjects = {p: scorer.extract_spec_ordinals(corpus["blobs"][h]) for p, h in scorer.extract_subject_pins(text)
                    if h in corpus["blobs"]}
        for name in dict.fromkeys(SPEC_NAME.findall(text)):
            if name in names and not any(p.endswith(name) for p in subjects):
                subjects[names[name]] = scorer.extract_spec_ordinals(corpus["specs"][names[name]])
        found, err = scorer.parse_record_findings(text, mode="spec-audit", subjects=subjects)
        if err:
            out["unread"].append(f"{path} · {err.split(':')[0]}")
            continue
        out["read"] += 1
        for item in found["items"]:
            spec = names.get(pathlib.PurePosixPath(item["path"]).name) if item["path"] else None
            out["by_spec"][spec] += 1 if spec else 0
            out["canon"] += 1 if scorer.check_canon_read(item["ref"], subjects) else 0
            if item["line"] in TAGS:
                out["tags"][item["line"]] += 1
                path_, where = scorer.derive_ref_parts(item["ref"])
                named = derive_entry_tags(where, None, scorer.resolve_ordinals(path_, subjects)) | {item["line"]}
                out["every"].update(named)
                out["several"] += len(named) > 1
            else:
                out["untagged"] += 1
    return out


def derive_entry_tags(entry, text, ordinals=None):
    """Every section tag a revision-log entry, or a finding's address, names, each reference read alone by the scorer's
    `extract_section_ref`: a number through the headings of `text`, its own spec, or through `ordinals`, a tag as
    itself, and an `S`, `AC` or `F` item by its label's section."""
    ordinals = scorer.extract_spec_ordinals(text) if text is not None else ordinals or scorer.CANON_ORDINALS
    refs = [m[0] for pattern in (scorer.SECTION_REF, scorer.ITEM_SECTION) for m in pattern.finditer(entry)]
    return {scorer.extract_section_ref(f"x.md:{ref}", {"x.md": ordinals})[1] for ref in refs} & set(TAGS)


def measure_divergence(corpus):
    """M2 over the CLOSED units, and M4's revisions before the first build commit over every built unit:
    `{"tags", "untagged", "revisions", "closed", "measured", "diverged", "apart", "late", "before", "by_spec"}`."""
    built, place = derive_first_builds(corpus["log"]), {c[0]: n for n, c in enumerate(corpus["log"])}
    out = {"tags": collections.Counter(), "untagged": 0, "revisions": 0, "closed": 0, "measured": 0, "diverged": 0,
           "apart": 0, "late": 0, "before": [], "by_spec": {}}
    for path, text in sorted(corpus["specs"].items()):
        uid, status = read_uid(text), read_header(text)[0]
        out["closed"] += status == "CLOSED"
        steps = corpus["revisions"].get(path)
        if uid not in built or not steps:
            out["apart"] += status == "CLOSED"
            continue
        if place.get(steps[0][0], 0) > built[uid][0]:
            out["late"] += status == "CLOSED"
            continue
        before, after = 0, 0
        for sha, old, new in steps:
            low, high = read_header(old or "")[2] or 0, read_header(new or "")[2] or 0
            if place.get(sha, 0) <= built[uid][0]:
                before += max(high - low, 0)
                continue
            entries = design.read_rev_log(new) if high > low else {}
            for n in range(low + 1, high + 1):
                after += 1
                if status == "CLOSED":
                    tags = derive_entry_tags(entries.get(n, ""), new)
                    out["tags"].update(tags)
                    out["untagged"] += not tags
        out["before"].append(before)
        out["by_spec"][path] = after
        if status == "CLOSED":
            out["measured"] += 1
            out["revisions"] += after
            out["diverged"] += after > 0
    return out


def measure_cost(corpus):
    """M4's bytes per tag over every spec, and `{unit: spec-audit records naming it}`."""
    size, audits = collections.Counter(), collections.Counter()
    for text in corpus["specs"].values():
        for tag in TAGS:
            size[tag] += len((design.read_spec_section(text, tag) or "").encode("utf-8"))
    for text in corpus["records"].values():
        first = next((x for x in text.split("\n") if x.startswith("**Serves:**")), "")
        if first.startswith(scorer.SPEC_SERVES_PREFIX):
            audits.update({m.rsplit("@", 1)[0] for m in re.findall(r"[A-Z][\w-]*-[0-9]+(?=@rev-|\s|$)", first)})
    return size, audits


def derive_shares(counts):
    """Each tag's share of `counts`, 0 throughout where nothing was counted."""
    whole = sum(counts[t] for t in TAGS)
    return {t: counts[t] / whole if whole else 0.0 for t in TAGS}


def derive_recommendation(f, v, b):
    """Section 4's rule for one tag's shares of findings, revisions and bytes."""
    if f + v > STRUCTURE_FACTOR * b:
        return "structure"
    return "trim" if f == 0 and v == 0 and b >= TRIM_BYTES else "keep"


def render_recommendations(f, v, b):
    return [f"- {t} · {derive_recommendation(f[t], v[t], b[t])} · f {f[t]:.3f} · v {v[t]:.3f} · b {b[t]:.3f}" for t in TAGS]


def derive_form(text):
    """`field` where a spec carries all three field sub-heads, `old` where it carries none, else `mixed`."""
    heads = set(checker.FIELD_HEAD.findall(checker.render_unfenced(text))) & set(checker.FIELD_SECTIONS)
    return "old" if not heads else "field" if len(heads) == len(checker.FIELD_SECTIONS) else "mixed"


def derive_trial(corpus):
    """`(verdict, population lines)`: section 4's rule over the CLOSED Tier-2 specs dated on or after this unit's own
    first build commit that a spec-audit record names, `(findings, revisions, bytes)` of each by its form."""
    landed = derive_first_builds(corpus["log"]).get(UNIT)
    audits, found, moved = measure_cost(corpus)[1], measure_findings(corpus)["by_spec"], measure_divergence(corpus)["by_spec"]
    forms = {"field": [], "old": [], "mixed": []}
    for path, text in corpus["specs"].items():
        date, (status, tier, _rev, _line) = design.SPEC_FILE_DATE.search("/" + path), read_header(text)
        if landed and date and date[1] >= landed[1] and status == "CLOSED" and tier == 2 and audits[read_uid(text)]:
            forms[derive_form(text)].append((found[path], moved.get(path, 0), len(text.encode("utf-8"))))
    lines = [f"- dated on or after {landed[1]}, this unit's first build commit" if landed
             else "- this unit has no build commit at this commit, so no spec is dated after it"]
    for name, rows in forms.items():
        lines.append(f"- {name} form: {len(rows)} spec(s)" + ("" if not rows else
                     f" · mean findings {statistics.mean(r[0] for r in rows):.3f} · mean revisions "
                     f"{statistics.mean(r[1] for r in rows):.3f} · median bytes {statistics.median(r[2] for r in rows):.0f}"))
    return derive_trial_verdict(forms["field"], forms["old"]), lines


def derive_trial_verdict(field, old):
    if min(len(field), len(old)) < TRIAL_FLOOR:
        return "PENDING"
    worse = any(statistics.mean(r[n] for r in field) >= statistics.mean(r[n] for r in old) for n in (0, 1))
    size = [statistics.median(r[2] for r in rows) for rows in (field, old)]
    return "LOSE" if worse or size[0] > TRIAL_BYTES * size[1] else "WIN"


def render_trial(corpus):
    verdict, lines = derive_trial(corpus)
    return ["## The trial", "", *lines, f"- floor {TRIAL_FLOOR} of each form · bytes at most {TRIAL_BYTES} times",
            "", f"verdict: {verdict}"]


def render_table(title, head, rows):
    return ["", f"## {title}", "", "| " + " | ".join(head) + " |", "|" + "---|" * len(head),
            *("| " + " | ".join(str(c) for c in r) + " |" for r in rows)]


def render_measure(corpus):
    """The whole reading as Markdown: the commit, the counts, the four tables, the recommendations and the trial."""
    specs = corpus["specs"]
    if not specs or not corpus["records"]:
        raise Refusal(f"{len(specs)} spec(s) and {len(corpus['records'])} spec-audit record(s), so nothing is recommended")
    m1, m2, (size, audits) = measure_findings(corpus), measure_divergence(corpus), measure_cost(corpus)
    if not m1["tags"] or not m2["measured"]:
        raise Refusal(f"{sum(m1['tags'].values())} finding(s) and {m2['measured']} built unit(s) read, so nothing is recommended")
    heads = {p: read_header(t) for p, t in specs.items()}
    dropped = [(read_uid(specs[p]), h[3]) for p, h in heads.items() if h[0] == "WONTDO"]
    named = sum(1 for uid, line in dropped if set(UID.findall(line)) - {uid})
    f, v, b, e = (derive_shares(c) for c in (m1["tags"], m2["tags"], size, m1["every"]))
    per = [audits[read_uid(t)] for t in specs.values()]
    out = [f"measured at {corpus['commit']}", "",
           f"- specs: {len(specs)}, {sum(h[1] == 2 for h in heads.values())} Tier-2 and {sum(h[1] == 1 for h in heads.values())} Tier-1",
           f"- spec-audit records: {m1['read']} read, {len(m1['unread'])} unread",
           *(f"- unread by reason: {why}, {n}" for why, n in sorted(collections.Counter(
               u.split(" · ")[1] for u in m1["unread"]).items()))]
    out += render_table("M1 where findings land", ("tag", "findings", "share f"), [(t, m1["tags"][t], f"{f[t]:.3f}") for t in TAGS])
    out += ["", f"{m1['untagged']} finding(s) name no section and are in no share; {m1['canon']} read by the Tier-2 canon.",
            f"{m1['several']} finding(s) name more than one section and count under the first named."]
    out += render_table("M2 where builders diverge", ("tag", "revisions", "share v"), [(t, m2["tags"][t], f"{v[t]:.3f}") for t in TAGS])
    out += ["", f"{m2['revisions']} revision(s) after a first build commit; {m2['untagged']} untagged and in no share; one revision "
            "counts once under each tag it names."]
    out += render_table("M3 rework after the spec", ("what", "count"), [
        ("CLOSED units", m2["closed"]), ("with a build commit, measured", m2["measured"]),
        ("measured units with a later revision", m2["diverged"]), ("their share of the measured", f"{m2['diverged'] / m2['measured']:.3f}"),
        ("their share of every CLOSED unit", f"{m2['diverged'] / m2['closed']:.3f}"),
        ("set apart, no build commit names the unit", m2["apart"]), ("set apart, the spec file is younger than the build", m2["late"]),
        ("WONTDO units", len(dropped)), ("WONTDO units whose header names a successor", named)])
    out += render_table("M4 cost", ("tag", "bytes", "share b"), [(t, size[t], f"{b[t]:.3f}") for t in TAGS])
    out += ["", f"Revisions before the first build commit, over {len(m2['before'])} built specs: mean {statistics.mean(m2['before']):.2f}, "
            f"median {statistics.median(m2['before']):.0f}, most {max(m2['before'])}.",
            f"Spec-audit records per spec: {sum(1 for n in per if n)} of {len(per)} specs have one, mean {statistics.mean(per):.2f} over all, "
            f"{statistics.mean([n for n in per if n] or [0]):.2f} over those, most {max(per)}."]
    out += ["", "## The recommendations", "", f"`structure` when f + v > {STRUCTURE_FACTOR} b; `trim` when f = 0, v = 0 and "
            f"b >= {TRIM_BYTES}; `keep` otherwise.", "", *render_recommendations(f, v, b), "",
            "Were each finding counted under every section it names: " + ("; ".join(
                f"{t} would read {derive_recommendation(e[t], v[t], b[t])} at f {e[t]:.3f}" for t in TAGS
                if derive_recommendation(e[t], v[t], b[t]) != derive_recommendation(f[t], v[t], b[t])) or "no line would change") + ".",
            "", *render_trial(corpus)]
    return out + ["", "## The unread records", "", *(f"- {u}" for u in m1["unread"])] if m1["unread"] else out


# ---- the fixtures: planted corpora in the shape `read_corpus` returns, read by the same functions.

def render_spec(uid, tier, rev, log, status="CLOSED", extra="", pad=0):
    titles = [t for t in design.SPEC_SECTION_TAGS if tier == 2 or t not in ("Production-readiness checklist", "Reuse audit")]
    out = [f"# {uid} — a fixture\n", f"**Status:** {status} · rev-{rev} · 2027-01-02 · node t · Tier-{tier} · base 0123abcd\n"]
    for n, title in enumerate(titles, 1):
        body = "\n".join(log) if title == "Revision log" else "words " * (pad if title == "Design" else 1)
        out.append(f"## {n}. {title}\n\n{body}\n" + (extra if title == "Design" else ""))
    return "\n".join(out)


def render_record(refs, serves, lead=""):
    rows = "".join(f"| {n} | coherence | {r} | high | confirmed |\n" for n, r in enumerate(refs, 1))
    return (f"**Serves:** spec-audit {serves}\n\n{lead}\n\nraw {len(refs)}, confirmed {len(refs)}\n\n{scorer.APPENDIX_HEADING}\n\n"
            f"| id | lens | ref | severity | verdict |\n|---|---|---|---|---|\n{rows}")


def build_corpus(specs, records=None, log=(), revisions=None, blobs=None):
    return {"commit": "f" * 40, "specs": specs, "records": records or {}, "blobs": blobs or {}, "log": list(log),
            "revisions": revisions or {}}


def derive_fixture_path(seq):
    return f"memory/builds/tFix/spec/2027-01-02-spec-TOOL-tFix-{seq}.md"


def read_findings_case():
    """AC1: the Tier-2 spec read at the measured commit, the Tier-1 spec through its pinned blob, and AC2 by its label."""
    two, one = derive_fixture_path(1), derive_fixture_path(2)
    specs = {two: render_spec("TOOL-tFix-1", 2, 1, ["- rev-1"]), one: render_spec("TOOL-tFix-2", 1, 1, ["- rev-1"])}
    record = render_record([f"{two}:§6 the witness", f"{two}:AC2 its break", f"{one}:§5 the first"],
                           "TOOL-tFix-1@rev-1 TOOL-tFix-2@rev-1", f"Reviewed: {one}@{'ab' * 20}")
    got = measure_findings(build_corpus(specs, {"r.md": record}, blobs={"ab" * 20: specs[one]}))
    return [("M1", dict(got["tags"]), {"section.acceptance": 3}), ("unread", got["unread"], [])]


def read_divergence_case():
    """AC2: the spec at rev-1, a build commit naming the unit by its trailer, then rev-2 naming `§4 · AC3`; an earlier
    commit whose subject names the unit and whose trailer says `none` is no build commit, nor is one of unit twelve or
    one naming the unit past the head of its subject (TOOL-dIndexedDesign-38 AC24)."""
    path = derive_fixture_path(1)
    one = render_spec("TOOL-tFix-1", 2, 1, ["- rev-1 · 2027-01-02 · initial draft."], "INPROGRESS")
    two = render_spec("TOOL-tFix-1", 2, 2, ["- rev-1 · 2027-01-02 · initial draft.", "- rev-2 · 2027-01-03 · §4 · AC3 · it moved."])
    log = read_log("".join(f"\x1e{sha}\x1f2027-01-02\x1f{subject}\x1f{passes}\x1f\n{names}\n" for sha, subject, passes, names in (
        ("a0", "build(tFix): TOOL-tFix-12 — another unit", "", "tools/x.py"), ("a5", "fix(x): what TOOL-tFix-1 needs", "", "tools/x.py"),
        ("a2", "wip TOOL-tFix-1", "none", "tools/x.py"), ("a1", "records(TOOL-tFix-1): specced", "", "memory/x.md"),
        ("a3", "build: the unit", "TOOL-tFix-1", "tools/x.py"), ("a4", "records(TOOL-tFix-1): rev-2", "none", "memory/x.md"))))
    got = measure_divergence(build_corpus({path: two}, log=log, revisions={path: [("a1", None, one), ("a4", one, two)]}))
    return [("M2", dict(got["tags"]), {"section.design": 1, "section.acceptance": 1}),
            ("M2 revisions, untagged, units", (got["revisions"], got["untagged"], got["diverged"]), (1, 0, 1)),
            ("M4 revisions before the build", got["before"], [1])]


def read_recommend_case():
    """AC3: three planted tags, each printed as its line."""
    rows = {TAGS[0]: (0.30, 0.20, 0.10), TAGS[1]: (0, 0, 0.08), TAGS[2]: (0.10, 0.10, 0.10)}
    f, v, b = ({t: rows.get(t, (0, 0, 0.01))[n] for t in TAGS} for n in range(3))
    want = ["structure · f 0.300 · v 0.200 · b 0.100", "trim · f 0.000 · v 0.000 · b 0.080", "keep · f 0.100 · v 0.100 · b 0.100"]
    return [("lines", render_recommendations(f, v, b)[:3], [f"- {t} · {w}" for t, w in zip(TAGS, want)])]


def build_trial_corpus(fields, olds, field_findings, old_findings, field_pad, revised):
    """`fields` field-form specs and `olds` old-form ones, each CLOSED, audited and built, with the findings of each
    form, the field form's size, and whether each old-form spec was revised once after its build."""
    extra = "\n" + "".join(f"### {h}\n\nnone\n\n" for h in checker.FIELD_SECTIONS)
    specs, records, revisions = {}, {}, {}
    log = [("b0", "2027-01-01", {UNIT}, True)] + [(f"s{n}", "2027-01-02", set(), False) for n in range(fields + olds)]
    log += [(f"c{n}", "2027-01-02", {f"TOOL-tFix-{n + 1}"}, True) for n in range(fields + olds)]
    log += [(f"d{n}", "2027-01-03", set(), False) for n in range(fields + olds)]
    for n in range(fields + olds):
        path, uid, new = derive_fixture_path(n + 1), f"TOOL-tFix-{n + 1}", n < fields
        rev = 2 if revised and not new else 1
        entries = [f"- rev-{k} · 2027-01-02 · §4 · it moved." for k in range(1, rev + 1)]
        specs[path] = render_spec(uid, 2, rev, entries, extra=extra if new else "", pad=field_pad if new else 2000)
        first = render_spec(uid, 2, 1, entries[:1], "INPROGRESS")
        revisions[path] = [(f"s{n}", None, first), (f"d{n}", first, specs[path])]
        records[f"r{n}.md"] = render_record([f"{path}:§4"] * (field_findings if new else old_findings), f"{uid}@rev-1")
    return build_corpus(specs, records, log, revisions)


def read_trial_case():
    """AC9: seven of the field form is too few; equal mean findings lose; fewer of both at 1.1 times the bytes wins."""
    return [("seven field-form specs", derive_trial(build_trial_corpus(7, 8, 1, 2, 2200, True))[0], "PENDING"),
            ("equal mean findings", derive_trial(build_trial_corpus(8, 8, 2, 2, 2200, True))[0], "LOSE"),
            ("equal mean revisions", derive_trial(build_trial_corpus(8, 8, 1, 2, 2200, False))[0], "LOSE"),
            ("fewer findings and revisions", derive_trial(build_trial_corpus(8, 8, 1, 2, 2200, True))[0], "WIN"),
            ("the same at 1.3 times the bytes", derive_trial(build_trial_corpus(8, 8, 1, 2, 2600, True))[0], "LOSE")]


CASES = {"findings": read_findings_case, "divergence": read_divergence_case, "recommend": read_recommend_case,
         "trial": read_trial_case}


def run_fixture(case):
    rows = CASES[case]()
    for name, got, want in rows:
        print(f"fixture {case} · {name} · {'ok' if got == want else 'BAD, want ' + str(want)} · {got}")
    return 0 if all(got == want for _name, got, want in rows) else 1


def main(argv):
    try:
        if argv[:1] == ["--fixture"] and len(argv) == 2 and argv[1] in CASES:
            return run_fixture(argv[1])
        if argv == ["measure"]:
            print("\n".join(render_measure(read_corpus())))
        elif argv == ["trial"]:
            corpus = read_corpus()
            print("\n".join([f"measured at {corpus['commit']}", "", *render_trial(corpus)]))
        else:
            raise Refusal(f"usage: measure | trial | --fixture <{'|'.join(CASES)}>")
    except (Refusal, design.DesignRefusal, OSError) as exc:
        print(f"spec-measure: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
