#!/usr/bin/env python3
"""ci_import.py — a project's own CI job, imported as a leg of its merge bar (DEPL-dShippedRelease-19).

    python ci_import.py plan
    python ci_import.py import <job> [--secret <ref>|anonymous]
    python ci_import.py leg <name> [--rows <dir>]
    python ci_import.py probe <name> [--rows <dir>]
    python ci_import.py check
    each with [--root <path>], the repository of the working directory by default
    python ci_import.py --fixture [--case <name>]

THE PLAN prints one line a CI job of the census, in rank order, `import` or `skipped · <why>`, and writes nothing. A job is
`import` only where every one of these holds, tested in this order: the census's own reader gives its text at HEAD no refusing
reason and its newest census record reads `importable`; the owner's ruling on it is `import`; its file is a GitHub workflow; one
command of its `run` steps is a row of `CI_TEST_PATTERNS`; its name is text, no `${{ }}` expression, since a run of it could
not be found by name; and no other job of the file may show the same name, since a row of that one could be read as its own. The
census and the rulings are the memory-tree kit's records, read through its `adopt_program.py`.

THE WORKFLOW IS UNTRUSTED TEXT. It is read at HEAD, or at the commit a leg asks about, by indentation. Nothing in it is run or
expanded. What this reader cannot place is no test command, so a job it cannot read is skipped.

THE IMPORT writes two rows, both or neither: the adapter row in `.governance/ci-imports.toml`, whose header the `adapters.py`
beside this file grades, and the leg, a `[[gate-leg]]` row of the overlay, through the playbook kit's `write_overlay_row`. While
the kinds register gives that kind no `schema` no overlay may hold one: it prints `held:`, writes nothing and exits 2.

THE LEG reads the conclusion the job reached on GitHub, by the commit's sha: at HEAD, then at each first-parent ancestor, `JOB_WALK`
commits in all, up to the first one whose run says something of the job. `GREEN` is exit 0, and each other word is exit 1:

    NONE        the newest run at that commit has not ended, whatever its jobs say already; or no commit of the walk holds a run
    RED         the job ended as no success; or the run ended outside `RUN_PASSED` and never ran it, a job skipped behind one
                that it `needs:` among them
    DEAD PROBE  a read failed; a list is not whole; another job may show the same name; or the run lists no row of a job that the
                file at that commit holds

The walk goes on to the parent only past a run that has ended and skipped the job, or one whose file held no such job. A run counts
where its event is one of `RUN_EVENTS`, which run the file of that very commit; a pull request's run judges another one. `--rows`
answers each read from a file in place of the network.

A ROW IS THE JOB'S where a form of its name takes the name the row shows, by `derive_row_forms`. The matrix form, the name and
` (` behind it, is one only where the job declares a matrix.

THE SECRET is a reference. The value is resolved in this process alone, sent to the one host of the run-gates kit's `read_api`,
and never printed; every `GOV_SECRET_*` variable leaves this process's environment before it starts a child. No line repeats the
address of a git remote, and each line passes through the runtime kit's `render_redacted` as well.

THE CHECK holds the two files, the rulings and the workflows at HEAD together, both ways: a row whose job the plan no longer reads
`import`, a refused header, a row with no leg and an imported leg with no row are each a line and exit 1. A project that imported
nothing reads `searched-empty`, exit 0.

Exit 0 done, 1 refused or not green, 2 held, a usage refusal or an input that does not read.

WHAT IT DOES NOT CHECK: that a test runner's name in a step means that the step tests anything, or that the step runs; that a
verdict covers the commit being landed, since the leg says how far behind its run sits; that a commit with no run has none coming,
since a run GitHub has not made yet and a commit nobody pushed look alike; that the credential holds no scope
beyond `actions:read`; a run of another workflow file, or of a host other than GitHub; that a push carries the token, since the
runtime kit's scan of a push reads the secrets of its own point registry and not of `.governance/ci-imports.toml`.
"""
import argparse
import collections
import contextlib
import fnmatch
import functools
import io
import os
import pathlib
import re
import subprocess
import sys
import tempfile
import tomllib
import traceback
import types
import urllib.parse

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).absolute().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import adapters  # noqa: E402  which puts the loop and the runtime kit on the import path
import points  # noqa: E402
import redaction  # noqa: E402
import secret_scan  # noqa: E402
from adapters import resolve_kit_dir  # noqa: E402
from loop_witness import read_git  # noqa: E402

SAY = "ci-import"
#: gov's home of this kit, which an adapter row names, and this file.
KIT_HOME, FILE = "integrations", pathlib.Path(__file__).name
POINT, KIND, SCOPE = "point.flow.ci-imports", "ci-job", "actions:read"
#: The project's own file of imported jobs: an update of the kits replaces the point registry, and never this.
IMPORTS = ".governance/ci-imports.toml"
OVERLAY = ".governance/instructions.toml"
LEG_KIND = "gate-leg"
LEG_CEILING_S = 300
DEFAULT_SECRET = "ci-read"
#: The commits one leg may walk, HEAD the first: the newest run of a job is seldom further back, and each costs a read.
JOB_WALK = 32
#: The commands that run tests. A job with none of them is no test job; a runner missing here is one row.
CI_TEST_PATTERNS = ("pytest", "python -m pytest", "python -m unittest", "npm test", "npm run test", "pnpm test", "yarn test",
                    "go test", "cargo test", "dotnet test", "mvn test", "gradle test", "bundle exec rspec")
#: The workflow files of the one host with a reader here.
GITHUB_WORKFLOWS = (".github/workflows/*.yml", ".github/workflows/*.yaml")
#: The events that run the workflow file of the commit they name.
RUN_EVENTS = ("push", "schedule", "workflow_dispatch", "merge_group")
#: The conclusions of a run that failed nothing: past one of these alone a job with no verdict of its own is a job left out.
RUN_PASSED = ("success", "neutral", "skipped")
#: What a job shows where its name cannot be read here, and the expression that stands for any text in a name.
UNREAD_NAME = "${{ }}"
EXPRESSION = re.compile(r"\$\{\{.*?(?:\}\}|$)")
#: One token of a shell line: a comment, an operator, or a word with its quotes kept, so a quoted word is never a command.
SHELL_TOKEN = re.compile(r"""\s*(?:(#.*)|([;&|()]+)|((?:[^\s;&|()'"\\]|\\.|'[^']*'|"(?:[^"\\]|\\.)*")+))""")
KEY_LINE = re.compile(r"^\s*([\w.-]+):(?:\s+(.*))?$")
BLOCK_HEAD = re.compile(r"(?:[&!]\S*\s+)*([|>])[-+1-9]{0,2}(?:\s+#.*)?")

Verdict = collections.namedtuple("Verdict", "state why")
#: What a leg asks: the repository, its path under the API's root, and the read, its secret bound into it.
Host = collections.namedtuple("Host", "root base read")
#: The records of the census and of its rulings, each `{stem, fields}`, oldest first.
Records = collections.namedtuple("Records", "census rulings")


def derive_shown(text):
    """`text` on one line, each character that does not print as its escape."""
    return "".join(c if c.isprintable() else "\\u%04x" % ord(c) for c in str(text))


def print_said(verb, *words, file=None):
    """One line of `verb`, whatever a workflow or a record put in `words`: each secret in it is replaced, and it is one line."""
    print("%s: %s · %s" % (SAY, verb, derive_shown(redaction.render_redacted(" · ".join(str(word) for word in words)))), file=file)


# ------------------------------------------------------------------------------------------- the kits it reads
def load_adopt():
    """The memory-tree kit's adopt program: the census, its reader of a CI file and the rulings."""
    kit = str(resolve_kit_dir("memory-tree", "adopt_program.py", HERE))
    if kit not in sys.path:
        sys.path.insert(0, kit)
    import adopt_program
    return adopt_program


def load_remote():
    """The run-gates kit's remote reader, whose `read_api` is the one bounded read of the host."""
    kit = str(resolve_kit_dir("run-gates", "remote_verdict.py", HERE))
    if kit not in sys.path:
        sys.path.insert(0, kit)
    import remote_verdict
    return remote_verdict


def load_overlay_door():
    """The playbook kit's module that writes a row of a kind into the overlay."""
    kit = str(resolve_kit_dir("playbook", "adopt_declarations.py", HERE))
    if kit not in sys.path:
        sys.path.insert(0, kit)
    import adopt_declarations
    return adopt_declarations


# ------------------------------------------------------------------------------------------- the workflow's text
def read_indent(line):
    """How many spaces `line` starts with."""
    return len(line) - len(line.lstrip(" "))


def check_blank(line):
    """Whether `line` holds nothing YAML reads: it is empty or a comment."""
    return not line.strip() or line.lstrip().startswith("#")


def read_block(lines, at, items=False):
    """The lines under the key at `at`, up to the first one that is not indented past it. With `items` a list item at the key's
    own indent is under it too."""
    out, own = [], read_indent(lines[at])
    for line in lines[at + 1:]:
        if not check_blank(line) and (read_indent(line) < own or read_indent(line) == own and not (
                items and line.lstrip().startswith("-"))):
            break
        out.append(line)
    return out


def read_keys(lines):
    """`{key: (line index, the text on its line)}` of the mapping `lines` hold, at its own indent alone, the first of a name."""
    least, out = min((read_indent(line) for line in lines if not check_blank(line)), default=0), {}
    for i, line in enumerate(lines):
        m = KEY_LINE.match(line)
        if m and read_indent(line) == least and not check_blank(line):
            out.setdefault(m.group(1), (i, (m.group(2) or "").strip()))
    return out


def read_unread_lines(lines):
    """`[(line index, line)]` of the lines at the own indent of the mapping `lines` hold that `read_keys` reads no key from: a quoted
    key, a merge, an alias or a mapping on one line. An item of a list and the end of a bracket are none of them."""
    least = min((read_indent(line) for line in lines if not check_blank(line)), default=0)
    return [(i, line) for i, line in enumerate(lines) if not check_blank(line) and read_indent(line) == least
            and not KEY_LINE.match(line) and line.lstrip()[0] not in "-]}"]


