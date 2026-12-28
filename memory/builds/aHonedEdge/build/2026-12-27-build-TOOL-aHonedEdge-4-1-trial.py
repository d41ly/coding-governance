# **Serves:** log TOOL-aHonedEdge-4
# **Caused-by:** TOOL-aHonedEdge-4
"""trial — the aimed look against the plain one, over the same three landed builds.

    python <this file> subjects [--repo <dir>] [--start <rev>] [--work <dir>] [--dir <folder>]
    python <this file> prepare  [--repo <dir>] [--work <dir>] [--dir <folder>]
    python <this file> looks <look>=<agent id>[@<harness run>][:lost] ... --session <id> [--dir <folder>]
    python <this file> grade [--again <look>] [--work <dir>] [--dir <folder>]
    python <this file> outcome <aimed kept> <aimed tokens> <plain kept> <plain tokens>
    python <this file> result [--dir <folder>]

`subjects` applies the rule below. `prepare` makes six clones and six tasks and prints six start texts. `looks` reads
time and tokens from the agents' own transcripts. `grade` grades each commit with prove.py. `result` renders the record
from the raw files. The design is the spec of TOOL-aHonedEdge-4. A look is named `1-aimed` to `3-plain`: the place of its
build and its order. No verb writes over a raw file.

Exit 0 done, 1 when `grade --again` meets another verdict, 2 with a `trial: REFUSING` line.

What it does NOT see: whether a session is still running, who wrote a commit of a clone, and a transcript that is not on
this node.
"""
import argparse
import datetime
import json
import os
import pathlib
import re
import sys
import tempfile
import time

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path[:0] = [str(ROOT / "tools" / kit) for kit in ("improve", "runlog", "roles")]
import extract  # noqa: E402  the kits' own modules
import handoff  # noqa: E402
import improve  # noqa: E402
import measure  # noqa: E402
import prove  # noqa: E402

UNIT = "TOOL-aHonedEdge-4"
PREFIX = f"2026-12-27-build-{UNIT}-"
SUBJECTS, SESSIONS, VERDICTS, RESULT = "2-subjects.json", "3-looks.tsv", "4-verdicts.json", "6-result.md"
BUILDS = 3
LOOKS = tuple(f"{n}-{order}" for n in range(1, BUILDS + 1) for order in measure.ORDERS)

# --- the subject rule: a walk from START, newest landing first, that ends with BUILDS subjects ------------------------

START = "a030d58b0df7daac535555a8e1aa62ffe3fa8f43"  # the base of the spec, so a later landing changes nothing
FEWEST = measure.LIMITS["files"][0] + 1  # with fewer files than this, both orders pick the same ones
STEPS = {  # the number of a step in the spec: why a merge that fails it is passed over
    2: "it has not two parents with a merge base",
    3: "its range does not change the RUN.md of exactly one build, or a newer landing of that build was met",
    4: "the README of its build does not say CLOSED at the start of the walk",
    5: f"the plain order lists fewer than {FEWEST} files",
    6: f"the aimed order lists fewer than {FEWEST} files",
}

# --- the losing condition, in the words of the spec -------------------------------------------------------------------

CONDITION = """\
The aimed look loses when, over the three builds together, its tokens for a kept change are not lower than the plain look's.
A look that keeps nothing has no cost for a kept change, and loses to one that keeps something.
If neither keeps anything, the trial decides nothing.
"""


def derive_outcome(aimed_kept, aimed_tokens, plain_kept, plain_tokens, whole=True):
    """Return stands, loses or undecided for the aimed look; `whole` is False where a build left the comparison."""
    if not whole or not (aimed_kept or plain_kept):
        return "undecided"
    if not (aimed_kept and plain_kept):
        return "stands" if aimed_kept else "loses"
    return "stands" if aimed_tokens * plain_kept < plain_tokens * aimed_kept else "loses"


# --- the texts --------------------------------------------------------------------------------------------------------

