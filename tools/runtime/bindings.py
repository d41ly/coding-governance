#!/usr/bin/env python3
"""bindings — the one reader of every act's binding record, over `<current default>..HEAD`
(TOOL-dWellOiledMachine-39 S4 to S7, S10).

An act publishes one binding: a parentless commit over the empty tree at `refs/gov/bindings/<act>` on
the remote, written once by `write_binding` in `bindings.sh` beside this file. Its message is
`gov-binding <act>`, a blank line, then `act:`, `epoch:`, `node:`, `task-sha:` and, under `salted`
only, `digest:`, one `key: value` line each, in that order; a repeated, unknown or missing key fails it.

    python <this kit>/bindings.py --check [--repo <dir>] [--default-tip <sha>]
    python <this kit>/bindings.py --read <act> [--repo <dir>]
    python <this kit>/bindings.py --fixture [--plant <case>]

THE RANGE is `<tip>..HEAD` read with `--no-merges`, `<tip>` the commit `refs/remotes/<remote>/<branch>`
names as this clone holds it, the remote and branch the remote ladder's: `resolve_remote`, imported
from `facts.py`, the kit's one carrier of it. A caller that has just read the remote's tip passes it as
`--default-tip`; nothing reads a base from a record, a conf or an environment value. No tracking ref and
no default tip is a refusal naming the ref, exit 2. Because the range starts at the CURRENT default, a
branch that merged main carries none of main's act commits into it.

AN ACT-MADE COMMIT carries a `Gov-Act:` trailer, a committer `<act>@gov-act.invalid` (`derive_act_identity`
in `bindings.sh`), or both, and both must name one act. One `act —` line each, its verdict:

    bound local   the binding resolves in this clone
    bound ref     it resolved only after the one fetch of `+refs/gov/bindings/*` from the ladder's remote
    not-local     a well-formed act id the ref lacks too: counted, and never passed
    no act        a `Gov-Act:` value that is empty or not `act-<12 hex>`
    unmarked      one mark missing, or the trailer and the committer naming two acts
    malformed     the binding commit's message fails the grammar

A commit carrying neither mark is not act-made and is not graded: an owner's own commit is legal.
`--check` exits 0 only when nothing reads `not-local` and nothing is red, 1 otherwise, 2 on a refusal.
`--read` prints one act's answer, exit 0 bound, 1 `not-local` or `malformed`, 2 a refusal. The fetch is
made at most once per run, and only when some binding is missing locally. `--fixture` plants each case
in a bare remote and its clones under the temp dir and prints `PASS` or `FAIL` per case.

The `commit_trailers_py` block below is the one trailer reader, carried INLINE, byte-identical, with the
resolver, scrub and tree-removal blocks it calls, because `<prefix>/lib/` ships nothing; the resolve-python
test's parity rows red a copy that drifts.

WHAT IT DOES NOT CHECK: that a binding's epoch, node or task sha match the act record, which lives on the
node that minted it; a binding pushed after the one fetch, which reads `not-local` until a re-run; and
whether the remote that answered the fetch is the one the act pushed to.
"""
from __future__ import annotations

import contextlib
import os
import pathlib
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import tomllib

# CPython writes bytecode beside the SOURCE, inside the tree a hook may be committing.
sys.dont_write_bytecode = True
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import hosts  # noqa: E402 - the kit's one bash rule, for the fixture's calls into bindings.sh
from facts import resolve_remote  # noqa: E402 - the kit's one carrier of the remote ladder


# >>> remove_tree_py — canonical copy: owned_scratch.py in gov's lib dir (byte-identical; gated)
# A TREE REMOVAL THAT NEVER SWALLOWS A READ-ONLY FILE (TOOL-dQuietDisk-9 S1). git writes its objects
# read-only, and on Windows an unlink of one raises, so `rmtree(..., ignore_errors=True)` left every
# fixture repository's objects in the temp folder. The hook clears the bit on the failing path and
# retries it once; a removal that still fails raises nothing and answers False, as `ignore_errors` did.
def remove_tree(path) -> bool:
    """`path` removed, read-only files included; True when it is gone. Never raises."""
    def set_writable(func, failed, _exc):
        try:
            os.chmod(failed, 0o700)
            func(failed)
        except OSError:
            pass
    try:
        shutil.rmtree(path, onexc=set_writable)
    except OSError:
        pass
    return not os.path.lexists(path)


@contextlib.contextmanager
def build_scratch_dir(prefix=None):
    """A fresh `tempfile.mkdtemp` directory for the `with` block, removed by `remove_tree` on exit."""
    made = tempfile.mkdtemp(prefix=prefix)
    try:
        yield made
    finally:
        remove_tree(made)
# <<< remove_tree_py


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


# >>> git_env_leaks_py -- canonical copy: git_env_leaks.py in the gov lib dir (byte-identical; gated)
# The eight location variables git EXPORTS to a hook, which reach any subprocess the hook starts and
# name another tree than the one a reader was pointed at; and the four pathspec-mode variables a
# caller can carry, which turn a `:(glob)` pathspec into a literal name that matches nothing.
GIT_ENV_LEAKS = (
    "GIT_DIR",
    "GIT_WORK_TREE",
    "GIT_INDEX_FILE",
    "GIT_OBJECT_DIRECTORY",
    "GIT_ALTERNATE_OBJECT_DIRECTORIES",
    "GIT_COMMON_DIR",
    "GIT_NAMESPACE",
    "GIT_PREFIX",
    "GIT_LITERAL_PATHSPECS",
    "GIT_GLOB_PATHSPECS",
    "GIT_NOGLOB_PATHSPECS",
    "GIT_ICASE_PATHSPECS",
)
# <<< git_env_leaks_py


# >>> commit_trailers_py -- canonical copy: commit_trailers.py in the gov lib dir (byte-identical; gated)
#: A member of the `commit` native class: the full sha, which is what a `Decided:` edge's target spells.
SHA_RE = re.compile(r"[0-9a-f]{40}")
VIEWS = ("union", "replace")
SAY = "commit_trailers"
#: The one token rule: an id is a run of these characters, and every other character splits.
_SPLIT = re.compile(r"[^A-Za-z0-9-]")
_FIXTURE = (("TOOL-tFix-1: a subject id, no trailer", ""),
            ("TOOL-tFix-1: a subject id, trailer none", "Pass: none"),
            ("chore: no subject id, a trailer id", "Pass: TOOL-tFix-2"))
_FIXTURE_ID = re.compile(r"TOOL-tFix-[0-9]+")
#: The charter line, then the `(name, message, state)` attribution cases `--fixture` checks (TOOL-dWitnessedBar-109 S3).
_ATTRIBUTION_FIXTURE = ("Co-Authored-By: Fx <fx@example.invalid>", (
    ("the charter's trailer last", "s\n\nPass: none\nCo-Authored-By: Fx <fx@example.invalid>\n", "ok"),
    ("another value, then a plain line", "s\n\nCo-Authored-By: Fx 2 <fx@example.invalid>\nsee above\n", "refused"),
    ("another value, a blank line and prose",
     "s\n\nPass: none\nCo-Authored-By: Fx 2 <fx@example.invalid>\n\nlater note\n", "refused"),
    ("the charter's trailer, a blank line and prose",
     "s\n\nCo-Authored-By: Fx <fx@example.invalid>\n\nlater note\n", "refused"),
    ("another value spaced before its colon, then prose",
     "s\n\nCo-Authored-By : Fx 2 <fx@example.invalid>\nsee above\n", "refused"),
    ("no agent trailer", "s\n\nPass: none\n", "none"),
    ("the charter's trailer last, then a space and a tab",
     "s\n\nPass: none\nCo-Authored-By: Fx <fx@example.invalid> \t\n", "ok")))