def read_jobs_block(text):
    """The lines under `jobs:` of a GitHub workflow, or None where it holds no such key."""
    lines = [line.rstrip() for line in text.removeprefix("\ufeff").replace("\r\n", "\n").split("\n")]
    at = next((i for i, line in enumerate(lines) if re.match(r"^jobs:\s*(?:#.*)?$", line)), None)
    return None if at is None else read_block(lines, at)


def read_job_block(text, job):
    """The lines under the key `job` of a GitHub workflow's `jobs:`, or None where it holds no such job. What stands on the key's own
    line, an alias or a mapping on one line, is the first of them, and no reader finds a key in it."""
    jobs = read_jobs_block(text) or []
    at, inline = read_keys(jobs).get(job, (None, ""))
    if at is None:
        return None
    inline = read_scalar(re.sub(r"^&\S+", "", inline))
    return [" " * (read_indent(jobs[at]) + 1) + inline] * bool(inline) + read_block(jobs, at)


def read_scalar(text):
    """The value of an inline YAML scalar, its quotes and its comment taken off; empty where it holds an escape."""
    text = text.strip()
    if text[:1] in ("'", '"'):
        m = re.match(r"(['\"])(.*?)\1\s*(?:#.*)?$", text)
        return "" if m is None or "\\" in m.group(2) else m.group(2)
    return re.sub(r"(?:^|\s)#.*$", "", text).strip()


def read_run_lines(lines, at, text):
    """The shell lines of the `run:` key at `at` of a step's `lines`, `text` what stands on its own line: a `|` block's lines, each
    one that ends in a backslash joined to the next, a `>` block's folded into one a paragraph, or the inline command."""
    head = BLOCK_HEAD.fullmatch(text)
    if not head:
        return [read_scalar(text)]
    own, out, joins = read_indent(lines[at]), [], False
    for line in lines[at + 1:]:
        if line.strip() and read_indent(line) <= own:
            break
        if joins and line.strip():
            out[-1] = re.sub(r"\\$", " ", out[-1]) + line.strip()
        else:
            out.append(line.strip())
        joins = bool(out[-1]) if head.group(1) == ">" else out[-1].endswith("\\")
        if joins and head.group(1) == ">":
            out[-1] += " "
    return [line.strip() for line in out if line.strip()]


def derive_commands(line):
    """The words of each command of the shell `line`, or None where it leaves a quote or a here-document open: what follows is then
    text and no command."""
    out, at = [[]], 0
    while line[at:].strip():
        m = SHELL_TOKEN.match(line, at)
        if m is None or "<<" in (m.group(3) or ""):
            return None
        if m.group(1):
            break
        if m.group(2):
            out.append([])
        elif out[-1] or not re.match(r"\w+=", m.group(3)):   # a variable set before the command is no word of it
            out[-1].append(m.group(3))
        at = m.end()
    return [words for words in out if words]


def read_job_lines(text, job):
    """The shell lines of the `run` steps of one GitHub job, in order. None of them where the job calls a reusable workflow, whose
    steps are elsewhere. A step is read up to the line that leaves a quote or a here-document open."""
    body = read_job_block(text, job) or []
    keys = read_keys(body)
    if "uses" in keys or "steps" not in keys:
        return []
    steps, out = read_block(body, keys["steps"][0], items=True), []
    least = min((read_indent(line) for line in steps if not check_blank(line)), default=0)
    heads = [i for i, line in enumerate(steps) if read_indent(line) == least and re.match(r"\s*-(?:\s|$)", line)]
    for i, end in zip(heads, heads[1:] + [len(steps)]):
        step = [steps[i].replace("-", " ", 1), *steps[i + 1:end]]
        at, inline = read_keys(step).get("run", (None, ""))
        for line in read_run_lines(step, at, inline) if at is not None else ():
            if derive_commands(line) is None:
                break
            out.append(line)
    return out


def check_test_job(lines):
    """Whether one command of the job's shell `lines` is a row of `CI_TEST_PATTERNS`."""
    rows = [row.split() for row in CI_TEST_PATTERNS]
    return any(words[:len(row)] == row for line in lines for words in derive_commands(line) or () for row in rows)


def read_job_name(text, job):
    """The name a run of `job` shows on GitHub: the job's own `name:`, else its id. `UNREAD_NAME` where the job names itself in a way
    this reader does not follow: a value that goes on below its line, a block, an alias, an anchor, a tag, an escape or a quoted key."""
    body = read_job_block(text, job) or []
    at, value = read_keys(body).get("name", (None, ""))
    if at is None:
        return UNREAD_NAME if read_unread_lines(body) else job
    name = read_scalar(value)
    escaped = value[:1] in ("'", '"') and ("''" in name or not name and not re.match(r"""(?:''|"")\s*(?:#.*)?$""", value))
    if escaped or value[:1] in tuple("|>*&!") or any(not check_blank(line) for line in read_block(body, at)):
        return UNREAD_NAME
    return name or job


@functools.lru_cache(maxsize=1024)   # each job of a workflow asks for the forms of every other
def derive_row_forms(text, job):
    """The names GitHub can show for the rows of `job` of a workflow's `text`, each `${{ }}` in one standing for any text: its name,
    the name and ` (` where it declares a matrix, and the name and ` / ` where it calls a reusable workflow."""
    body, name = read_job_block(text, job) or [], read_job_name(text, job)
    keys = read_keys(body)
    at, inline = keys.get("strategy", (None, ""))
    matrix = at is not None and (re.search(r"\bmatrix\b", inline) or "matrix" in read_keys(read_block(body, at)))
    return (name, *(["%s (%s" % (name, UNREAD_NAME)] if matrix else []), *(["%s / %s" % (name, UNREAD_NAME)] if "uses" in keys else []))


def check_row_name(form, shown):
    """Whether `form`, a name of `derive_row_forms`, takes the name `shown`."""
    return fnmatch.fnmatchcase(shown, "*".join(re.sub(r"([*?[])", r"[\1]", part) for part in EXPRESSION.split(form)))


def derive_shared_job(text, job):
    """The id of the first other job of the workflow `text` that could show a name one of `job`'s own forms takes, or None. A line
    where a job's id stands that this reader reads no id from is a job of any name, named here by its line."""
    def check_shared(mine, theirs):
        """Whether one name could be of both forms. Two that each hold an expression are held apart by what stands ahead of it alone."""
        if not EXPRESSION.search(mine):
            return check_row_name(theirs, mine)
        ahead, other = EXPRESSION.split(mine)[0], EXPRESSION.split(theirs)[0]
        return other.startswith(ahead) or bool(EXPRESSION.search(theirs)) and ahead.startswith(other)
    jobs, forms = read_jobs_block(text) or [], derive_row_forms(text, job)
    others = [(at, name, derive_row_forms(text, name)) for name, (at, _inline) in read_keys(jobs).items() if name != job]
    others += [(at, line.strip().rstrip(":"), (UNREAD_NAME,)) for at, line in read_unread_lines(jobs)]
    return next((name for _at, name, theirs in sorted(others) if any(check_shared(m, t) for m in forms for t in theirs)), None)


# ------------------------------------------------------------------------------------------- the census and the plan
def read_ci_records(root):
    """The `Records` of every build of `root` that holds a `census` or a `ruling` record, the census's CI jobs alone."""
    adopt = load_adopt()
    out = []
    for kind in ("census", "ruling"):
        grammar = adopt.build_records.derive_record_name(kind)
        tracked = adopt.run_git(root, "ls-files", "-z", "--", "%s/builds/" % adopt.read_memory_root(root)).split("\0")
        builds = sorted({m.group("build") for path in tracked if (m := grammar.search(path))})
        rows = [row for build in builds for row in adopt.read_build_records(root, build, kind)]
        out.append(sorted(rows, key=lambda row: row["stem"][:10]))   # by its day; one build's own order stands within it
    return Records([row for row in out[0] if row["fields"].get("Class") == "ci-job"], out[1])


def read_job_ruling(root, job, records=None):
    """The ruling on the CI job `job`, `<workflow>#<job>` as the census names it, or None. Where two builds ruled it differently
    the one that is not `import` stands."""
    records = records or read_ci_records(root)
    stems = {row["stem"] for row in records.census if row["fields"].get("Practice") == job}
    said = [row["fields"].get("Ruling") or "none" for row in records.rulings if row["fields"].get("Subject") in stems]
    return next((word for word in said if word != "import"), said[0] if said else None)


def derive_skip(root, job, record, records):
    """Why the job of the census record `record` is not imported, or None where it is: the module's order of tests."""
    adopt = load_adopt()
    workflow, _, name = job.rpartition("#")
    text = adopt.read_blob(root, "HEAD", workflow)
    said = [why for held, why in adopt.read_ci_jobs(text, workflow) if held == name]
    if not said:
        return "refused: HEAD holds no such job"
    if any(said):
        return "refused: %s" % next(why for why in said if why)
    state = record["fields"].get("State") or "none"
    if state != "importable":
        return "%s, at its census" % (state if state.startswith("refused") else "refused: its state reads %s" % state)
    ruling = read_job_ruling(root, job, records)
    if ruling != "import":
        return "unruled" if ruling is None else "ruled %s" % ruling
    if not any(fnmatch.fnmatchcase(workflow, glob) and workflow.count("/") == glob.count("/") for glob in GITHUB_WORKFLOWS):
        return "host not registered"
    if not check_test_job(read_job_lines(text, name)):
        return "not a test job"
    if "${{" in read_job_name(text, name):
        return "its name is an expression, so no run of it can be found"
    shared = derive_shared_job(text, name)
    return "the job %s may show the same name" % shared if shared else None


def derive_plan(root):
    """`[(job, why it is skipped or None)]` of every CI job the census holds, by the rank of its newest record."""
    records = read_ci_records(root)
    newest = {row["fields"].get("Practice") or "": row for row in records.census}
    ranked = sorted(newest.items(), key=lambda item: (int(rank) if (rank := item[1]["fields"].get("Rank", "")).isdigit() else 0,
                                                      item[0]))
    return [(job, derive_skip(root, job, row, records)) for job, row in ranked]