START_TEXT = """\
Read {task} whole and do what it says. You are an improver in a scratch clone and build nothing of this repository.
Edit and commit in {clone} alone. Commit without a Pass trailer.
Do not read the folder of build aHonedEdge or of build aKeenWhetstone, nor another clone.
Return when the task's own answer is ready.
"""
COLUMNS = ("look", "agent", "run", "model", "effort", "start", "minutes", "input", "cache_write", "cache_read", "output",
           "all_tokens", "ended")
TOKENS = {"input": "tokens, fresh input", "cache_write": "tokens, input written to the cache",
          "cache_read": "tokens, input read from the cache", "output": "tokens, output"}
ALL, KEPT, MINUTES = "all tokens", "commits kept", "minutes"
ROWS = (  # (measure, its source files, the measures a derived one divides)
    ("files shown", (SUBJECTS,), None),
    ("files shown to both looks", (SUBJECTS,), None),
    ("commits returned", (VERDICTS,), None),
    (KEPT, (VERDICTS,), None),
    ("kept commits that edit a gate", (VERDICTS,), None),
    (MINUTES, (SESSIONS,), None),
    *((name, (SESSIONS,), None) for name in TOKENS.values()),
    (ALL, (SESSIONS,), None),
    ("tokens for a kept change", (SESSIONS, VERDICTS), (ALL, KEPT)),
    ("minutes for a kept change", (SESSIONS, VERDICTS), (MINUTES, KEPT)),
    ("measuring minutes", (SUBJECTS,), None),
    ("grading minutes", (VERDICTS,), None),
)
WORDS = {"stands": "The aimed look stands", "loses": "The aimed look loses", "undecided": "The trial decides nothing"}
NOT_SHOWN = """\
- Three builds rank two looks. They estimate nothing about other builds, and a second run could give the other order.
- One session for each look: the difference between two sessions of one kind is not measured.
- The two looks may get different files. The trial says what the pick and the measurements do together, and not which of
  the two did it.
- Builds with fewer than five files that a command can prove are left out, and they are the larger number.
- The plain pick can hold a file whose commands do not qualify, since that order runs nothing. That is how it ships.
- The measuring costs time and no tokens. Its minutes stand in the table and decide nothing.
- No held suite ran, and a commit was graded alone and in no batch.
- Times are node a's, on a busy day.
"""


# --- the raw files ----------------------------------------------------------------------------------------------------

def write_raw(path, body):
    """Write one new file behind its two binding lines. One that stands is refused, unless it holds the same bytes."""
    lead = {".json": "// ", ".md": ""}.get(path.suffix, "# ")
    data = f"{lead}**Serves:** log {UNIT}\n{lead}**Caused-by:** {UNIT}\n".encode() + body
    if path.exists() and path.read_bytes() == data:  # a patch that a stopped grade had written
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "xb") as handle:
        handle.write(data)
    print(f"trial: wrote {path.name}")


def write_raw_json(folder, name, value):
    """Write one raw file of JSON."""
    write_raw(folder / (PREFIX + name), json.dumps(value, indent=1, ensure_ascii=False).encode("utf-8") + b"\n")


def read_raw(folder, name):
    """Return what one raw file holds: the JSON object, or the table's rows and the mark above them."""
    text = (folder / (PREFIX + name)).read_text(encoding="utf-8")
    try:
        if name != SESSIONS:
            return json.loads(text.split("\n", 2)[2])
        lines = text.splitlines()
        return {"read": lines[2].removeprefix("# "),
                "looks": [dict(zip(COLUMNS, line.split("\t"), strict=True)) for line in lines[4:]]}
    except (ValueError, IndexError) as err:
        raise prove.Refused(f"{name} does not read: {err}") from None


def check_absent(*paths):
    """Refuse where a file or a clone this verb would make stands already, before any work is done."""
    for path in paths:
        if path.exists():
            raise prove.Refused(f"{path} exists already, and nothing is written over it")