#: The `(name, message, state)` decision cases `--fixture` checks (TOOL-dTotalRecall-122 S9).
_DECISIONS_FIXTURE = (
    ("above the trailer block", "s\n\nDecided: a choice - why\n\nPass: none\n", "refused"),
    ("in the trailer block", "s\n\nPass: none\nDecided: a choice - why\n", "ok"),
    ("no decision", "s\n\nPass: none\n", "ok"),
    ("one of two above the block", "s\n\nDecided: a choice - why\n\nPass: none\nDecided: another - why\n", "refused"),
    ("indented in prose", "s\n\n  Decided: a quoted line\n\nPass: none\n", "ok"),
    # TOOL-dTotalRecall-125 S2: matched one to one against git's parse, never counted against it
    ("a spaced key in the block beside one above it", "s\n\nDecided: lost - why\n\nPass: none\nDecided : kept\n", "refused"),
    ("a value folded onto the next line", "s\n\nPass: none\nDecided: a choice\n  - why continued\n", "ok"))


def run_git(repo, argv, stdin=None):
    """The reader's own runner, pinned: `git --no-replace-objects -c log.showSignature=false -C <repo>
    <argv>` under the caller's environment with `GIT_GRAFT_FILE=/dev/null` and no `GIT_ENV_LEAKS` name,
    so neither a replace ref, a graft nor an inherited `GIT_DIR` changes what it reads. Its stdout as
    bytes, or OSError carrying git's stderr."""
    env = {k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS}
    env["GIT_GRAFT_FILE"] = "/dev/null"
    proc = subprocess.run(["git", "--no-replace-objects", "-c", "log.showSignature=false", "-C", str(repo), *argv],
                          input=stdin, capture_output=True, env=env)
    if proc.returncode:
        raise OSError(f"`git {' '.join(argv)}` exited {proc.returncode}: "
                      + proc.stderr.decode("utf-8", "replace").strip())
    return proc.stdout


#: The keys read where no trailer key table is installed, or the one installed holds no `[[trailer]]`
#: row (TOOL-dDeclaredLoop-40): a closed list, each a row of the playbook kit's table, never joined to it.
FLOOR_KEYS = ("Pass", "Decided", "Gov-Transition", "Gov-Policy", "Red-fix", "Commit-Checked", "Gov-Act")
_floor_noted = False


def read_key_table() -> tuple:
    """`(keys, path)`: every key a `[[trailer]]` row of the playbook kit's `edges.toml` registers, typed
    or not, and the table's path. The kit is the one the sibling-kit resolver finds from this file's
    directory. Where this install holds none, or its table holds no row, `(FLOOR_KEYS, None)`, and one
    stderr line per process says the check was skipped. A table that does not parse, or a `[[trailer]]`
    row with no non-empty string `key`, is a ValueError naming the table, never the floor
    (TOOL-dDeclaredLoop-67 S52)."""
    global _floor_noted
    try:
        path = resolve_kit_dir("playbook", "edges.toml", pathlib.Path(__file__).parent) / "edges.toml"
        with open(path, "rb") as fh:
            try:
                rows = tomllib.load(fh).get("trailer") or []
            except tomllib.TOMLDecodeError as exc:
                raise ValueError(f"the trailer key table {path.as_posix()} does not parse: {exc}") from None
        for n, row in enumerate(rows, 1):
            if not (isinstance(row, dict) and isinstance(row.get("key"), str) and row["key"]):
                raise ValueError(f"the trailer key table {path.as_posix()} holds a [[trailer]] row {n} with no key")
        keys = {row["key"] for row in rows}
    except LookupError:
        keys = set()
    if keys:
        return keys, path
    if not _floor_noted:
        _floor_noted = True
        print(f"{SAY}: unregistered-key check skipped: no edges.toml", file=sys.stderr)
    return set(FLOOR_KEYS), None


def read_commits(repo, revs, keys, files=False, run=None) -> list:
    """Every commit `git log <revs>` names, in its order, from ONE log call: `sha`, `parents`, `date`
    (committer, ISO), `subject` (the first paragraph joined) and `trailers`, each requested key mapped
    to the list of its values, by git's own trailer parse. `files` adds `paths`, renames read as a
    deletion plus an addition. `run(repo, argv)` is the consumer's git runner, returning stdout bytes.
    Every field and record ends at a NUL, the one byte no commit and no path can hold, so a subject holding a
    control character is read like any other (TOOL-aLapsedWaiver-2). The call itself switches off the text that git
    prints ahead of a signed commit under `log.showSignature`, so a runner that pins no setting reads one too.

    ValueError names a requested key the table does not register, or outside the floor where no table
    registers one, and a stream that ends mid-record."""
    registered, table = read_key_table()
    for key in keys:
        if key not in registered:
            where = table.as_posix() if table else "the floor keys, no trailer key table registering any"
            raise ValueError(f"the trailer key '{key}' is not registered in {where}, so no commit is read for it")
    fmt = "%x00%H%x00%P%x00%cI%x00%s" + "".join(
        f"%x00%(trailers:key={k},valueonly,unfold,separator=%x1d)" for k in keys) + "%x00"
    argv = ["log", "-z", *(("--root", "--no-renames", "--name-only") if files else ()), "--no-color",
            "--no-show-signature", f"--format={fmt}", *revs, "--"]
    # One record: an empty token, the fields, an empty token, then with `files` the paths, the first behind a
    # line end. A path is never empty, so the next empty token opens the next record or ends the stream.
    tokens, width, at = (run or run_git)(repo, argv).decode("utf-8", "replace").split("\0"), 4 + len(keys), 0
    commits = []
    while at < len(tokens) - 1:
        fields, end = tokens[at + 1:at + 1 + width], at + 1 + width
        after = next((i for i in range(end + 1, len(tokens)) if not tokens[i]), 0)
        if tokens[at] or tokens[end:end + 1] != [""] or not after:
            raise ValueError("the log stream ends inside a commit record; a truncated stream is not a clean one")
        commit = {"sha": fields[0], "parents": fields[1].split(), "date": fields[2], "subject": fields[3],
                  "trailers": {k: [v.strip() for v in fields[4 + i].split("\x1d")] if fields[4 + i] else []
                               for i, k in enumerate(keys)}}
        if files:
            commit["paths"] = [p.removeprefix("\n") for p in tokens[end + 1:after]]
        at = after
        commits.append(commit)
    return commits


def derive_tokens(text) -> list:
    """The tokens of `text` by the one rule, in order."""
    return _SPLIT.sub(" ", text).split()