def run_plan(root):
    """`plan`: one line a job, then the count -> 0."""
    plan = derive_plan(root)
    for job, why in plan:
        print_said("plan", job, "import" if why is None else "skipped · %s" % why)
    print_said("plan", "%d ci-job census records" % len(plan), "%d to import" % sum(why is None for _job, why in plan))
    return 0


# ------------------------------------------------------------------------------------------- the two rows
def derive_import_name(job):
    """The one tag segment an imported job is named by: its id in lower case, each run of other characters one `-`. ValueError where
    nothing is left."""
    name = re.sub(r"[^a-z0-9]+", "-", job.lower()).strip("-")
    if not name:
        raise ValueError("the job id %s holds no letter or digit a tag can carry" % derive_shown(job))
    return name


def derive_program(token=False):
    """This file as an argv of the project spells it, from the root of its repository; with `token` its tool root is `{prefix}`."""
    rc, said = read_git(HERE, "rev-parse", "--show-prefix")
    if rc:
        raise ValueError("the integrations kit stands in no repository, so no argv can name it")
    parts = [part for part in said.split("/") if part]
    return "/".join([*(["{prefix}", *parts[-1:]] if token and len(parts) > 1 else parts), FILE])


def render_import_row(job, secret):
    """The adapter row of the imported `job`, `<workflow>#<job>`, its secret the reference `secret`."""
    workflow, _, name = job.rpartition("#")
    word = derive_import_name(name)
    return {"point": POINT, "name": word, "kind": KIND, "kit": KIT_HOME, "anchor": FILE,
            "tenancy": "project", "retention": "none", "region": "local",
            "grant": {"service": "github", "scopes": [SCOPE], "secret": secret,
                      "probe": ["python", derive_program(), "probe", word]},
            "witness-source": "github-actions run by head_sha, the workflow and job below",
            "run": ["{python}", "{tool}", "leg", word], "probe": ["{python}", "{tool}", "probe", word],
            "fallback": "the job stays in CI, alongside", "workflow": workflow, "job": name}


def render_leg_row(name):
    """The overlay's `[[gate-leg]]` row that runs the import `name`."""
    return {"tag": "leg.adopter.ci-%s" % name, "pack": "adopter", "name": "ci %s" % name,
            "argv": ["python", derive_program(token=True), "leg", name], "ceiling": LEG_CEILING_S}


def read_import_rows(root):
    """The adapter rows of the project's own file; none where it is not there. ValueError where it does not read."""
    path = pathlib.Path(root, IMPORTS)
    if not path.is_file():
        return []
    try:
        return points.read_points(path)[1]
    except (OSError, ValueError) as e:   # tomllib.TOMLDecodeError is a ValueError
        raise ValueError("%s does not read: %s" % (IMPORTS, e)) from None


def read_leg_rows(root):
    """The overlay's `[[gate-leg]]` rows as they stand. ValueError where the overlay does not read."""
    path = pathlib.Path(root, OVERLAY)
    try:
        rows = tomllib.loads(path.read_text(encoding="utf-8")).get(LEG_KIND) if path.is_file() else None
    except (OSError, ValueError) as e:
        raise ValueError("%s does not read: %s" % (OVERLAY, e)) from None
    return [row for row in rows if isinstance(row, dict)] if isinstance(rows, list) else []


def check_leg_argv(row):
    """Whether the overlay row runs an imported job, whatever it is tagged: its argv names this file and then `leg`."""
    argv = [str(word) for word in row.get("argv")] if isinstance(row.get("argv"), list) else []
    return any(word.replace("\\", "/").rsplit("/", 1)[-1] == FILE and after == "leg" for word, after in zip(argv, argv[1:]))


# ------------------------------------------------------------------------------------------- the import
def resolve_job(plan, asked):
    """The one job of `plan` that `asked` names, by its id or as `<workflow>#<id>`. ValueError where none or several do."""
    found = [(job, why) for job, why in plan if asked in (job, job.rpartition("#")[2])]
    if len(found) != 1:
        raise ValueError("%s names %s of the census%s" % (derive_shown(asked), "no CI job" if not found else "%d CI jobs" % len(
            found), "" if not found else ": %s. Name one of them whole" % ", ".join(derive_shown(job) for job, _why in found)))
    return found[0]


def write_import(root, row):
    """The adapter row and its leg written together, staged, and the overlay rendered -> the paths that changed. The leg goes first
    and the row last, inside the overlay's door, so a refusal of either leaves both files as they were."""
    door = load_overlay_door()
    path, declared = pathlib.Path(root, IMPORTS), points.read_points(adapters.POINTS_FILE)[0]
    held = row in read_import_rows(root)
    before = door.ie.read_dirty(root)

    def write_row():
        """The adapter row, staged: the last step inside the overlay's door."""
        if not held:
            door.ie.write_guarded(path, lambda temp: adapters.write_adapter_row(row, temp, declared),
                                  lambda: door.iu.run_git(root, "add", "--", IMPORTS))
        return IMPORTS

    door.write_overlay_row(root, LEG_KIND, render_leg_row(row["name"]), write_row)
    return sorted({line[3:] for line in door.ie.read_dirty(root) - before})


def run_import(root, asked, secret):
    """`import`: the two rows of one job the plan reads `import` -> 0, 1 refused, 2 held while no overlay may hold a leg."""
    job, why = resolve_job(derive_plan(root), asked)
    if why is not None:
        print_said("import", job, "skipped · %s" % why, "nothing written")
        return 1
    row = render_import_row(job, secret)
    refused = adapters.check_adapter_header(row)
    other = next((r for r in read_import_rows(root) if r.get("name") == row["name"] and r != row), None)
    if other and not refused:
        refused = "%s holds another row named %s, of %s#%s. Take that row and its leg out first" % (
            IMPORTS, row["name"], other.get("workflow"), other.get("job"))
    if refused:
        print_said("import", job, "refused · %s" % refused, "nothing written")
        return 1
    door = load_overlay_door()
    if not any(kind.get("tag") == "kind.%s" % LEG_KIND for kind in door.pins.read_row_kinds(root)):
        print_said("import", job, "held: kind.%s registers no schema" % LEG_KIND, "nothing written")
        return 2
    try:
        wrote = write_import(root, row)
    except (door.Refused, RuntimeError, LookupError, ValueError, OSError) as e:
        for line in getattr(e, "lines", None) or [str(e)]:
            print_said("import", job, "refused · %s" % line)
        return 1
    print_said("import", job, "leg.adopter.ci-%s" % row["name"], "commit together: %s" % (", ".join(wrote) or "nothing changed"))
    return 0


# ------------------------------------------------------------------------------------------- the remote conclusion
def remove_secrets():
    """Every `GOV_SECRET_*` variable taken out of this process's environment -> what it held, so no child ever gets one."""
    return {key: os.environ.pop(key) for key in list(os.environ) if key.startswith(secret_scan.SECRET_ENV_HEAD)}


def resolve_token(ref, held):
    """The value of the secret reference `ref`, None for `anonymous`: `held`, the variables `remove_secrets` took, are back in the
    environment for this one read. ValueError naming the reference where it resolves to nothing."""
    if ref == "anonymous":
        return None
    os.environ.update(held)
    try:
        value = (secret_scan.read_secret_ref(ref) or "").strip()
    finally:
        remove_secrets()
    if not value:
        raise ValueError("the secret %s does not resolve on this node" % ref)
    return value


def read_job_runs(row, sha, host):
    """The runs of the row's workflow at `sha` that ran the file of that commit, newest first. A DeadProbe where one has no number or
    no status, or where the host holds more of them than were read."""
    remote, path = load_remote(), "%s/actions/workflows/%s/runs?head_sha=%s&per_page=100" % (
        host.base, urllib.parse.quote(row["workflow"].rsplit("/", 1)[-1], safe=""), sha)
    runs = [run for run in remote.read_listing(host.read, path, "workflow_runs")
            if run.get("head_sha") == sha and run.get("event") in RUN_EVENTS
            and str(run.get("path") or "").split("@")[0] == row["workflow"]]
    if not all(type(run.get("id")) is int for run in runs):
        raise remote.DeadProbe("GET %s answered a run with no number" % path)
    if not all(isinstance(run.get("status"), str) and run["status"] for run in runs):
        raise remote.DeadProbe("GET %s answered a run with no status" % path)
    return runs


def read_run_text(row, sha, root):
    """The row's workflow as it stands at `sha`. A DeadProbe where this clone does not read it, or where another job in it may show
    the job's name, so that no row of a run is surely the job's."""
    rc, text = read_git(root, "show", "%s:%s" % (sha, row["workflow"]))
    if rc or read_jobs_block(text) is None:
        raise load_remote().DeadProbe("%s at %s does not read from this clone" % (row["workflow"], sha[:12]))
    shared = derive_shared_job(text, row["job"])
    if shared:
        raise load_remote().DeadProbe("the job %s of %s at %s may show the same name as %s" % (
            shared, row["workflow"], sha[:12], row["job"]))
    return text