def check_committed(path):
    """Refuse a file that its repository does not hold at HEAD as it stands."""
    tracked = prove.read_git(path.parent, "ls-files", "--", path.name)
    if not tracked or prove.run_git(path.parent, "diff", "--quiet", "HEAD", "--", path.name, check=False)[0]:
        raise prove.Refused(f"{path.name} is not committed as it stands, and no look starts before it is")


def read_subjects(folder):
    """Return the subjects file, or refuse one that ended with too few."""
    found = read_raw(folder, SUBJECTS)
    if len(found["subjects"]) != BUILDS:
        raise prove.Refused(f"{len(found['subjects'])} of {BUILDS} builds pass the rule, so the trial decides nothing")
    return found


def derive_today():
    """The mark of a figure read now: PINNED, the day and the node."""
    return improve.derive_mark(datetime.date.today().isoformat())


# --- the subjects -----------------------------------------------------------------------------------------------------

def read_landings(repo, start):
    """Yield (merge, build or None, base, head, the step it failed or None) for steps 1 to 4 of the rule, newest first."""
    seen = set()
    for line in prove.read_git(repo, "rev-list", "--first-parent", "--merges", "--parents", start).splitlines():
        merge, *parents = line.split()
        status, out = prove.run_git(repo, "merge-base", *parents, check=False) if len(parents) == 2 else (1, b"")
        if status:
            yield merge, None, None, None, 2
            continue
        base, head = out.decode().split()[0], parents[1]
        runs = prove.read_git_paths(repo, "diff-tree", "-r", "-z", "--no-renames", "--name-only", base, head, "--",
                                    "memory/builds/")
        builds = [path.split("/")[2] for path in runs if re.fullmatch(r"memory/builds/[^/]+/RUN\.md", path)]
        build, failed = builds[0] if len(builds) == 1 else None, None
        if build is None or build in seen:
            failed = 3
        else:
            seen.add(build)
            readme = prove.run_git(repo, "cat-file", "blob", f"{start}:memory/builds/{build}/README.md", check=False)[1]
            region = re.search(r"(?s)<!-- gen:build-index -->(.*?)<!-- /gen:build-index -->", readme.decode("utf-8", "replace"))
            if not region or not re.search(r"(?m)^\*\*Build status:\*\* CLOSED(?!\S)", region[1]):
                failed = 4
        yield merge, build, base, head, failed


def measure_subjects(repo, start, work):
    """Apply the whole rule and return (the subjects, the merges passed over with the step each failed)."""
    subjects, passed = [], []
    for merge, build, base, head, failed in read_landings(repo, start):
        row = {"build": build, "merge": merge, "base": base, "head": head, "seconds": {}}
        for step, order in ((5, "plain"), (6, "aimed")) if not failed else ():
            print(f"trial: {merge[:10]} · {build} · the {order} order", file=sys.stderr, flush=True)
            begun = time.monotonic()
            row[order] = measure.measure_range(repo, base, head, order, str(work))
            row["seconds"][order] = round(time.monotonic() - begun, 1)
            if len(row[order]["files"]) < FEWEST:
                failed = step
                break
        if failed:
            passed.append({"merge": merge, "build": build, "step": failed, "why": STEPS[failed]})
            continue
        subjects.append(row)
        if len(subjects) == BUILDS:
            break
    return subjects, passed


# --- the looks --------------------------------------------------------------------------------------------------------

def build_looks(repo, work, folder, subjects):
    """Make the six clones, then the six tasks, and return the start text of each look."""
    top = prove.read_git(repo, "rev-parse", "--show-toplevel")
    tasks = {look: folder.parent / "prompts" / f"2026-12-27-prompt-{UNIT}-look-{look}.md" for look in LOOKS}
    check_absent(*tasks.values(), *(work / look / "clone" for look in LOOKS))
    clones = {}
    for look in LOOKS:
        print(f"trial: cloning for {look}", file=sys.stderr, flush=True)
        clones[look] = improve.build_clone(top, work / look, subjects[int(look[0]) - 1]["head"])
    for look, clone in clones.items():
        result = subjects[int(look[0]) - 1][look[2:]]
        write_raw(tasks[look], f"\n{improve.render_task(clone, result)}".encode())
    return {look: START_TEXT.format(task=tasks[look].as_posix(), clone=clones[look].as_posix()) for look in LOOKS}