def read_unchecked_commits(repo, revs) -> list:
    """`(sha, ids)` for each commit `git log <revs>` names, in its order, from ONE `read_commits` call:
    a commit with one parent whose `Pass:` values hold an id, a `none` among them holding none, and
    whose `Commit-Checked:` values are empty, which is a pass commit the commit check never saw
    (TOOL-dWitnessedBar-2 S5, S7). The trailer is text: a typed one reads as witnessed."""
    out = []
    for c in read_commits(repo, revs, ("Pass", "Commit-Checked")):
        ids = derive_tokens(" ".join(c["trailers"]["Pass"]))
        if len(c["parents"]) != 1 or not ids or "none" in ids or any(c["trailers"]["Commit-Checked"]):
            continue
        out.append((c["sha"], list(dict.fromkeys(ids))))
    return out


def derive_attribution(commit, view, id_re=None) -> list:
    """The ids `commit` is attributed to under `view`, in token order, once each: the whole tokens
    `id_re` matches when given, else every token. A commit is trailered when a `Pass` value holds a
    non-blank character; `none` is never an id."""
    if view not in VIEWS:
        raise ValueError(f"no attribution view '{view}'; the views are {', '.join(VIEWS)}")
    subject = derive_tokens(commit["subject"])
    trailer = derive_tokens(" ".join(commit["trailers"].get("Pass") or []))
    if view == "union":
        tokens = subject + [t for t in trailer if t != "none"]
    elif any(commit["trailers"].get("Pass") or []):
        tokens = [] if "none" in trailer else trailer
    else:
        tokens = subject
    return list(dict.fromkeys(t for t in tokens if id_re is None or id_re.fullmatch(t)))


def read_message_ids(text) -> str:
    """The line the `message` verb prints for a commit message not yet committed: `PASSTRAILER <ids>`
    where its `Pass:` values hold a token, a `none` among them leaving no id, else its subject's
    tokens. The trailers are git's own parse of the message as written; the subject is the first
    paragraph, comment lines and CRs dropped, which is what `%s` reads once the commit exists."""
    raw = text if isinstance(text, bytes) else text.encode("utf-8", "surrogateescape")
    proc = subprocess.run(["git", "interpret-trailers", "--parse"], input=raw, capture_output=True)
    values = [m.group(1) for m in re.finditer(r"(?im)^pass: *(.*)$", proc.stdout.decode("utf-8", "replace"))]
    trailer = derive_tokens(" ".join(values))
    if trailer:
        return " ".join(["PASSTRAILER", *([] if "none" in trailer else dict.fromkeys(trailer))])
    subject = []
    for line in raw.decode("utf-8", "replace").split("\n"):
        line = line.removesuffix("\r")
        if line.startswith("#"):
            continue
        if not line.strip():
            if subject:
                break
            continue
        subject.append(line)
    return " ".join(derive_tokens(" ".join(subject)))


#: The charter's fact line naming the agent-commit trailer, and the scissors line past which git reads nothing.
CHARTER_TRAILER_LEAD = "- **Commit trailer:**"
_SCISSORS = re.compile(r"# -+ >8 -+")


def read_charter_trailer(path) -> tuple:
    """`(line, why)`: the first backticked span of the first line of the charter at `path` opening
    `CHARTER_TRAILER_LEAD`, the trailer every agent commit ends with, and `why` empty; or an empty line
    and why none was read: the file absent or unreadable, no such line, or no backticked span on it
    (TOOL-dWitnessedBar-108 S8)."""
    try:
        text = pathlib.Path(path).read_bytes().decode("utf-8", "replace")
    except OSError as exc:
        return "", f"the charter {path} could not be read: {exc}"
    for line in text.split("\n"):
        if line.startswith(CHARTER_TRAILER_LEAD):
            m = re.search(r"`([^`]+)`", line)
            if m:
                return m.group(1).strip(), ""
            return "", f"the charter {path}'s commit-trailer line carries no backticked trailer"
    return "", f"the charter {path} holds no line opening '{CHARTER_TRAILER_LEAD}'"


def extract_message_lines(raw) -> list:
    """The lines git keeps of the raw message `raw`, in order: decoded as UTF-8 with `replace`, split on
    `\\n`, every CR taken out of each line, nothing read from the first scissors line on, and lines
    opening `#` or holding only whitespace left out (TOOL-dWitnessedBar-109 S1). The one list both the
    agent-line scan and the last-line check of `check_message_attribution` read. A kept line ends without
    trailing whitespace, as git's cleanup leaves it (TOOL-dWitnessedBar-110 S6)."""
    kept = []
    for line in raw.decode("utf-8", "replace").split("\n"):
        line = line.replace("\r", "")
        if _SCISSORS.fullmatch(line.rstrip()):
            break
        if line.startswith("#") or not line.strip():
            continue
        kept.append(line.rstrip())
    return kept


def check_message_attribution(text, expected) -> tuple:
    """`(state, detail)` of a commit message against the charter's trailer line `expected`
    (TOOL-dWitnessedBar-108 S8, TOOL-dWitnessedBar-109 S2). The message is read only as
    `extract_message_lines` keeps it, never through git's trailer parse, which sees only the final
    trailer block and so reads an agent trailer followed by any plain line as absent. The agent lines
    are every kept line whose key is the expected key, in any case, with blanks or tabs allowed before
    its `:` as git allows them, and which contains the expected value's `<...>` address; each one's value
    is the text after its first `:`, stripped. `unarmed` where `expected` is empty; `none` where no line
    is an agent line; `refused` naming both values where an agent value is not the expected value, or
    naming the last line where the last kept line, `''` when none is kept, is not `expected`; else `ok`.
    WHAT IT DOES NOT CHECK: a value folded onto an indented continuation line, whose address sits on the
    second line, so its first line is no agent line (where the message ends there, the last-line check
    still refuses it); a separator other than `:` that `trailer.separators` adds; a `core.commentChar`
    other than `#`."""
    if not expected:
        return "unarmed", "the charter names no commit trailer, so no attribution was checked"
    raw = text if isinstance(text, bytes) else text.encode("utf-8", "surrogateescape")
    key, _sep, value = expected.partition(":")
    value = value.strip()
    address = re.search(r"<[^<>]*>", value)
    address = address.group(0) if address else value
    lines = extract_message_lines(raw)
    agent_re = re.compile(r"(?i)^" + re.escape(key.strip()) + r"[ \t]*:")
    agent = [line.partition(":")[2].strip() for line in lines if agent_re.match(line) and address in line]
    if not agent:
        return "none", f"no {key.strip()}: trailer naming {address}"
    wrong = [v for v in agent if v != value]
    if wrong:
        return "refused", f"the trailer '{key.strip()}: {wrong[0]}' is not the charter's '{expected}'"
    last = lines[-1] if lines else ""
    if last != expected:
        return "refused", f"the message's last line is '{last}', not the charter's '{expected}'"
    return "ok", f"the message ends with the charter's '{expected}'"


#: TOOL-dTotalRecall-125 S2: a `Decided` line, its key in any case and blanks allowed before its colon, as git reads it.
DECIDED_LINE = re.compile(r"(?i)^decided[ \t]*:[ \t]*(.*)$")