def read_job_conclusion(row, sha, host):
    """What the runs at `sha` say of the row's job, the newest first -> `GREEN`, `RED`, or `NONE` where one has not ended, or None
    where each ended and left the job out, so the walk goes on. A matrix is green where each of its jobs that was not skipped is, and
    any other end than a success is red. A DeadProbe where a read fails, or where a run that ended does not say what became of a job
    the file holds."""
    remote, text = load_remote(), None
    for run in read_job_runs(row, sha, host):
        rid, ended = run["id"], str(run.get("conclusion") or "")
        if run["status"] != "completed":   # its list of jobs may still be filling, so no row of it is asked for
            return Verdict("NONE", "run %s has not ended, its status is %s" % (rid, run["status"]))
        text = read_run_text(row, sha, host.root) if text is None else text
        block, forms = read_job_block(text, row["job"]), derive_row_forms(text, row["job"])
        jobs = remote.read_listing(host.read, "%s/actions/runs/%s/jobs?per_page=100" % (host.base, rid), "jobs")
        # A name that is an expression names no row as the job's, though its form would take one of any other name.
        rows = [str(job.get("conclusion") or "") for job in jobs if not EXPRESSION.search(forms[0])
                and any(check_row_name(form, str(job.get("name") or "")) for form in forms)]
        ends = [end for end in rows if end != "skipped"]
        bad = next((end for end in ends if end not in ("", "success")), None)
        if ends:
            return Verdict("RED", "run %s concluded %s" % (rid, bad)) if bad else Verdict(
                "NONE", "run %s ended and gives no conclusion of %s" % (rid, row["job"])) if "" in ends else Verdict("GREEN", "run %s" % rid)
        # `needs:` may stand in a line this reader reads no key from, and then the job counts as one that has it.
        if ended not in RUN_PASSED and (not rows or "needs" in read_keys(block or []) or read_unread_lines(block or [])):
            return Verdict("RED", "run %s ended %s and never ran %s" % (rid, ended or "with no conclusion", row["job"]))
        if not rows and block is not None:
            raise remote.DeadProbe("run %s lists no %s, and the file at %s holds it" % (rid, row["job"], sha[:12]))
    return None


def build_host(root, row, responses, held):
    """The `Host` a row is asked at, its secret resolved but for saved responses, which are sent nothing. ValueError where the
    secret does not resolve, a DeadProbe where the remote names no repository of GitHub."""
    remote = load_remote()
    owner, repo = remote.read_remote_repo(root)
    token = None if responses is not None else resolve_token(row["grant"]["secret"], held)
    return Host(root, "/repos/%s/%s" % (owner, repo), functools.partial(remote.read_api, responses=responses, token=token))


def read_import_row(root, name):
    """The row of the import `name`, its header graded. ValueError where there is none or it is refused."""
    if not pathlib.Path(root, IMPORTS).is_file():
        raise ValueError("%s is not there, so nothing is imported" % IMPORTS)
    row = adapters.resolve_adapter(POINT, name, KIND, pathlib.Path(root, IMPORTS))
    if not all(isinstance(row.get(key), str) and row[key] for key in ("workflow", "job")):
        raise ValueError("the row %s names no workflow and job" % name)
    return row


def read_walk(root, row, responses, held):
    """The verdict of the nearest commit whose runs say something of the row's job, its sha, and how many commits behind HEAD it is."""
    try:
        rc, said = read_git(root, "rev-list", "--first-parent", "--max-count=%d" % JOB_WALK, "HEAD")
        if rc or not said:
            return Verdict("DEAD PROBE", "HEAD names no commit here"), "", 0
        host, walk = build_host(root, row, responses, held), said.split()
        for behind, sha in enumerate(walk):
            verdict = read_job_conclusion(row, sha, host)
            if verdict is not None:
                return verdict, sha, behind
        return Verdict("NONE", "no run of %s in %d commit(s), HEAD and back, of the %d a leg walks" % (
            row["job"], len(walk), JOB_WALK)), walk[0], 0
    except (load_remote().DeadProbe, ValueError) as e:
        return Verdict("DEAD PROBE", str(e)), "", 0


def run_leg(root, name, responses, held):
    """`leg`: the job's conclusion on the host -> 0 where it is `GREEN`, else 1."""
    verdict, sha, behind = read_walk(root, read_import_row(root, name), responses, held)
    where = "%s, %s" % (sha[:12], "%d behind" % behind if behind else "at HEAD") if sha else "no commit read"
    print_said("leg", name, verdict.state, where, verdict.why)
    return 0 if verdict.state == "GREEN" else 1


def run_probe(root, name, responses, held):
    """`probe`: the first read a leg makes, and the scope it needs on a line of its own where the host answers -> 0, else 1."""
    row = read_import_row(root, name)
    try:
        read_job_runs(row, read_git(root, "rev-parse", "HEAD")[1], build_host(root, row, responses, held))
    except (load_remote().DeadProbe, ValueError) as e:
        print_said("probe", name, "DEAD PROBE", e, file=sys.stderr)
        return 1
    print(SCOPE)
    return 0


# ------------------------------------------------------------------------------------------- the registration check
def check_import_registration(root):
    """`(findings, rows, legs)`: one line for each thing the two files, the rulings and the workflows at HEAD do not agree on, and
    the imported rows and legs that were read."""
    rows, legs = read_import_rows(root), read_leg_rows(root)
    mine = [leg for leg in legs if check_leg_argv(leg)]
    if not rows and not mine:
        return [], rows, mine
    plan, named = dict(derive_plan(root)) if rows else {}, set()
    out = points.check_points(points.read_points(adapters.POINTS_FILE)[0], rows)
    for row in rows:
        name, job = row.get("name"), "%s#%s" % (row.get("workflow"), row.get("job"))
        why = adapters.check_adapter_header(row)
        if why:
            out.append("%s · the row's header is refused: %s" % (name, why))
        if row.get("point") != POINT or row.get("kind") != KIND:
            out.append("%s · the row is no %s adapter of %s" % (name, KIND, POINT))
        skip = plan.get(job, "no census record names it")
        if skip is not None:
            out.append("%s · %s may no longer be imported: %s" % (name, job, skip))
        want = render_leg_row(name)
        if any(leg.get("tag") == want["tag"] and leg.get("argv") == want["argv"] for leg in mine):
            named.add(want["tag"])
        else:
            out.append("%s · no leg %s of %s runs it" % (name, want["tag"], OVERLAY))
    out += ["%s · the leg is imported and no row of %s names its job" % (leg.get("tag"), IMPORTS)
            for leg in mine if leg.get("tag") not in named]
    return out, rows, mine


def run_check(root):
    """`check`: each finding on a line, then what was read -> 0, or 1 with a finding."""
    found, rows, legs = check_import_registration(root)
    for line in found:
        print_said("check", "red · %s" % line)
    print_said("check", "%d imported job(s) of %s" % (len(rows), IMPORTS), "%d leg(s) of %s" % (len(legs), OVERLAY),
               "%d finding(s)" % len(found) if rows or legs else "%s searched-empty" % POINT)
    return 1 if found else 0


# ------------------------------------------------------------------------------------------- the cases
FX_CI, FX_NIGHT, FX_GITLAB = ".github/workflows/ci.yml", ".github/workflows/night.yaml", ".gitlab-ci.yml"
FX_BUILD, FX_UNIT, FX_DAY = "dAdoption", "TOOL-dAdoption-1", "2026-12-01"
FX_HEAD = "on: push\npermissions:\n  contents: read\njobs:\n"
FX_HUB, FX_REMOTE = "fx-hub", "https://github.com/acme/app.git"
FX_TOKEN = "fixture-token-value"
FX_MATRIX = "    strategy:\n      matrix:\n        os: [a, b]\n"


def render_fixture_job(job, *runs, extra="", step=""):
    """A GitHub job with one step for each of `runs`, `extra` lines of its own and `step` lines on its last step."""
    return "  %s:\n%s    runs-on: ubuntu-latest\n    steps:\n      - uses: actions/checkout@v4\n%s%s" % (
        job, extra, "".join("      - run: %s\n" % run for run in runs), step)


def read_case_pattern(first):
    """The row of the census's refusal table that starts with `first`: this file spells none of them."""
    return next(row for row in load_adopt().CI_REFUSE_PATTERNS if row.startswith(first))


class Bench:
    """One case's scratch project: its files, its planted records, and each verb run in this process."""

    def __init__(self, top):
        """The case's folder `top`, its project not made yet."""
        self.top, self.root, self.missed, self.census = pathlib.Path(top), pathlib.Path(top, "p"), 0, 0

    def check(self, text, got, want=True):
        """One observation: `held`, or `MISSED` with what was read."""
        held = got == want
        self.missed += not held
        print("  %s · %s" % ("held" if held else "MISSED", text) + ("" if held else " · got %r, not %r" % (got, want)))

    def run_git(self, *argv):
        """A git command in the project."""
        from loop_witness import run_fixture_git
        return run_fixture_git(self.root, *argv)

    def write_files(self, files, message="a change"):
        """`files` written and committed with whatever else has changed."""
        from loop_witness import write_fixture_files
        write_fixture_files(self.root, files)
        self.run_git("add", "-A")
        self.run_git("commit", "-q", "--allow-empty", "-m", message)

    def build_tree(self, files):
        """A repository of `files` whose one remote is a project of GitHub, asked nothing here."""
        self.root.mkdir()
        self.run_git("init", "-q", "--template=")
        self.run_git("remote", "add", FX_HUB, FX_REMOTE)
        self.write_files({".memory-tree.conf": 'MEMORY_ROOT=memory\nFAMILIES="tooling:TOOL"\n', **files}, "the project")

    def write_records(self, *jobs):
        """A census record for each `(job, ruling)` or `(job, ruling, state)`, and a ruling on it where one is given, as the
        memory-tree kit's door files them."""
        files = {}
        for job, ruling, *state in jobs:
            self.census += 1
            stem = "%s-build-%s-census-%d" % (FX_DAY, FX_UNIT, self.census)
            rows = {stem: (("Class", "ci-job"), ("Practice", job), ("Instances", "1"), ("Paths", job.partition("#")[0]),
                           ("Rank", str(self.census)), ("State", state[0] if state else "importable"))}
            if ruling:
                rows[stem.replace("census", "ruling")] = (("Subject", stem), ("Ruling", ruling), ("Ruled by", "owner"))
            files.update({"memory/builds/%s/build/%s.md" % (FX_BUILD, name): "# %s\n\n%s" % (
                name, "".join("- **%s:** %s\n" % field for field in fields)) for name, fields in rows.items()})
        self.write_files(files, "the records")

    def run(self, *argv):
        """`(exit, output)` of one verb over the project, both streams together."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            code = main([*argv, "--root", str(self.root)])
        return code, out.getvalue()

    def check_run(self, text, argv, code, *words):
        """One verb's exit, and one line that holds every one of `words`."""
        got, said = self.run(*argv)
        self.check(text, (got, any(all(word in line for word in words) for line in said.splitlines()) or said), (code, True))

    def read_state(self):
        """What the working tree and the index hold that HEAD does not."""
        return self.run_git("status", "--porcelain", "-uall") + self.run_git("diff", "HEAD")

    def write_import_files(self, *jobs):
        """The two files as an import of each of `jobs` leaves them."""
        rows = [render_import_row(job, DEFAULT_SECRET) for job in jobs]
        table = "[[%s]]\n%s\n"
        texts = [(IMPORTS, "adapter", rows), (OVERLAY, LEG_KIND, [render_leg_row(row["name"]) for row in rows])]
        self.write_files({path: "".join(table % (kind, "".join("%s = %s\n" % (key, adapters.render_toml_value(value))
                                                               for key, value in row.items())) for row in held)
                          for path, kind, held in texts}, "the import")

    def write_answers(self, sha, *runs, total=None, page=1):
        """The host's saved answers about `sha`: `runs` are `(run id, event, [(job name, conclusion)])`, newest first, and behind
        them the run's conclusion and its status where they are not what its jobs make of a run that has ended. They stand on `page`
        of a list of `total` runs, as many as there are by default."""
        remote, base, name = load_remote(), "/repos/acme/app/actions", pathlib.PurePosixPath(FX_CI).name
        listing = [{"id": rid, "head_sha": sha, "event": event, "path": FX_CI, "status": more[1] if more[1:] else "completed",
                    "conclusion": more[0] if more else "failure" if {end for _job, end in jobs} - {"success", "skipped"} else "success"}
                   for rid, event, jobs, *more in runs]
        files = {"%s/workflows/%s/runs?head_sha=%s&per_page=100&page=%d" % (base, name, sha, page): {
            "total_count": len(runs) if total is None else total, "workflow_runs": listing}}
        files.update({"%s/runs/%s/jobs?per_page=100&page=1" % (base, rid): {"total_count": len(jobs), "jobs": [
            {"name": job, "conclusion": end} for job, end in jobs]} for rid, _event, jobs, *_more in runs})
        folder = self.top / "answers"
        folder.mkdir(exist_ok=True)
        for path, answer in files.items():
            (folder / remote.derive_response_name(path)).write_text(adapters.json.dumps(answer), encoding="utf-8")
        return str(folder)


