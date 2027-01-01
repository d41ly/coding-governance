#!/usr/bin/env python3
"""improve — the improvement step of a build: one look before its closing review, and only what is proved lands.

    python <this kit>/improve.py owed <slug> [--base <sha>] [--anchor <kind>] [--repo <dir>]
    python <this kit>/improve.py open <slug> [--base <sha>] [--work <dir>] [--repo <dir>]
    python <this kit>/improve.py settle <slug> [--work <dir>] [--apply <unit> | --drop <why>] [--repo <dir>]

`owed` says whether the build owes the step. `open` picks the files of the build's range that changed most often, the
order `plain` of measure.py, and runs none of their commands. It makes a clone and writes the unit's spec and the
improver's task. `settle` grades each commit of that clone with prove.py, puts the
proven ones into an ordinary batch and a gate batch, and grades each batch again. `settle --apply` stages one batch.
`settle --drop` ends the step, unless a batch whose unit is not CLOSED stands on the branch or a file of it is staged. None of
them starts an agent, commits, or writes the run-state file: they print those lines. The kit's README holds the record's
parts and the rules.

Exit 0 done, 1 the step is owed (`owed` alone), 2 a refusal, with an `improve: REFUSING` line.

What it does NOT see:
- the record is a file of the branch, so a run could write one by hand: the closing review reads it;
- how long the improver ran is the main loop's to hold; the record names the time the agent ledger gives;
- a file that is not UTF-8 gives another patch id here than `git show | git patch-id` gives a person;
- the state of a settling lies outside what the improver is handed, and not outside what its user can write; the log of
  the clone names the repository it came from;
- a batch that landed split over several commits, or changed on the way, is not found by a drop, which goes by the patch id;
- the policy is the landed one this clone knows, so an owner's change that was not fetched is not seen, and neither is one
  that lands between the staging and the commit.
"""
import argparse
import copy
import datetime
import json
import os
import pathlib
import platform
import re
import shlex
import sys
import tempfile
import time

import measure
import prove

CLOSE_KEY = "improve.close"
GATES_KEY = "improve.gates"
DEFAULTS = {CLOSE_KEY: "opt-in", GATES_KEY: "auto"}  # what holds where no policy kit resolves; the self-test joins them
# key: (figure, source)
LIMITS = {
    "session_minutes": (45, "the session of the trial design of build aKeenWhetstone"),
    "commits": (8, "the number of improvements of the same design"),
    # an estimate: one commit took 46 minutes here, PINNED on 2026-12-27, and seven more share its old side
    "grading_seconds": (14400, "the spec of TOOL-aHonedEdge-3"),
}
# the owner's words that opt a build in, read in the quoted prompt alone
ASK = (r"(?i)(?<![\w-])improve:\s*\d{4}-\d\d-\d\d|(?<![a-z])opt[ -]?in\s+(?:in|into|to)\s+(?:the\s+)?improvement\s+"
       r"(?:step|unit)\s+for\s+this\s+build")
DONE = ("CLOSED", "WONTDO")
HEAD = ("State", "Units", "Range", "Outcome")
KINDS = ("ordinary", "gate")
EMPTY_STATE = {"spent": 0, "grades": {}, "batches": {}, "second": None}  # what a settling knows at its start
KIT_PATH = f"{prove.ROOT_SLASH}{prove.KIT.name}"
COMMAND = f"python {KIT_PATH}/improve.py"
TASK = """\
Work in the clone at {clone}, on the branch that is checked out. It is a scratch copy. A command grades each commit, and
only what it proves is carried to the real branch.

Your task is to improve the code of these files, and to leave behaviour exactly as it is:
{files}

An improvement makes the code more compact, more efficient or faster. It belongs to one of seven classes:
dead code; true duplication; needless process spawns; repeated reads or parses; algorithmic cost; verbose code;
stale flexibility.

Behaviour is what a caller can observe: output, exit status, files written, messages, and what is refused. Not an
improvement: a feature, a bug fix, a rename for taste, a style pass. If you meet a bug, leave it and name it in your
answer.

Do not change these; name them in your answer instead: a public surface that people or other repositories rely on; a
gate's rule or its threshold; a security, data or write surface; any behaviour.

Rules for each commit:
- One improvement in one commit, and nothing else in it.
- Each commit has to stand alone: it is applied to the starting commit without the others.
- Do not edit a file that judges a change: a test, a fixture, a waiver or baseline list, a limit, a policy or conf file,
  the leg manifest, or anything under {kit}. A commit that does is dropped. A file marked `gate` below may be edited, in
  a commit that touches no unmarked file.
- Do not keep a cache that outlives a run.
- Do not change what a command prints.
- Before you edit, decide what the change will gain. End the message with three trailers:
    Class: one of the seven classes
    Predicted: the gain you expect, as something that can be measured
    Claims: one or more of speed, work, size, separated by commas
  work means fewer processes started or fewer files opened. size means fewer lines of code.

How a commit is judged. Its files' commands run with the old and the new code, on the clone as it is and on copies
with a changed data file. Exit status, output and leftover files have to be the same. A changed or added line that no
command reaches counts as not proven. For a file marked `gate`, one altered copy also has to make the old and the new
file fail in the same way. Then the processes started, the files opened, the lines of code and, where the commit
claims speed, the time are compared.

You have one session of at most {minutes} minutes, and at most {commits} improvements. Fewer good ones are better than
{commits} weak ones, and none is an allowed answer. Start no other agent and read no other clone.

Answer with one line for each commit: its sha, its class and its predicted gain.
"""
INSERTS = {
    "plain": """
Read the files whole, and search the tree for copies of what you change. You are given no measurement, and you take
none: do not time, profile or count anything.
""",
    "aimed": """
Read the files whole, and search the tree for copies of what you change. Below is what a command read about each file:
lines gained, launches added and names nobody uses. For each of its commands it gives the processes started, the files
opened and the files opened more than once, before and after this build. Let it tell you where to look first.

{table}
""",
}
SPEC = """\
# {unit} — the improvement step of {slug}: {batch}

**Status:** {status} · rev-{rev} · {date} · node {node} · Tier-1 · base {base} · streams {streams} · order {order}

## 1. Goal

One look at the code this build touched, before its closing review. This unit lands {batch}, and nothing that
`{kit}/prove.py` did not prove. The record is `{record}`.

## 2. Scope (IN)

- **S1** — {batch}, in one commit that can be reverted alone. Observed by AC1.

## 3. Non-goals (OUT)

- A feature, a bug fix, or an edit to a test, a limit or another file that judges a change.
- A commit the record names as dropped.

## 4. Design

`{kit}/improve.py settle {slug} --apply {unit}` stages the batch, and the main loop commits it. The record holds each
commit with its verdict, and what a kept one still owes.

### Files touched (estimate)

{files}

## 5. Acceptance criteria

- **AC1** — When `git show <pass commit> -- <files> | git patch-id --stable` runs, it prints {patch}.
  Red when: a line of the batch is missing from the commit, or the commit holds a line the batch does not.

## 6. Gates

{gates}

## 7. Open questions

none

## 8. Revision log

{log}
"""