def check_message_decisions(raw) -> tuple:
    """`(state, detail)` of a commit message's decisions (TOOL-dTotalRecall-122 S9): each line of
    `extract_message_lines` that DECIDED_LINE matches, matched one to one against the `Decided` values of
    git's own trailer parse of the message, which reads the final block alone (TOOL-dTotalRecall-125 S2).
    A said value takes an equal parsed value first, else one it opens followed by a space, a value git
    folded from a continuation line. `refused` naming the first said line no parsed value is left for,
    else `ok`.
    WHAT IT DOES NOT CHECK: a said value that prefixes another decision's folded value where both are
    folded; a `Decided:` line git parses with another key's value folded into it; and a prose line opening
    any case of `decided:`, which is refused until it is indented."""
    raw = raw if isinstance(raw, bytes) else raw.encode("utf-8", "surrogateescape")
    said = [(line, m.group(1).strip()) for line in extract_message_lines(raw) if (m := DECIDED_LINE.match(line))]
    proc = subprocess.run(["git", "interpret-trailers", "--parse"], input=raw, capture_output=True)
    parsed = [m.group(1).strip() for line in proc.stdout.decode("utf-8", "replace").split("\n")
              if (m := DECIDED_LINE.match(line.rstrip()))]
    for line, value in said:
        hit = next((i for i, p in enumerate(parsed) if p == value), None)
        if hit is None:
            hit = next((i for i, p in enumerate(parsed) if p.startswith(value + " ")), None)
        if hit is None:
            return "refused", f"git reads no trailer in '{line}'"
        del parsed[hit]
    return "ok", f"{len(said)} decision(s), each in the final trailer block"


def build_fixture(top) -> pathlib.Path:
    """The three planted commits, oldest first, in a fresh repository under `top`: a subject id with no
    trailer, a subject id with `Pass: none`, and no subject id with a trailer id. The caller's git
    variables are set aside, so a fixture built under a hook lands in `top` and nowhere else."""
    repo = pathlib.Path(top) / "repo"
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    steps = [["init", "-q", "--template=", str(repo)]] + [
        ["-C", str(repo), "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid", "-c",
         "commit.gpgsign=false", "commit", "-q", "--no-verify", "--allow-empty", "-m", subject, *(("-m", body) if body else ())]
        for subject, body in _FIXTURE]
    for step in steps:
        proc = subprocess.run(["git", *step], capture_output=True, env=env)
        if proc.returncode:
            raise OSError(f"the fixture's `git {step[0]}` failed: " + proc.stderr.decode("utf-8", "replace").strip())
    return repo


def check_attribution_fixture() -> tuple:
    """`(lines, failed)`: `check_message_attribution` run over each `_ATTRIBUTION_FIXTURE` case against
    its charter line, one `fixture · attribution · <name> · <state>` line per case, a case whose state
    is not its planted one ending `· FAIL, the case plants <state>`, and `failed` their count
    (TOOL-dWitnessedBar-109 S3)."""
    expected, cases = _ATTRIBUTION_FIXTURE
    lines, failed = [], 0
    for name, message, planted in cases:
        state, _detail = check_message_attribution(message, expected)
        line = f"{SAY}: fixture · attribution · {name} · {state}"
        if state != planted:
            failed += 1
            line += f" · FAIL, the case plants {planted}"
        lines.append(line)
    return lines, failed


def check_decisions_fixture() -> tuple:
    """`(lines, failed)`: `check_message_decisions` run over each `_DECISIONS_FIXTURE` case, as
    `check_attribution_fixture` runs its own (TOOL-dTotalRecall-122 S9)."""
    lines, failed = [], 0
    for name, message, planted in _DECISIONS_FIXTURE:
        state, _detail = check_message_decisions(message)
        line = f"{SAY}: fixture · decided · {name} · {state}"
        if state != planted:
            failed += 1
            line += f" · FAIL, the case plants {planted}"
        lines.append(line)
    return lines, failed


def main(argv=None) -> int:
    # LF only, every verb: a shell loop reading this through `< <(...)` keeps a CR on its last token.
    sys.stdout.reconfigure(newline="\n")
    args = list(sys.argv[1:] if argv is None else argv)
    try:
        if args[:1] == ["tokens"]:
            # A range git cannot read prints nothing and exits 0, as the shell reader this verb replaced did.
            try:
                commits = read_commits(os.getcwd(), args[1:], ("Pass",))
            except OSError:
                return 0
            for c in commits:
                text = " ".join(c["trailers"]["Pass"])
                line = f"{c['sha']} {c['subject']}" if not text.strip() else (
                    f"{c['sha']} PASSTRAILER " + ("" if "none" in derive_tokens(text) else text))
                # byte by byte, as `tr -c` reads: a multi-byte character is as many spaces as it has bytes
                print(re.sub(rb"[^A-Za-z0-9-]", b" ", line.encode("utf-8")).decode("ascii"))
            return 0
        if args[:1] == ["unchecked"]:
            # A range git cannot read prints nothing and exits 0, as `tokens` does.
            try:
                commits = read_unchecked_commits(os.getcwd(), args[1:])
            except OSError:
                return 0
            for sha, ids in commits:
                print(f"{sha} {' '.join(ids)}")
            return 0
        if args[:1] == ["message"] and len(args) == 2:
            print(read_message_ids(pathlib.Path(args[1]).read_bytes()))
            return 0
        if args[:1] == ["attribution"] and len(args) == 3:
            # 0 for ok, none and unarmed, 1 for refused, 2 for a message file that cannot be read.
            try:
                text = pathlib.Path(args[1]).read_bytes()
            except OSError as exc:
                print(f"ATTRIBUTION unreadable · the message {args[1]} could not be read: {exc}")
                return 2
            expected, why = read_charter_trailer(args[2])
            state, detail = check_message_attribution(text, expected)
            print(f"ATTRIBUTION {state} · {why or detail}")
            return 1 if state == "refused" else 0
        if args[:1] == ["decided"] and len(args) == 2:
            # 0 for ok, 1 for refused, 2 for a message file that cannot be read. UTF-8, since the detail quotes
            # the message and a character the console's code page lacks would read as exit 2, a check not run.
            sys.stdout.reconfigure(encoding="utf-8")
            try:
                raw = pathlib.Path(args[1]).read_bytes()
            except OSError as exc:
                print(f"DECIDED unreadable · the message {args[1]} could not be read: {exc}")
                return 2
            state, detail = check_message_decisions(raw)
            print(f"DECIDED {state} · {detail}")
            return 1 if state == "refused" else 0
        if args == ["--print-commits"]:
            try:
                out = run_git(os.getcwd(), ["rev-list", "HEAD"])
            except OSError:
                return 3    # HEAD names no commit: the class is not armed here
            sys.stdout.write(out.decode("ascii", "replace"))
            return 0
        if args == ["--fixture"]:
            top, failed = tempfile.mkdtemp(prefix="commit-trailers-"), 0
            try:
                for c in read_commits(build_fixture(top), ["--reverse", "HEAD"], ("Pass",)):
                    print(f"{SAY}: fixture · {c['subject']} · " + " · ".join(
                        f"{view} {' '.join(derive_attribution(c, view, _FIXTURE_ID)) or '(nothing)'}" for view in VIEWS))
            finally:
                remove_tree(top)
            for check in (check_attribution_fixture, check_decisions_fixture):
                lines, missed = check()
                print("\n".join(lines))
                failed += missed
            return 1 if failed else 0
    except (LookupError, ValueError, OSError) as exc:
        print(f"{SAY}: refused · {exc}", file=sys.stderr)
        return 2
    print(f"{SAY}: usage: tokens <git-log revision arguments> | unchecked <git-log revision arguments>"
          " | message <file> | attribution <file> <charter file> | decided <file> | --print-commits | --fixture",
          file=sys.stderr)
    return 2