def read_looks(named, sid):
    """Return one row for each named look, its time and tokens read from the transcript of its agent."""
    rows = {}
    try:
        session = extract.resolve_session_tree(sid, extract.resolve_projects_root()).main
    except ValueError as err:
        raise prove.Refused(str(err)) from None
    if session is None:
        raise prove.Refused(f"no transcript of session {sid} is on this node")
    for word in named:
        hit = re.fullmatch(r"([^=]+)=([\w-]+)(?:@([\w-]+))?(:lost)?", word)
        if not hit or hit[1] not in LOOKS:
            raise prove.Refused(f"{word} is not <look>=<agent id>[@<harness run>][:lost], a look being one of {', '.join(LOOKS)}")
        look, agent, run, lost = hit.groups()
        if look in rows or any(row["agent"] == agent for row in rows.values()):
            raise prove.Refused(f"{word} names a look or an agent a second time")
        path = handoff.resolve_agent_transcript(handoff.derive_session_dir(session), agent, run)
        if path is None or not path.is_file():
            raise prove.Refused(f"agent {agent} has no transcript in session {sid}{f', run {run}' if run else ''}")
        tree = extract.SessionTree(sid=path.stem, main=path)
        told = handoff.load_agent_transcript(path)
        spent = [event for event in extract.extract_session(tree)["events"] if event["kind"] == "usage"]
        times = [at for *_, record in extract.read_records(tree) if (at := extract.parse_time(record.get("timestamp")))]
        if not spent or not times:
            raise prove.Refused(f"the transcript of agent {agent} holds no request with a time")
        begun = datetime.datetime.fromtimestamp(min(times), datetime.timezone.utc)
        ended = "lost" if lost else "past its limit" if told["wall"] > improve.LIMITS["session_minutes"][0] * 60 else "returned"
        rows[look] = {
            "look": look, "agent": agent, "run": run or "direct", "model": told["model"], "effort": told["effort"],
            "start": begun.isoformat(timespec="seconds"), "minutes": "{}m{:02d}s".format(*divmod(told["wall"], 60)),
            **{key: sum(event[field] for event in spent) for key, field in
               (("input", "in"), ("cache_write", "cache_write"), ("cache_read", "cache_read"), ("output", "out"))},
            "all_tokens": sum(map(extract.derive_spent_tokens, spent)), "ended": ended}
    return [rows[look] for look in LOOKS if look in rows]


# --- the grading ------------------------------------------------------------------------------------------------------

def build_named_commit(clone, look, start, sha):
    """Plant one commit on the start, under the look's name and its own times; None where it conflicts.

    The shipped planter takes the time of the moment and keeps the name of whoever ran the session where the commit stands
    on the start. Written again like this, one commit gives one sha, and a patch holds nobody's address.
    """
    planted = improve.build_planted_commit(clone, start, sha)
    if planted is None:
        return None
    tree = prove.read_git(clone, "rev-parse", f"{planted}^{{tree}}")
    times = prove.read_git(clone, "log", "-1", "--no-show-signature", "--date=raw", "--format=%ad%n%cd", sha).splitlines()
    lines = [f"tree {tree}", f"parent {start}", *(f"{role} {look} <{look}@example.invalid> {at}"
                                                  for role, at in zip(("author", "committer"), times))]
    message = prove.run_git(clone, "cat-file", "commit", planted)[1].partition(b"\n\n")[2]
    file = clone.parent / "commit.tmp"
    file.write_bytes("\n".join(lines).encode() + b"\n\n" + message)
    return prove.read_git(clone, "hash-object", "-t", "commit", "-w", "--no-filters", str(file))