# --- blocks carried inline ----------------------------------------------------------------------------------------

# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir


def resolve_driver():
    """The words that start this install's unattended driver; its bare file name where no such kit resolves."""
    name = "unattended.sh"
    try:
        home = resolve_kit_dir("unattended", name, prove.KIT)
    except LookupError:
        return f"bash {name}"
    root = next((folder for folder in home.parents if (folder / ".git").exists()), home.parent)
    return f"bash {(home / name).relative_to(root).as_posix()}"


# --- what a build says of itself ----------------------------------------------------------------------------------

def resolve_policy_value(repo, key):
    """One policy key at the landed revision, through the policy kit; the default where no such kit is installed."""
    try:
        home = str(resolve_kit_dir("policy", "policy.py", prove.KIT))
    except LookupError:
        return DEFAULTS[key]
    if home not in sys.path:
        sys.path.insert(0, home)
    import policy
    try:
        return policy.resolve(key, str(repo)).value
    except policy.Refusal as err:
        raise prove.Refused(f"{key} does not read: {err}") from None


def resolve_build(repo, slug):
    """Return (top directory, the build's folder in it, relative), or refuse a slug that names none."""
    if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", slug):
        raise prove.Refused(f"{slug!r} is no build slug")
    top = pathlib.Path(prove.read_git(repo, "rev-parse", "--show-toplevel"))
    folder = f"{prove.read_memory_root(lambda name: prove.read_side_text(top, name))}/builds/{slug}"
    if not (top / folder).is_dir():
        raise prove.Refused(f"{folder} is no build folder of {top}")
    return top, folder


def read_header(text):
    """The first value of each front-matter key, front matter opening at line 1 as the driver reads it."""
    found, lines = {}, text.splitlines()
    for line in lines[1:] if lines and lines[0].startswith("---") else ():
        if re.fullmatch(r"---\s*", line):
            break
        if hit := re.match(r"([a-z-]+):\s*(.*?)\s*$", line):
            found.setdefault(hit[1], hit[2])
    return found


def read_specs(top, folder):
    """Return {unit: its spec's path, text and status fields} for each spec of the build with a status header."""
    found = {}
    for path in sorted((top / folder / "spec").rglob("*.md")):
        text = path.read_text(encoding="utf-8", errors="replace")
        name = re.search(r"(?m)^# ([A-Z][A-Z0-9]*-[\w-]+-\d+) ", text)
        status = re.search(r"(?m)^\*\*Status:\*\* (\w+) · rev-(\d+) · \S+ · node (\S+) · .*$", text)
        if name and status:
            streams, order = (re.search(rf" · {word} ([\w+-]+)", status[0]) for word in ("streams", "order"))
            found[name[1]] = {"path": path.relative_to(top).as_posix(), "text": text, "line": status[0], "status": status[1],
                              "rev": int(status[2]), "node": status[3], "streams": streams[1] if streams else "tooling",
                              "order": int(order[1]) if order and order[1].isdigit() else 0}
    return found


def derive_number(unit):
    """The sequence number an id ends with."""
    return int(unit.rsplit("-", 1)[1])


def derive_unit_id(top, folder, slug):
    """Return the next free id of a build: one past the highest number any file of its folder names, in that family."""
    ids = set()
    for path in (path for path in (top / folder).rglob("*") if path.is_file()):
        ids.update(re.findall(rf"\b[A-Z][A-Z0-9]*-{re.escape(slug)}-\d+", f"{path.name}\n{path.read_text('utf-8', 'replace')}"))
    if not ids:
        raise prove.Refused(f"no file of {folder} names a unit, so the new one has no family")
    last = max(ids, key=lambda unit: (derive_number(unit), unit))
    return f"{last.rsplit('-', 1)[0]}-{derive_number(last) + 1}"


def check_opt_in(repo, base, folder, header, anchor):
    """Return why the README's `improve:` key does not count, or an empty text where the owner asked for the step."""
    value, mode = header["improve"], header.get("authorized-by") or "slug"
    try:
        dated = bool(re.fullmatch(r"\d{4}-\d\d-\d\d", value) and datetime.date.fromisoformat(value))
    except ValueError:
        dated = False
    if not dated:
        return f"the README's improve: key holds no date: {value or '(empty)'}"
    if mode == "slug":
        return "" if anchor == "default-branch" else (
            f"the README's improve: key stands at a base of the anchor {anchor or '(not named)'}, which the run could have written")
    if mode != "prompt":
        return f"the README's improve: key stands in a {mode} README, which the run could have written"
    for path in prove.read_git_paths(repo, "ls-tree", "-z", "--name-only", "--full-tree", base, "--", f"{folder}/prompts/"):
        text = prove.run_git(repo, "cat-file", "blob", f"{base}:{path}")[1].decode("utf-8", "replace")
        part = re.search(r"(?ms)^## The prompt\s*?$(.*?)(?=^## |\Z)", text)
        if part and re.search(ASK, " ".join(re.findall(r"(?m)^> (.*?)\r?$", part[1]))):
            return ""
    return "no prompt record at the base quotes the owner asking for the step"


def read_record(top, folder):
    """Return the build's one record: its head, its parts and the batches of its `Units`; None where none stands."""
    paths = sorted((top / folder / "build").glob("*-improvement.md"))
    if not paths:
        return None
    text = paths[-1].read_text(encoding="utf-8")
    head, *parts = re.split(r"(?m)^## ", text)
    record = {"path": paths[-1].relative_to(top).as_posix(), "date": paths[-1].name[:10],
              "unit": re.sub(r"^.{10}-build-|-improvement\.md$", "", paths[-1].name), "parts": {}, "batches": []}
    for key in HEAD:
        hit = re.search(rf"(?m)^- {key}: (.*)$", head)
        if not hit:
            raise prove.Refused(f"{record['path']} has no {key} line")
        record[key] = hit[1]
    for part in parts:
        title, _, body = part.partition("\n")
        record["parts"][title.strip()] = body.strip("\n")
    for line in record["parts"].get("The batches", "").splitlines():
        cells = [cell.strip() for cell in line.strip("|").split(" | ")]
        if cells[0] in KINDS and cells[1] in read_units(record):
            record["batches"].append({"kind": cells[0], "unit": cells[1], "files": cells[5].split(", "), "patch": cells[6]})
    return record