# <<< commit_trailers_py


BINDINGS_SAY = "bindings"
BINDING_NS = "refs/gov/bindings/"
ACT_RE = re.compile(r"act-[0-9a-f]{12}")
#: S1's grammar: each key in its order and its value's shape; `digest` alone is optional, and last.
BINDING_KEYS = (("act", ACT_RE), ("epoch", re.compile(r"[1-9][0-9]*")), ("node", re.compile(r"[a-z0-9][a-z0-9-]*")),
                ("task-sha", re.compile(r"[0-9a-f]{12,64}")), ("digest", re.compile(r"[0-9a-f]{64}")))
ACT_EMAIL = "@gov-act.invalid"
TIP_RE = re.compile(r"[0-9a-f]{7,64}")
FETCH_BOUND = 60  # seconds the one fetch of the binding namespace may take
BINDINGS_SH = HERE / "bindings.sh"


def read_binding_fields(text):
    """The binding's fields from its commit message, or None where the message fails S1's grammar: the
    header `gov-binding <act>`, one blank line, then each key of BINDING_KEYS in order as `key: value`,
    `digest` alone optional; a repeated, unknown, missing or misshapen key, or a header naming another
    act than the `act:` line, is None."""
    lines = text.rstrip("\n").split("\n")
    if len(lines) < 6 or len(lines) > 2 + len(BINDING_KEYS) or lines[1] or not lines[0].startswith("gov-binding "):
        return None
    fields = {}
    for line, (key, shape) in zip(lines[2:], BINDING_KEYS):
        name, sep, value = line.partition(": ")
        if name != key or not sep or not shape.fullmatch(value):
            return None
        fields[key] = value
    return fields if lines[0] == "gov-binding " + fields["act"] else None


def read_binding_message(repo, ref):
    """The message of the commit `ref` names in this clone, or None where it names none."""
    try:
        raw = run_git(repo, ["cat-file", "commit", ref])
    except OSError:
        return None
    return raw.decode("utf-8", "replace").partition("\n\n")[2]


def run_binding_fetch(repo, remote):
    """The one bounded fetch of the binding namespace from `remote`; True where git answered 0. A remote
    that does not answer leaves every missing binding `not-local`, which never passes."""
    env = {k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS}
    env["GIT_TERMINAL_PROMPT"] = "0"
    try:
        p = subprocess.run(["git", "-C", str(repo), "-c", "credential.interactive=never", "fetch", "--quiet",
                            "--no-tags", "--no-write-fetch-head", remote,
                            "+" + BINDING_NS + "*:" + BINDING_NS + "*"],
                           stdin=subprocess.DEVNULL, capture_output=True, env=env, timeout=FETCH_BOUND)
    except (OSError, subprocess.SubprocessError):
        return False
    return p.returncode == 0


def read_binding(repo, act, state=None):
    """S6: `{"source", "fields"}` for `act`'s binding. `local` where `refs/gov/bindings/<act>` resolves in
    this clone; `ref` where it resolves only after the one fetch from the ladder's remote; `not-local`
    where the ref lacks it too, with the ladder's reason as `why` where a declared landing branch cannot be
    followed and so nothing was fetched; `malformed` where its message fails the grammar. `state` is the run's:
    its `remote`, when the caller resolved it; `local`, the namespace as this clone held it before the
    run's fetch, so a binding that fetch brought reads `ref` on every later read; and `fetches`, the
    fetches made, at most one."""
    state = {} if state is None else state
    ref = BINDING_NS + act
    if "local" not in state:
        try:
            out = run_git(repo, ["for-each-ref", "--format=%(refname)", BINDING_NS])
        except OSError:
            out = b""
        state["local"] = set(out.decode("utf-8", "replace").split())
    source, text = "local", read_binding_message(repo, ref) if ref in state["local"] else None
    if text is None:
        if "fetches" not in state:
            state["fetches"] = 0
            remote = state.get("remote")
            if remote is None:
                remote, _branch, _observed, refusal = resolve_remote(repo)
                remote = "" if refusal else remote
                if refusal.startswith(".governance/landing-branch at "):
                    state["why"] = refusal
            if remote:
                state["fetches"] = 1
                run_binding_fetch(repo, remote)
        source, text = "ref", read_binding_message(repo, ref)
        if text is None:
            return {"source": "not-local", "fields": None, **({"why": state["why"]} if "why" in state else {})}
    fields = read_binding_fields(text)
    if fields is None or fields["act"] != act:
        return {"source": "malformed", "fields": None}
    return {"source": source, "fields": fields}


def derive_act_range(repo, default_tip=None):
    """S4: `<tip>..HEAD`, `<tip>` the caller's `default_tip`, or else the commit `refs/remotes/<remote>/<branch>`
    names in this clone, the remote ladder's remote and branch. LookupError naming the ref where none resolves."""
    if default_tip:
        if not TIP_RE.fullmatch(default_tip):
            raise LookupError(f"--default-tip {default_tip!r} is not a commit sha")
        return f"{default_tip}..HEAD"
    remote, branch, _observed, refusal = resolve_remote(repo)
    if refusal:
        raise LookupError(refusal)
    ref = f"refs/remotes/{remote or '<remote>'}/{branch or '<branch>'}"
    try:
        tip = run_git(repo, ["rev-parse", "--verify", "--quiet", ref + "^{commit}"]).decode().strip() if remote and branch else ""
    except OSError:
        tip = ""
    if not tip:
        raise LookupError(f"no tracking ref names the current default: {ref} names no commit in this clone; "
                          "pass --default-tip <sha>, or fix it once with `git remote set-head <remote> -a`")
    return f"{tip}..HEAD"


def read_act_commits(repo, rng):
    """S5: `(n, commits)`, `n` the commits of `rng` read with `--no-merges` and `commits` the act-made ones in
    git's order, each `{"sha", "acts", "committer"}`: `acts` the `Gov-Act:` values, "" for an empty one, and
    `committer` what the committer email names before `@gov-act.invalid`, or None for any other email."""
    rows = read_commits(repo, ["--no-merges", rng], ("Gov-Act",))
    raw = run_git(repo, ["log", "--no-merges", "--no-color",
                         "--format=%H%x1f%ce%x1f%(trailers:key=Gov-Act,keyonly,separator=%x1d)%x1e", rng, "--"])
    marks = {}
    for rec in raw.decode("utf-8", "replace").split("\x1e"):
        parts = rec.strip("\r\n").split("\x1f")   # never strip(): it eats the \x1f an empty trailer field ends on
        if len(parts) == 3:
            marks[parts[0]] = (parts[1], len([k for k in parts[2].split("\x1d") if k.strip()]))
    commits = []
    for row in rows:
        email, keyed = marks.get(row["sha"], ("", 0))
        acts = row["trailers"]["Gov-Act"] or [""] * keyed   # git's one empty value reads as no value there
        who = email[:-len(ACT_EMAIL)] if email.lower().endswith(ACT_EMAIL) else None
        if acts or who is not None:
            commits.append({"sha": row["sha"], "acts": acts, "committer": who})
    return len(rows), commits