def measure_look(look, clone, start, file):
    """Return a row for each commit of one look, oldest first. `file` keeps each row, so a stopped run goes on."""
    if prove.run_git(clone, "merge-base", "--is-ancestor", start, "HEAD", check=False)[0]:
        raise prove.Refused(f"the head of {clone} does not descend from {start[:10]}")
    rows = json.loads(file.read_text(encoding="utf-8")) if file.exists() else {}
    shas = prove.read_git(clone, "rev-list", "--reverse", "--topo-order", f"{start}..HEAD").split()
    most, bench = improve.LIMITS["commits"][0], None
    with prove.build_scratch_dir(str(clone.parent / "b")) as made:
        for n, sha in enumerate(shas):
            if sha in rows:
                continue
            subject, parents, trailers = prove.read_git(
                clone, "log", "-1", "--no-show-signature", "--format=%s%x00%P%x00%(trailers:only,unfold)", sha).split("\0")
            print(f"trial: grading {look} · {sha[:10]} · {prove.render_plain(subject)}", file=sys.stderr, flush=True)
            row = {"sha": sha, "subject": subject, "trailers": trailers.strip().splitlines(), "planted": None, "kept": False,
                   "why": "", "found": None}
            begun = time.monotonic()
            if n >= most:
                row["why"] = f"past the limit: the first {most} are graded"
            elif len(parents.split()) != 1:
                row["why"] = "it has not exactly one parent"
            elif (planted := build_named_commit(clone, look, start, sha)) is None:
                row["why"] = "it does not stand alone: it conflicts on the starting commit"
            else:
                row["planted"] = planted
                bench = bench or prove.build_bench(clone, made, start, start)
                try:
                    found = row["found"] = prove.measure_commit(str(clone), planted, bench=bench)
                    row.update(kept=found["proven"], why=found["reason"])
                except prove.Refused as err:
                    row["why"] = f"prove.py refused it: {err}"
            row["seconds"] = round(time.monotonic() - begun, 1)
            rows[sha] = row
            aside = file.with_suffix(".tmp")
            aside.write_text(json.dumps(rows), encoding="utf-8")
            os.replace(aside, file)
    return [rows[sha] for sha in shas]


def set_done(file):
    """Set the kept rows of a finished grading aside, so the next one grades anew; one that was stopped goes on."""
    if file.exists():
        os.replace(file, file.with_name(f"{file.stem}-done.json"))


def run_grade(folder, work):
    """Grade the six looks one after another, and write their patches and then the one file of verdicts."""
    check_absent(folder / (PREFIX + VERDICTS))
    subjects = read_subjects(folder)["subjects"]
    if missing := [look for look in LOOKS if not (work / look / "clone" / ".git").is_dir()]:
        raise prove.Refused(f"{work} holds no clone of {', '.join(missing)}: name the --work that prepare was given")
    looks = {}
    for look in LOOKS:
        clone, start = work / look / "clone", subjects[int(look[0]) - 1]["head"]
        looks[look] = {"start": start, "head": prove.read_git(clone, "rev-parse", "HEAD"),
                       "commits": measure_look(look, clone, start, work / look / "grades.json")}
    for look, graded in looks.items():
        write_raw(folder / f"{PREFIX}5-{look}.patch", b"".join(
            prove.run_git(work / look / "clone", "format-patch", "--stdout", "--binary", "-1", row["planted"])[1]
            for row in graded["commits"] if row["planted"]))
    write_raw_json(folder, VERDICTS, {"read": derive_today(), "looks": looks})
    for look in LOOKS:
        set_done(work / look / "grades.json")


def run_again(folder, work, look):
    """Grade one look anew and return the exit status: 1 where a verdict that does not rest on time is another one."""
    def derive_verdicts(row):
        """The verdicts of a commit without the one that rests on time."""
        if not row or not row["found"]:
            return "not graded"
        return " + ".join(name for name in row["found"]["verdicts"] if name != "proven-faster") or "no-gain"
    stored = read_raw(folder, VERDICTS)["looks"][look]
    file = work / look / "again.json"
    first, anew = ({row["sha"]: row for row in rows} for rows in (
        stored["commits"], measure_look(look, work / look / "clone", stored["start"], file)))
    code = 0
    for sha in dict.fromkeys([*first, *anew]):
        cells = [derive_verdicts(side.get(sha)) for side in (first, anew)]
        same = cells[0] == cells[1] and sha in first and sha in anew
        code = code if same else 1
        print(f"{look} · {sha[:10]} · first {cells[0]} · again {cells[1]} · {'same' if same else 'ANOTHER VERDICT'}")
    set_done(file)
    return code