def read_units(record):
    """The ids of the units a record names."""
    return [] if record["Units"] == "none" else record["Units"].split()


def write_text(top, path, text):
    """Write one file of the repository with its line ends as given."""
    file = pathlib.Path(top) / path
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text, encoding="utf-8", newline="\n")


def write_record(top, slug, record):
    """Write a record: its binding lines, its head and its parts."""
    unit = record["unit"]
    serves = " ".join(dict.fromkeys([unit, *read_units(record)]))
    lines = [f"# {unit} — the improvement step of {slug}", "", f"**Serves:** log {serves}", f"**Caused-by:** {unit}", ""]
    lines += [f"- {key}: {prove.render_plain(record[key]).strip()}" for key in HEAD]
    for title, body in record["parts"].items():
        lines += ["", f"## {title}", "", body]
    write_text(top, record["path"], "\n".join(lines) + "\n")


def write_batch_end(record, unit, went, held):
    """Rewrite the row of one unit's batch in the record's table: `held` is its unit cell now, and `went` its last one."""
    lines = record["parts"].get("The batches", "").split("\n")
    for n, line in enumerate(lines):
        kind, *cells = line.strip("|").split(" | ")
        if kind.strip() in KINDS and cells[0] == unit:
            lines[n] = f"|{kind} | {' | '.join([held, *cells[1:-1]])} {render_row(went)}"
    record["parts"]["The batches"] = "\n".join(lines)


def derive_mark(date):
    """The words that pin a figure to the day and the machine it was read on."""
    return f"PINNED on {date}, node {platform.node()}"


def derive_answer(repo, slug, base="", anchor=""):
    """Return (exit code, line): whether the build owes the step, from the policy, its README and its record."""
    top, folder = resolve_build(repo, slug)
    close = resolve_policy_value(top, CLOSE_KEY)
    if close == "off":
        return 0, "improve: not owed"
    if close == "opt-in":
        if base:
            prove.read_git(top, "rev-parse", "--verify", f"{base}^{{commit}}")
            status, out = prove.run_git(top, "cat-file", "blob", f"{base}:{folder}/README.md", check=False)
            text = "" if status else out.decode("utf-8", "replace")
        else:
            text = prove.read_side_text(top, f"{folder}/README.md") or ""
        header = read_header(text)
        if "improve" not in header:
            return 0, "improve: not owed"
        if not base:
            raise prove.Refused("the README holds an improve: key, and the run's base decides whether it counts: name it with --base")
        if why := check_opt_in(top, base, folder, header, anchor):
            return 0, prove.render_plain(f"improve: not owed · {why}")
    record = read_record(top, folder)
    if record is None:
        return 1, f"improve: owed · no record of the step stands · next: {COMMAND} open {slug}{f' --base {base}' if base else ''}"
    if record["State"] != "settled":
        return 1, f"improve: owed · {record['path']} is open · next: {COMMAND} settle {slug}"
    specs = read_specs(top, folder)
    for unit in read_units(record):
        status = specs[unit]["status"] if unit in specs else "no spec"
        if status not in DONE:
            return 1, (f"improve: owed · {unit} reads {status} and has to be landed and CLOSED · next: "
                       f"{COMMAND} settle {slug} --apply {unit}")
    return 0, f"improve: done · {record['path']}"


# --- opening ------------------------------------------------------------------------------------------------------

def derive_range(repo, base):
    """Return (base, head) of the build's own commits: from the fork off the branch builds land on, or from the named base."""
    head = prove.read_git(repo, "rev-parse", "HEAD")
    named = prove.read_git(repo, "rev-parse", "--verify", f"{base}^{{commit}}") if base else ""
    landing = list(dict(prove.read_defaults(repo)).values())  # one a remote: the last pair, which read_defaults followed
    if len(landing) == 1:
        status, out = prove.run_git(repo, "merge-base", landing[0], "HEAD", check=False)
        fork = "" if status else out.decode().strip()
        if fork and (not named or prove.run_git(repo, "merge-base", "--is-ancestor", named, fork, check=False)[0] == 0):
            return fork, head
    if not named:
        raise prove.Refused("no remote's default branch is known here and no --base is given, so the range has no start")
    return named, head


def build_clone(repo, work, head):
    """Make the improver's clone under `work`: no remote, one branch `improve` at the head, and the default branches there too."""
    prove.check_work(repo, work)
    clone = work / "clone"
    if clone.exists():
        raise prove.Refused(f"{clone} exists already and no record names it: move it away, or name another --work")
    work.mkdir(parents=True, exist_ok=True)
    try:
        prove.run_git(repo, "clone", "-q", "--local", "--no-checkout", "--no-tags", "-o", "source", "-c", "core.longpaths=true",
                      str(repo), str(clone))
        prove.run_git(clone, "remote", "remove", "source")
        prove.set_defaults(clone, prove.read_defaults(repo), head)  # the grading makes its copies from this clone
        prove.run_git(clone, "-c", "checkout.workers=8", "checkout", "-q", "-B", "improve", head)
    except BaseException:
        prove.remove_tree(clone)
        raise
    return clone


def render_task(clone, result):
    """Return the improver's task for one pick: the common text, then the measurements or the rule to take none."""
    files = []
    for row in (row for path in result["pick"] for row in result["files"] if row["path"] == path):
        files.append(f"- `{row['path']}`{' · `gate`' if row['gate'] else ''}")
        files += [f"  - `python {' '.join(command['argv'])}`" for command in row["commands"]]
    table = "~~~text\n" + measure.render_table(result) + "\n~~~"
    text = TASK.format(clone=pathlib.Path(clone).as_posix(), files="\n".join(files), kit=f"`{KIT_PATH}/`",
                       minutes=LIMITS["session_minutes"][0], commits=LIMITS["commits"][0])
    return text + INSERTS[result["order"]].replace("{table}", table)