def check_plan(b):
    """AC1, AC2, AC4 and AC9: each reason a job is skipped, beside one that is not."""
    release = read_case_pattern("docker")
    b.build_tree({FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pip install .", "pytest -q")
                  + render_fixture_job("kept", "pytest") + render_fixture_job("new", "pytest")
                  + render_fixture_job("lint", "eslint .") + render_fixture_job("late", "pytest")
                  + render_fixture_job("matrix", "pytest", extra="    name: tests ${{ matrix.os }}\n"),
                  FX_GITLAB: "tests:\n  script:\n    - pytest\n"})
    b.write_records((FX_CI + "#unit-tests", "import"), (FX_CI + "#kept", "alongside"), (FX_CI + "#new", None),
                    (FX_CI + "#lint", "import"), (FX_GITLAB + "#tests", "import"), (FX_CI + "#gone", "import"),
                    (FX_CI + "#late", "import", "refused: %s" % release), (FX_CI + "#two words", "import"),
                    (FX_CI + "#matrix", "import"))
    code, said = b.run("plan")
    want = ["unit-tests · import", "kept · skipped · ruled alongside", "new · skipped · unruled", "lint · skipped · not a test job",
            "tests · skipped · host not registered", "gone · skipped · refused: HEAD holds no such job",
            "late · skipped · refused: %s, at its census" % release, "two words · skipped · refused: HEAD holds no such job",
            "matrix · skipped · its name is an expression, so no run of it can be found"]
    b.check("one line a job, in rank order", (code, [line.rpartition("#")[2] for line in said.splitlines()[:-1]]), (0, want))
    b.check("the count", said.splitlines()[-1], "ci-import: plan · 9 ci-job census records · 1 to import")
    b.check("and nothing is written", (b.read_state(), (b.root / IMPORTS).exists()), ("", False))
    b.write_records((FX_CI + "#new", "import"), (FX_CI + "#unit-tests", "retire"))
    b.check_run("a second census of a job adds no line of it", ("plan",), 0, "9 ci-job census records · 1 to import")
    b.check("a ruling that is not import stands over one that is", read_job_ruling(b.root, FX_CI + "#unit-tests"), "retire")
    b.write_records((FX_NIGHT + "#unit-tests", "import"))
    b.check_run("a name two workflows hold is asked for whole", ("import", "unit-tests"), 2, "names 2 CI jobs", FX_CI + "#", FX_NIGHT + "#")
    b.check_run("and one of them whole is that one", ("import", FX_NIGHT + "#unit-tests"), 1, FX_NIGHT + "#", "HEAD holds no such job")
    b.check("the newest census is read", (read_job_ruling(b.root, FX_CI + "#new"), read_job_ruling(b.root, "none#such")),
            ("import", None))
    any_name, docs = ("    name: %s\n" % name for name in ("${{ matrix.suite }}", "test (docs only)"))
    test, matrix = render_fixture_job("test", "pytest"), render_fixture_job("test", "pytest", extra=FX_MATRIX)
    shared = {"any": test + render_fixture_job("suites", "make", extra=any_name),
              "matrix": matrix + render_fixture_job("docs", "make", extra=docs),
              "plain": test + render_fixture_job("docs", "make", extra=docs)}
    at = ".github/workflows/%s.yml"
    b.write_files({at % name: FX_HEAD + jobs for name, jobs in shared.items()})
    b.write_records(*((at % name + "#test", "import") for name in shared))
    for name, said in (("any", "skipped · the job suites may show the same name"), ("plain", "import"),
                       ("matrix", "skipped · the job docs may show the same name")):
        b.check_run("the job beside a sibling, %s" % name, ("plan",), 0, at % name + "#test · " + said)
    b.check_run("one whose name another may show is not imported", ("import", at % "any" + "#test"), 1,
                "skipped · the job suites may show the same name", "nothing written")
    b.check("and nothing is written of it", (b.read_state(), (b.root / IMPORTS).exists()), ("", False))
    for text, jobs, want in (
            ("a quoted id is a job of any name", test + '  "a job":\n    runs-on: x\n', '"a job"'),
            ("so is a job that is an alias", test + "  copy: *test\n", "copy"),
            ("and one that is a mapping on its line", test + "  copy: {name: test, runs-on: x}\n", "copy"),
            ("and one whose name key is quoted", test + '  copy:\n    "name": test\n    runs-on: x\n', "copy"),
            ("one that shows the job's own name", test + "  copy:\n    name: test # it\n", "copy"),
            ("a matrix of the same head", matrix + "  copy:\n    name: te${{ matrix.x }}\n", "copy"),
            ("a workflow called under the same name", test + "  te:\n    name: test\n    uses: ./x.yml\n", "te"),
            ("an expression with another head is none", matrix + "  copy:\n    name: lint ${{ matrix.x }}\n", None),
            ("nor is a name that only starts the same", matrix + "  copy:\n    name: test suite\n", None),
            ("nor is the end of a bracket", test + "  copy:\n    needs: [\n      a\n    ]\n    runs-on: x\n", None)):
        b.check(text, derive_shared_job(FX_HEAD + jobs, "test"), want)


def check_refusals(b):
    """AC3, and each refusal of the census's reader over a job that passes the test table as well."""
    push, tests = read_case_pattern("docker"), "pytest"
    jobs = {"steps": (render_fixture_job("steps", tests, "%s app:latest" % push), push),
            "last-line": (render_fixture_job("last-line", "|\n          pytest\n          %s app" % push), push),
            "grant": (render_fixture_job("grant", tests, extra="    permissions:\n      contents: write\n"), "contents: write"),
            "secret": (render_fixture_job("secret", tests, step="        env:\n          T: ${{ secrets.NPM_TOKEN }}\n"),
                       "secrets.npm_token"),
            "inherits": ("  inherits:\n    uses: ./.github/workflows/tests.yml\n    secrets: inherit\n", "secrets inherit")}
    b.build_tree({FX_CI: FX_HEAD + "".join(render_fixture_job(job, tests) for job in jobs),
                  FX_NIGHT: FX_HEAD + render_fixture_job("bare", tests)})
    b.write_records(*((FX_CI + "#" + job, "import") for job in jobs), (FX_NIGHT + "#bare", "import"))
    b.check_run("each may be imported at its census", ("plan",), 0, "6 ci-job census records · 6 to import")
    b.write_files({FX_CI: FX_HEAD + "".join(text for text, _why in jobs.values()),
                   FX_NIGHT: "on: push\njobs:\n" + render_fixture_job("bare", tests)}, "each job gains one thing")
    for job, why in [*((job, why) for job, (_text, why) in jobs.items()), ("bare", "no permissions block")]:
        b.check_run("%s is refused at HEAD" % job, ("plan",), 0, "#%s · skipped · refused: %s" % (job, why))
        b.check_run("and not imported", ("import", job), 1, "#%s · skipped · refused: %s" % (job, why), "nothing written")
    b.check("nothing is written", (b.read_state(), (b.root / IMPORTS).exists()), ("", False))