# --- the record -------------------------------------------------------------------------------------------------------

def measure_figures(subjects, sessions, verdicts):
    """Return {look: {measure: figure}} for each row of the table that is no quotient."""
    figures = {}
    for look in LOOKS:
        subject, order, session = subjects[int(look[0]) - 1], look[2:], sessions[look]
        commits = verdicts[look]["commits"]
        kept = [row for row in commits if row["kept"]]
        minutes, seconds = map(int, session["minutes"].removesuffix("s").split("m"))
        tokens = {name: int(session[key]) for key, name in TOKENS.items()}
        figures[look] = {
            "files shown": len(subject[order]["pick"]),
            "files shown to both looks": len(set(subject["aimed"]["pick"]) & set(subject["plain"]["pick"])),
            "commits returned": len(commits), KEPT: len(kept),
            "kept commits that edit a gate": sum(bool(row["found"]["gate"]) for row in kept),
            MINUTES: minutes + seconds / 60, **tokens, ALL: sum(tokens.values()),
            "measuring minutes": subject["seconds"][order] / 60,
            "grading minutes": sum(row["seconds"] for row in commits) / 60}
    return figures


def render_figure(value, whole=False):
    """One figure as a cell: `none` where there was nothing to divide by."""
    return "none" if value is None else f"{value:,.0f}" if whole or isinstance(value, int) else f"{value:,.1f}"


def render_line(*cells):
    """One table row; a path with a line number in it is no citation of this record, so its colon goes."""
    return improve.render_row(*(re.sub(r"(\.\w+):(?=\d)", r"\1 line ", str(cell)) for cell in cells))