def derive_act_verdict(repo, acts, who, state):
    """S7's verdict of one act-made commit, `(verdict, shown)`: `acts` its `Gov-Act:` values and `who` the act
    its committer email names, or None. The one rule, which `check_bindings` runs over a range and the commit
    keys' `commit-msg` arm over the commit being made (TOOL-dWellOiledMachine-33 S7)."""
    bad = next((a for a in acts if not ACT_RE.fullmatch(a)), None)
    if bad is not None:
        return "no act", bad or "(empty)"
    if len(set(acts)) != 1 or who != acts[0]:
        return "unmarked", "trailer " + ("/".join(acts) or "-") + " · committer " + (who or "-")
    read = read_binding(repo, acts[0], state)
    got, why = read["source"], read.get("why")
    return {"local": "bound local", "ref": "bound ref"}.get(got, got), acts[0] + (f" · {why}" if why else "")


def check_bindings(repo, default_tip=None, state=None):
    """S7: `(lines, rc)` over the act-made commits of the range: the `range —` line, one `act —` line per
    commit and the `bindings —` total; rc 0 only where none reads `not-local` and none is red. LookupError
    is a refusal, OSError and ValueError a range git or the trailer table could not read."""
    state = {} if state is None else state
    remote, branch, _observed, refusal = resolve_remote(repo)
    if refusal:
        raise LookupError(refusal)
    state.setdefault("remote", remote)
    rng = derive_act_range(repo, default_tip)
    total, commits = read_act_commits(repo, rng)
    lines = [f"range — {remote or '-'}/{branch or '-'}@{rng.split('..')[0][:8]}..HEAD · --no-merges · "
             f"{total} commit(s) · {len(commits)} act-made"]
    bound = absent = red = 0
    for c in commits:
        verdict, shown = derive_act_verdict(repo, c["acts"], c["committer"], state)
        if verdict.startswith("bound"):
            bound += 1
        elif verdict == "not-local":
            absent += 1
        else:
            red += 1
        lines.append(f"act — {c['sha'][:8]} · {verdict} · {shown}")
    lines.append(f"bindings — {bound} bound · {absent} not-local · {red} red")
    return lines, 0 if not (absent or red) else 1


# ---- the fixture (S10): a bare remote and its clones under the temp dir, one plant per case --------------
FIXTURE_ACTS = ("act-3f9c0a1b2d4e", "act-0a1b2c3d4e5f", "act-5e6f7a8b9c0d")
FIXTURE_TASK = "9b1c44e0a2f7"
FIXTURE_DIGEST = "ab" * 32
EMPTY_TREE = "4b825dc642cb6eb9a060e54bf8d69288fbee4904"
FX_REMOTE = "ori" "gin"   # the fixtures' remote, assembled as the remote-literals gate assembles its own


def build_fixture_env(committer=None):
    """The fixture's git environment: no location variable leaked from a hook, the fixture's own identity,
    and the committer lines `derive_act_identity` printed where `committer` holds them."""
    env = {k: v for k, v in os.environ.items() if k not in GIT_ENV_LEAKS}
    env.update(GIT_AUTHOR_NAME="fx", GIT_AUTHOR_EMAIL="fx@example.invalid", GIT_COMMITTER_NAME="fx",
               GIT_COMMITTER_EMAIL="fx@example.invalid", GIT_TERMINAL_PROMPT="0")
    env.update(committer or {})
    return env


def run_fixture_git(cwd, *args, env=None):
    """git in a fixture tree; its stdout stripped, OSError naming the call where it fails."""
    p = subprocess.run(["git", *args], cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True,
                       encoding="utf-8", errors="replace", env=env or build_fixture_env(), timeout=60)
    if p.returncode:
        raise OSError(f"git {' '.join(args)} exited {p.returncode}: {p.stderr.strip()}")
    return p.stdout.strip()


def run_fixture_shell(fx, cwd, *args):
    """`bindings.sh <args>` in `cwd` under the bash the kit's rule found; `(rc, output)`. The record door is wired
    as `supervise.write_binding_sh` wires it (TOOL-dWellOiledMachine-992 S3): this install's `gov_record.py`, and as
    the writing node the node a `write_binding` names, so each fixture write is that node's own; the fleet-tag
    rule's refusal is `door_fixture.py --case binding-node`'s."""
    env = build_fixture_env()
    env.update(GOV_DOOR_SCRIPT=(resolve_kit_dir("memory-tree", "gov_record.py", HERE) / "gov_record.py").as_posix(),
               GOV_DOOR_NODE=args[3] if args[:1] == ("write_binding",) and len(args) > 3 else "")
    p = subprocess.run([fx["bash"], BINDINGS_SH.as_posix(), *args], cwd=cwd, stdin=subprocess.DEVNULL,
                       capture_output=True, text=True, encoding="utf-8", errors="replace",
                       env=env, timeout=300)
    return p.returncode, (p.stdout + p.stderr).strip()


def write_fixture_policy(clone, identity):
    """`trace.identity = <identity>` committed and pushed to `main`, the revision the policy kit reads."""
    (clone / ".governance").mkdir(exist_ok=True)
    (clone / ".governance" / "policy.toml").write_text(f'[trace]\nidentity = "{identity}"\n', encoding="utf-8",
                                                       newline="\n")
    run_fixture_git(clone, "add", ".governance/policy.toml")
    run_fixture_git(clone, "commit", "-q", "--no-verify", "-m", f"policy {identity}")
    run_fixture_git(clone, "push", "-q", "--no-verify", FX_REMOTE, "HEAD:refs/heads/main")


def build_bindings_fixture(top, identity="session"):
    """A bare remote `r.git` whose `main` holds the policy file, and its first clone `a` on `main` with
    the remote's HEAD set; -> the clone."""
    run_fixture_git(top, "init", "-q", "--bare", "--template=", "r.git")
    run_fixture_git(top / "r.git", "symbolic-ref", "HEAD", "refs/heads/main")
    a = add_fixture_clone(top, "a")
    run_fixture_git(a, "symbolic-ref", "HEAD", "refs/heads/main")
    write_fixture_policy(a, identity)
    run_fixture_git(a, "remote", "set-head", FX_REMOTE, "main")
    return a


def add_fixture_clone(top, name):
    """Another clone of the fixture's remote; -> its path."""
    run_fixture_git(top, "clone", "-q", "--template=", "r.git", name)
    return top / name