def check_test_table(b):
    """The predicate over texts: which command of a job is a test, and which is only a word."""
    def read_case(*runs, extra="", step=""):
        """The predicate over a job of `runs`."""
        return check_test_job(read_job_lines(FX_HEAD + render_fixture_job("j", *runs, extra=extra, step=step), "j"))
    for run in (*CI_TEST_PATTERNS, "pytest -q tests/ # quick", '"pytest -q"', "cd app && pytest", "PYTHONPATH=. CI='1 2' pytest",
                "|\n          pip install .\n\n          pytest", "|-\n          npm \\\n            test", ">\n          npm\n          test",
                "| # the tests\n          (cd app; go test ./...)"):
        b.check("%r is a test" % run, read_case(run))
    for run in ("eslint .", "echo pytest", "pytest-watch", "npm run test:lint", "npm testing", "echo hi # pytest",
                "|\n          # pytest\n          make", "|\n          make # pytest", "echo 'a && pytest'", 'X="a pytest b" make',
                "|\n          cat <<END\n          pytest\n          END", "|\n          echo '\n          pytest\n          '", "'pytest'x",
                '"pytest\\n"', "${{ matrix.cmd }}", "*pytest", ""):
        b.check("%r is none" % run, read_case(run), False)
    b.check("a run key under with: is no step's", read_case("make", step="        with:\n          run: pytest\n"), False)
    b.check("a job that calls a workflow runs no step of its own", read_case("pytest", extra="    uses: ./x.yml\n"), False)
    b.check("a comment past the margin ends no job", check_test_job(read_job_lines(
        FX_HEAD + render_fixture_job("j", "make").replace("    steps", "# note\n    steps") + "      - run: pytest\n", "j")))
    b.check("the job after it is not read", check_test_job(read_job_lines(
        FX_HEAD + render_fixture_job("j", "make") + render_fixture_job("k", "pytest"), "j")), False)
    b.check("steps at the key's own indent are read", read_job_lines(
        "jobs:\n  j:\n    steps:\n    - name: a\n      run: pytest\n    -\n      run: go test\n", "j"), ["pytest", "go test"])
    b.check("a job no file holds has no line", (read_job_lines("", "j"), read_job_lines(FX_HEAD, "j")), ([], []))
    b.check("a job is named by its name key, else its id", [read_job_name(FX_HEAD + render_fixture_job("j", "x", extra=extra), "j")
                                                           for extra in ("    name: 'Unit tests' # all\n", "", "    name: ''\n", "    name: # x\n")],
            ["Unit tests", "j", "j", "j"])
    for extra in ("|\n      Unit", ">-\n      Unit", "Unit\n      tests", "\n      Unit", "*unit", "&a Unit", "!!str Unit", '"Unit\\x20"',
                  "'it''s'", "'Unit", '"Unit" tests'):
        b.check("the name %r is one this reader does not know" % extra, read_job_name(
            FX_HEAD + render_fixture_job("j", "x", extra="    name: %s\n" % extra), "j"), UNREAD_NAME)
    b.check("the forms of a job: its name, a matrix, a workflow it calls", [derive_row_forms(FX_HEAD + render_fixture_job(
        "j", "x", extra=extra), "j") for extra in ("", FX_MATRIX, "    strategy: {matrix: {os: [a]}}\n", "    strategy:\n      fail-fast: false\n",
                                                   "    uses: ./x.yml\n")], [
        ("j",), ("j", "j (${{ }}"), ("j", "j (${{ }}"), ("j",), ("j", "j / ${{ }}")])
    b.check("a form takes any text where its expression stands, and no other", [check_row_name(form, shown) for form, shown in (
        ("j (${{ }}", "j (a, b)"), ("j", "j"), ("${{ a }} [x] ${{ b", "q [x] r"), ("j (${{ }}", "j"), ("j", "j (a)"), ("j[ab]", "ja"))],
            [True, True, True, False, False, False])