def render_unit_spec(top, folder, record, unit, order, batch=None):
    """Return one unit's micro-spec: the spec that stands with its revision raised where the text moved, or a new one.

    `batch` is the kept batch the unit lands; None before anything was graded, when `record` holds the picked files.
    """
    specs = read_specs(top, folder)
    held = specs.get(unit)
    newest = specs[max((name for name in specs if name != unit), key=derive_number, default=unit)] if specs else \
        {"node": "a", "streams": "tooling"}
    files = batch["files"] if batch else record["pick"]
    legs = prove.read_manifest({"old": top}) or []
    named = [leg["name"] for leg in legs if any(
        path == cell or cell.endswith("/") and path.startswith(cell) for cell in leg["guard"] for path in files)]
    named = named or [leg["name"] for leg in legs if not leg["guard"]][:1]
    facts = {
        "unit": unit, "slug": folder.rsplit("/", 1)[1], "kit": KIT_PATH, "record": record["path"], "order": order,
        "batch": f"the proven {batch['kind']} changes" if batch else "the first batch of proven changes",
        "status": held["status"] if held else "INPROGRESS", "node": (held or newest)["node"],
        "streams": (held or newest)["streams"], "base": record["Range"][:10],
        "files": " · ".join(f"`{path}`" for path in files),
        "patch": f"`{batch['patch']}`, the patch id the record gives for this batch" if batch else
                 "the patch id the record gives for this batch",
        "gates": " · ".join(f"`{name}`" for name in dict.fromkeys(named)) or "none: this repository has no leg manifest",
    }
    today = datetime.date.today().isoformat()
    if held is None:
        return SPEC.format(**facts, rev=1, date=today, log=f"- rev-1 · {today} · initial draft.")
    # the generated region between the header and the Goal is the index's, so it takes no part in the comparison
    old = re.sub(r"(?s)<!-- gen:spec-records -->.*?<!-- /gen:spec-records -->\n+", "", held["text"])
    log, date = old.split("## 8. Revision log\n\n", 1)[1].rstrip("\n"), held["line"].split(" · ")[2]
    if SPEC.format(**facts, rev=held["rev"], date=date, log=log) == old:
        return held["text"]
    rev = held["rev"] + 1
    return SPEC.format(**facts, rev=rev, date=today, log=f"{log}\n- rev-{rev} · {today} · §1 §2 §4 §6 AC1 · the kept batch, "
                                                         "its files and its patch id, read from the record.")


def render_steps(top, folder, record, work):
    """Return the lines the main loop acts on next, from the record alone, so a second call prints the same ones."""
    slug = folder.rsplit("/", 1)[1]
    place = "" if work == derive_work(slug) else f" --work {work.as_posix()}"
    specs, units = read_specs(top, folder), read_units(record)
    task = f"{folder}/prompts/{record['date']}-prompt-{units[0]}-improver.md" if units else ""
    driver = resolve_driver()

    def render_added(unit, files):
        """The lines that make a unit one of the build's: its row, its place in the table, the commit and its brief."""
        if unit not in specs:
            raise prove.Refused(f"{record['path']} names {unit}, which has no spec")
        return [f'{driver} --rescope {slug} --act add --item {unit} --reason "the improvement step this build asked for"',
                f"add to the units table of {folder}/README.md: | {specs[unit]['order']} | `{unit}` | "
                f"{specs[unit]['text'].splitlines()[0].split(' — ', 1)[1]} |",
                f"commit {files} and the table in a records commit, `Pass: none`",
                f"{driver} --brief {slug} --unit {unit} --path {task}"]
    steps = []
    if record["State"] == "open":
        steps = [*render_added(units[0], "the record, the spec, the task"),
                 "commit the run-state file in a records commit, `Pass: none`: the builder's work order waits for the brief row",
                 f"start one gov-builder on {task}, once, and stop it after {LIMITS['session_minutes'][0]} minutes",
                 f"in the background: {COMMAND} settle {slug}{place}"]
    for batch in record["batches"]:
        unit = batch["unit"]
        if unit not in specs or specs[unit]["status"] in DONE:
            continue
        steps += [f"commit the record and the spec of {unit} in a records commit, `Pass: none`"] if unit == units[0] else \
            render_added(unit, "the record, the spec")
        steps += [f"{driver} --dispatch {slug} --pass {unit} --writes {' '.join(batch['files'])}",
                  "commit the run-state file in a records commit, `Pass: none`: the next line needs an empty index",
                  f"{COMMAND} settle {slug}{place} --apply {unit}, then commit with the subject and trailers it prints",
                  f"set the status of {specs[unit]['path']} to CLOSED in the next records commit"]
    steps += [f'{driver} --rescope {slug} --act retire --item {unit} --reason "this unit of the improvement step lands nothing"'
              for unit in units if unit in specs and specs[unit]["status"] == "WONTDO"]
    return [f"improve: {slug} · {record['State']} · {record['path']} · {record['Outcome']}"] + [
        f"{n}. {step}" for n, step in enumerate(steps, 1)]


def derive_work(slug):
    """The directory `open` and `settle` share where the caller names none."""
    return pathlib.Path(tempfile.gettempdir()).resolve() / f"improve-{slug}"


def derive_state_file(top, slug):
    """The file that holds the state of a build's settling, one for every worktree and outside what the improver is handed."""
    common = prove.read_git(top, "rev-parse", "--path-format=absolute", "--git-common-dir")
    return pathlib.Path(common) / "gov" / prove.KIT.name / f"{slug}.json"


def write_state(file, state):
    """Put the state on disk in one step, so a stopped run finds the last whole one."""
    file.parent.mkdir(parents=True, exist_ok=True)
    aside = file.with_suffix(".tmp")
    aside.write_text(json.dumps(state), encoding="utf-8")
    os.replace(aside, file)


def run_open(repo, slug, base, work):
    """Open the step: the range, the pick, the record, the clone, the unit's spec and the task. Return the next lines."""
    top, folder = resolve_build(repo, slug)
    if (record := read_record(top, folder)) is not None:
        return render_steps(top, folder, record, work)
    ends = derive_range(top, base)
    found, today = measure.measure_range(top, *ends, "plain", str(work)), datetime.date.today().isoformat()
    specs = read_specs(top, folder)
    record = {"date": today, "Range": "..".join(ends), "pick": found["pick"], "batches": [], "parts": {
        "The pick": f"What `measure.py` read, {derive_mark(today)}.\n\n~~~text\n{measure.render_table(found)}\n~~~"}}
    if not found["pick"]:
        unit = max(specs, key=derive_number) if specs else derive_unit_id(top, folder, slug)
        record.update(unit=unit, State="settled", Units="none", Outcome=found["empty"])
        record["path"] = f"{folder}/build/{today}-build-{unit}-improvement.md"
        write_record(top, slug, record)
        return render_steps(top, folder, record, work)
    unit = derive_unit_id(top, folder, slug)
    record.update(unit=unit, State="open", Units=unit, Outcome="the improver has not been graded yet",
                  path=f"{folder}/build/{today}-build-{unit}-improvement.md")
    spec = render_unit_spec(top, folder, record, unit, max((row["order"] for row in specs.values()), default=0) + 1)
    clone = build_clone(top, work, ends[1])
    write_state(derive_state_file(top, slug), {"start": ends[1], **EMPTY_STATE})  # nothing an earlier step left is taken over
    write_text(top, f"{folder}/spec/{today}-spec-{unit}.md", spec)
    write_text(top, f"{folder}/prompts/{today}-prompt-{unit}-improver.md",
               f"# {unit} — the improver's task\n\n**Serves:** log {unit}\n**Caused-by:** {unit}\n\n{render_task(clone, found)}")
    write_record(top, slug, record)
    return render_steps(top, folder, record, work)