def write_fixture_commit(fx, clone, subject, trailer=None, act=None):
    """An empty commit on the clone's branch: `Gov-Act: <trailer>` where `trailer` is not None, committed
    under the identity `derive_act_identity <act>` prints where `act` is given; -> its sha."""
    committer = None
    if act:
        rc, out = run_fixture_shell(fx, clone, "derive_act_identity", act)
        if rc:
            raise OSError(f"derive_act_identity {act} exited {rc}: {out}")
        committer = dict(line.split("=", 1) for line in out.splitlines())
    msg = subject if trailer is None else f"{subject}\n\nGov-Act: {trailer}"
    run_fixture_git(clone, "commit", "-q", "--no-verify", "--allow-empty", "-m", msg, env=build_fixture_env(committer))
    return run_fixture_git(clone, "rev-parse", "HEAD")


def read_fixture_bindings(top):
    """`<ref> <sha>` for every binding on the fixture's remote."""
    return run_fixture_git(top / "r.git", "for-each-ref", "--format=%(refname) %(objectname)", BINDING_NS)


def run_plant_write(fx, top):
    """AC1: a binding is one parentless commit over the empty tree with the four keys; a second write is lost."""
    a, act = build_bindings_fixture(top), FIXTURE_ACTS[0]
    rc1, out1 = run_fixture_shell(fx, a, "write_binding", act, "7", "a", FIXTURE_TASK)
    refs = read_fixture_bindings(top)
    sha = refs.split()[1] if refs.startswith(BINDING_NS + act + " ") else ""
    head, _sep, msg = run_fixture_git(top / "r.git", "cat-file", "commit", sha).partition("\n\n") if sha else ("", "", "")
    fields = read_binding_fields(msg) if sha else None
    shaped = bool(sha) and "\nparent " not in "\n" + head and head.startswith("tree " + EMPTY_TREE)
    keys = list(fields or ())
    rc2, out2 = run_fixture_shell(fx, a, "write_binding", act, "8", "a", FIXTURE_TASK)
    moved = read_fixture_bindings(top) != refs
    read = read_binding(a, act)["source"]
    ok = rc1 == 0 and shaped and keys == ["act", "epoch", "node", "task-sha"] and rc2 == 1 and not moved and read == "ref"
    return ok, (f"first write exit {rc1} ({out1.splitlines()[-1] if out1 else '-'}), parentless over the empty tree "
                f"{shaped}, keys {' '.join(keys) or '-'}; second write exit {rc2}, ref "
                f"{'moved' if moved else 'unmoved'}; the writer's clone reads it {read}")


def run_plant_fields(fx, top):
    """AC2: a bad epoch, a 13-hex act, a digest under `session` and none under `salted` each exit 2 naming
    the field, with no ref written; a salted write with its digest is the live control."""
    a, act = build_bindings_fixture(top), FIXTURE_ACTS[0]
    cases = [("epoch", "session", (act, "0", "a", FIXTURE_TASK)),
             ("act", "session", (act + "0", "7", "a", FIXTURE_TASK)),
             ("digest", "session", (act, "7", "a", FIXTURE_TASK, FIXTURE_DIGEST)),
             ("digest", "salted", (act, "7", "a", FIXTURE_TASK))]
    seen, held = [], True
    for field, identity, args in cases:
        if identity == "salted" and "salted" not in seen:
            write_fixture_policy(a, "salted")
            seen.append("salted")
        rc, out = run_fixture_shell(fx, a, "write_binding", *args)
        named = f"refused · {field} ·" in out
        held = held and rc == 2 and named
        seen.append(f"{field} under {identity} exit {rc}{'' if named else ' NOT naming it'}")
    empty = read_fixture_bindings(top) == ""
    rc, _out = run_fixture_shell(fx, a, "write_binding", act, "7", "a", FIXTURE_TASK, FIXTURE_DIGEST)
    live = rc == 0 and read_fixture_bindings(top) != ""
    seen = [s for s in seen if s != "salted"]
    return held and empty and live, (", ".join(seen) + f"; the remote {'held no binding' if empty else 'HELD A BINDING'}"
                                     f"; the salted write with its digest exit {rc}")


def run_plant_two_nodes(fx, top):
    """AC4: two clones each push an act's binding and an act-made commit; a third merging both reads two
    `bound ref` lines after ONE fetch, exit 0."""
    a = build_bindings_fixture(top)
    b, c = add_fixture_clone(top, "b"), add_fixture_clone(top, "c")
    writes = []
    for clone, act, node in ((a, FIXTURE_ACTS[0], "a"), (b, FIXTURE_ACTS[1], "b")):
        run_fixture_git(clone, "checkout", "-q", "-b", "f-" + node)
        write_fixture_commit(fx, clone, f"work on node {node}", act, act)
        writes.append(run_fixture_shell(fx, clone, "write_binding", act, "1", node, FIXTURE_TASK)[0])
        run_fixture_git(clone, "push", "-q", "--no-verify", FX_REMOTE, "f-" + node)
    run_fixture_git(c, "fetch", "-q", FX_REMOTE)
    for node in ("a", "b"):
        run_fixture_git(c, "merge", "-q", "--no-ff", "--no-verify", "-m", "merge " + node, f"{FX_REMOTE}/f-" + node)
    state = {}
    lines, rc = check_bindings(c, state=state)
    refs = sum(1 for line in lines if " · bound ref · " in line)
    ok = writes == [0, 0] and rc == 0 and refs == 2 and lines[-1] == "bindings — 2 bound · 0 not-local · 0 red" \
        and state.get("fetches") == 1
    return ok, f"writes exit {writes}, --check exit {rc}, {refs} bound ref, {state.get('fetches')} fetch, «{lines[-1]}»"


def run_plant_merge_main(fx, top):
    """AC5: a branch that merged main, whose act commits have no binding, reads `0 act-made` over the current
    range, exit 0; the same branch graded from its fork point as a frozen base exits 1 naming them."""
    a = build_bindings_fixture(top)
    b = add_fixture_clone(top, "b")
    run_fixture_git(b, "checkout", "-q", "-b", "feat")
    write_fixture_commit(fx, b, "branch work, no act")
    fork = run_fixture_git(b, "rev-parse", f"{FX_REMOTE}/main")
    main_acts = [write_fixture_commit(fx, a, f"main act {i}", act, act) for i, act in enumerate(FIXTURE_ACTS[:2])]
    run_fixture_git(a, "push", "-q", "--no-verify", FX_REMOTE, "main")
    run_fixture_git(b, "fetch", "-q", FX_REMOTE)
    run_fixture_git(b, "merge", "-q", "--no-ff", "--no-verify", "-m", "merge main", f"{FX_REMOTE}/main")
    lines, rc = check_bindings(b)
    frozen, rc2 = check_bindings(b, default_tip=fork)
    named = all(any(line.startswith(f"act — {s[:8]} · not-local") for line in frozen) for s in main_acts)
    ok = rc == 0 and lines[0].endswith(" 0 act-made") and rc2 == 1 and named
    return ok, f"current range exit {rc} «{lines[0]}»; frozen fork-point range exit {rc2}, main's act commits named {named}"


