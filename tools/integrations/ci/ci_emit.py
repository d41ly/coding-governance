#!/usr/bin/env python3
"""ci_emit.py — the merge bar as a GitHub Actions workflow, a job for each platform the project supports, for a project that asks for
one, and the check of its pins (DEPL-dShippedRelease-8, DEPL-dShippedRelease-26).

    python ci_emit.py render --target <root>
    python ci_emit.py check [--root <kit folder>] [--workflow <file>]...
    python ci_emit.py --fixture [--case <name>]

`action-pins.toml` beside this file is the one declaration of the actions a workflow may use, each by the full sha of a commit.
`gov-bar.template.yml` is the one workflow this kit renders, and it names an action by a token alone.

`render` writes `.github/workflows/gov-bar.yml` where the target's `.governance/deploy.toml` holds `[gate_runner.ci]`, and where it
does not it says `not declared` and exits 3, so that no exit of 0 stands for a file that is missing. A file that a render wrote and no
table asks for any more is called stale on standard error, with what to do about it: this program deletes nothing, and the file runs
on at the host until somebody does (DEPL-dShippedRelease-89). One of that name that no render wrote is the project's own, and has an
exit of its own. What goes in: the pins; the
default branch by the remote ladder below; the path of the bar's runner in that project, where its receipt says the kit sits
(DEPL-dShippedRelease-54), and with no runner there nothing is written; the Python floor the receipt records as `python_floor`, or,
in a tree that declares the floor itself as gov's does, that declaration; and the platforms. What stands below `jobs:` is one job,
and it is rendered once for each platform `platforms.supported` names that has a runner row of `point.flow.platform-runners`, whose
`runs-on` it takes. A platform with no row gets no job, and a line says so. Those values are an adopter's own words going into YAML
that a runner executes, so each is held to an alphabet with no quote, no line break and no expression in it, and one outside it is
refused. A file that is there already is replaced only where its FIRST line is `# gov:ci-emit`, and a render that changes nothing
writes nothing.

`check` renders each template of the kit folder with placeholder values, and reads that and each `--workflow` file by line, since
the standard library reads no YAML:
  - each `uses:` is `<name>@<sha> # <tag>`, equal to a row of the pins;
  - a template holds a `permissions:` block at the top, and every value of every such block is `read` or `none`;
  - each row of the pins is used. That is asked only where a `--workflow` is given: a project that installed this kit holds no
    workflow of gov's, so a row that only gov uses is no finding there, and the line says that nothing was graded.

Exit 0 written, unchanged, or a check with no finding; 1 a finding, or a case that missed; 2 refused, nothing written; 3 a render
that no table asked for, nothing written, with a stale file named where one is left; 4 the same where the file there is the project's.

WHAT IT DOES NOT CHECK: that a sha is the commit its tag names upstream, which takes a network read; that the rendered job passes
on a runner, or that one is there to run it; an action or an image named by any other key than `uses:`; a key written with an
escape or an anchor; any workflow of the project's own; and an emptied render over a file that is there already, which reads as rendered.
"""
import argparse
import contextlib
import importlib.util
import io
import json
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
import tomllib
import traceback

sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).absolute().parent


# >>> remote_ladder_py -- canonical copy: resolve_remote.py in the gov lib dir (byte-identical; gated)
def read_landing(root, rev):
    """-> (branch, refusal): the branch .governance/landing-branch names at <rev>, a commit or a ref. Both
    are empty where <rev> holds no file. A failed read is a refusal, never "no file", and no refusal prints
    the content. Bytes are read: text mode would accept a leading space or a lone CR.
    """
    import subprocess

    def read(*args):
        try:
            p = subprocess.run(["git", "-C", str(root), *args], capture_output=True)
        except OSError:
            return None
        return p.stdout if p.returncode == 0 else None

    at = ".governance/landing-branch at " + rev
    unread = at + " cannot be read in this clone. Fetch that commit first."
    # --full-tree: without it the path is taken from <root>, and a subdirectory reads "no file".
    row = read("ls-tree", "--full-tree", rev, "--", ".governance/landing-branch")
    if row is None:
        return "", unread
    if not row:
        return "", ""
    data = b""
    if row.startswith(b"100"):
        data = read("cat-file", "blob", row.split()[2].decode("ascii"))
        if data is None:
            return "", unread
    try:
        name = data.rstrip(b"\r\n").decode("utf-8")
        # The comparison matters: check-ref-format expands @{-1} to another branch and exits 0.
        said = read("check-ref-format", "--branch", name) if name else None
    except ValueError:  # no UTF-8, or a NUL no argument can carry
        said = None
    if said is None or said.rstrip(b"\r\n") != name.encode("utf-8"):
        return "", (at + " does not hold one line naming one branch. A person corrects it on the remote, "
                    "then this clone fetches.")
    return name, ""


def resolve_remote(root):
    """-> (remote, branch, observed, refusal) for the repository at <root>. Fetches nothing.

    remote    GOV_REMOTE, else branch.<current>.remote unless it is ".", else the ONLY remote.
              Several remotes and none chosen, or a chosen name that is not a remote here, is a
              REFUSAL naming GOV_REMOTE. No remote at all is remote "" and NO refusal: the caller
              keeps its own no-remote fallback.
    observed  the branch refs/remotes/<remote>/HEAD names, or "", then the branch .governance/landing-branch
              names there: one hop, read at the tracking ref. A caller whose GOV_DEFAULT_BRANCH only
              CROSS-CHECKS the observation reads this one.
    branch    GOV_DEFAULT_BRANCH, else observed, else "".
    A refusal empties the other three, so no caller can pick a remote the ladder refused.
    """
    import os
    import subprocess

    def read(*args):
        try:
            p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                               encoding="utf-8", errors="replace")
        except OSError:
            return ""
        return p.stdout.strip() if p.returncode == 0 else ""

    names = read("remote").split()
    listed = " ".join(names) or "none"
    # FULL refs, never `--short`: a tag or branch sharing the name makes the short form ambiguous
    # (`heads/x`, `remotes/r/x`), and the prefix is stripped exactly instead.
    cur = read("symbolic-ref", "--quiet", "HEAD")
    cur = cur[len("refs/heads/"):] if cur.startswith("refs/heads/") else ""
    remote, how = os.environ.get("GOV_REMOTE") or "", "GOV_REMOTE"
    if not remote and cur:
        remote, how = read("config", "branch." + cur + ".remote"), "branch." + cur + ".remote"
        if remote == ".":
            remote = ""
    if not remote and len(names) == 1:
        remote = names[0]
    if not remote and len(names) > 1:
        where = "branch " + cur if cur else "a detached HEAD"
        return "", "", "", ("cannot choose a remote: GOV_REMOTE is unset, %s has no configured remote, "
                            "and this repository has %d remotes (%s). Name it: export GOV_REMOTE=<remote>."
                            % (where, len(names), listed))
    if remote and remote not in names:
        return "", "", "", ("%s names %s, which is no remote of this repository (%s). Name one that is: "
                            "export GOV_REMOTE=<remote>." % (how, remote, listed))
    observed = ""
    if remote:
        pre = "refs/remotes/" + remote + "/"
        head = read("symbolic-ref", "--quiet", pre + "HEAD")
        if head.startswith(pre) and len(head) > len(pre):
            observed = head[len(pre):]
            landing, why = read_landing(root, head)
            # A default branch this clone never fetched declares nothing here, and its readers say the ref is missing.
            if why and read("rev-parse", "--verify", "--quiet", head + "^{commit}"):
                return "", "", "", why
            if landing and not read("rev-parse", "--verify", "--quiet", pre + landing + "^{commit}"):
                return "", "", "", (".governance/landing-branch at %s names %s, and this clone holds no %s. Fetch it: "
                                    "git fetch %s +refs/heads/%s:%s."
                                    % (head, landing, pre + landing, remote, landing, pre + landing))
            observed = landing or observed
    return remote, os.environ.get("GOV_DEFAULT_BRANCH") or observed, observed, ""
# <<< remote_ladder_py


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


SAY, SAY_PINS = "ci emit", "ci pins"
#: The exit of a `render` that no table asked for. The descriptor of this kit accepts it by an outcome row of the same number.
EXIT_NOT_DECLARED = 3
#: The exit where no table asked and the file of that name is the project's own, which an outcome row of its own accepts: the other
#: row forbids the file, so that one a render left behind is a failure and this one is none.
EXIT_NOT_OURS = 4
PINS = "action-pins.toml"
MARKER = "# gov:ci-emit"
#: Where a target says that it wants the workflow, where its receipt is, and the one file a render writes.
DEPLOY, RECEIPT, DEST = ".governance/deploy.toml", ".governance/install.json", ".github/workflows/gov-bar.yml"
#: What a render says of its own file where no table asks for it, on standard error: an install carries a stopped adopter's last words
#: from there. The kits cannot know which of the two the project meant, so the line says when each is the one to do.
STALE = ("not declared · gov-bar.yml stale: a render wrote %s, and no [gate_runner.ci] in %s asks for it now. Delete that file if you "
         "want no workflow, or put the table back if you want one" % (DEST, DEPLOY))
#: The tokens a template may hold: each action's by the name of its row, and each value's by the alphabet it is held to.
ACTION_TOKENS = {"{{ACTION_CHECKOUT}}": "actions/checkout", "{{ACTION_SETUP_PYTHON}}": "actions/setup-python"}
VALUE_TOKENS = {"{{DEFAULT_BRANCH}}": re.compile(r"[A-Za-z0-9_][A-Za-z0-9._/-]*"),
                "{{BAR_RUNNER}}": re.compile(r"(?!-)(?!(?:.*/)?\.\.(?:/|\Z))[A-Za-z0-9._-]+(?:/[A-Za-z0-9._-]+)*"),
                "{{PYTHON_FLOOR}}": re.compile(r"[0-9]+\.[0-9]+")}