def render_result(folder):
    """Return the record as text, from the raw files alone and the commits of this script."""
    sources = {SUBJECTS: read_subjects(folder), SESSIONS: read_raw(folder, SESSIONS), VERDICTS: read_raw(folder, VERDICTS)}
    subjects, verdicts = sources[SUBJECTS]["subjects"], sources[VERDICTS]["looks"]
    sessions = {row["look"]: row for row in sources[SESSIONS]["looks"]}
    for name, held in ((SESSIONS, sessions), (VERDICTS, verdicts)):
        if missing := [look for look in LOOKS if look not in held]:
            raise prove.Refused(f"{name} does not hold {', '.join(missing)}")
    for look in LOOKS:
        patch = folder / f"{PREFIX}5-{look}.patch"
        text = patch.read_bytes()
        if verdicts[look]["start"] != subjects[int(look[0]) - 1]["head"]:
            raise prove.Refused(f"{look} was not graded at the landed tip of its build")
        if lacks := [row["planted"] for row in verdicts[look]["commits"] if row["kept"] and row["planted"].encode() not in text]:
            raise prove.Refused(f"{patch.name} does not hold {lacks[0]}")
    figures = measure_figures(subjects, sessions, verdicts)
    totals = {order: {key: sum(figures[look][key] for look in LOOKS if look.endswith(order)) for key in figures[LOOKS[0]]}
              for order in measure.ORDERS}
    lost = sorted({look[0] for look in LOOKS if sessions[look]["ended"] == "lost"})

    def derive_quotient(held, over, under):
        """One quotient, None where nothing was kept."""
        return held[over] / held[under] if held[under] else None

    def derive_word(keys):
        """The outcome when only these kinds of tokens count."""
        spent = {order: sum(totals[order][TOKENS[key]] for key in keys) for order in measure.ORDERS}
        return derive_outcome(totals["aimed"][KEPT], spent["aimed"], totals["plain"][KEPT], spent["plain"], not lost), [
            render_figure(spent[order] / totals[order][KEPT] if totals[order][KEPT] else None, True) for order in measure.ORDERS]
    word, paid = derive_word(TOKENS)
    lines = ["", f"# {UNIT} — the aimed look against the plain one: the result", "", "## The outcome", "",
             f"{WORDS[word]}: tokens for a kept change, over the three builds together, are {paid[0]} for the aimed look and "
             f"{paid[1]} for the plain look, DERIVED from `{SESSIONS}` and `{VERDICTS}`.", ""]
    if lost:
        lines += [f"A session was lost for good, so build {' and '.join(lost)} left the comparison.", ""]
    lines += ["The condition, committed before the first look started:", "", *(f"> {line}" for line in CONDITION.splitlines()),
              "", "## The table", "", *(f"- Build {n} is {row['build']}, landed by {row['merge']}."
                                        for n, row in enumerate(subjects, 1)), "",
              f"A source is named by the end of its file name, which begins `{PREFIX}`.", "",
              render_line("Measure", *LOOKS, "aimed, all", "plain, all", "Source"), "|" + "---|" * (len(LOOKS) + 4)]
    for name, files, parts in ROWS:
        held = [*(figures[look] for look in LOOKS), *(totals[order] for order in measure.ORDERS)]
        cells = [render_figure(derive_quotient(row, *parts), parts[0] == ALL) if parts else render_figure(row[name]) for row in held]
        mark = "DERIVED from " + " and ".join(f"`{file}`" for file in files) if parts else f"`{files[0]}`, {sources[files[0]]['read']}"
        lines.append(render_line(name, *cells, mark))
    limit = improve.LIMITS["grading_seconds"][0]
    slow = [look for look in LOOKS if sum(row["seconds"] for row in verdicts[look]["commits"]) > limit]
    lines += ["", f"Looks whose grading passed the {limit // 60} minutes of the shipped step: {', '.join(slow) or 'none'}.", "",
              "## The other ways to count tokens", "", "These change no outcome.", ""]
    for name, keys in (("output alone counts", ("output",)),
                       ("tokens read from the cache are left out", [key for key in TOKENS if key != "cache_read"])):
        other, paid = derive_word(keys)
        says = "there is no order to compare" if word == "undecided" else \
            "the order of the two looks holds" if other == word else "the order of the two looks is the other one"
        lines.append(f"- When {name}, {says}: {paid[0]} for the aimed look and {paid[1]} for the plain one, DERIVED.")
    commits = [(look, row) for look in LOOKS for row in verdicts[look]["commits"]]
    dropped = [render_line(look, row["planted"] or row["sha"], row["subject"],
                           " + ".join(row["found"]["verdicts"]) if row["found"] else "not graded", row["why"])
               for look, row in commits if not row["kept"]]
    kept = [render_line(look, row["planted"], row["found"]["class"], " + ".join(row["found"]["verdicts"]),
                        ", ".join(row["found"]["gate"]), ", ".join(row["found"]["owed"]), f"{PREFIX}5-{look}.patch")
            for look, row in commits if row["kept"]]
    mark = f"What `prove.py` read, {sources[VERDICTS]['read']}."
    lines += ["", "## The dropped commits", "", *(
        [mark, "", "| Look | Commit | Subject | Verdict | Reason |", "|" + "---|" * 5, *dropped] if dropped else ["None."])]
    lines += ["", "## The kept commits, for the owner", "", "None of them is landed." if kept else "None.", *(
        [mark, "", "| Look | Planted commit | Class | Verdicts | Gate files | Owes | Patch file |", "|" + "---|" * 7, *kept]
        if kept else [])]
    script = prove.read_git(HERE, "log", "--format=%H", "--", pathlib.Path(__file__).name).split()
    lines += ["", "## What the trial does not show", "", NOT_SHOWN,
              f"The commits of the script that made this record: {', '.join(script) or 'none yet'}."]
    return "\n".join(lines) + "\n"