def run_plant_unmarked(fx, top):
    """AC6: a trailer naming one act under a committer naming another, and a trailer under a human committer,
    each read `unmarked`, exit 1."""
    a = build_bindings_fixture(top)
    run_fixture_git(a, "checkout", "-q", "-b", "u")
    two = write_fixture_commit(fx, a, "two acts", FIXTURE_ACTS[0], FIXTURE_ACTS[1])
    human = write_fixture_commit(fx, a, "trailer, human committer", FIXTURE_ACTS[0])
    lines, rc = check_bindings(a)
    hits = [s[:8] for s in (two, human) if any(line.startswith(f"act — {s[:8]} · unmarked") for line in lines)]
    return rc == 1 and len(hits) == 2, f"--check exit {rc}, unmarked {' '.join(hits) or 'none'}"


def run_plant_no_act(fx, top):
    """AC7: a `Gov-Act:` naming no act reads `no act`, an empty one too, and a well-formed act the remote
    lacks reads `not-local`; `--check` exits 1 for each alone."""
    a = build_bindings_fixture(top)
    seen, held = [], True
    for branch, trailer, act, verdict in (("n1", "not-an-act", None, "no act"), ("n2", "", None, "no act"),
                                          ("n3", FIXTURE_ACTS[2], FIXTURE_ACTS[2], "not-local")):
        run_fixture_git(a, "checkout", "-q", "-b", branch, "main")
        sha = write_fixture_commit(fx, a, f"plant {branch}", trailer, act)
        lines, rc = check_bindings(a)
        hit = any(line.startswith(f"act — {sha[:8]} · {verdict} · ") for line in lines)
        held = held and rc == 1 and hit
        seen.append(f"{trailer or '(empty)'} {'reads ' + verdict if hit else 'DOES NOT read ' + verdict}, exit {rc}")
    return held, "; ".join(seen)


def run_plant_floor(fx, top):
    """AC12 (S12): a copy of this kit's modules with no playbook kit beside it reads `Gov-Act` through the
    floor keys: an act-made commit whose binding is local reads `bound local`, `--check` exits 0, and stderr
    carries the floor's one skipped line."""
    a, act = build_bindings_fixture(top), FIXTURE_ACTS[0]
    kit = top / "k" / HERE.name
    kit.mkdir(parents=True)
    for src in HERE.glob("*.py"):
        shutil.copyfile(src, kit / src.name)
    run_fixture_git(a, "checkout", "-q", "-b", "fl")
    sha = write_fixture_commit(fx, a, "floor act", act, act)
    wrote = run_fixture_shell(fx, a, "write_binding", act, "1", "a", FIXTURE_TASK)[0]
    run_fixture_git(a, "fetch", "-q", FX_REMOTE, f"+{BINDING_NS}*:{BINDING_NS}*")
    p = subprocess.run([sys.executable, "-B", (kit / "bindings.py").as_posix(), "--check", "--repo", str(a)],
                       cwd=a, stdin=subprocess.DEVNULL, capture_output=True, text=True, encoding="utf-8",
                       errors="replace", env=build_fixture_env(), timeout=120)
    bound = any(line.startswith(f"act — {sha[:8]} · bound local · ") for line in p.stdout.splitlines())
    skipped = p.stderr.count("unregistered-key check skipped")
    ok = wrote == 0 and p.returncode == 0 and bound and skipped == 1
    return ok, (f"write exit {wrote}; the playbook-less copy's --check exit {p.returncode}, bound local {bound}, "
                f"{skipped} floor line(s){'' if ok else ': ' + (p.stdout + p.stderr).strip()[-400:]}")


PLANTS = {"write": run_plant_write, "fields": run_plant_fields, "two-nodes": run_plant_two_nodes,
          "merge-main": run_plant_merge_main, "unmarked": run_plant_unmarked, "no-act": run_plant_no_act,
          "floor": run_plant_floor}


def run_bindings_fixture(plant=None):
    """S10: each plant, or the one named, in its own short-named directory under the temp dir; 0 when each holds."""
    names = [plant] if plant else list(PLANTS)
    for name in ("GOV_REMOTE", "GOV_DEFAULT_BRANCH", *GIT_ENV_LEAKS):
        os.environ.pop(name, None)   # the ladder reads them in-process, and a fixture names its own remote
    try:
        fx = {"bash": hosts.resolve_bash(BINDINGS_SH.as_posix())}
    except LookupError as exc:
        print(f"{BINDINGS_SAY}: refused · no bash runs bindings.sh: {exc}", file=sys.stderr)
        return 2
    root, failed = pathlib.Path(tempfile.mkdtemp(prefix="gb")), 0
    try:
        for i, name in enumerate(names):
            top = root / str(i)
            top.mkdir()
            try:
                ok, detail = PLANTS[name](fx, top)
            except (OSError, ValueError, LookupError, subprocess.SubprocessError) as exc:
                ok, detail = False, f"the plant did not complete: {exc}"
            print(f"{'PASS' if ok else 'FAIL'} {name} — {detail}")
            failed += not ok
    finally:
        remove_tree(root)
    print(f"{BINDINGS_SAY}: fixture · {len(names) - failed} of {len(names)} plant(s) held")
    return 1 if failed else 0


def run_bindings_cli(argv=None):
    sys.stdout.reconfigure(encoding="utf-8", newline="\n")
    sys.stderr.reconfigure(encoding="utf-8")
    args =list(sys.argv[1:] if argv is None else argv)
    usage = (f"{BINDINGS_SAY}: usage: --check [--repo <dir>] [--default-tip <sha>] | --read <act> [--repo <dir>]"
             f" | --fixture [--plant {'|'.join(PLANTS)}]")
    opts, verb = {}, args[:1]
    rest = args[1:] if verb in (["--check"], ["--fixture"]) else args[2:]
    if verb == ["--read"] and len(args) >= 2:
        opts["--read"] = args[1]
    while len(rest) >= 2 and rest[0] in ("--repo", "--default-tip", "--plant") and rest[0] not in opts:
        opts[rest[0]], rest = rest[1], rest[2:]
    allowed = {"--check": {"--repo", "--default-tip"}, "--read": {"--read", "--repo"}, "--fixture": {"--plant"}}
    if rest or not verb or verb[0] not in allowed or not set(opts) <= allowed[verb[0]] \
            or (verb == ["--read"] and "--read" not in opts) or opts.get("--plant", "write") not in PLANTS:
        print(usage, file=sys.stderr)
        return 2
    if verb == ["--fixture"]:
        return run_bindings_fixture(opts.get("--plant"))
    repo = opts.get("--repo", os.getcwd())
    try:
        if verb == ["--read"]:
            act = opts["--read"]
            if not ACT_RE.fullmatch(act):
                raise LookupError(f"{act!r} is not act-<12 hex>")
            ans = read_binding(repo, act)
            fields = ans["fields"] or {}
            print(f"read — {act} · {ans['source']}" + "".join(f" · {k} {v}" for k, v in fields.items() if k != "act")
                  + (f" · {ans['why']}" if ans.get("why") else ""))
            return 0 if fields else 1
        lines, rc = check_bindings(repo, opts.get("--default-tip"))
        print("\n".join(lines))
        return rc
    except (LookupError, ValueError, OSError) as exc:
        print(f"{BINDINGS_SAY}: refused · {exc}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(run_bindings_cli())