#: The tokens of the one job, filled anew for each platform, and the line it stands below.
JOB_TOKENS = {"{{PLATFORM}}": re.compile(r"[a-z][a-z0-9-]*"), "{{RUNS_ON}}": re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")}
JOBS = "\njobs:\n"
#: What `check` renders a template with: words of the right shape, and no project's.
CHECK_VALUES = {"{{DEFAULT_BRANCH}}": "branch", "{{BAR_RUNNER}}": "runner", "{{PYTHON_FLOOR}}": "0.0"}
CHECK_JOBS = [("platform", "runner")]
#: The kit that holds the bar's runner, the runner's file, and the module there that reads what a job of the emitted file concluded.
RUNNER_KIT, RUNNER, MATRIX = "run-gates", "run-gates.sh", "platform_matrix.py"
#: The registry of the platform runners, and its point; the module that reads a policy value; and the one that reads gov's floor.
REGISTRY_KIT, REGISTRY, POINT = "runtime", "points.toml", "point.flow.platform-runners"
POLICY_KIT, POLICY_READER, POLICY_KIT_HOME = "loop", "deploy_items.py", "policy"
FLOOR_KIT, FLOOR_READER = "playbook", "kit_factory.py"
TOKEN = re.compile(r"\{\{[A-Z][A-Z0-9_]*\}\}")
SHA = re.compile(r"[0-9a-f]{40}")
#: The shapes a pin's name and tag may have. Both go into a workflow as they stand.
PIN_SHAPES = {"name": re.compile(r"[A-Za-z0-9_.-]+(?:/[A-Za-z0-9_.-]+)+"), "tag": re.compile(r"[A-Za-z0-9_.+/-]+")}
GRANT = re.compile(r"""\s+(["']?)[A-Za-z-]+\1\s*:\s+(["']?)(?:read|none)\2\s*""")


# --------------------------------------------------------------------------------------------- the pins and the template
def read_action_pins(path):
    """`{name: (sha, tag)}` of the declaration at `path`, in its order. ValueError naming the row that is refused."""
    try:
        with open(path, "rb") as f:
            table = tomllib.load(f).get("action")
    except tomllib.TOMLDecodeError as e:
        raise ValueError("%s does not read: %s" % (PINS, e)) from None
    if not isinstance(table, list) or not table:
        raise ValueError("%s holds no [[action]] row" % PINS)
    rows = {}
    for at, row in enumerate(table, 1):
        name, sha, tag = (row.get(key) if isinstance(row, dict) else None for key in ("name", "sha", "tag"))
        if not (isinstance(name, str) and PIN_SHAPES["name"].fullmatch(name)):
            raise ValueError("%s · row %d · the name %r is no <owner>/<action>" % (PINS, at, name))
        if name in rows:
            raise ValueError("%s · %s · the name is on two rows" % (PINS, name))
        if not (isinstance(sha, str) and SHA.fullmatch(sha)):
            raise ValueError("%s · %s · the sha %r is not 40 lowercase hex digits" % (PINS, name, sha))
        if not (isinstance(tag, str) and PIN_SHAPES["tag"].fullmatch(tag)):
            raise ValueError("%s · %s · the tag %r is empty or no single word" % (PINS, name, tag))
        rows[name] = (sha, tag)
    return rows


def check_token_value(token, shape, value):
    """`value` where it is text of the alphabet `shape`. ValueError naming the token otherwise."""
    if not (isinstance(value, str) and shape.fullmatch(value)):
        raise ValueError("%s would be %s, which holds more than a workflow can take as plain text" % (token, json.dumps(value)))
    return value


def render_template(text, rows, values, jobs):
    """`text` with each action token filled from the pins `rows`, each value token from `values`, and the job below its `jobs:` line once
    for each `(platform, runs-on)` of `jobs`. ValueError where a value is outside its alphabet, a token has no value, there is no job, or
    the first line is not the marker a later render looks for."""
    filled = {}
    for token, name in ACTION_TOKENS.items():
        if name not in rows:
            raise ValueError("%s holds no row %s, which %s names" % (PINS, name, token))
        filled[token] = "%s@%s # %s" % (name, *rows[name])
    for token, shape in VALUE_TOKENS.items():
        filled[token] = check_token_value(token, shape, values.get(token))
    unknown = sorted(set(TOKEN.findall(text)) - {*filled, *JOB_TOKENS})
    if unknown:
        raise ValueError("the template holds %s, which nothing fills" % ", ".join(unknown))
    if text.split("\n", 1)[0] != MARKER:
        raise ValueError("the first line of the template is not %s" % MARKER)
    head, line, job = text.partition(JOBS)
    if not line or not jobs:
        raise ValueError("the workflow would hold no job")
    each = [{token: check_token_value(token, shape, value) for (token, shape), value in zip(JOB_TOKENS.items(), of)} for of in jobs]
    return TOKEN.sub(lambda m: filled[m.group()], head + line) + "".join(
        TOKEN.sub(lambda m, own={**filled, **one}: own[m.group()], job) for one in each)


# --------------------------------------------------------------------------------------------------------- the check
def scan_key(text, key):
    """Each `<key>:` of the YAML `text`, as `(line number, indent, the text after it)`. The last is None where the key sits in a
    flow mapping, which this reader does not take apart."""
    head = re.compile(r"""(\s*)(?:-\s+)*(["']?)%s\2\s*:(.*)""" % key)
    flow = re.compile(r"""[{,]\s*(["']?)%s\1\s*:""" % key)
    for at, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith("#"):
            continue
        m = head.fullmatch(line)
        if m:
            yield at, len(m.group(1)), m.group(3)
        elif flow.search(derive_code(line)):
            yield at, 0, None


def derive_code(line):
    """`line` with its comment taken off."""
    return re.split(r"(?:^|\s)#", line, maxsplit=1)[0]


def check_uses(rest, rows):
    """`(name, why)` of one `uses:` whose text after the colon is `rest`: the action it names, or None, and why it is refused, or
    None where it equals its row."""
    m = re.fullmatch(r"\s+([^\s@#]+)@([^\s#]+)(?:\s+#\s*(.*?))?\s*", rest or "")
    if not m:
        return None, "a uses: of another form than <name>@<sha> # <tag>"
    name, sha, tag = m.groups()
    if not SHA.fullmatch(sha):
        return name, "%s is pinned by %s, which is no full commit sha" % (name, sha)
    if name not in rows:
        return name, "%s has no row in %s" % (name, PINS)
    if sha != rows[name][0]:
        return name, "%s is at another sha than its row in %s" % (name, PINS)
    if tag != rows[name][1]:
        return name, "%s carries %s, and its row in %s says %s" % (
            name, "the comment %r" % tag if tag else "no tag comment", PINS, rows[name][1])
    return name, None


def check_permissions(text, template):
    """`(line number, why)` for each `permissions:` of `text` that is no block of `read` and `none` values, and for a `template`
    with none at the top, whose job would take the repository's default token."""
    found, top, lines = [], False, text.splitlines()
    for at, indent, rest in scan_key(text, "permissions"):
        top = top or (indent == 0 and rest is not None)
        if rest is None or derive_code(rest).strip():
            found.append((at, "a permissions: that is no block, one value on each line"))
            continue
        held = 0
        for below, line in enumerate(lines[at:], at + 1):
            code = derive_code(line)
            if not code.strip():
                continue
            if len(code) - len(code.lstrip()) <= indent:
                break
            held += 1
            if not GRANT.fullmatch(code):
                found.append((below, "%s in a permissions: block, where read and none alone may stand" % code.strip()))
        if not held:
            found.append((at, "a permissions: that names no value"))
    if template and not top:
        found.append((1, "no permissions: at the top, so its job takes the default token of the repository"))
    return found


def check_emitted(text, rows, template=False):
    """`(findings, names)` over one workflow's `text`: each finding `(line number, why)`, and the action each `uses:` line read
    names, None among them where one could not be told."""
    found, names = [], []
    for at, _indent, rest in scan_key(text, "uses"):
        name, why = check_uses(rest, rows)
        names.append(name)
        if why:
            found.append((at, why))
    return sorted(found + check_permissions(text, template)), names


def check_rows_used(rows, names):
    """The rows of the pins that no name in `names` uses."""
    return [name for name in rows if name not in names]


def print_check(root, workflows):
    """`check`: a line for each finding over the templates under `root` and the `workflows`, then the counts -> 0, or 1."""
    folder, count = root / HERE.name, 0
    rows, names = read_action_pins(folder / PINS), []
    templates = sorted(folder.glob("*.template.yml"))
    subjects = [(path.relative_to(root).as_posix(), render_template(path.read_text(encoding="utf-8"), rows, CHECK_VALUES, CHECK_JOBS), True)
                for path in templates]
    subjects += [(path, pathlib.Path(path).read_text(encoding="utf-8"), False) for path in workflows]
    for where, text, template in subjects:
        found, used = check_emitted(text, rows, template)
        names += used
        count += len(found)
        for at, why in found:
            print("%s — %s:%d · %s" % (SAY_PINS, where, at, why))
    if workflows:
        for name in check_rows_used(rows, names):
            count += 1
            print("%s — %s/%s · %s · no uses: line names the row" % (SAY_PINS, HERE.name, PINS, name))
    else:
        print("row use — not graded · no --workflow")
    for what, held in (("template", templates), ("uses: line", names)):
        if not held:
            count += 1
            print("%s — no %s was read, so nothing was graded" % (SAY_PINS, what))
    print("%s — %d template(s) · %d workflow(s) · %d uses: line(s) · %d row(s) · %d finding(s)" % (
        SAY_PINS, len(templates), len(workflows), len(names), len(rows), count))
    return 1 if count else 0


# --------------------------------------------------------------------------------------------------------- the render
def read_ci_table(target):
    """The `[gate_runner.ci]` table the project at `target` declares, or None. ValueError where its file does not read, or the
    table asks for a system this kit has no template for."""
    path = target / DEPLOY
    if not path.exists():
        return None
    try:
        runner = tomllib.loads(path.read_text(encoding="utf-8")).get("gate_runner", {})
    except ValueError as e:   # tomllib.TOMLDecodeError and UnicodeDecodeError are ValueErrors
        raise ValueError("%s does not read: %s" % (DEPLOY, e)) from None
    table = runner.get("ci") if isinstance(runner, dict) else runner
    if table is None:
        return None
    system = table.get("system") if isinstance(table, dict) else None
    if system != "github-actions":
        raise ValueError("[gate_runner.ci].system in %s is %r, and github-actions is the one system rendered here" % (DEPLOY, system))
    return table


def load_kit_module(home, anchor):
    """The module `anchor` of the kit gov homes at `home`, found from this kit and imported by its own name. LookupError where that kit is
    not installed."""
    kit = resolve_kit_dir(home, anchor, HERE.parent)
    if str(kit) not in sys.path:
        sys.path.insert(0, str(kit))
    return importlib.import_module(anchor.removesuffix(".py"))


def read_supported_platforms(target):
    """The platforms the project at `target` supports, by its landed policy. ValueError where the policy does not read."""
    try:
        return load_kit_module(POLICY_KIT, POLICY_READER).read_policy_value("platforms.supported", target)
    except (LookupError, ImportError) as e:
        raise ValueError("platforms.supported does not read: %s" % e) from None


def read_platform_jobs(target):
    """`([(platform, runs-on)], [each supported platform with no runner row])` of the project at `target`, in its policy's order."""
    try:
        path = resolve_kit_dir(REGISTRY_KIT, REGISTRY, HERE.parent) / REGISTRY
    except LookupError as e:
        raise ValueError("no platform runner is known: %s" % e) from None
    held = tomllib.loads(path.read_text(encoding="utf-8")).get("adapter") or []
    runs_on = {row.get("name"): row.get("runs-on") for row in held if row.get("point") == POINT}
    supported = read_supported_platforms(target)
    return [(name, runs_on[name]) for name in supported if name in runs_on], [name for name in supported if name not in runs_on]


def read_render_floor(target, receipt):
    """The interpreter floor of the project at `target`: what its `receipt` records, or, where that records none, what the tree itself
    declares, which gov's alone does. ValueError where neither answers."""
    held = receipt.get("python_floor")
    if held is not None:
        return held
    try:
        factory = load_kit_module(FLOOR_KIT, FLOOR_READER)
    except (LookupError, ImportError) as e:
        why = e
    else:
        try:
            return factory.read_python_floor(target)
        except factory.KitRefused as e:
            why = e
    raise ValueError("%s records no python_floor, and this project declares no floor of its own: update the kits, which records it (%s)"
                     % (RECEIPT, why))


def resolve_render_values(target):
    """The value of each value token for the project at `target`. ValueError where one is not known there."""
    remote, branch, _observed, refusal = resolve_remote(target)
    if refusal:
        raise ValueError(refusal)
    if not branch:
        raise ValueError("the default branch is not known here: run git remote set-head %s --auto, or export "
                         "GOV_DEFAULT_BRANCH=<branch>" % (remote or "<remote>"))
    try:
        receipt = json.loads((target / RECEIPT).read_text(encoding="utf-8"))
        prefix = receipt["prefix"]
    except (OSError, ValueError, KeyError, TypeError) as e:
        raise ValueError("%s states no install prefix (%s)" % (RECEIPT, type(e).__name__)) from None
    top = pathlib.Path(os.path.abspath(target))   # with no `..` in it, since the resolver reads no row through one
    try:
        runner = resolve_kit_dir(RUNNER_KIT, RUNNER, top / prefix) / RUNNER
    except (LookupError, TypeError) as e:
        raise ValueError("the merge bar's runner is not in this project: %s" % e) from None
    if not runner.is_relative_to(top):
        raise ValueError("the merge bar's runner is outside this project, at %s" % runner.as_posix())
    return {"{{DEFAULT_BRANCH}}": branch, "{{BAR_RUNNER}}": runner.relative_to(top).as_posix(),
            "{{PYTHON_FLOOR}}": read_render_floor(target, receipt)}


def read_emitted(target):
    """The bytes of the workflow an earlier render left at `target`, or None where nothing is there. ValueError where what is there
    is not this kit's to replace: a file without the marker on its first line, a folder, or a link on the way."""
    parts = DEST.split("/")
    for depth in range(1, len(parts) + 1):
        rel = "/".join(parts[:depth])
        path = target / rel
        if os.path.islink(path) or os.path.isjunction(path):
            raise ValueError("%s is a link, and a render writes through none" % rel)
        if path.exists() and not (path.is_file() if depth == len(parts) else path.is_dir()):
            raise ValueError("%s is no %s" % (rel, "file" if depth == len(parts) else "folder"))
    if not (target / DEST).exists():
        return None
    held = (target / DEST).read_bytes()
    if held.split(b"\n", 1)[0].rstrip(b"\r") != MARKER.encode():
        raise ValueError("%s is there and its first line is not %s, so it is the project's own and stays as it is" % (DEST, MARKER))
    return held


def read_undeclared(target):
    """`(exit, the line that says it)` of a render that no table asked for, by whose the file at `target` is. The first look is the one the
    outcome rows take, so a link that leads nowhere reads as no file in both."""
    if not (target / DEST).exists():
        return EXIT_NOT_DECLARED, "not declared"
    try:
        read_emitted(target)
    except ValueError:   # no marker, a folder, or a link on the way: a render writes none of them
        return EXIT_NOT_OURS, "not declared · gov-bar.yml is the adopter's own"
    return EXIT_NOT_DECLARED, STALE


def write_workflow(target):
    """`render`: the workflow of the project at `target`, written where it asked for one -> `(exit, the line that says what happened)`, a
    line of each supported platform that gets no job printed before it. ValueError where anything is refused, and then nothing was
    written."""
    if not target.is_dir():
        raise ValueError("%s is no folder" % target.as_posix())
    if read_ci_table(target) is None:
        return read_undeclared(target)
    held = read_emitted(target)
    text = (HERE / "gov-bar.template.yml").read_text(encoding="utf-8")
    values = resolve_render_values(target)
    jobs, lost = read_platform_jobs(target)
    new = render_template(text, read_action_pins(HERE / PINS), values, jobs).encode("utf-8")
    for name in lost:
        print("%s — %s · no runner row, so no job" % (SAY, name))
    if held is not None and held.replace(b"\r\n", b"\n") == new:   # a checkout may have given the committed file CRLF
        return 0, "unchanged · %s" % DEST
    (target / DEST).parent.mkdir(parents=True, exist_ok=True)
    (target / DEST).write_bytes(new)
    return 0, "wrote · %s" % DEST


# ----------------------------------------------------------------------------------------------------------- the cases
def run_captured(argv):
    """`(exit, lines)` of this program run with `argv` in this process, what it says on both streams in `lines`."""
    said = io.StringIO()
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        status = main([str(word) for word in argv])
    return status, said.getvalue().splitlines()


def check_fixture_baseline(argv):
    """Run `argv` before anything is planted -> its exit. AssertionError unless that is 0: a plant over a red baseline shows
    nothing."""
    status, said = run_captured(argv)
    if status:
        raise AssertionError("baseline %d · %s" % (status, " | ".join(said)))
    return status


def check_planted(label, argv, want, line, baseline):
    """Run `argv` over what a case planted: AssertionError unless it exits `want` and says `line` whole. `baseline` is the exit
    `check_fixture_baseline` read before that plant, and the line of the plant prints both."""
    status, said = run_captured(argv)
    if status != want or line not in said:
        raise AssertionError("%s · exit %d, not %d with the line %r · %s" % (label, status, want, line, " | ".join(said)))
    print("%s: fixture · %s · baseline %d · planted %d" % (SAY, label, baseline, status))


#: What a plant of `check` edits: a file, the text taken out and the text put in, whether the run takes the workflow, its exit, and
#: the line it says, `{at}` the line of the file where the new text starts. A pattern in place of the text taken out is each place of it.
CHECK_PLANTS = {
    "pins": (
        ("a tag for a sha", "template", "{{ACTION_CHECKOUT}}", "actions/checkout@v6", False, 1,
         "ci pins — {file}:{at} · actions/checkout is pinned by v6, which is no full commit sha"),
        ("a sha with no comment", "template", "{{ACTION_CHECKOUT}}", "actions/checkout@{sha}", False, 1,
         "ci pins — {file}:{at} · actions/checkout carries no tag comment, and its row in action-pins.toml says {tag}"),
        ("two words in the comment", "template", "{{ACTION_CHECKOUT}}", "actions/checkout@v6 # v6 and more", False, 1,
         "ci pins — {file}:{at} · actions/checkout is pinned by v6, which is no full commit sha"),
        ("an action of the repository's own", "template", "{{ACTION_CHECKOUT}}", "./checkout", False, 1,
         "ci pins — {file}:{at} · a uses: of another form than <name>@<sha> # <tag>"),
        ("a quoted key", "template", "uses: {{ACTION_CHECKOUT}}", "\"uses\": other/action@{sha} # v1", False, 1,
         "ci pins — {file}:{at} · other/action has no row in action-pins.toml"),
        ("a flow mapping", "template", "- name: the merge bar", "- { name: x, uses: actions/checkout@v6 }\n      - name: the merge bar", False, 1,
         "ci pins — {file}:{at} · a uses: of another form than <name>@<sha> # <tag>"),
        ("a tag moved in the row alone", "pins", "tag = \"{tag}\"", "tag = \"v0.0.1\"", True, 1,
         "ci pins — {workflow}:8 · actions/checkout carries the comment '{tag}', and its row in action-pins.toml says v0.0.1"),
        ("another sha in the workflow", "workflow", "actions/checkout@{sha}", "actions/checkout@" + "0" * 40, True, 1,
         "ci pins — {workflow}:{at} · actions/checkout is at another sha than its row in action-pins.toml"),
    ),
    "permissions": (
        ("a write", "template", "  contents: read", "  contents: write", False, 1,
         "ci pins — {file}:{at} · contents: write in a permissions: block, where read and none alone may stand"),
        ("no block", "template", "permissions:\n  contents: read\n", "", False, 1,
         "ci pins — {file}:1 · no permissions: at the top, so its job takes the default token of the repository"),
        ("write-all", "template", "permissions:\n  contents: read", "permissions: write-all", False, 1,
         "ci pins — {file}:{at} · a permissions: that is no block, one value on each line"),
        ("read-all", "template", "permissions:\n  contents: read", "permissions: read-all", False, 1,
         "ci pins — {file}:{at} · a permissions: that is no block, one value on each line"),
        ("an empty block", "template", "permissions:\n  contents: read", "permissions:", False, 1,
         "ci pins — {file}:{at} · a permissions: that names no value"),
        ("a write of the job's own", "template", "    runs-on:", "    permissions:\n      id-token: write\n    runs-on:", False, 1,
         "ci pins — {file}:{below} · id-token: write in a permissions: block, where read and none alone may stand"),
    ),
    "rows": (
        ("a row nothing uses", "pins", "[[action]]", "[[action]]\nname = \"actions/cache\"\nsha = \"{sha}\"\ntag = \"v1\"\n\n[[action]]",
         True, 1, "ci pins — {folder}/action-pins.toml · actions/cache · no uses: line names the row"),
        ("a row nothing uses and no workflow", "pins", "[[action]]",
         "[[action]]\nname = \"actions/cache\"\nsha = \"{sha}\"\ntag = \"v1\"\n\n[[action]]", False, 0,
         "row use — not graded · no --workflow"),
        ("no uses: line", "template", re.compile("uses: "), "run: ", False, 1,
         "ci pins — no uses: line was read, so nothing was graded"),
    ),
    "malformed": (
        ("a sha one digit short", "pins", "{sha}", "{short}", False, 2,
         "ci emit — refused · action-pins.toml · actions/checkout · the sha '{short}' is not 40 lowercase hex digits"),
        ("a name twice", "pins", "actions/setup-python", "actions/checkout", False, 2,
         "ci emit — refused · action-pins.toml · actions/checkout · the name is on two rows"),
        ("no tag", "pins", "\"{tag}\"", "\"\"", False, 2,
         "ci emit — refused · action-pins.toml · actions/checkout · the tag '' is empty or no single word"),
        ("a name that is no action", "pins", "\"actions/checkout\"", "\"checkout\"", False, 2,
         "ci emit — refused · action-pins.toml · row 1 · the name 'checkout' is no <owner>/<action>"),
        ("a token nothing fills", "template", "{{ACTION_CHECKOUT}}", "{{ACTION_OTHER}}", False, 2,
         "ci emit — refused · the template holds {{ACTION_OTHER}}, which nothing fills"),
        ("no marker", "template", "# gov:ci-emit\n", "", False, 2,
         "ci emit — refused · the first line of the template is not # gov:ci-emit"),
        ("no job", "template", "\njobs:\n", "\njobs: {}\n", False, 2, "ci emit — refused · the workflow would hold no job"),
    ),
}
#: The case whose copy is red before its plant, by a tag for a sha: that plant would exit 1 there too, so nothing but its baseline
#: may stop it. And why it misses, whole: the finding of the red copy alone, and never the plant's own.
RED_CASE = "baseline-red"
CHECK_PLANTS[RED_CASE] = CHECK_PLANTS["rows"][:1]
RED_WHY = re.compile(r"baseline 1 · ci pins — .+:\d+ · actions/checkout is pinned by v6, which is no full commit sha \| "
                     r"ci pins — .+ · 1 finding\(s\)")


def run_check_plants(top, case):
    """The plants of `case`, each over a fresh copy of this folder and a workflow that uses every row."""
    rows = read_action_pins(HERE / PINS)
    sha, tag = rows["actions/checkout"]
    for n, (label, kind, old, new, whole, want, line) in enumerate(CHECK_PLANTS[case]):
        root = top / str(n)
        files = {"template": root / HERE.name / "gov-bar.template.yml", "pins": root / HERE.name / PINS, "workflow": root / "own.yml"}
        files["pins"].parent.mkdir(parents=True)
        for kind_held in ("template", "pins"):
            files[kind_held].write_text((HERE / files[kind_held].name).read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
        files["workflow"].write_text("name: own\npermissions:\n  contents: read\njobs:\n  own:\n    steps:\n      # the rows\n" + "".join(
            "      - uses: %s@%s # %s\n" % (name, *rows[name]) for name in rows), encoding="utf-8", newline="\n")
        argv = ["check", "--root", root, *(["--workflow", files["workflow"].as_posix()] if whole else [])]
        if case == RED_CASE:
            text = files["template"].read_text(encoding="utf-8")
            files["template"].write_text(text.replace("{{ACTION_CHECKOUT}}", "actions/checkout@v6"), encoding="utf-8", newline="\n")
        base = check_fixture_baseline(argv)
        words = {"sha": sha, "tag": tag, "short": sha[:-1], "folder": HERE.name, "workflow": files["workflow"].as_posix(),
                 "file": files["template"].relative_to(root).as_posix()}
        every = isinstance(old, re.Pattern)
        old, new = (re.sub(r"\{(sha|tag|short)\}", lambda m: words[m.group(1)], text) for text in (old.pattern if every else old, new))
        text = files[kind].read_text(encoding="utf-8")
        if old not in text:
            raise AssertionError("%s · %r is not in the copy, so nothing was planted" % (label, old))
        at = text[:text.index(old)].count("\n") + 1
        files[kind].write_text(text.replace(old, new, -1 if every else 1), encoding="utf-8", newline="\n")
        words.update(at=str(at), below=str(at + 1))
        check_planted(label, argv, want, re.sub(r"\{([a-z]+)\}", lambda m: words[m.group(1)], line), base)


#: The line of a file a render left behind, spelled out here as a project reads it.
STALE_LINE = ("ci emit — not declared · gov-bar.yml stale: a render wrote .github/workflows/gov-bar.yml, and no [gate_runner.ci] in "
              ".governance/deploy.toml asks for it now. Delete that file if you want no workflow, or put the table back if you want one")
#: The one remote of a scratch project.
REMOTE = "hub"
#: Its install prefix, and the floor its receipt records, which is no floor of gov's.
PREFIX = "kits/gov"
FLOOR = "9.41"
#: Its policy file, and the kits' library folder, which no install holds, with the module that reads the declared floor.
POLICY = ".governance/policy.toml"
LIB, LIB_FLOOR = "lib", "python_floor.py"


def write_runner(root, folder, listed=True):
    """The runner's kit at `folder` of the project at `root`, and a receipt whose one row names it there, or that holds no row."""
    path = "%s/%s" % (folder, RUNNER)
    (root / folder).mkdir(parents=True, exist_ok=True)
    (root / path).write_text("exit 0\n", encoding="utf-8", newline="\n")
    rows = [{"source": "kits/%s/%s" % (RUNNER_KIT, RUNNER), "path": path, "role": "engine"}] if listed else []
    (root / RECEIPT).write_text(json.dumps({"prefix": PREFIX, "python_floor": FLOOR, "files": rows}), encoding="utf-8", newline="\n")


def write_target(root):
    """A project at `root` that opted in: a repository whose remote names its default branch, the table, and a receipt that states
    its prefix over the runner's kit in the folder gov gives it."""
    (root / ".governance").mkdir(parents=True)
    (root / DEPLOY).write_text("[gate_runner.ci]\nsystem = \"github-actions\"\n", encoding="utf-8", newline="\n")
    write_runner(root, "%s/%s" % (PREFIX, RUNNER_KIT), listed=False)
    for words in (("init", "-q"), ("remote", "add", REMOTE, "https://example.invalid/a.git"),
                  ("symbolic-ref", "refs/remotes/%s/HEAD" % REMOTE, "refs/remotes/%s/trunk" % REMOTE)):
        subprocess.run(["git", "-C", str(root), *words], check=True, capture_output=True)
    return ["render", "--target", root]


def write_landed(root, table):
    """The commit the default branch of the project at `root` lands at, its policy file holding `table` under `[platforms]`."""
    path = root / POLICY
    path.write_text("[platforms]\n" + table, encoding="utf-8", newline="\n")
    for words in (("add", "-f", POLICY), ("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "--allow-empty", "-m", "p"),
                  ("update-ref", "refs/remotes/%s/trunk" % REMOTE, "HEAD")):
        subprocess.run(["git", "-C", str(root), *words], check=True, capture_output=True)


def render_run_line(folder):
    """The line of the workflow that runs the bar whose kit is `folder` of the project."""
    return "        run: GATE_FULL=1 bash %s/%s" % (folder, RUNNER)


def run_render_plants(top, _case):
    """A render into a project that opted in, twice, and one into projects that did not."""
    argv, dest = write_target(top / "in"), top / "in" / DEST
    base = check_fixture_baseline(argv)
    rows, held = read_action_pins(HERE / PINS), dest.read_bytes()
    lines = held.decode("utf-8").split("\n")
    uses = [line.split("uses: ", 1)[1] for line in lines if "uses: " in line]
    if (lines[0], uses) != (MARKER, 2 * ["%s@%s # %s" % (name, *rows[name]) for name in ACTION_TOKENS.values()]):
        raise AssertionError("the file opens %r and uses %r" % (lines[0], uses))
    for text in ("    branches: ['trunk']", "permissions:", render_run_line("%s/%s" % (PREFIX, RUNNER_KIT)),
                 "          python-version: '%s'" % FLOOR):
        if text not in lines:
            raise AssertionError("the file holds no line %r" % text)
    check_planted("a second render", argv, 0, "ci emit — unchanged · %s" % DEST, base)
    dest.write_bytes(held.replace(b"\n", b"\r\n"))
    check_planted("a second render over CRLF", argv, 0, "ci emit — unchanged · %s" % DEST, base)
    if dest.read_bytes().replace(b"\r\n", b"\n") != held:
        raise AssertionError("a render that changed nothing moved a byte")
    dest.write_bytes(held + b"# an edit\n")
    check_planted("an edit under the marker", argv, 0, "ci emit — wrote · %s" % DEST, base)
    if dest.read_bytes() != held:
        raise AssertionError("the edit was not replaced")
    shutil.rmtree(top / "in" / PREFIX)
    write_runner(top / "in", "scripts/the-bar")
    check_planted("the runner's kit in a folder of the project's own", argv, 0, "ci emit — wrote · %s" % DEST, base)
    if render_run_line("scripts/the-bar") not in dest.read_text(encoding="utf-8").split("\n"):
        raise AssertionError("the job does not run the kit where the receipt says it sits")
    declared = (top / "in" / DEPLOY).read_bytes()
    for name, deploy in (("no-table", b"[gate_runner]\nkind = \"none\"\n"), ("no-file", None)):
        (top / "in" / DEPLOY).write_bytes(declared)
        base = check_fixture_baseline(argv)
        shutil.rmtree(top / "in" / ".github")
        (top / "in" / DEPLOY).unlink()
        if deploy:
            (top / "in" / DEPLOY).write_bytes(deploy)
        check_planted(name, argv, 3, "ci emit — not declared", base)   # the number, not the constant: the outcome row states it too
        if (top / "in" / ".github").exists():
            raise AssertionError("%s · a project that did not opt in was given a file" % name)
    own, folder = "ci emit — not declared · gov-bar.yml is the adopter's own", dest.parent
    folder.mkdir(parents=True)
    for label, planted, want, line in (
            ("no table and a file a render left", held, 3, STALE_LINE), ("the same over CRLF", held.replace(b"\n", b"\r\n"), 3, STALE_LINE),
            ("no table and a file of the project's", b"name: mine\n", 4, own),
            ("the marker on a later line of it", b"name: mine\n# gov:ci-emit\n", 4, own), ("an empty one", b"", 4, own)):
        dest.write_bytes(planted)
        check_planted(label, argv, want, line, base)
        if dest.read_bytes() != planted:
            raise AssertionError("%s · the file was changed" % label)
    dest.unlink()
    dest.mkdir()
    check_planted("no table and a folder of that name", argv, 4, own, base)
    dest.rmdir()
    folder.rmdir()
    (top / "away").mkdir()
    if not build_link(folder, top / "away", True):
        raise AssertionError("this host makes no link to a folder")
    check_planted("no table and a link above no file", argv, 3, "ci emit — not declared", base)
    (top / "away" / dest.name).write_bytes(held)
    check_planted("no table and a link above a file", argv, 4, own, base)


def read_jobs(root):
    """`[(job, runs-on, python-version)]` of the workflow at `root`."""
    text = (root / DEST).read_text(encoding="utf-8")
    return re.findall(r"(?m)^  ([\w-]+):\n    runs-on: (\S+)\n(?:    .*\n)*?          python-version: '([^']*)'$", text)


def run_platform_plants(top, _case):
    """The jobs of a project whose landed policy names its platforms, read by the policy kit; then the floor: of the receipt, of a tree
    that declares its own, and of neither."""
    root = top / "in"
    argv = write_target(root)
    write_landed(root, "")
    check_fixture_baseline(argv)
    both = [("bar-windows-gitbash", "windows-latest", FLOOR), ("bar-linux", "ubuntu-latest", FLOOR)]
    if read_jobs(root) != both:
        raise AssertionError("the default set gives %r" % read_jobs(root))
    reader = load_kit_module(RUNNER_KIT, MATRIX)
    text = (root / DEST).read_text(encoding="utf-8")
    if (DEST, text.count("\n  %s" % reader.CI_JOB), text.count("\n      - name: %s\n" % reader.CI_STEP)) != (reader.CI_WORKFLOW, 2, 2):
        raise AssertionError("the reader of a platform's verdict asks for %s, %s and %r, which are no names of the file" % (
            reader.CI_WORKFLOW, reader.CI_JOB, reader.CI_STEP))
    status, said = run_captured(["check", "--root", HERE.parent])
    held = check_emitted(text, read_action_pins(HERE / PINS), template=True)
    if status or held[0] or len(held[1]) != 4:
        raise AssertionError("the rendered file is no clean subject of the check: %r · %r" % (held, said))
    write_landed(root, "supported = [\"macos\", \"linux\"]\n")
    check_planted("one platform with a row and one with none", argv, 0, "ci emit — macos · no runner row, so no job", 0)
    if read_jobs(root) != both[1:]:
        raise AssertionError("macos and linux give %r" % read_jobs(root))
    write_landed(root, "supported = [\"macos\"]\n")
    check_planted("no platform with a row", argv, 2, "ci emit — refused · the workflow would hold no job", 0)
    write_landed(root, "supported = []\n")
    status, said = run_captured(argv)
    if status != 2 or not said[-1].startswith("ci emit — refused · platforms.supported is set to a refused value at the landed revision: "):
        raise AssertionError("an empty set · exit %d · %r" % (status, said))
    if read_jobs(root) != both[1:]:
        raise AssertionError("a refusal moved the file")
    write_landed(root, "")
    receipt = json.loads((root / RECEIPT).read_text(encoding="utf-8"))
    for label, lost in (("a receipt that records no floor", None), ("a receipt that lacks the field", "gone")):
        receipt["python_floor"] = lost
        if lost:
            del receipt["python_floor"]
        (root / RECEIPT).write_text(json.dumps(receipt), encoding="utf-8", newline="\n")
        status, said = run_captured(argv)
        if status != 2 or not said[-1].startswith("ci emit — refused · %s records no python_floor, and this project declares no floor of "
                                                  "its own: " % RECEIPT):
            raise AssertionError("%s · exit %d · %r" % (label, status, said))
    try:
        floor = load_kit_module(LIB, LIB_FLOOR)
    except LookupError as e:
        print("%s: fixture · a tree that declares its own floor · NOT DRIVEN · %s" % (SAY, e))
        return
    declared = root / floor.derive_lib_rel() / floor.DECLARATION
    declared.parent.mkdir(parents=True)
    declared.write_text("7.3\n", encoding="utf-8", newline="\n")
    check_planted("a tree that declares its own floor", argv, 0, "ci emit — wrote · %s" % DEST, 0)
    if [job[2] for job in read_jobs(root)] != ["7.3", "7.3"]:
        raise AssertionError("the declared floor gives %r" % read_jobs(root))


def build_link(path, to, folder):
    """A link at `path` to `to`, a junction for a folder on Windows, which asks for no right -> whether this host made one."""
    try:
        if folder and os.name == "nt":
            import _winapi
            _winapi.CreateJunction(str(to), str(path))
        else:
            path.symlink_to(to, target_is_directory=folder)
        return True
    except OSError:
        return False


def run_refusal_plants(top, _case):
    """What a render refuses: a workflow that is the project's own, a path that is no file of its own, and a project that does not
    say what goes in. Each leaves what was there."""
    argv, dest = write_target(top / "own"), top / "own" / DEST
    own = "ci emit — refused · %s is there and its first line is not %s, so it is the project's own and stays as it is" % (DEST, MARKER)
    base = check_fixture_baseline(argv)
    for label, held in (("no marker", b"name: mine\n"), ("the marker on a later line", b"name: mine\n# gov:ci-emit\n"),
                        ("a longer first line", b"# gov:ci-emit and more\n"), ("an empty file", b"")):
        dest.write_bytes(held)
        check_planted(label, argv, 2, own, base)
        if dest.read_bytes() != held:
            raise AssertionError("%s · the file was changed" % label)
    dest.unlink()
    dest.mkdir()
    check_planted("a folder of that name", argv, 2, "ci emit — refused · %s is no file" % DEST, base)
    dest.rmdir()
    away = top / "away.yml"
    away.write_bytes(b"# gov:ci-emit\n")
    if build_link(dest, away, False):
        check_planted("a link of that name", argv, 2, "ci emit — refused · %s is a link, and a render writes through none" % DEST, base)
        dest.unlink()
    else:
        print("%s: fixture · a link of that name · NOT DRIVEN · this host makes no file link for this user" % SAY)
    if away.read_bytes() != b"# gov:ci-emit\n":
        raise AssertionError("a render wrote through a link")
    folder = DEST.rsplit("/", 1)[0]
    dest.parent.rmdir()
    (top / "elsewhere").mkdir()
    if not build_link(dest.parent, top / "elsewhere", True):
        raise AssertionError("this host makes no link to a folder")
    check_planted("a link above it", argv, 2, "ci emit — refused · %s is a link, and a render writes through none" % folder, base)
    if list((top / "elsewhere").iterdir()):
        raise AssertionError("a render wrote through a link")
    for label, path, text, line in (
            ("another system", DEPLOY, "[gate_runner.ci]\nsystem = \"jenkins\"\n",
             "[gate_runner.ci].system in %s is 'jenkins', and github-actions is the one system rendered here" % DEPLOY),
            ("no prefix", RECEIPT, "{}", "%s states no install prefix (KeyError)" % RECEIPT)):
        root = top / label.replace(" ", "-")
        argv = write_target(root)
        base = check_fixture_baseline(argv)
        (root / path).write_text(text, encoding="utf-8", newline="\n")
        check_planted(label, argv, 2, "ci emit — refused · %s" % line, base)
    root = top / "no-runner"
    argv, kit = write_target(root), root / PREFIX / RUNNER_KIT
    base = check_fixture_baseline(argv)
    held = (root / DEST).read_bytes()
    shutil.rmtree(kit)
    places = (root / RECEIPT, kit, kit.parent.parent / RUNNER_KIT)
    check_planted("no runner", argv, 2, "ci emit — refused · the merge bar's runner is not in this project: no %s kit holding %s in this "
                  "install: looked in %s, %s and %s" % (RUNNER_KIT, RUNNER, *(place.as_posix() for place in places)), base)
    (root / RECEIPT).write_text(json.dumps({"prefix": ""}), encoding="utf-8", newline="\n")
    (top / RUNNER_KIT).mkdir()
    (top / RUNNER_KIT / RUNNER).write_text("exit 0\n", encoding="utf-8", newline="\n")
    check_planted("a runner beside the project", argv, 2, "ci emit — refused · the merge bar's runner is outside this project, at %s" % (
        top / RUNNER_KIT / RUNNER).as_posix(), base)
    if (root / DEST).read_bytes() != held:
        raise AssertionError("a refused runner moved the file")
    write_runner(root, "%s/%s" % (PREFIX, RUNNER_KIT))
    base = check_fixture_baseline(argv)
    subprocess.run(["git", "-C", str(root), "remote", "set-head", REMOTE, "--delete"], check=True, capture_output=True)
    check_planted("no default branch", argv, 2, "ci emit — refused · the default branch is not known here: run git remote set-head "
                  "%s --auto, or export GOV_DEFAULT_BRANCH=<branch>" % REMOTE, base)


def run_value_plants(top, _case):
    """A branch name and a path of the runner that would be more than text in the workflow: each is refused, and nothing is written.
    A folder of each name that a host can make is planted; the others go to the reader of a value alone."""
    from unittest import mock
    root = top / "values"
    argv = write_target(root)
    base = check_fixture_baseline(argv)
    held = (root / DEST).read_bytes()
    line = "ci emit — refused · {{%s}} would be %s, which holds more than a workflow can take as plain text"
    hostile = ("a'b", "a\"b", "a\nb", "a\n", "a: b", "a #b", "${{github.token}}", "$(id)", "`id`", "a;id", "main*", "!main", "-a", "../a", "")
    for value in hostile:
        if value:   # an empty variable is an unset one, by the ladder's own rule
            with mock.patch.dict(os.environ, GOV_DEFAULT_BRANCH=value):
                check_planted("a branch %s" % json.dumps(value), argv, 2, line % ("DEFAULT_BRANCH", json.dumps(value)), base)
    rows, text = read_action_pins(HERE / PINS), (HERE / "gov-bar.template.yml").read_text(encoding="utf-8")
    for value in (*hostile, "a/../b"):
        try:
            render_template(text, rows, {**CHECK_VALUES, "{{BAR_RUNNER}}": value}, CHECK_JOBS)
        except ValueError as e:
            if "ci emit — refused · %s" % e != line % ("BAR_RUNNER", json.dumps(value)):
                raise AssertionError("a runner %s · %s" % (json.dumps(value), e)) from None
        else:
            raise AssertionError("a runner %s was taken" % json.dumps(value))
    for token, value, values, jobs in (("PYTHON_FLOOR", "3.x' #", {"{{PYTHON_FLOOR}}": "3.x' #"}, CHECK_JOBS),
                                       ("PYTHON_FLOOR", None, {"{{PYTHON_FLOOR}}": None}, CHECK_JOBS),
                                       ("PLATFORM", "a: b", {}, [("a: b", "runner")]), ("RUNS_ON", "[self-hosted]", {}, [("a", "[self-hosted]")])):
        try:
            render_template(text, rows, {**CHECK_VALUES, **values}, jobs)
        except ValueError as e:
            if "ci emit — refused · %s" % e != line % (token, json.dumps(value)):
                raise AssertionError("%s %s · %s" % (token, json.dumps(value), e)) from None
        else:
            raise AssertionError("%s %s was taken" % (token, json.dumps(value)))
    for folder in ("a'b", "a #b", "$(id)", "`id`", "a;id", "!main", "-a"):
        write_runner(root, folder)
        check_planted("a runner's folder %s" % json.dumps(folder), argv, 2, line % ("BAR_RUNNER", json.dumps("%s/%s" % (folder, RUNNER))), base)
    if (root / DEST).read_bytes() != held:
        raise AssertionError("a refused value moved the file")


#: The kit that installs the others, and its engine. It is installed nowhere, so a project's own copy of this file drives no install.
DEPLOYER_KIT, DEPLOYER = "govkit", "govkit.py"


def load_deployer():
    """The deployer's engine as a module, or None where the tree holds none."""
    try:
        engine = resolve_kit_dir(DEPLOYER_KIT, DEPLOYER, HERE.parent.parent) / DEPLOYER
    except LookupError:
        return None
    spec = importlib.util.spec_from_file_location(DEPLOYER_KIT, engine)
    module = importlib.util.module_from_spec(spec)
    sys.modules[DEPLOYER_KIT] = module   # by the name its own siblings import
    spec.loader.exec_module(module)
    return module


def write_commit(root):
    """Everything under `root`, committed in a repository there."""
    for words in (("init", "-q"), ("add", "-A"),
                  ("-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-q", "--allow-empty", "-m", "base")):
        subprocess.run(["git", "-C", str(root), *words], check=True, capture_output=True)


def write_source(root):
    """A tree at `root` that ships this kit alone, as it stands beside this file, and the kit's id. The kits it requires are taken out
    of the copy's descriptor: each asks a project for answers of its own, and none has a part in the render."""
    kit = root / PREFIX / HERE.parent.name
    shutil.copytree(HERE.parent, kit, ignore=shutil.ignore_patterns("__pycache__"))
    text, cut = re.subn(r"(?m)^requires = \[.*\]$", "requires = []", (kit / "kit.toml").read_text(encoding="utf-8"))
    if cut != 1:
        raise AssertionError("the descriptor holds %d line(s) of the kits it requires" % cut)
    (kit / "kit.toml").write_text(text, encoding="utf-8", newline="\n")
    name = tomllib.loads(text)["id"]
    floor = load_kit_module(LIB, LIB_FLOOR)   # which the tree of the deployer that installs this source holds
    declared = root / floor.derive_lib_rel() / floor.DECLARATION
    declared.parent.mkdir(parents=True, exist_ok=True)
    declared.write_text(FLOOR + "\n", encoding="utf-8", newline="\n")
    registry = root / PREFIX / DEPLOYER_KIT / "registry.toml"
    registry.parent.mkdir()
    registry.write_text("[[entry]]\nid = \"%s\"\ndescriptor = \"{prefix}/%s/kit.toml\"\n" % (name, kit.name), encoding="utf-8", newline="\n")
    write_commit(root)
    return name


def write_install_target(root, name, declared):
    """A project at `root` that selected the kit `name` and has installed nothing, with everything a render reads: it holds the table of
    `write_target` where `declared`."""
    write_target(root)
    (root / RECEIPT).unlink()
    # The two kits the render reads that this source does not ship: the runner rows as they stand, and a reader of the catalogue default.
    for home, name_held, text in ((REGISTRY_KIT, REGISTRY, (resolve_kit_dir(REGISTRY_KIT, REGISTRY, HERE.parent) / REGISTRY).read_text(
            encoding="utf-8")), (POLICY_KIT, POLICY_READER, "def read_policy_value(_key, _root):\n    return [\"windows-gitbash\", \"linux\"]\n")):
        (root / PREFIX / home).mkdir(parents=True)
        (root / PREFIX / home / name_held).write_text(text, encoding="utf-8", newline="\n")
    table = (root / DEPLOY).read_text(encoding="utf-8") if declared else ""
    (root / DEPLOY).write_text("prefix = \"%s\"\nkits = [\"%s\"]\n[gate_runner]\nkind = \"none\"\n%s" % (PREFIX, name, table),
                               encoding="utf-8", newline="\n")
    write_commit(root)


def check_deployed(label, verb, deployer, source, target, want, holds, lacks):
    """Run the deployer's `verb`, `apply`, `install` or `update`, of `source` over `target`: AssertionError unless it exits `want`, and
    each of `holds`, the words of one line, stands on a line while each of `lacks` stands on none."""
    said = io.StringIO()
    with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
        status = (deployer.cmd_update(source, target, "HEAD", True) if verb == "update" else
                  deployer.cmd_install(source, target, "default", [], {}) if verb == "install" else
                  deployer.cmd_apply(source, target, "default", [], resume=False))
    lines = said.getvalue().splitlines()
    unmet = [words for words in holds if not any(all(word in line for word in words) for line in lines)]
    found = [word for word in lacks if any(word in line for line in lines)]
    if status != want or unmet or found:
        raise AssertionError("%s · exit %d, not %d · on no line %s · on a line %s · %s" % (label, status, want, unmet, found, " | ".join(lines)))
    print("%s: fixture · %s · %s %d" % (SAY, label, verb, status))


def check_opted_install(deployer, source, root, name):
    """Install the kit `name` of `source` into a project at `root` that asked for the workflow: AssertionError unless it reads as rendered
    and the file is there with its jobs."""
    write_install_target(root, name, True)
    check_deployed("a table", "apply", deployer, source, root, 0, (("CONFIGURE %s: adopter exit 0 — ci-rendered" % name,),),
                   ("%s: not rendered" % DEST, "problem(s)", "ci-not-declared", "landed-but-inert"))
    if [job[2] for job in read_jobs(root)] != [FLOOR, FLOOR]:
        raise AssertionError("the installed file does not take the floor its receipt records: %r" % read_jobs(root))


def write_moved_pin(source, sha):
    """Commit in the tree at `source` that the checkout action is pinned by `sha`, so that an update of any project has this kit to move."""
    pins = source / PREFIX / HERE.parent.name / HERE.name / PINS
    pins.write_text(pins.read_text(encoding="utf-8").replace(read_action_pins(pins)["actions/checkout"][0], sha), encoding="utf-8", newline="\n")
    write_commit(source)


def write_stub_emitter(source, text=""):
    """Commit in the tree at `source` an emitter that is `text`. One of no bytes exits 0 and writes nothing."""
    (source / PREFIX / HERE.parent.name / HERE.name / pathlib.Path(__file__).name).write_text(text, encoding="utf-8", newline="\n")
    write_commit(source)


def check_opted_updates(deployer, source, root, name):
    """Two updates of the project at `root` that `check_opted_install` left. A pin that moved is rendered again and accepted. Then the file
    is gone and the emitter is emptied, so that it exits 0 and writes nothing: that is refused, by the outcome row of exit 0 alone, since
    `update` looks at no rendered file afterwards as `apply` does."""
    ran, moved = "ran %s: " % name, "0" * 40
    write_commit(root)
    write_moved_pin(source, moved)
    check_deployed("a pin that moved", "update", deployer, source, root, 0, ((ran, "-> exit 0 (ci-rendered)"),),
                   ("REFUSED", "problem(s)", "landed-but-inert"))
    if "actions/checkout@%s " % moved not in (root / DEST).read_text(encoding="utf-8"):
        raise AssertionError("the update left the pin it had")
    (root / DEST).unlink()
    write_commit(root)
    write_stub_emitter(source)
    check_deployed("an exit of 0 and no file", "update", deployer, source, root, 1,
                   ((ran, "-> exit 0  REFUSED"), ("'%s'" % name, "exited 0 and no declared outcome accepts that"), ("1 problem(s)",)),
                   ("(ci-rendered)", "ci-not-declared"))


def check_stale_file(deployer, source, top, name):
    """Take the table out of the project `check_opted_install` left under `top`. Each verb fails with the emitter's own line and leaves
    the file, whether the receipt holds its render or never did. Once the file is gone too, an update is accepted, and the receipt keeps
    its row as it stood."""
    root, carried = top / "table", (("Its stderr ended: " + STALE_LINE,),)   # right behind the colon: no earlier word of the run stands there
    held = (root / DEST).read_bytes()
    (root / DEPLOY).write_text((root / DEPLOY).read_text(encoding="utf-8").partition("[gate_runner.ci]")[0], encoding="utf-8", newline="\n")
    write_commit(root)
    write_moved_pin(source, "0" * 40)
    unread = top / "unread"
    write_install_target(unread, name, False)
    (unread / DEST).parent.mkdir(parents=True)
    (unread / DEST).write_bytes(held)
    write_commit(unread)
    for label, verb, target in (("a render whose table is gone", "update", root), ("a render whose table is gone", "apply", root),
                                ("a render whose table is gone", "install", root), ("a render no receipt holds", "apply", unread)):
        check_deployed(label, verb, deployer, source, target, 1, carried, ("ci-not-declared", "ci-file-not-ours", "%s: not rendered" % DEST))
        if (target / DEST).read_bytes() != held:
            raise AssertionError("%s · %s changed the file" % (label, verb))
    (root / DEST).unlink()
    write_commit(root)
    write_moved_pin(source, "1" * 40)
    check_deployed("the file deleted", "update", deployer, source, root, 0,
                   (("ran %s: " % name, "-> exit 3 (ci-not-declared)"), ("KEPT [rendered] %s" % DEST, "without rendering")), ("REFUSED", "problem(s)"))


def check_unmarked_file(deployer, source, root, name):
    """Install and update a project at `root` that asked for no workflow and keeps one of its own under that name: AssertionError where a
    verb fails, calls it stale or changes a byte of it."""
    held = b"name: mine\non: push\n"
    write_install_target(root, name, False)
    (root / DEST).parent.mkdir(parents=True)
    (root / DEST).write_bytes(held)
    write_commit(root)
    stop = ("CONFIGURE %s: adopter exit 4 — ci-file-not-ours [accepted stop]" % name,)
    for verb, holds in (("apply", (stop,)), ("install", (stop, ("outcome: applied",))), ("update", (("ran %s: " % name, "-> exit 4 (ci-file-not-ours)"),))):
        if verb == "update":
            write_commit(root)
            write_moved_pin(source, "0" * 40)
        check_deployed("a workflow of the project's own", verb, deployer, source, root, 0, holds, ("problem(s)", "REFUSED", "gov-bar.yml stale"))
        if (root / DEST).read_bytes() != held:
            raise AssertionError("%s changed the project's own file" % verb)


def check_absent_emitter(deployer, source, top, name):
    """Install the kit `name` twice into a project that asked for no workflow, by an emitter that says nothing and exits as the stop does. Where
    it stays in the project that is the accepted stop. Where it takes itself out first, no row names that run: AssertionError unless it
    fails there."""
    ends, stub = "CONFIGURE %s: adopter exit %d" % (name, EXIT_NOT_DECLARED), "import os\nimport sys\n%s" + "sys.exit(%d)\n" % EXIT_NOT_DECLARED
    lost = "'%s': its adopter exited %d — unclassified" % (name, EXIT_NOT_DECLARED)
    for label, act, want, holds, lacks in (
            ("an emitter that stays", "", 0, ((ends + " — ci-not-declared [accepted stop]",), (DEST, "not rendered")), ("problem(s)",)),
            ("an emitter that is gone", "os.remove(__file__)\n", 1, ((ends,), (lost,), ("'%s'" % DEST, "absent")),
             ("not rendered", "accepted", "ci-not-declared"))):
        root = top / ("gone" if act else "stays")
        write_stub_emitter(source, stub % act)
        write_install_target(root, name, False)
        check_deployed(label, "apply", deployer, source, root, want, holds, lacks)
        if (root / PREFIX / HERE.parent.name / HERE.name / pathlib.Path(__file__).name).exists() is bool(act):
            raise AssertionError("%s · the project holds the emitter where it should not, or lacks it where it should" % label)


def run_apply_plants(top, case):
    """An install of this kit by the deployer's own `apply`, its render run as a project's is. A project that asked for no workflow reads
    an accepted stop. One that asked gets its file, and an `update` renders it again. One that asked and got none fails by the path, by
    the emitter's own refusal and by an emitter that exits 0 and writes nothing. A file that no table asks for fails where a render left
    it, and is no failure where it is the project's. An exit of the stop with no emitter left in the project fails."""
    deployer = load_deployer()
    if deployer is None:
        print("%s: fixture · %s · NOT DRIVEN · no %s kit is in this tree, and it is what installs" % (SAY, case, DEPLOYER_KIT))
        return
    source = top / "source"
    name = write_source(source)
    if case == "apply-unmarked-file":
        check_unmarked_file(deployer, source, top / "own", name)
        return
    if case == "stop-kit-file-absent":
        check_absent_emitter(deployer, source, top, name)
        return
    if case != "apply-not-declared":
        check_opted_install(deployer, source, top / "table", name)
    if case == "apply-stale-file":
        check_stale_file(deployer, source, top, name)
        return
    if case == "apply-opting":
        check_opted_updates(deployer, source, top / "table", name)
        return
    ends = ("CONFIGURE %s: adopter exit " % name, "%s: not rendered" % DEST)
    root = top / "none"
    write_install_target(root, name, case != "apply-not-declared")
    if case == "apply-not-declared":
        check_deployed("no table", "apply", deployer, source, root, 0,
                       ((ends[0] + "3 — ci-not-declared [accepted stop]",), (ends[1], "accepted")), ("problem(s)",))
        if (root / ".github").exists():
            raise AssertionError("a project that did not opt in was given a file")
        return
    subprocess.run(["git", "-C", str(root), "remote", "set-head", REMOTE, "--delete"], check=True, capture_output=True)
    check_deployed("a table and no default branch", "apply", deployer, source, root, 1, ((ends[0] + "2",), ("'%s'" % DEST, "absent")),
                   (ends[1], "ci-not-declared"))
    if (root / DEST).exists():
        raise AssertionError("a refused render left a file")
    root = top / "emptied"
    write_install_target(root, name, True)
    write_stub_emitter(source)
    check_deployed("a table and a render that writes nothing", "apply", deployer, source, root, 1, ((ends[0] + "0",), ("'%s'" % DEST, "absent")),
                   (ends[1], "ci-rendered", "ci-not-declared"))


#: The one kit file a case takes its measure from, the kits its copy reads beside it, and a mailbox that keeps what it was asked.
CURRENCY = "check_currency.py"
MAILBOX = "import pathlib, sys\npathlib.Path(__file__).with_name('posted.txt').write_text(' '.join(sys.argv[1:]))\n"
#: A runner that is the bar's one leg on the releases behind: it says that it ran, and its exit is the leg's.
CURRENCY_BAR = "echo the bar ran\npython \"$(dirname \"$0\")/%s\" --leg\n" % CURRENCY


def read_job_steps(root):
    """Each `run:` of the first job of the workflow at `root`, in its order."""
    text = (root / DEST).read_text(encoding="utf-8").partition(JOBS)[2]
    return re.findall(r"(?m)^        run: (.+)$", text.partition("\n  bar-")[0])


def write_measured_project(world, on_behind, release):
    """The project of `world`, a scratch install of the run-gates kit, landed on its remote with the run-gates and policy kits it runs,
    the bar's runner a stub, and the workflow a render of it wrote. Its policy says `on_behind` and its receipt `release`."""
    root = world.root
    for home in (RUNNER_KIT, POLICY_KIT_HOME):
        kit = resolve_kit_dir(home, {RUNNER_KIT: CURRENCY, POLICY_KIT_HOME: "policy.py"}[home], HERE.parent)
        shutil.copytree(kit, root / PREFIX / home, ignore=shutil.ignore_patterns("__pycache__", "*.test.sh", "fixtures"))
    (root / PREFIX / RUNNER_KIT / RUNNER).write_text(CURRENCY_BAR, encoding="utf-8", newline="\n")
    (root / PREFIX / REGISTRY_KIT).mkdir()
    (root / PREFIX / REGISTRY_KIT / "owner_items.py").write_text(MAILBOX, encoding="utf-8", newline="\n")
    for path, text in (("gate-legs.json", "[]\n"), ("%s/windows-only-legs.txt" % RUNNER_KIT, "# none\n")):   # which name gov's own legs
        (root / PREFIX / path).write_text(text, encoding="utf-8", newline="\n")
    world.write_tags()
    world.write_receipt(release=release, prefix=PREFIX, python_floor=FLOOR)
    (root / DEPLOY).write_text("[gate_runner.ci]\nsystem = \"github-actions\"\n", encoding="utf-8", newline="\n")
    world.write_commit("[currency]\non-behind = \"%s\"\n" % on_behind)
    check_fixture_baseline(["render", "--target", root])
    world.write_commit(message="the workflow")


def run_measured_clone(world, address, bash):
    """A fresh clone of the project of `world`, whose receipt names the kits' repository at `address`, as a runner's checkout leaves it,
    and the workflow's own lines after that run in it by `bash` -> `(the clone, the exit and the lines of each)`."""
    clone = world.top / "clone"
    for words in (("clone", "-q", "-o", REMOTE, world.origin.as_uri(), str(clone)),
                  ("-C", str(clone), "config", "url.%s.insteadOf" % world.hub.as_posix(), address)):
        subprocess.run(["git", *words], check=True, capture_output=True)
    return clone, [run_job_line(clone, bash, line) for line in read_job_steps(clone)[2:]]


def run_job_line(clone, bash, line):
    """`(exit, its lines)` of one `run:` line in `clone`, by `bash` with the options a runner gives it."""
    p = subprocess.run([bash, "--noprofile", "--norc", "-eo", "pipefail", "-c", line], cwd=clone, stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout.splitlines()


def run_measure_plants(top, _case):
    """The workflow's own lines in a fresh clone, which holds no record: under `red` the bar's leg grades the count, an install within its
    bound passes and one over it fails by its number, and under `owner-item` over the bound nothing is raised and the bar runs. A kit
    without the program, and a program that fails, end no job. Then the plain bar of `run-held-wsl.sh`, over the same clone."""
    from unittest import mock
    currency = load_kit_module(RUNNER_KIT, CURRENCY)
    bash = load_kit_module(REGISTRY_KIT, "hosts.py").resolve_bash()
    (top / "bin").mkdir()   # the interpreter the job's own setup step puts on the path
    (top / "bin/python").write_text("#!/bin/sh\nexec \"%s\" \"$@\"\n" % pathlib.Path(sys.executable).as_posix(), encoding="utf-8", newline="\n")
    (top / "bin/python").chmod(0o755)
    config = {"GIT_CONFIG_COUNT": str(len(currency.FX_CONFIG)), **{"GIT_CONFIG_%s_%d" % (part, n): pair[at] for n, pair in enumerate(
        currency.FX_CONFIG) for at, part in enumerate(("KEY", "VALUE"))}}
    ran, tags = "the bar ran", currency.FX_TAGS
    with mock.patch.dict(os.environ, {**config, "PATH": os.pathsep.join((str(top / "bin"), os.environ.get("PATH", "")))}):
        for n, (label, value, release, want, line) in enumerate((
                ("red, one release behind", "red", tags[4], 0, "currency — within · behind 1 · from %s · newest %s" % (tags[4], tags[5])),
                ("red, five releases behind", "red", tags[0], 1, "currency — RED · behind 5, over currency.max-behind 2 · from %s · newest %s" % (
                    tags[0], tags[5])),
                ("owner-item, five releases behind", "owner-item", tags[0], 0, "currency — not armed: currency.on-behind is owner-item"))):
            (top / str(n)).mkdir()
            world = currency.CurrencyWorld(label, top / str(n))
            write_measured_project(world, value, release)
            clone, (*measured, bar) = run_measured_clone(world, currency.FX_ADDRESS, bash)
            posted = clone / PREFIX / REGISTRY_KIT / "posted.txt"
            if any(status for status, _said in measured) or bar != (want, [ran, line]) or posted.exists():
                raise AssertionError("%s · the measure %r · the bar %r · an item %s" % (label, measured, bar, "raised" if posted.exists() else "not raised"))
            print("%s: fixture · %s · the bar's leg %d" % (SAY, label, bar[0]))
            if n == 0:
                run_half_plant(world, clone, bash, line)
        program = clone / PREFIX / RUNNER_KIT / CURRENCY
        for label, act in (("a program that fails", lambda: program.write_text("raise SystemExit(1)\n", encoding="utf-8", newline="\n")),
                           ("no program", program.unlink)):
            act()
            status, said = run_job_line(clone, bash, read_job_steps(clone)[2])
            if status:
                raise AssertionError("%s ended the job by %d · %r" % (label, status, said))
            print("%s: fixture · %s · the step 0" % (SAY, label))


def run_half_plant(world, clone, bash, line):
    """The function `run_half` of the held runner over `clone`, its record deleted first, by the word `bar`: the leg grades what it
    measured."""
    shutil.rmtree(clone / ".git/govkit")
    out = world.top / "half"
    kit = "%s/%s" % (PREFIX, RUNNER_KIT)
    script = "set +e +o pipefail\neval \"$(sed -n '/^run_half() {/,/^}/p' %s/run-held-wsl.sh)\"\nPYBIN=python KITREL=%s MANIFEST_REL=%s/gate-legs.json\n" \
             "run_half linux \"$PWD\" '%s' bar fx\n" % (kit, kit, PREFIX, out.as_posix())
    status, said = run_job_line(clone, bash, script)
    bar = (out / "stdout").read_text(encoding="utf-8").splitlines() if (out / "stdout").is_file() else []
    if status or bar[-1:] != [line]:
        raise AssertionError("the plain bar of the held runner · exit %d · %r · %r" % (status, said, bar))
    print("%s: fixture · the plain bar of the held runner · the bar's leg graded" % SAY)


CASES = {
    "pins": ("a uses: that is not its row", run_check_plants),
    "permissions": ("a token wider than read", run_check_plants),
    "rows": ("a row nothing uses, and a check that read nothing", run_check_plants),
    "malformed": ("a declaration or a template that does not hold", run_check_plants),
    "render": ("a project that opted in, and two that did not", run_render_plants),
    "platforms": ("a job for each platform, at the floor", run_platform_plants),
    "currency": ("a fresh clone whose bar grades the releases behind", run_measure_plants),
    "refusals": ("what a render leaves as it is", run_refusal_plants),
    "values": ("a branch and a path that are more than text", run_value_plants),
    "apply-not-declared": ("an install that asked for no workflow", run_apply_plants),
    "apply-opting": ("an install that asked for one, and its updates", run_apply_plants),
    "apply-render-lost": ("an install that asked for one and got none", run_apply_plants),
    "apply-stale-file": ("a render whose table is gone", run_apply_plants),
    "apply-unmarked-file": ("a workflow of the project's own under that name", run_apply_plants),
    "stop-kit-file-absent": ("an exit of the stop with the emitter gone", run_apply_plants),
    RED_CASE: ("a plant over a copy that was red before it", run_check_plants),
}


def run_case(case, whole=False):
    """The case in a scratch folder of its own, with no git setting of this machine -> 0 held, 1 missed, its reason printed.
    `RED_CASE` misses by its baseline. Named alone it answers so, exit 1; in the `whole` set that miss is what holds it, and a
    miss for any other reason, or none, is the set's."""
    from unittest import mock
    env = {k: v for k, v in os.environ.items() if not k.startswith(("GIT_", "GOV_"))}
    # A case installs this checkout, which is past every release; the deployer reads that word here and in a child alike.
    env.update(GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1", GOVKIT_INSTALL_FROM="any-commit")
    text, run = CASES[case]
    why = None
    # Only the case of the platforms lands a policy to read; elsewhere the catalogue's default is what the reader answers.
    policy = contextlib.nullcontext() if case == "platforms" else mock.patch.object(
        sys.modules[__name__], "read_supported_platforms", lambda _target: ["windows-gitbash", "linux"])
    try:
        with tempfile.TemporaryDirectory(prefix="ce-") as top, mock.patch.dict(os.environ, env, clear=True), policy:
            run(pathlib.Path(top).resolve(), case)
    except Exception as e:   # one broken case must not hide the ones after it
        if not isinstance(e, AssertionError):
            traceback.print_exc(file=sys.stdout)
        why = str(e) if isinstance(e, AssertionError) else "it raised"
    if whole and case == RED_CASE:
        if why and RED_WHY.fullmatch(why):
            why, text = None, "%s misses by it: %s" % (text, why)
        else:
            why = "%s was not stopped by its baseline: %s" % (text, why or "it held")
    if why is not None:
        print("%s: fixture · %s · MISSED · %s" % (SAY, case, why))
        return 1
    print("%s: fixture · %s · held · %s" % (SAY, case, text), flush=True)
    return 0


def run_fixture(argv):
    """`--fixture`: one case or every one -> 0 where each held, else 1."""
    ap = argparse.ArgumentParser(prog="ci_emit.py --fixture", description="Run the cases of the render and the check.")
    ap.add_argument("--case", choices=list(CASES), help="one case, where %s exits 1 by its baseline" % RED_CASE)
    case = ap.parse_args(argv).case
    names = [case] if case else list(CASES)
    missed = [name for name in names if run_case(name, whole=not case)]
    print("%s: fixture · %d case(s) · %d missed%s" % (SAY, len(names), len(missed), "".join(" " + name for name in missed)))
    return 1 if missed else 0


def main(argv):
    """The command line -> the exit."""
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):   # a case runs a verb under a captured stream
            stream.reconfigure(encoding="utf-8", errors="replace", newline="\n")
    if argv[:1] == ["--fixture"]:
        return run_fixture(argv[1:])
    ap = argparse.ArgumentParser(prog="ci_emit.py", description="Render the merge bar as a workflow, or check what one uses.")
    sub = ap.add_subparsers(dest="verb", required=True)
    sub.add_parser("render", help="write the workflow of a project that declares one").add_argument("--target", required=True)
    pc = sub.add_parser("check", help="hold each uses: and each permissions: to the declaration")
    pc.add_argument("--root", default=str(HERE.parent), help="the kit folder, this one by default")
    pc.add_argument("--workflow", action="append", default=[], help="a workflow file to read too")
    args = ap.parse_args(argv)
    try:
        if args.verb == "check":
            return print_check(pathlib.Path(args.root), args.workflow)
        status, said = write_workflow(pathlib.Path(args.target))
        print("%s — %s" % (SAY, said), file=sys.stderr if said == STALE else sys.stdout)
        return status
    except (ValueError, OSError) as e:
        print("%s — refused · %s" % (SAY, e), file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