# --- settling -----------------------------------------------------------------------------------------------------

def build_merge(clone, base, ours, theirs):
    """Return the tree of one three-way merge made without a checkout, or None where it conflicts."""
    status, out = prove.run_git(clone, "merge-tree", "--write-tree", "--no-messages", f"--merge-base={base}", ours, theirs,
                                check=False)
    if status > 1:
        raise prove.Refused(f"git merge-tree failed in {clone}")
    return None if status else out.decode().split()[0]


def build_commit(clone, tree, parent, message):
    """Write one commit object and return its sha; no branch moves."""
    return prove.read_git(clone, "-c", "user.name=improve", "-c", "user.email=improve@localhost", "commit-tree", tree, "-p", parent,
                          "-m", message)


def build_planted_commit(clone, start, commit):
    """Return the commit made again on the start alone, itself where it stands there already, None where it conflicts."""
    parent = prove.read_git(clone, "rev-parse", f"{commit}^")
    if parent == start:
        return commit
    tree = build_merge(clone, parent, start, commit)
    return tree and build_commit(clone, tree, start, prove.read_git(clone, "log", "-1", "--format=%B", commit))


def build_batch(clone, start, parent, kind, rows):
    """Put the proven rows of one kind on `parent`; return (commit or None, the rows it holds, the rows that conflict)."""
    held, lost, tip = [], [], parent
    for row in (row for row in rows if row["proven"] and bool(row["found"]["gate"]) == (kind == "gate")):
        tree = build_merge(clone, start, tip, row["planted"])
        if tree is None:
            lost.append(row)
            continue
        held.append(row)
        tip = build_commit(clone, tree, tip, "one step of a batch")
    if not held:
        return None, held, lost
    if len(held) == 1 and parent == start:
        return held[0]["planted"], held, lost
    trailers = {key: ", ".join(dict.fromkeys(cell for row in held for cell in re.split(r"\s*,\s*", row["found"][key.lower()]) if cell))
                for key in ("Class", "Claims")}
    message = f"the {kind} batch\n\n" + "\n".join(f"{key}: {value}" for key, value in trailers.items() if value)
    return build_commit(clone, prove.read_git(clone, "rev-parse", f"{tip}^{{tree}}"), parent, message), held, lost


def derive_patch_id(repo, *args):
    """The stable patch id of what one git command shows, as `git patch-id --stable` prints it for a person."""
    text = prove.run_git(repo, *args)[1].decode("utf-8", "surrogateescape")
    status, out, _ = prove.run_bounded(["git", "patch-id", "--stable"], str(repo), prove.PARAMS["git_seconds"], stdin=text)
    if status or not out.strip():
        raise prove.Refused(f"git patch-id read nothing in {repo}")
    return out.split()[0]


def read_session(top, folder, unit):
    """Return (time, output tokens, a word on the limit) of the unit's last gov-builder from the agent ledger, or why not."""
    rows = [line.split(" · ") for path in sorted((top / folder / "build").glob("*-agent-ledger.md"))
            for line in path.read_text(encoding="utf-8", errors="replace").splitlines()]
    begun = [cells for cells in rows if cells[0] == "- agent — gov-builder" and unit in cells]
    if not begun:
        return "not read: the agent ledger has no gov-builder row that names the unit"
    back = [cells for cells in rows if cells[0].startswith("- returned — gov-builder") and cells[-1] == begun[-1][-1]]
    spent = next((hit for cell in (back[-1] if back else ()) if (hit := re.fullmatch(r"(?:(\d+)h)?(\d+)m(?:(\d+)s)?", cell))), None)
    tokens = next((cell for cell in (back[-1] if back else ()) if re.fullmatch(r"[\d.]+[kM]? out", cell)), None)
    if not spent:
        return "not read: the agent ledger has no returned row for the unit's run"
    limit = LIMITS["session_minutes"][0]
    over = int(spent[1] or 0) * 60 + int(spent[2]) + (int(spent[3] or 0) > 0) > limit
    return (f"time {spent[0]} · output tokens {tokens[:-4] if tokens else 'not read'} · "
            f"{'it passed' if over else 'inside'} its limit of {limit} minutes")


def measure_commits(clone, start, state, file, read_bench):
    """Return a row for each commit of the clone, oldest first; each verdict is kept as soon as it is made.

    A row holds `sha`, `subject`, `predicted`, `planted`, `proven`, `why` and `found`, the last None where nothing graded it.
    """
    rows = []
    shas = prove.read_git(clone, "rev-list", "--reverse", "--topo-order", f"{start}..HEAD").split()
    for n, sha in enumerate(shas):
        subject, predicted, parents = prove.read_git(
            clone, "log", "-1", "--no-show-signature", "--format=%s%x00%(trailers:key=Predicted,valueonly,separator=%x2C)%x00%P",
            sha).split("\0")
        row = {"sha": sha, "subject": subject, "predicted": predicted.strip(), "planted": None, "proven": False, "found": None}
        rows.append(row)
        if n >= LIMITS["commits"][0]:
            row["why"] = f"past the limit: the first {LIMITS['commits'][0]} are graded"
        elif len(parents.split()) != 1:
            row["why"] = "it is a merge, and one with exactly one parent can be graded"
        elif sha not in state["grades"] and state["spent"] >= LIMITS["grading_seconds"][0]:
            row["why"] = "not graded: the budget was spent"
        else:
            if sha not in state["grades"]:
                print(f"improve: grading {sha[:10]} · {prove.render_plain(subject)}", file=sys.stderr, flush=True)
                begun, grade = time.monotonic(), {"planted": build_planted_commit(clone, start, sha), "found": None}
                if grade["planted"] is None:
                    grade["why"] = "it does not stand alone: it conflicts on the starting commit"
                else:
                    bench = read_bench()  # outside the try: its refusal is no commit's fault
                    try:
                        grade["found"] = prove.measure_commit(str(clone), grade["planted"], bench=bench)
                    except (prove.Refused, OSError) as err:  # one refused commit leaves the others standing
                        grade["why"] = f"prove.py refused it: {err}"
                state["grades"][sha] = grade
                state["spent"] = round(state["spent"] + time.monotonic() - begun, 1)
                write_state(file, state)
            row.update(state["grades"][sha])
            if row["found"]:
                row["proven"], row["why"] = row["found"]["proven"], row["found"]["reason"]
    return rows