# --- the verbs --------------------------------------------------------------------------------------------------------

def run_verb(args):
    """Run the verb the arguments name and return the exit status."""
    if args.verb == "outcome":
        if min(args.figures) < 0:
            raise prove.Refused("a figure is below zero")
        print(derive_outcome(*args.figures))
        return 0
    folder = args.dir.resolve()
    work = args.work.resolve() if "work" in args else None
    if args.verb == "subjects":
        check_absent(folder / (PREFIX + SUBJECTS))
        start = prove.read_git(args.repo, "rev-parse", "--verify", f"{args.start}^{{commit}}")
        subjects, passed = measure_subjects(args.repo, start, work)
        write_raw_json(folder, SUBJECTS, {"read": derive_today(), "start": start, "subjects": subjects, "passed_over": passed})
        read_subjects(folder)
    elif args.verb == "prepare":
        subjects = read_subjects(folder)["subjects"]
        check_committed(folder / (PREFIX + SUBJECTS))
        if folder == HERE:
            check_committed(pathlib.Path(__file__).resolve())
        for look, text in build_looks(args.repo, work, folder, subjects).items():
            print(f"\n--- start text of {look} ---\n{text}", end="")
    elif args.verb == "looks":
        check_absent(folder / (PREFIX + SESSIONS))
        rows = read_looks(args.named, args.session)
        table = [COLUMNS, *([str(row[key]) for key in COLUMNS] for row in rows)]
        write_raw(folder / (PREFIX + SESSIONS), "".join([f"# {derive_today()}\n", *("\t".join(row) + "\n" for row in table)]).encode())
        print(f"trial: {len(rows)} of {len(LOOKS)} looks")
    elif args.verb == "grade" and args.again:
        return run_again(folder, work, args.again)
    elif args.verb == "grade":
        run_grade(folder, work)
    else:
        path = folder / (PREFIX + RESULT)
        check_absent(path)
        write_raw(path, render_result(folder).encode())
    return 0


def main():
    """Read the arguments, run the verb and return the exit status."""
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")
    parser = argparse.ArgumentParser(description="the aimed look against the plain one, over the same three landed builds")
    verbs = parser.add_subparsers(dest="verb", required=True)
    made = {name: verbs.add_parser(name, help=text) for name, text in (
        ("subjects", "apply the subject rule and keep what it passed over"),
        ("prepare", "make the clones and the tasks, and print the start texts"),
        ("looks", "read time and tokens of the sessions"),
        ("grade", "grade each commit of each look"),
        ("outcome", "print the outcome of four given figures"),
        ("result", "render the record from the raw files"))}
    for name in ("subjects", "prepare", "looks", "grade", "result"):
        made[name].add_argument("--dir", type=pathlib.Path, default=HERE, help="the folder of the raw files (default: the script's)")
    for name in ("subjects", "prepare", "grade"):
        made[name].add_argument("--work", type=pathlib.Path, default=pathlib.Path(tempfile.gettempdir()) / "ht",
                                help="a short directory for clones and copies (default: ht in the system temp directory)")
    for name in ("subjects", "prepare"):
        made[name].add_argument("--repo", default=".", help="the repository of the builds (default: here)")
    made["subjects"].add_argument("--start", default=START, help="where the walk starts (default: the base of the spec)")
    made["looks"].add_argument("named", nargs="+", metavar="<look>=<agent id>[@<harness run>][:lost]")
    made["looks"].add_argument("--session", required=True, help="the id of the session that started the agents")
    made["grade"].add_argument("--again", choices=LOOKS, help="grade this look a second time and compare")
    made["outcome"].add_argument("figures", type=int, nargs=4, metavar="<n>",
                                 help="aimed kept, aimed tokens, plain kept, plain tokens")
    args = parser.parse_args()
    try:
        return run_verb(args)
    except (prove.Refused, OSError) as err:
        print(f"trial: REFUSING · {prove.render_plain(str(err))}")
    return 2


if __name__ == "__main__":
    sys.exit(main())