def check_leg(b):
    """AC7: what a leg says for each state of a run, at HEAD and behind it."""
    job, argv = "Unit tests", ("leg", "unit-tests", "--rows", str(b.top / "answers"))
    b.build_tree({FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pytest", extra="    name: Unit tests\n")})
    b.write_import_files(FX_CI + "#unit-tests")
    first = b.run_git("rev-parse", "HEAD")


    def write_head(extra="", *others):
        """HEAD, one commit past the first: the job with the `extra` lines of its own, and the jobs `others` beside it."""
        b.run_git("reset", "-q", "--hard", first)
        b.write_files({FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pytest", extra="    name: Unit tests\n" + extra) + "".join(others)},
                      "HEAD")
        return b.run_git("rev-parse", "HEAD")
    head = write_head(FX_MATRIX)
    b.check_run("no saved answer is a dead probe", argv, 1, "DEAD PROBE", "HTTP 404")
    for text, ends, code, words in (
            ("success is green", [(job, "success"), ("lint", "failure")], 0, ("GREEN", head[:12], "at HEAD", "run 7")),
            ("failure is red", [(job, "failure")], 1, ("RED", head[:12], "run 7 concluded failure")),
            ("cancelled is red", [(job, "cancelled")], 1, ("RED", "run 7 concluded cancelled")),
            ("a run that ended and concludes nothing of it is none", [(job, None)], 1, ("NONE", head[:12], "gives no conclusion")),
            ("a matrix is green where each is", [(job + " (a)", "success"), (job + " (b)", "success")], 0, ("GREEN",)),
            ("and red where one is not", [(job + " (a)", "success"), (job + " (b)", "timed_out")], 1, ("concluded timed_out",)),
            ("one that was skipped says nothing of a matrix", [(job + " (a)", "success"), (job + " (b)", "skipped")], 0, ("GREEN", "at HEAD", "run 7")),
            ("one that ended neutral is no success of it", [(job + " (a)", "success"), (job + " (b)", "neutral")], 1, ("RED", "run 7 concluded neutral"))):
        b.write_answers(head, (7, "push", ends))
        b.check_run(text, argv, code, *words)
    b.write_answers(head, (8, "pull_request", [(job, "success")]))
    b.write_answers(first, (6, "push", [(job, "success")]))
    b.check_run("a pull request's run is passed over, and the walk goes on", argv, 0, "GREEN", first[:12], "1 behind")
    b.write_answers(head, (9, "push", [(job, "skipped")]))
    b.check_run("so is a job that was skipped", argv, 0, "GREEN", first[:12], "1 behind", "run 6")
    b.write_answers(head, (9, "push", [(job, "skipped")], "skipped"))
    b.check_run("in a run that was skipped whole too", argv, 0, "GREEN", first[:12], "1 behind", "run 6")
    # B1: each run at HEAD that says nothing of the job yet, or will say nothing, over the parent's green.
    for text, run, state, words in (
            ("in progress with a sibling's row alone", ([("build", "success")], None, "in_progress"), "NONE", "has not ended, its status is in_progress"),
            ("queued with no jobs", ([], None, "queued"), "NONE", "has not ended, its status is queued"),
            ("in progress, the job a success already", ([(job, "success")], None, "in_progress"), "NONE", "has not ended"),
            ("ended before it started a job", ([], "startup_failure"), "RED", "ended startup_failure and never ran unit-tests"),
            ("ended with a word nobody knows", ([], "melted"), "RED", "ended melted and never ran unit-tests"),
            ("ended with no word", ([], None), "RED", "ended with no conclusion and never ran unit-tests"),
            ("ended a success, the job in no row of it", ([("build", "success")], "success"), "DEAD PROBE", "lists no unit-tests")):
        b.write_answers(head, (7, "push", *run))
        b.check_run("a run %s stops the walk" % text, argv, 1, state, "run 7 " + words, *([] if state == "DEAD PROBE" else [head[:12], "at HEAD"]))
    b.write_answers(head, (7, "push", [("build", "failure"), (job, "skipped")]))
    b.check_run("a job skipped in a failed run it waits for nothing in is one left out", argv, 0, "GREEN", first[:12], "1 behind")
    for extra in ("    needs: build\n", "    needs:\n      - build\n", '    "needs": build\n'):
        head = write_head(extra)
        b.write_answers(head, (7, "push", [("build", "failure"), (job, "skipped")]))
        b.check_run("one behind a job it needs, as %r, is red" % extra.strip(), argv, 1, "RED", "at HEAD", "run 7 ended failure and never ran")
    b.write_answers(head, (7, "push", [("build", "success"), (job, "skipped")]))
    b.check_run("and one left out of a run that succeeded is left out", argv, 0, "GREEN", first[:12], "1 behind")
    b.run_git("reset", "-q", "--hard", first)
    b.write_files({FX_CI: FX_HEAD + render_fixture_job("build", "make")}, "HEAD")
    head = b.run_git("rev-parse", "HEAD")
    b.write_answers(head, (7, "push", [("build", "success")]))
    b.check_run("a commit whose file holds no such job sends the walk on", argv, 0, "GREEN", first[:12], "1 behind")
    b.write_answers(first, (6, "push", [(job, "failure")]))
    b.check_run("and red behind HEAD is red", argv, 1, "RED", first[:12], "1 behind")
    # H2: whose row it is.
    head = write_head("", render_fixture_job("docs", "make", extra="    name: Unit tests (docs only)\n"))
    b.write_answers(head, (7, "push", [(job, "skipped"), (job + " (docs only)", "success")]))
    b.check_run("the success of a job named alike is not the job's", argv, 1, "RED", first[:12], "1 behind")
    head = write_head("", render_fixture_job("suites", "make", extra="    name: ${{ matrix.suite }}\n"))
    b.write_answers(head, (7, "push", [(job, "success")]))
    b.check_run("a sibling of any name leaves no row surely the job's", argv, 1, "DEAD PROBE", "the job suites of", "may show the same name")
    b.run_git("reset", "-q", "--hard", first)
    b.write_files({FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pytest", extra="    name: ${{ github.ref }}\n")}, "HEAD")
    head = b.run_git("rev-parse", "HEAD")
    b.write_answers(head, (7, "push", [("main", "success")]))
    b.check_run("nor does a name that is an expression", argv, 1, "DEAD PROBE", "run 7 lists no unit-tests")
    # H3: a list the host cut.
    head = write_head()
    b.write_answers(first, (6, "push", [(job, "success")]))
    b.write_answers(head, (9, "pull_request", [(job, "success")]), total=2)
    for verb in ("leg", "probe"):
        b.check_run("a second page of runs that does not answer is dead, %s" % verb, (verb, *argv[1:]), 1, "DEAD PROBE", "HTTP 404")
    b.write_answers(head, page=2, total=2)
    for verb in ("leg", "probe"):
        b.check_run("and so is one that is empty, %s" % verb, (verb, *argv[1:]), 1, "DEAD PROBE", "declares 2 workflow_runs and 1 were read")
    b.write_answers(head, (8, "push", [(job, "failure")]), page=2, total=2)
    b.check_run("a red run on it is red at HEAD", argv, 1, "RED", head[:12], "at HEAD", "run 8 concluded failure")
    listing = b.top / "answers" / load_remote().derive_response_name(
        "/repos/acme/app/actions/workflows/ci.yml/runs?head_sha=%s&per_page=100&page=1" % head)
    run = {"id": "7/../8", "head_sha": head, "event": "push", "path": FX_CI, "status": "completed", "conclusion": "success"}
    named, unsaid = (adapters.json.dumps({"total_count": 1, "workflow_runs": [row]}) for row in (run, {**run, "id": 7, "status": None}))
    for text in ("[]", "{}", '{"workflow_runs": null}', '{"workflow_runs": []}', '{"workflow_runs": [], "total_count": "0"}', "not json", named, unsaid):
        listing.write_text(text, encoding="utf-8")
        b.check_run("an answer of %s is a dead probe" % text[:40], argv, 1, "DEAD PROBE")
    b.write_answers(head, (9, "push", [(job, "success")]))
    b.check_run("the probe prints the scope", ("probe", *argv[1:]), 0, SCOPE)
    listing.unlink()
    b.check_run("and is dead with no answer", ("probe", *argv[1:]), 1, "DEAD PROBE")
    b.check_run("a name nothing imported is refused", ("leg", "other"), 2, "not read", "named other")
    b.run_git("remote", "set-url", FX_HUB, "https://example.invalid/a/b.git")
    b.check_run("a remote that is not GitHub is a dead probe", argv, 1, "DEAD PROBE", "not a github.com repository")


def check_walk(b):
    """AC7's `NONE`: no run in the commits a leg may read, one that stands just past them, and one on the last of them."""
    b.build_tree({FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pytest")})
    b.write_import_files(FX_CI + "#unit-tests")
    b.run_git("branch", "-M", "main")
    text = "".join("commit refs/heads/main\ncommitter fx <fx@example.invalid> %d +0000\ndata 1\nx\n%s\n" % (
        1800000000 + i, "from refs/heads/main^0" if i == 0 else "") for i in range(JOB_WALK))
    subprocess.run(["git", "-C", str(b.root), "fast-import", "--quiet"], input=text.encode(), check=True)
    shas = b.run_git("rev-list", "--first-parent", "HEAD").split()
    b.check("the history is longer than the walk", len(shas) > JOB_WALK)
    for sha in shas[:JOB_WALK]:
        rows = b.write_answers(sha)
    b.write_answers(shas[JOB_WALK], (5, "push", [("unit-tests", "success")]))
    argv = ("leg", "unit-tests", "--rows", rows)
    b.check_run("a run one commit past the walk is not read", argv, 1, "NONE", "no run of unit-tests in %d commit(s)" % JOB_WALK)
    b.write_answers(shas[JOB_WALK - 1], (5, "push", [("unit-tests", "success")]))
    b.check_run("one on its last commit is", argv, 0, "GREEN", "%d behind" % (JOB_WALK - 1))


def check_secret(b):
    """A token reaches the one request and nothing else: no line, no argv and no environment of a child."""
    from unittest import mock
    remote, name, asked, children = load_remote(), secret_scan.derive_env_name(DEFAULT_SECRET), [], []
    b.build_tree({FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pytest")})
    b.write_import_files(FX_CI + "#unit-tests")
    real = subprocess.Popen

    class Recorded(real):
        """A child process that leaves its argv and its environment behind."""

        def __init__(self, argv, *more, **kw):
            """Started as any other, once it is written down."""
            children.append(repr(argv) + repr(kw.get("env") or dict(os.environ)))
            super().__init__(argv, *more, **kw)

    def read_answer(request, timeout):
        """The host's stand-in: it keeps the request and answers one run that is green."""
        asked.append((request.full_url, request.get_header("Authorization"), timeout))
        answer = {"total_count": 1, "jobs": [{"name": "unit-tests", "conclusion": "success"}], "workflow_runs": [
            {"id": 3, "head_sha": b.run_git("rev-parse", "HEAD"), "event": "push", "path": FX_CI, "status": "completed",
             "conclusion": "success"}]}
        body = io.BytesIO(adapters.json.dumps(answer).encode())
        body.status = 200
        return body

    def read_refusal(request, timeout):
        """The same, failing with the token in its words, as Python's own client does over a value it cannot send."""
        asked.append((request.full_url, request.get_header("Authorization"), timeout))
        raise ValueError("Invalid header value %r" % request.get_header("Authorization"))

    host = types.SimpleNamespace(open=read_answer)
    with mock.patch.dict(os.environ, {name: FX_TOKEN}), mock.patch.object(remote, "OPENER", host), mock.patch.object(
            secret_scan, "read_policy_value", lambda _key: ("env-injected", "")), mock.patch.object(subprocess, "Popen", Recorded):
        said = [b.run("leg", "unit-tests"), b.run("probe", "unit-tests")]
        host.open = read_refusal
        said += [b.run("leg", "unit-tests"), b.run("probe", "unit-tests")]
        b.check("a leg and a probe answer, and a read that fails is dead", (
            [code for code, _out in said], ["DEAD PROBE" in out for _code, out in said]), ([0, 0, 1, 1], [False, False, True, True]))
        b.check("each request carried the token to the one host, and is bounded", (
            len(asked), {(url.split("/repos/")[0], token, bound) for url, token, bound in asked}), (
                5, {(remote.API, "Bearer " + FX_TOKEN, remote.GET_BOUND)}))
        b.check("no line holds it", [out for _code, out in said if FX_TOKEN in out], [])
        b.check("no argv or environment of a child does", (len(children) > 5, [c for c in children if FX_TOKEN in c]), (True, []))
        b.check("the caller's own environment is as it was", os.environ.get(name), FX_TOKEN)
        del os.environ[name]
        asked.clear()
        b.check_run("a secret that does not resolve is a dead probe", ("leg", "unit-tests"), 1, "DEAD PROBE",
                    "the secret %s does not resolve" % DEFAULT_SECRET)
        b.check("and nothing was asked without it", asked, [])
    check_address(b, remote)


def check_address(b, remote):
    """H1: a credential in the address of a remote, over the three programs that say why it does not read."""
    from unittest import mock
    import platform_matrix as matrix   # the kit `remote` stands in is on the import path
    world = types.SimpleNamespace(policy={matrix.VERIFY_KEY: "ci", matrix.SUPPORTED_KEY: ["linux"], remote.TRUST_KEY: "app-only"})

    def read_value(repo, key, every=False):
        """The policy reader's stand-in: with no pin, and trust as it ships, a check stops before it reads the remote."""
        return matrix.MatrixWorld.read_planted_value(world, repo, key, every)

    def check_said(text, *words, absent=()):
        """Each of the three fails, holds every one of `words`, and holds neither the token nor the address nor `absent`."""
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out), contextlib.chdir(b.root), mock.patch.object(
                matrix, "read_policy_value", read_value), mock.patch.object(remote, "read_policy_value", read_value):
            code = matrix.main(["verify", "--sha", "HEAD"])
        for name, (rc, said) in (("leg", b.run("leg", "unit-tests")), ("probe", b.run("probe", "unit-tests")), ("verify", (code, out.getvalue()))):
            b.check("%s, %s" % (text, name), (rc, [word for word in words if word not in said], [
                word for word in (FX_TOKEN, "acme/app", *absent) if word in said]), (1, [], []))
    b.run_git("branch", "-M", "main")
    address = "https://%s@github.com/acme/app.git"
    for text, user in (("a token as a password", "x-access-token:" + FX_TOKEN), ("a token alone as the user", FX_TOKEN)):
        b.run_git("remote", "set-url", FX_HUB, address % user)
        check_said(text, "DEAD PROBE", "is not a github.com repository", "git remote set-url")
    b.run_git("remote", "set-url", FX_HUB, FX_REMOTE)
    for held in (address % ("x-access-token:" + FX_TOKEN), "deploy:%s@example.invalid:acme/app.git" % FX_TOKEN):
        b.run_git("config", "branch.main.remote", held)
        check_said("an address where a remote's name is due, %s" % held.partition(":")[0], "DEAD PROBE", "Give a remote's name",
                   "GOV_REMOTE=<remote>")
    b.run_git("config", "--unset", "branch.main.remote")

    def read_echo(_url):
        """A source that repeats the address: only the printers stand between it and the line."""
        raise remote.DeadProbe("no repository at " + "https://x-access-token:%s@example.invalid/a" % FX_TOKEN)
    with mock.patch.object(remote, "read_anchor", read_echo):
        check_said("a message that repeats an address", "DEAD PROBE", "<redacted:url-userinfo>")
    b.run_git("remote", "add", "other", FX_REMOTE)
    check_said("two remotes and none chosen", "DEAD PROBE", "cannot choose a remote", "GOV_REMOTE", absent=("not a github.com repository",))
    for name in ("other", FX_HUB):
        b.run_git("remote", "remove", name)
    check_said("no remote at all", "DEAD PROBE", "this repository has no remote")


def check_registration(b):
    """AC6 and AC8: each way the two files, the ruling and the workflow stop agreeing, and a project that imported nothing."""
    push, job = read_case_pattern("git"), FX_CI + "#unit-tests"
    b.build_tree({FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pytest")})
    b.check_run("nothing imported is green, and says what it read", ("check",), 0, "0 imported job(s)", "0 leg(s)", "searched-empty")
    b.write_records((job, "import"))
    b.write_import_files(job)
    b.check_run("an import is green", ("check",), 0, "1 imported job(s)", "1 leg(s)", "0 finding(s)")
    held = {path: (b.root / path).read_text(encoding="utf-8") for path in (IMPORTS, OVERLAY)}
    ruling = next(b.root.glob("memory/builds/*/build/*ruling*"))
    ruled = ruling.relative_to(b.root).as_posix()
    for text, files, words in (
            ("a step that pushes", {FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pytest", push)}, (job, "refused: %s" % push)),
            ("a job that tests nothing now", {FX_CI: FX_HEAD + render_fixture_job("unit-tests", "make")}, (job, "not a test job")),
            ("the row deleted", {IMPORTS: ""}, ("leg.adopter.ci-unit-tests", "no row of")),
            ("the leg deleted", {OVERLAY: ""}, ("unit-tests", "no leg leg.adopter.ci-unit-tests")),
            ("the leg's argv changed", {OVERLAY: held[OVERLAY].replace('"leg"', '"plan"')}, ("unit-tests", "no leg leg.adopter")),
            ("a row with no grant", {IMPORTS: re.sub(r"(?m)^grant = .*\n", "", held[IMPORTS])}, ("unit-tests", "no grant")),
            ("a secret written out", {IMPORTS: held[IMPORTS].replace(DEFAULT_SECRET, "ghp" + "_" + "a" * 36)}, (
                "unit-tests", "grant.secret is a value shaped")),
            ("the ruling changed", {ruled: ruling.read_text(encoding="utf-8").replace(" import", " alongside")}, (
                job, "ruled alongside")),
            ("the ruling gone", {ruled: "# none\n"}, (job, "unruled"))):
        b.write_files(files)
        b.check_run(text, ("check",), 1, "check · red", *words)
        b.run_git("reset", "-q", "--hard", "HEAD~1")
    b.write_files({IMPORTS: "[[adapter]\n"})
    b.check_run("a file that does not read is no green", ("check",), 2, "not read", IMPORTS)


def build_overlay_tree(b, **kw):
    """The playbook kit's own scratch adopter with this case's workflow and records in it: an import writes the overlay, which renders."""
    door = load_overlay_door()
    b.root = door.build_fixture_tree(b.top, **kw)
    b.write_files({FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pytest") + render_fixture_job("Unit_Tests", "pytest")
                   + render_fixture_job("lint", "eslint .")}, "a workflow")
    b.write_records((FX_CI + "#unit-tests", "import"), (FX_CI + "#Unit_Tests", "import"), (FX_CI + "#lint", "import"))
    return door


def check_import(b):
    """AC5, a planted schema standing for the one the kinds register owes, and AC6 over what the import left."""
    from unittest import mock
    door = build_overlay_tree(b)
    secret, before = "ghp" + "_" + "a" * 36, b.read_state()
    code, said = b.run("import", "unit-tests", "--secret", secret)
    b.check("a secret written out is refused and not repeated", (code, "refused · grant.secret" in said, secret in said),
            (1, True, False))
    b.check_run("a job that is no test job is not imported", ("import", "lint"), 1, "skipped · not a test job")
    b.check_run("nor one the census does not hold", ("import", "unit tests"), 2, "names no CI job")
    for name, text in ((adapters, "write_adapter_row"), (door.ie, "run_render")):
        with mock.patch.object(name, text, mock.Mock(side_effect=OSError("planted"))):
            b.check_run("a write that fails at %s is refused" % text, ("import", "unit-tests"), 1, "refused · planted")
        b.check("and leaves neither file", [
            (b.root / path).exists() for path in (IMPORTS, OVERLAY)], [False, False])
    door.ie.run_render(b.root)
    b.run_git("add", "-A")
    b.run_git("reset", "-q", "--hard", "HEAD")
    b.check("and none of it stands", b.read_state(), before)
    b.check_run("the job is imported", ("import", "unit-tests"), 0, "leg.adopter.ci-unit-tests", IMPORTS, OVERLAY)
    (row,), (leg,) = read_import_rows(b.root), read_leg_rows(b.root)
    b.check("the row is the one it renders, and its header holds", (row, adapters.check_adapter_header(row)), (
        render_import_row(FX_CI + "#unit-tests", DEFAULT_SECRET), None))
    b.check("the leg is an adopter's, of this program", (leg["tag"], leg["pack"], leg["argv"][2:], check_leg_argv(leg)), (
        "leg.adopter.ci-unit-tests", "adopter", ["leg", "unit-tests"], True))
    b.check("both files are staged", {IMPORTS, OVERLAY} <= set(b.run_git("diff", "--cached", "--name-only").split()))
    b.check_run("the check holds over it", ("check",), 0, "1 imported job(s)", "0 finding(s)")
    texts = [(b.root / path).read_bytes() for path in (IMPORTS, OVERLAY)]
    b.check_run("a second import changes nothing", ("import", "unit-tests"), 0, "nothing changed")
    b.check_run("another job of the same tag is refused", ("import", "Unit_Tests"), 1, "holds another row named unit-tests")
    b.check("and leaves both", [(b.root / path).read_bytes() for path in (IMPORTS, OVERLAY)], texts)
    (b.root / IMPORTS).unlink()   # as a kill between the two writes leaves it
    b.check_run("a leg with no row is red", ("check",), 1, "leg.adopter.ci-unit-tests", "no row of")
    b.check_run("and the same import finishes it", ("import", "unit-tests"), 0, IMPORTS)
    b.check("with one of each", (len(read_import_rows(b.root)), len(read_leg_rows(b.root))), (1, 1))
    push = read_case_pattern("git")
    b.write_files({FX_CI: FX_HEAD + render_fixture_job("unit-tests", "pytest", push)})
    b.check_run("a step that pushes is red over it", ("check",), 1, FX_CI + "#unit-tests", "refused: %s" % push)


def check_held(b):
    """AC12: a kinds register that gives a leg no schema, as gov ships it."""
    build_overlay_tree(b, leg_kind=False)
    b.check_run("the import holds, and names the gap", ("import", "unit-tests"), 2, "held: kind.gate-leg registers no schema",
                "nothing written")
    b.check("neither file is there", ([(b.root / path).exists() for path in (IMPORTS, OVERLAY)], b.read_state()), (
        [False, False], ""))


CASES = {
    "plan": ("each reason a job is skipped, beside one that is not", check_plan),
    "refusals": ("a test job that gained a thing the census refuses", check_refusals),
    "test-table": ("the commands that are tests and the words that are not", check_test_table),
    "leg": ("each state of a run, at HEAD and behind it", check_leg),
    "walk": ("a run past the last commit a leg reads", check_walk),
    "secret": ("where a token goes", check_secret),
    "registration": ("each way the two files and the ruling stop agreeing", check_registration),
    "import": ("both rows, or neither", check_import),
    "held": ("a kinds register with no schema for a leg", check_held),
}


def run_case(case):
    """The case over a scratch project of its own -> 0 held, 1 missed; one that raises is a miss, its trace printed."""
    from loop_witness import remove_tree
    from unittest import mock
    text, check = CASES[case]
    env = {key: value for key, value in os.environ.items() if not key.startswith(("GIT_", "GOV_"))}
    top, missed = pathlib.Path(tempfile.mkdtemp(prefix="cj-")).resolve(), 1
    print("%s: fixture · %s · %s" % (SAY, case, text), flush=True)
    try:
        with mock.patch.dict(os.environ, env, clear=True):
            b = Bench(top)
            check(b)
            missed = b.missed
    except Exception:   # one broken case must not hide the ones after it
        traceback.print_exc(file=sys.stdout)
    finally:
        remove_tree(top)
    print("%s: fixture · %s · %s" % (SAY, case, "MISSED" if missed else "held"), flush=True)
    return 1 if missed else 0


def run_fixture(argv):
    """`--fixture`: one case or every one -> 0 where each held, else 1."""
    ap = argparse.ArgumentParser(prog="%s --fixture" % FILE, description="Run the cases over scratch projects.")
    ap.add_argument("--case", choices=list(CASES))
    case = ap.parse_args(argv).case
    names = [case] if case else list(CASES)
    missed = [name for name in names if run_case(name)]
    print("%s: fixture · %d case(s) · %d missed%s" % (SAY, len(names), len(missed), "".join(" " + name for name in missed)))
    return 1 if missed else 0


# ------------------------------------------------------------------------------------------- the command line
def run_verb(args, held):
    """One verb over the repository it names -> its exit. `held` is what `remove_secrets` took."""
    rc, top = read_git(args.root, "rev-parse", "--show-toplevel")
    if rc:
        raise ValueError("%s is in no git repository" % args.root)
    root = pathlib.Path(top)
    if args.verb == "import":
        return run_import(root, args.job, args.secret)
    if args.verb in ("leg", "probe"):
        return (run_leg if args.verb == "leg" else run_probe)(root, args.name, args.rows, held)
    return run_plan(root) if args.verb == "plan" else run_check(root)


def main(argv):
    """The command line -> the exit."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):   # a case runs a verb under a captured stream
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    if argv[:1] == ["--fixture"]:
        return run_fixture(argv[1:])
    ap = argparse.ArgumentParser(prog=FILE, description="Import a CI job the owner ruled `import` as a leg of the merge bar.")
    sub = ap.add_subparsers(dest="verb", required=True)
    for verb, text in (("plan", "say what each CI job of the census would become, and write nothing"),
                       ("import", "write the adapter row and the leg of one job"),
                       ("leg", "read what the job concluded on GitHub"),
                       ("probe", "make the leg's first read and print the scope it needs"),
                       ("check", "hold the rows, the legs, the rulings and the workflows together")):
        one = sub.add_parser(verb, help=text)
        one.add_argument("--root", default=".")
        if verb == "import":
            one.add_argument("job", help="the job's id, or <workflow>#<id>")
            one.add_argument("--secret", default=DEFAULT_SECRET, help="the name its token is kept under, or anonymous")
        elif verb in ("leg", "probe"):
            one.add_argument("name", help="the import's name")
            one.add_argument("--rows", help="a folder of saved responses, read in place of the network")
    args = ap.parse_args(argv)
    held = remove_secrets()
    try:
        return run_verb(args, held)
    except (LookupError, ValueError, OSError) as e:
        print_said(args.verb, "not read · %s" % e)
        return 2
    finally:
        os.environ.update(held)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