def measure_batches(clone, work, start, rows, state, file, read_bench):
    """Build and grade the two batches in order; return each with its commit, rows, files, patch id and verdict.

    A row that conflicts inside its batch, or whose batch fails as a whole, gets its new reason and is kept no longer.
    """
    batches, parent = [], start
    for kind in KINDS:
        commit, held, lost = build_batch(clone, start, parent, kind, rows)
        for row in lost:
            row.update(kept=False, why="it conflicts with an earlier commit of its batch")
        if commit is None:
            continue
        key = " ".join([kind, parent, *(row["sha"] for row in held)])
        if key not in state["batches"]:
            if commit == held[0]["planted"]:
                found = held[0]["found"]
            else:
                print(f"improve: grading the {kind} batch as a whole", file=sys.stderr, flush=True)
                try:
                    found = prove.measure_commit(str(clone), commit, str(work), bench=read_bench() if parent == start else None)
                except (prove.Refused, OSError) as err:
                    found = {"proven": False, "verdicts": ["refused"], "reason": str(err), "owed": []}
            state["batches"][key] = {"commit": commit, "found": found}
            write_state(file, state)
        commit, found = state["batches"][key]["commit"], state["batches"][key]["found"]
        files = prove.read_commit(clone, commit)[2]
        batches.append({"kind": kind, "commit": commit, "parent": parent, "rows": held, "found": found, "files": files, "unit": None,
                        "patch": derive_patch_id(clone, "show", "--format=", commit, "--", *files)})
        for row in held:
            row.update(kept=found["proven"], why=row["why"] if found["proven"] else f"its batch failed as a whole: {found['reason']}")
        parent = commit if found["proven"] else parent
    return batches


def render_row(*cells):
    """One table row, each cell on one line with its pipes escaped."""
    return "| " + " | ".join(prove.render_plain(str(cell)).strip().replace("|", "\\|") or "none" for cell in cells) + " |"


def render_parts(record, rows, batches, session, date):
    """Return the record's parts after the pick: the commits, the batches, the session and what is owed."""
    mark = derive_mark(date)
    table = ["| Commit | Subject | Result | Verdicts | Reason | Gate files | Class | Claims | Predicted | Counts, old to new | "
             "Code lines removed | Owes |", "|" + "---|" * 12]
    for row in rows:
        found = row["found"] or {}
        counts = [f"{count} {min(cell['old'])} to {min(cell['new'])}" for command in found.get("commands", ())
                  for count, cell in command["work"].items()]
        size = found.get("size")
        table.append(render_row(row["sha"][:10], row["subject"], "kept" if row.get("kept") else "dropped",
                                " + ".join(found.get("verdicts", ())) or "not graded", row["why"], ", ".join(found.get("gate", ())),
                                found.get("class", ""), found.get("claims", ""), row["predicted"], ", ".join(counts) or "not read",
                                "not read" if size is None else size["code_lines"], ", ".join(found.get("owed", ()))))
    plan = ["| Kind | Unit | Commits | Batch commit | Verdict | Files | Patch id | Where it went |", "|" + "---|" * 8]
    plan += [render_row(batch["kind"], batch["unit"] or "none", ", ".join(row["sha"][:10] for row in batch["rows"]), batch["commit"][:10],
                        " + ".join(batch["found"]["verdicts"]), ", ".join(batch["files"]), batch["patch"], batch["went"])
             for batch in batches]
    owed = sorted({name for batch in batches if batch["found"]["proven"]
                   for found in (batch["found"], *(row["found"] for row in batch["rows"])) for name in found["owed"]})
    return {**record["parts"],
            "The commits": f"What `prove.py` read of each commit alone, {mark}.\n\n" + "\n".join(table) if rows else
                           "The clone holds no new commit.",
            "The batches": f"What `prove.py` read of each batch as a whole, {mark}.\n\n" + "\n".join(plan) if batches else
                           "No commit was kept, so there is no batch.",
            "The session": f"The improver: {session}. {mark}.",
            "Owed": "\n".join(f"- {name}" for name in owed) or "Nothing: no kept commit names a suite or a timing."}


def write_retired(top, folder, unit, path):
    """Set one unit's spec to WONTDO with the record as its pointer; a unit with no spec or a closed one is left."""
    spec = read_specs(top, folder).get(unit)
    if spec and spec["status"] not in DONE:
        cells = spec["line"].split(" · ")
        cells[0], cells[2] = "**Status:** WONTDO", datetime.date.today().isoformat()
        write_text(top, spec["path"], spec["text"].replace(spec["line"], " · ".join([*cells, f"retired: {path}"]), 1))


def write_waiting_batch(top, folder, record, clone, batch):
    """Keep a gate batch as a patch of the build's folder and file one ask that names it; return where it went."""
    unit, slug = record["unit"], folder.rsplit("/", 1)[1]
    path = f"{folder}/build/{record['date']}-build-{unit}-improvement-gate.patch"
    diff = prove.run_git(clone, "diff-tree", "-p", "--binary", "--full-index", "--no-renames", "--no-color", batch["parent"],
                         batch["commit"])[1]
    (top / path).write_bytes(f"**Serves:** log {unit}\n**Caused-by:** {unit}\n\n".encode() + diff)
    text = (f"A PROVEN GATE CHANGE WAITS FOR THE OWNER. The improvement step of {slug} proved a change to {', '.join(batch['files'])} "
            f"and policy {GATES_KEY} is owner, so it is on no branch. `git apply --index {path}` stages it, and {record['path']} holds "
            "the proof")
    if batch["parent"] != record["Range"].split("..")[1]:
        text += ". It was graded on top of the ordinary batch, so it is applied only where that one stands on the branch"
    accept = f"the patch is landed in a commit of its own with patch id {batch['patch']}, or the owner declines it"
    try:
        kit = resolve_kit_dir("memory-tree", "gov_record.py", prove.KIT)
        status, out, err = prove.run_bounded(
            [sys.executable, str(kit / "gov_record.py"), "new", "ask", "--build", slug, "--family", unit.split("-")[0], "--text", text,
             "--clause", "accept", accept, "--sev", "LOW", "nothing is broken while it waits"],
            str(top), prove.PARAMS["git_seconds"], env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        hit = re.search(r"(?m)^(?:wrote|exists) \S+ (\S+) key ", out)
        why = "" if status == 0 and hit else f"{err} {out}".strip()[-300:]
    except LookupError as err:
        hit, why = None, str(err)
    if why:
        print(f"improve: the ask is not filed ({prove.render_plain(why)}). File it by hand: {text} · accept {accept}")
    return f"waits for the owner: {path} · {'the ask is not filed' if why else 'ask ' + hit[1]}"


def run_settle(repo, slug, work):
    """Grade what the clone holds, write the record and the specs, and return the next lines. A stopped run goes on."""
    top, folder = resolve_build(repo, slug)
    record = read_record(top, folder)
    if record is None:
        raise prove.Refused(f"no record of the step stands, so there is nothing to settle: {COMMAND} open {slug} comes first")
    if record["State"] == "settled":
        return render_steps(top, folder, record, work)
    clone, start, unit, file = work / "clone", record["Range"].split("..")[1], record["unit"], derive_state_file(top, slug)
    if not (clone / ".git").is_dir():
        raise prove.Refused(f"there is no clone at {clone}: name the --work that open was given")
    if prove.run_git(clone, "merge-base", "--is-ancestor", start, "HEAD", check=False)[0]:
        raise prove.Refused(f"the head of {clone} does not descend from the record's start {start[:10]}")
    try:
        state = json.loads(file.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        state = {}
    if state.get("start") != start:
        state = {"start": start, **copy.deepcopy(EMPTY_STATE)}
    bench = {}
    loose = len(prove.read_git_paths(clone, "status", "--porcelain", "-z", "-uno"))
    with prove.build_scratch_dir(str(work / "b")) as made:
        def read_bench():
            """The one bench at the start, made when the first grade needs it."""
            if not bench:
                bench.update(prove.build_bench(clone, made, start, start))
            return bench
        rows = measure_commits(clone, start, state, file, read_bench)
        batches = measure_batches(clone, work, start, rows, state, file, read_bench)
    waits = resolve_policy_value(top, GATES_KEY) == "owner"  # after the hours of grading, in which the owner may land it
    for batch in batches:
        batch["went"] = "dropped: " + batch["found"]["reason"]
    landed = [batch for batch in batches if batch["found"]["proven"] and not (waits and batch["kind"] == "gate")]
    held = [batch for batch in batches if batch["found"]["proven"] and batch not in landed]
    for n, batch in enumerate(landed):
        if n and not state["second"]:
            state["second"] = derive_unit_id(top, folder, slug)
            write_state(file, state)
        batch.update(unit=state["second"] if n else unit, went="a commit of its own on the branch")
    for batch in held:
        batch["went"] = write_waiting_batch(top, folder, record, clone, batch)
    kept = sum(row.get("kept", False) for row in rows)
    record.update(State="settled", Units=" ".join([unit, *(batch["unit"] for batch in landed[1:])]))
    record["Outcome"] = "the improver returned no commit" if not rows else (
        f"kept {kept} of {len(rows)}, in {len(landed) + len(held)} batch(es)" + "".join(
            f"; the {batch['kind']} batch was dropped, {batch['found']['reason']}" for batch in batches if not batch["found"]["proven"])
        + ("; the gate batch waits for the owner" if held else "")) if kept else "no commit was proven and kept" + "".join(
            f"; the {batch['kind']} batch was dropped, {batch['found']['reason']}" for batch in batches)
    record["Outcome"] += f" · {derive_mark(datetime.date.today().isoformat())}"
    order = read_specs(top, folder).get(unit, {}).get("order", 1)
    for n, batch in enumerate(landed):
        spec = read_specs(top, folder).get(batch["unit"])
        write_text(top, spec["path"] if spec else f"{folder}/spec/{record['date']}-spec-{batch['unit']}.md",
                   render_unit_spec(top, folder, record, batch["unit"], order + n, batch))
    if not landed:
        write_retired(top, folder, unit, record["path"])
    session = read_session(top, folder, unit) + (f" · it left {loose} edited file(s) with no commit, which nothing graded" if loose else "")
    record["parts"] = render_parts(record, rows, batches, session, datetime.date.today().isoformat())
    write_record(top, slug, record)
    return render_steps(top, folder, read_record(top, folder), work)


def run_apply(repo, slug, work, unit):
    """Stage one unit's batch, or refuse with nothing staged; return the message its commit needs.

    A gate batch is turned into a waiting one where the owner has taken the decision back since the settling.
    """
    top, folder = resolve_build(repo, slug)
    record, clone, file = read_record(top, folder), work / "clone", derive_state_file(top, slug)
    batch = next((row for row in record["batches"] if row["unit"] == unit), None) if record else None
    if batch is None or record["State"] != "settled":
        raise prove.Refused(f"no settled record of {slug} gives {unit} a batch")
    status = read_specs(top, folder).get(unit, {}).get("status", "no spec")
    if status in (*DONE, "no spec"):
        raise prove.Refused(f"{unit} reads {status}, so its batch is not staged")
    if staged := prove.read_git_paths(top, "diff", "--cached", "--name-only", "-z"):
        raise prove.Refused(f"the index holds a change already: {staged[0]}")
    if not (clone / ".git").is_dir():
        raise prove.Refused(f"there is no clone at {clone}: name the --work that open was given")
    try:
        graded = json.loads(file.read_text(encoding="utf-8"))["batches"]
    except (OSError, ValueError, KeyError, TypeError):
        graded = {}
    if not graded:
        raise prove.Refused(f"{file} holds no graded batch")
    commit = next((row["commit"] for key, row in graded.items() if key.startswith(batch["kind"] + " ") and row["found"]["proven"]
                   and derive_patch_id(clone, "show", "--format=", row["commit"], "--", *batch["files"]) == batch["patch"]), None)
    if commit is None:
        raise prove.Refused(f"{file} holds no batch with the patch id the record gives for {unit}")
    parent = prove.read_git(clone, "rev-parse", f"{commit}^")
    if batch["kind"] == "gate" and resolve_policy_value(top, GATES_KEY) == "owner":
        went = write_waiting_batch(top, folder, record, clone, {**batch, "commit": commit, "parent": parent})
        prove.run_git(top, "reset", "-q", "--", f"{folder}/BACKLOG.md")  # the ask's door stages what it writes
        write_batch_end(record, unit, went, "none")
        record["Outcome"] = "; the gate batch waits for the owner · PINNED on ".join(record["Outcome"].rsplit(" · PINNED on ", 1))
        write_record(top, slug, record)
        write_retired(top, folder, unit, record["path"])  # last: a stop before it leaves the step owed, which is loud
        raise prove.Refused(
            f"{GATES_KEY} reads owner now, so nothing is staged and the gate batch of {unit} {went} · next: commit the record, the "
            f"spec, the patch and the ask in a records commit, Pass: none, then run settle {slug} for the lines that remain")
    ground = prove.read_commit(clone, parent)[2] if parent != record["Range"].split("..")[1] else []
    for path in [*ground, *batch["files"]]:
        here, there = (prove.run_git(side, "rev-parse", "--verify", "-q", f"{name}:{path}", check=False)[1]
                       for side, name in ((top, "HEAD"), (clone, parent)))
        if here != there and path in ground:
            below = next((row["unit"] for row in record["batches"] if row["kind"] == "ordinary"), "no unit")
            raise prove.Refused(f"the ordinary batch of {below} does not stand on the branch as it was graded: {path}")
        if here != there:
            raise prove.Refused(f"{path} moved on the branch after the batch was graded")
    if moved := prove.read_git_paths(top, "diff", "--name-only", "-z", "--", *batch["files"]):
        raise prove.Refused(f"{moved[0]} has a change that is not committed")
    patch = work / "apply.patch"
    patch.write_bytes(prove.run_git(clone, "diff-tree", "-p", "--binary", "--full-index", "--no-renames", "--no-color", parent, commit)[1])
    prove.run_git(top, "apply", "--index", "--whitespace=nowarn", str(patch))
    if derive_patch_id(top, "diff", "--cached", "--", *batch["files"]) != batch["patch"]:
        prove.run_git(top, "apply", "--index", "--whitespace=nowarn", "-R", str(patch))
        raise prove.Refused("what was staged has another patch id than the record gives, so it was taken out again")
    return [f"improve: staged the {batch['kind']} batch of {unit} · {len(batch['files'])} file(s) · patch id {batch['patch']}",
            "commit it now with this message, and end it with the trailers your charter requires:", "",
            f"{unit}: the improvement step of {slug}, its {batch['kind']} batch, proved commit by commit and as a whole", "",
            f"Pass: {unit}"]


def derive_landing(top, record, batch):
    """Return the commit by which a batch stands on the branch, or None: the newest one that made or took back its change decides.

    Such a commit has the recorded patch id over the batch's files, forward for a landing and in reverse for a revert. A read
    of git that fails is a refusal, since it says nothing of the commit.
    """
    files = ["--", *batch["files"]]
    for sha in prove.read_git(top, "rev-list", "--topo-order", "--no-merges", f"{record['Range'].split('..')[1]}..HEAD", *files).split():
        for landed, args in ((True, ("show", "--format=", sha)), (False, ("diff", sha, f"{sha}^"))):
            if derive_patch_id(top, *args, *files) == batch["patch"]:
                return sha if landed else None
    return None


def run_drop(repo, slug, work, why):
    """End the step with a reason: a settled record, each open unit retired. It needs no clone and no record.

    It refuses while a batch whose unit is not CLOSED stands on the branch or a file of it holds a staged change, since the
    record would say that it was dropped. The command it prints for a staged change leaves the working tree alone.
    """
    top, folder = resolve_build(repo, slug)
    if not (why := prove.render_plain(why).strip()):
        raise prove.Refused("--drop needs a reason")
    record, specs, today = read_record(top, folder), read_specs(top, folder), datetime.date.today().isoformat()
    if record is None:
        unit = max(specs, key=derive_number) if specs else derive_unit_id(top, folder, slug)
        record = {"unit": unit, "path": f"{folder}/build/{today}-build-{unit}-improvement.md", "date": today, "batches": [],
                  "Units": "none", "Range": "not read", "parts": {}}
    units = read_units(record)
    closed = [unit for unit in units if specs.get(unit, {}).get("status") == "CLOSED"]
    if closed and all(specs.get(unit, {}).get("status") in DONE for unit in units):
        raise prove.Refused(f"{closed[-1]} is CLOSED, so its batch has landed: revert its commit instead")
    for batch in (batch for batch in record["batches"] if batch["unit"] not in closed):
        unit, files = batch["unit"], batch["files"]
        if staged := prove.read_git_paths(top, "diff", "--cached", "--no-renames", "--name-only", "-z", "--", *files):
            held = f"{staged[0]} of the batch of {unit} holds a staged change"
            if later := prove.read_git_paths(top, "diff", "--name-only", "-z", "--", *files):
                raise prove.Refused(f"{held}, and {later[0]} a later one: commit them, or sort them out by hand")
            # the staged files alone, since git refuses the whole command for a path it does not know
            raise prove.Refused(f"{held}: commit it, or unstage it with git restore --staged -- {shlex.join(staged)}, "
                                "which keeps it in the working tree")
        if sha := derive_landing(top, record, batch):
            raise prove.Refused(f"the batch of {unit} has landed in {sha[:10]}: set its spec to CLOSED, or revert that commit")
    for batch in record["batches"]:
        if batch["unit"] not in closed:
            write_batch_end(record, batch["unit"], f"dropped: {why}", batch["unit"])
    # a unit with no readable spec can never read CLOSED, so it leaves the record and `owed` waits for it no longer
    record.update(State="settled", Units=" ".join(unit for unit in units if unit in specs) or "none",
                  Outcome=f"dropped: {why} · {derive_mark(today)}")
    for unit in units:
        write_retired(top, folder, unit, record["path"])
    write_record(top, slug, record)
    return render_steps(top, folder, record, work)


def main():
    """Run the verb the arguments name and return the exit status."""
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="backslashreplace", newline="\n")
    parser = argparse.ArgumentParser(description="the improvement step of a build, before its closing review")
    verbs = parser.add_subparsers(dest="verb", required=True)
    owed = verbs.add_parser("owed", help="say whether the build owes the step: exit 0 not owed or done, 1 owed")
    start = verbs.add_parser("open", help="pick the files, make the clone and write the unit's spec and task")
    settle = verbs.add_parser("settle", help="grade what the clone holds and write the record")
    for verb in (owed, start, settle):
        verb.add_argument("slug", help="the build's slug")
        verb.add_argument("--repo", default=".", help="the repository that holds the build (default: here)")
    for verb in (owed, start):
        verb.add_argument("--base", default="", help="the commit the run started from")
    owed.add_argument("--anchor", default="", help="how that commit was found: default-branch, run-branch or local")
    for verb in (start, settle):
        verb.add_argument("--work", help="the directory of the clone (default: improve-<slug> in the system temp directory)")
    ends = settle.add_mutually_exclusive_group()
    ends.add_argument("--apply", metavar="<unit>", help="stage that unit's graded batch on the branch")
    ends.add_argument("--drop", metavar="<why>", help="end the step now, for this reason")
    args = parser.parse_args()
    try:
        if args.verb == "owed":
            code, line = derive_answer(args.repo, args.slug, args.base, args.anchor)
            print(line)
            return code
        work = pathlib.Path(args.work).resolve() if args.work else derive_work(args.slug)
        if args.verb == "open":
            lines = run_open(args.repo, args.slug, args.base, work)
        elif args.apply:
            lines = run_apply(args.repo, args.slug, work, args.apply)
        elif args.drop is not None:
            lines = run_drop(args.repo, args.slug, work, args.drop)
        else:
            lines = run_settle(args.repo, args.slug, work)
    except (prove.Refused, OSError) as err:
        out = "" if args.verb == "owed" else f" · to end the step: {COMMAND} settle {args.slug} --drop <why>"
        print(f"improve: REFUSING · {prove.render_plain(str(err))}{out}")
        return 2
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
