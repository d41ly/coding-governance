#!/usr/bin/env python3
"""extract.py — the runlog kit's transcript extractor (TOOL-dLoggedFlight-6). gov:kit runlog@1.27

The driver's journal lines cover a small share of what a run does. The rest — every tool call, every
owner turn, the compactions, the limits and the token cost — is recorded only in Claude Code's session
transcripts, on the machine that ran the build. This module reads those transcripts and keeps a
STRUCTURAL event list: no command text, no narration, no owner-turn text, no tool output. A command
is classified in memory and the text is dropped; the one command that yields tokens, a driver call,
is passed through the kit's redaction table before its verb and slug are read.

It is the Claude Code adapter and says so: the transcript format is not a contract, eight engine
versions appeared in one month, so unknown keys are tolerated, an unknown record type is counted,
and a torn line lands in the coverage block rather than raising. The rules it applies, and what each
was measured against, are in the kit README's extractor section and the unit's spec; they are not
restated here.

Reading is streamed. `read_records` holds one parsed record at a time, per open file, and it opens
one file at a time; everything the extractor keeps between records is a compact tuple. `parse_record`
is the one place a line becomes a record, which is the seam the self-test counts live records through.

Every path is passed in or resolved from the environment and git; a session id is shape-checked
before it reaches a path, and every constructed path is contained under its root. This file names
nothing outside itself.
"""
from __future__ import annotations

import datetime
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import time
from dataclasses import dataclass

HERE = pathlib.Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

import runlog_lib as rl  # noqa: E402


# A sibling kit's verb is run as a subprocess from the directory this block finds, never imported:
# the orientation report reads the policy kit's reader and budgets and the loop kit's steps through it
# (KICK-dKeptSession-9 S3).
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

SCHEMA = 1
# The CLOSED lists the self-test holds its fixtures against, in both directions: a member with no
# fixture producing it reds, and so does a fixture producing something that is not a member.
KINDS = ("tool", "tool_end", "owner", "keepalive", "compact", "api_error", "limit", "denial",
         "workflow", "agent", "usage", "notice")
CLASSES = ("driver", "git-commit", "git-merge", "git-push", "bar", "test", "read", "write", "edit",
           "workflow", "agent", "cron", "ask", "other")
FLAGS = ("destructive", "piped")
# The orientation class (TOOL-dFurnishedOrders-10 S1), a second reading of one call beside CLASSES: what the call
# was spent on, in the order it is decided. The git subcommands and the two alternations are the baseline
# instrument's, which lives only in the record that measured it.
ORIENTATION_CLASSES = ("state", "locate", "method", "content")
ORIENTATION_GIT_STATE = frozenset({"status", "log", "branch", "worktree", "rev-parse", "fetch", "remote",
                                   "show-ref", "merge-base", "describe"})
ORIENTATION_LOCATE_RE = re.compile(r"LIVE\.md|memory/builds/[^/\s]+/README\.md|memory/ledger|memory/plan|BACKLOG|ASKS"
                                   r"|gen_build_index|ls\s+\S*memory/builds/?(\s|$)")
ORIENTATION_METHOD_RE = re.compile(r"memory/guides/|TEMPLATE-SPEC|HYGIENE|AGENTS\.md|CLAUDE\.md|agents\.template\.md"
                                   r"|SKILL(\.template)?\.md|DECISIONS\.md|\.claude/rules/|\.claude/agents/")
ORIENTATION_PATH_KEYS = ("file_path", "notebook_path", "path", "pattern", "glob")
SOURCES = ("main", "agent", "workflow")
OWNER_VIA = ("typed", "queued", "interrupt")
ATTRIBUTIONS = ("driver", "given", "heuristic")
# The record types a transcript was measured to carry. Anything else is counted by name, never read.
KNOWN_TYPES = frozenset({"user", "assistant", "attachment", "system", "queue-operation", "summary",
                         "last-prompt", "custom-title", "ai-title", "atis-latch", "mode",
                         "file-history-snapshot", "file-history-delta", "frame-link"})

# A session id is a lowercase UUID and nothing else. It becomes a path component, so this shape is the
# gate every id passes before a glob or a write sees it.
SID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
# A value persisted from a transcript's structured fields — a label, a model, a status, a type name.
LABEL_RE = re.compile(r"[A-Za-z0-9._:-]{1,64}")
# A driver call's slug is read by the kit's ONE slug grammar, `rl.SLUG_RE`, the driver's own spelling.
VERB_RE = re.compile(r"--[a-z][a-z-]{1,30}")
NOTIFICATION_RE = re.compile(r"<task-notification>(.*?)</task-notification>", re.S)
TOOL_USE_ID_RE = re.compile(r"<tool-use-id>([A-Za-z0-9_-]{1,80})</tool-use-id>")
STATUS_RE = re.compile(r"<status>([a-z_]{1,20})</status>")
SUMMARY_RE = re.compile(r"<summary>(.*?)</summary>", re.S)
EXIT_CODE_RE = re.compile(r"exit code (-?[0-9]{1,5})", re.I)
RESULT_RC_RE = re.compile(r"Exit code (-?[0-9]{1,5})")
HOOK_LEAD_RE = re.compile(r"\s*(?:Pre|Post)ToolUse:")
LEAD_TAG_RE = re.compile(r"\s*<([a-z][a-z0-9-]{0,40})>")
# One block the desktop app writes into a transcript on its own, its opening tag with or without attributes. Matched
# block after block from the start, never as one repeated pattern: backtracking would stretch a block over the owner's
# words up to a later closing tag.
APP_NOTICE_RE = re.compile(r"\s*<(system-reminder|side-sessions-event)(?:\s[^>]*)?>.*?</\1>\s*", re.S)
EPOCH_RE = re.compile(r"[0-9]{1,12}(?:\.[0-9]{1,9})?")

# The READY witnesses `derive_ready_point` reads: the charter's READY micro-format, list marker
# optional, never the injected placeholder card; and the two words of the kickoff's card append.
READY_TEXT_RE = re.compile(r"^(?:- )?READY — (?!none yet)\S+ · node ", re.M)
READY_CARD_WORDS = ("--card", "--append")
INTERRUPT_LEAD = "[Request interrupted by user"
DRIVER_SCRIPT = "unattended.sh"
#: The driver's verbs that start a run: `--preflight`, and `--open-build`, which commits a build's folder and ends
#: in that same preflight (TOOL-aProppedDoor-2 S10). Every reader of a run's start asks this, in `model.py` too.
OPENING_VERBS = ("--preflight", "--open-build")
BAR_SCRIPT = "run-gates.sh"
GIT_NAMES = frozenset({"git", "git.exe"})
GIT_OPTS_WITH_ARG = frozenset({"-C", "-c", "--git-dir", "--work-tree", "--namespace",
                               "--config-env"})
GIT_CLASSES = {"commit": "git-commit", "merge": "git-merge", "push": "git-push"}
TEST_TAILS = (".test.sh", ".test.py", ".test.js")
TEST_NAMES = frozenset({"selftest.py", "selftest.sh", "pytest"})
SHELL_TOOLS = frozenset({"Bash", "PowerShell"})
WRAP_UP_TOOL = "mcp__ccd_turn__wrap_up"
TOOL_CLASSES = {"Read": "read", "Grep": "read", "Glob": "read", "LS": "read", "NotebookRead": "read",
                "Write": "write", "Edit": "edit", "MultiEdit": "edit", "NotebookEdit": "edit",
                "Workflow": "workflow", "Agent": "agent", "Task": "agent", "CronCreate": "cron",
                "CronDelete": "cron", "CronList": "cron", "AskUserQuestion": "ask"}
# Among a shell command's segments, the class is the FIRST of these that any segment names: a push
# that follows a commit in one `&&` chain is a push.
SHELL_PRIORITY = ("driver", "git-push", "git-merge", "git-commit", "bar", "test")
REPO_KEY_HEX = 16
STATE_DIR_NAME = "runlog"
SESSIONS_DIR = "sessions"
# The harness notices (TOOL-dFurnishedOrders-3): the closed list of their classes, and the classes each value
# of the policy key `notices.record` admits. `none` is the catalogue's default,
# typed here for the tree whose policy kit cannot answer.
NOTICES_DEFAULT = "none"
NOTICE_CLASSES = ("security", "failure", "other")
NOTICE_ADMITS = {"none": (), "security-and-failures": ("security", "failure"), "all": NOTICE_CLASSES}
# The bracket the harness opens a returned result with, its injection guard's form in the group `names`, the `.`
# closing that list in `end`: unmatched, the list was cut at RESULT_LEAD (TOOL-dFurnishedOrders-29 S5).
NOTICE_RE = re.compile(r"\s*\[harness: (?:subagent output matched instruction-shaped pattern\(s\): "
                       r"(?P<names>.*?)(?:(?P<end>\.)(?=\s|$)|$))?", re.S)
NOTICE_CUT = "truncated"
RESULT_LEAD = 200
# A line of a Workflow result's `logs` that carries an agent's bracket, behind the agent's own label (S4).
LOG_NOTICE_RE = re.compile(r"\[(?P<label>[^\]\n]{1,200})\] (?=\[harness: )")
RESULT_TAG_RE = re.compile(r"<result>(.{0,%d})" % RESULT_LEAD, re.S)


@dataclass(frozen=True)
class SessionTree:
    """One session's transcript files. `main` is None when no transcript for `sid` is on this machine."""
    sid: str
    main: pathlib.Path | None = None
    agents: tuple = ()
    workflow_agents: tuple = ()
    workflows: tuple = ()
    copies: int = 0
    escaped: int = 0


# ---------------------------------------------------------------------------------- small values

def parse_time(value) -> float | None:
    """Epoch seconds from an ISO-8601 stamp, an epoch string, or a number (milliseconds when huge)."""
    if isinstance(value, bool) or value is None:
        return None
    if isinstance(value, (int, float)):
        v = float(value)
        return v / 1000.0 if v > 1e11 else v
    if not isinstance(value, str) or not value.strip():
        return None
    s = value.strip()
    if EPOCH_RE.fullmatch(s):
        return float(s)
    try:
        stamp = datetime.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=datetime.timezone.utc)
    return stamp.timestamp()


def _derive_token(value) -> str | None:
    return value if isinstance(value, str) and LABEL_RE.fullmatch(value) else None


def _derive_label(value) -> str | None:
    """A label kept only when it is token-shaped AND the redaction table finds nothing in it."""
    token = _derive_token(value)
    return token if token is not None and not rl.scan_secrets(token) else None


def _derive_int(value) -> int | None:
    return value if isinstance(value, int) and not isinstance(value, bool) else None


def _derive_status(value) -> int | None:
    """An HTTP-style status as an int, whether the transcript wrote it as a number or a string."""
    if isinstance(value, str) and value.isdigit() and len(value) <= 3:
        return int(value)
    return _derive_int(value)


def _derive_hash(text: str) -> bytes:
    return hashlib.sha256(text.strip().encode("utf-8", "surrogatepass")).digest()[:16]


def _check_inside(path: pathlib.Path, root: pathlib.Path) -> bool:
    try:
        return path.resolve().is_relative_to(root)
    except OSError:
        return False


# ---------------------------------------------------------------------------------- locations

# >>> session_glob_py — canonical copy: extract.py in the runlog kit (byte-identical; gated)
def resolve_projects_root(env=None, platform=None, override=None):
    """Where Claude Code keeps its transcripts: `override`, else `$CLAUDE_CONFIG_DIR/projects`, else the
    profile's `.claude/projects`. Every root is read from `env`, so a caller can aim all of them."""
    import os
    import pathlib
    import sys
    if override:
        return pathlib.Path(override)
    env = os.environ if env is None else env
    plat = sys.platform if platform is None else platform
    if env.get("CLAUDE_CONFIG_DIR"):
        return pathlib.Path(env["CLAUDE_CONFIG_DIR"]) / "projects"
    home = (env.get("USERPROFILE") or env.get("HOME")) if plat.startswith("win") else env.get("HOME")
    if not home:
        raise ValueError("runlog: no transcripts root resolves: CLAUDE_CONFIG_DIR and the profile's "
                         "home are both unset; pass --transcripts")
    return pathlib.Path(home) / ".claude" / "projects"


def read_session_hits(sid, projects_root):
    """The main transcripts of `sid`, sorted, found by ONE glob of `<projects_root>/*/<sid>.jsonl`.

    The id is shape-checked before any path sees it, a lowercase UUID, and a hit resolving outside
    the root is refused by name: ValueError for both. No hit is an empty list, a state and not a
    refusal (TOOL-dWellOiledMachine-34 S2)."""
    import pathlib
    import re
    if not isinstance(sid, str) or re.fullmatch(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", sid) is None:
        raise ValueError(f"runlog: {str(sid)[:80]!r} is not a session id; a session id is a lowercase "
                         "UUID, and nothing else reaches a path")
    root = pathlib.Path(projects_root)
    inside = root.resolve()
    hits = sorted(root.glob(f"*/{sid}.jsonl"))
    outside = []
    for hit in hits:
        try:
            if not hit.resolve().is_relative_to(inside):
                outside.append(hit)
        except OSError:
            outside.append(hit)
    if outside:
        raise ValueError(f"runlog: session {sid} resolves outside the transcripts root through "
                         f"{len(outside)} project dir(s), and nothing outside the root is read")
    return hits
# <<< session_glob_py


# >>> node_home_py — canonical copy: node_home.py in gov's lib dir (byte-identical; gated)
def resolve_user_state_dir(override_var, name, env=None, platform=None):
    """The per-user state directory `name`: `env[override_var]` where set, else the platform's
    per-user state dir + `name` — `LOCALAPPDATA` on Windows, `~/Library/Application Support` on macOS,
    `XDG_STATE_HOME` or `~/.local/state` elsewhere. Refuses by name rather than guessing, and refuses a
    RELATIVE override, which would put the state inside whatever tree the command ran in, where git can
    commit it. Raises ValueError naming the variable to set; spawns nothing."""
    import os
    import pathlib
    import sys
    env = os.environ if env is None else env
    plat = sys.platform if platform is None else platform
    override = env.get(override_var)
    if override:
        path = pathlib.Path(override)
        if not path.is_absolute():
            raise ValueError(f"{name}: {override_var} is relative ({override!r}); the directory is "
                             "absolute or its state lands in whatever tree the command ran in")
        return path
    if plat.startswith("win"):
        base = env.get("LOCALAPPDATA")
        if not base:
            raise ValueError(f"{name}: no directory resolves: LOCALAPPDATA is unset; set {override_var}")
        return pathlib.Path(base) / name
    home = env.get("HOME")
    if not home:
        raise ValueError(f"{name}: no directory resolves: HOME is unset; set {override_var}")
    if plat == "darwin":
        return pathlib.Path(home) / "Library" / "Application Support" / name
    xdg = env.get("XDG_STATE_HOME") or os.path.join(home, ".local", "state")
    return pathlib.Path(xdg) / name


def resolve_node_home(env=None, platform=None):
    """The node's one home outside every repository (I5): `GOV_NODE_HOME`, else the per-user state
    dir + `gov`. It holds `profile.toml`, `facts.toml` and `ledgers/`."""
    return resolve_user_state_dir("GOV_NODE_HOME", "gov", env, platform)
# <<< node_home_py


def resolve_state_dir(env=None, platform=None) -> pathlib.Path:
    """The user-profile store: `RUNLOG_STATE_DIR`, else the platform's per-user state dir + `runlog`,
    through the shared `node_home_py` block (TOOL-dWellOiledMachine-61 S1). Refuses by name, and refuses
    a RELATIVE override, which would put extracts inside whatever tree the command ran in."""
    return resolve_user_state_dir("RUNLOG_STATE_DIR", STATE_DIR_NAME, env, platform)


def resolve_repo_key(start=None) -> str:
    """The first 16 hex of sha256 over the NORMALISED git common dir, so every worktree of one clone
    shares one store and two clones never do."""
    common = rl.resolve_journal_root(start).parent
    norm = os.path.normcase(os.path.normpath(str(common))).replace("\\", "/")
    return hashlib.sha256(norm.encode("utf-8")).hexdigest()[:REPO_KEY_HEX]


def build_session_tree(main, copies=1) -> SessionTree:
    """The tree beside a known main transcript: its agents, its workflow agents and its workflow files.

    A file resolving outside the session dir is not listed; it is counted in `escaped`.
    """
    main = pathlib.Path(main)
    sid = main.name[:-len(".jsonl")] if main.name.endswith(".jsonl") else main.stem
    sdir = main.with_name(sid)
    agents, wagents, flows = [], [], []
    escaped = 0
    if sdir.is_dir():
        inside = sdir.resolve()
        sub = sdir / "subagents"
        for path in sorted(sub.rglob("agent-*.jsonl")) if sub.is_dir() else ():
            if not _check_inside(path, inside):
                escaped += 1
                continue
            (wagents if path.relative_to(sub).parts[0] == "workflows" else agents).append(path)
        flow_dir = sdir / "workflows"  # a session transcript dir's own subdir, not the review-harness kit
        for path in sorted(flow_dir.glob("wf_*.json")) if flow_dir.is_dir() else ():
            if not _check_inside(path, inside):
                escaped += 1
                continue
            flows.append(path)
    return SessionTree(sid=sid, main=main, agents=tuple(agents), workflow_agents=tuple(wagents),
                       workflows=tuple(flows), copies=copies, escaped=escaped)


def resolve_session_tree(sid, projects_root) -> SessionTree:
    """The tree for `sid`, found by ONE glob of `<projects_root>/*/<sid>.jsonl`.

    The id is shape-checked before any path sees it, and a hit resolving outside the root is refused
    by name. No hit is a state, not a refusal: the tree comes back with `main` None.
    """
    hits = read_session_hits(sid, projects_root)
    if not hits:
        return SessionTree(sid=sid)
    main = max(hits, key=lambda p: (p.stat().st_size, p.as_posix()))
    return build_session_tree(main, copies=len(hits))


# ---------------------------------------------------------------------------------- the reader

def parse_record(raw) -> dict:
    """One transcript line into a record. Raises ValueError on a line that is not a JSON object."""
    try:
        rec = json.loads(raw)
    except RecursionError as exc:
        raise ValueError("a transcript line nested too deep to parse") from exc
    if not isinstance(rec, dict):
        raise ValueError("a transcript line that is not a JSON object")
    return rec


def _build_file_list(tree: SessionTree) -> list:
    if tree.main is None:
        return []
    return ([("main", tree.main)] + [("agent", p) for p in tree.agents]
            + [("workflow", p) for p in tree.workflow_agents])


def read_records(tree: SessionTree, coverage=None):
    """Yield `(src, file_no, lineno, record)` for every good line, ONE FILE AT A TIME.

    At most one parsed record is alive per open file: the record is handed out and never kept here,
    so what the caller drops is freed. A torn line and an unreadable file are counted into
    `coverage` when one is given, and never raise.
    """
    cov = {} if coverage is None else coverage
    for file_no, (src, path) in enumerate(_build_file_list(tree)):
        try:
            fh = open(path, "rb")
        except OSError:
            cov["unreadable"] = cov.get("unreadable", 0) + 1
            continue
        cov["files"] = cov.get("files", 0) + 1
        with fh:
            for lineno, raw in enumerate(fh, 1):
                if not raw.strip():
                    continue
                try:
                    yield src, file_no, lineno, parse_record(raw)
                except ValueError:
                    cov["torn"] = cov.get("torn", 0) + 1


def read_result_bytes(records):
    """Yield `(kind, id, name, value)` for every tool event of `records`, transcript records in file
    order: `use` per `tool_use` block, its value the call's input as written; `result` per
    `tool_result` block, its value the UTF-8 bytes of its content, a string or the text items of a
    list. The ONE tool-result byte counter (TOOL-dTotalRecall-43 S53), walked by the memory measure's
    `measure_agent_memory` and replay_scorer's `measure_bytes_before_act`."""
    for rec in records:
        msg = rec.get("message") if isinstance(rec, dict) else None
        content = msg.get("content") if isinstance(msg, dict) else None
        for block in content if isinstance(content, list) else ():
            if not isinstance(block, dict):
                continue
            if block.get("type") == "tool_use":
                yield "use", block.get("id"), block.get("name"), block.get("input")
            elif block.get("type") == "tool_result":
                body = block.get("content")
                size = (len(body.encode("utf-8", "surrogatepass")) if isinstance(body, str) else
                        sum(len(item["text"].encode("utf-8", "surrogatepass")) for item in body
                            if isinstance(item, dict) and isinstance(item.get("text"), str))
                        if isinstance(body, list) else 0)
                yield "result", block.get("tool_use_id"), None, size


def _read_json_file(path, coverage) -> dict | None:
    try:
        return parse_record(pathlib.Path(path).read_bytes())
    except OSError:
        coverage["unreadable"] += 1
    except ValueError:
        coverage["torn"] += 1
    return None


# ---------------------------------------------------------------------------------- classification

# >>> invocation_segments -- canonical copy: invocation_segments.py in the gov lib dir (byte-identical; gated)
ENV_ASSIGN_RE = re.compile(r"[A-Za-z_][A-Za-z0-9_]*=.*", re.S)
HEREDOC_RE = re.compile(r"<<-?[ \t]*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1")
WRAPPERS = frozenset({"sudo", "command", "exec", "time", "nice", "env", "nohup"})
INTERPRETERS = frozenset({"bash", "sh", "zsh", "dash", "python", "python3", "py", "node", "pwsh",
                          "powershell"})
SEPARATORS = ("&&", "||", "|&", "|", ";", "&", "\n", "(", ")")
# The characters a separator can start with. The tokenizer tries the separator list only at these, so
# an ordinary character costs one set lookup rather than one `startswith` per separator. Profiled over
# the largest local session, trying the whole list at every character cost more than parsing the JSON.
SEPARATOR_HEADS = frozenset(sep[0] for sep in SEPARATORS)


def _derive_basename(word: str) -> str:
    return word.replace("\\", "/").rsplit("/", 1)[-1]


def _remove_heredocs(command: str) -> str:
    """Drop every heredoc body, delimiter line included. A body is text, never a command."""
    if "<<" not in command:
        return command
    out, pending = [], []
    for line in command.split("\n"):
        if pending:
            if line.strip() == pending[0]:
                pending.pop(0)
            continue
        out.append(line)
        for m in HEREDOC_RE.finditer(line):
            if m.start() > 0 and line[m.start() - 1] == "<":
                continue
            pending.append(m.group(2))
    return "\n".join(out)


def _read_separator(text: str, i: int) -> str | None:
    for sep in SEPARATORS:
        if text.startswith(sep, i):
            if sep == "&" and ((i > 0 and text[i - 1] in "<>") or text.startswith("&>", i)):
                return None
            return sep
    return None


def extract_segments(command: str) -> list:
    """A shell command as `(words, separator-after)` pairs, honouring quotes, escapes and heredocs.

    A mention inside quotes stays inside ONE word and a heredoc body is dropped whole, so a commit
    message that names a destructive command is not one. This is not a shell: `$(...)` inside quotes,
    `bash -c` and `eval` are not descended into, and a call nested in one is not seen.
    """
    text = _remove_heredocs(command)
    segs, words, cur = [], [], []
    in_word = False
    i, n = 0, len(text)
    while i < n:
        ch = text[i]
        if ch == "'":
            j = text.find("'", i + 1)
            j = n if j < 0 else j
            cur.append(text[i + 1:j])
            in_word, i = True, j + 1
            continue
        if ch == '"':
            j, buf = i + 1, []
            while j < n and text[j] != '"':
                if text[j] == "\\" and j + 1 < n and text[j + 1] in '"\\$`':
                    buf.append(text[j + 1])
                    j += 2
                    continue
                buf.append(text[j])
                j += 1
            cur.append("".join(buf))
            in_word, i = True, j + 1
            continue
        if ch == "\\" and i + 1 < n:
            if text[i + 1] != "\n":
                cur.append(text[i + 1])
                in_word = True
            i += 2
            continue
        if ch in " \t\r":
            if in_word:
                words.append("".join(cur))
                cur, in_word = [], False
            i += 1
            continue
        if ch == "#" and not in_word:
            j = text.find("\n", i)
            i = n if j < 0 else j
            continue
        sep = _read_separator(text, i) if ch in SEPARATOR_HEADS else None
        if sep:
            if in_word:
                words.append("".join(cur))
                cur, in_word = [], False
            segs.append((words, sep))
            words = []
            i += len(sep)
            continue
        cur.append(ch)
        in_word = True
        i += 1
    if in_word:
        words.append("".join(cur))
    if words:
        segs.append((words, ""))
    return segs


def _derive_program(words: list) -> int | None:
    """The index of the word a segment RUNS: past env assignments and wrappers, and past an
    interpreter and its options, so `bash -x run.sh` runs `run.sh` and `grep x run.sh` runs grep.
    None when the segment runs inline code (`-c`) or nothing at all."""
    i = 0
    while i < len(words):
        word = words[i]
        if ENV_ASSIGN_RE.fullmatch(word) or word in WRAPPERS:
            i += 1
        elif word == "timeout":
            i += 2 if i + 1 < len(words) and words[i + 1][:1].isdigit() else 1
        else:
            break
    if i >= len(words):
        return None
    if _derive_basename(words[i]).lower().removesuffix(".exe") not in INTERPRETERS:
        return i
    j = i + 1
    while j < len(words) and words[j].startswith("-"):
        if words[j] == "-c":
            return None
        if words[j] == "-m" and j + 1 < len(words):
            return j + 1
        j += 1
    return j if j < len(words) else i
# <<< invocation_segments


def _derive_git_subcommand(args: list) -> tuple:
    i = 0
    while i < len(args):
        a = args[i]
        if a in GIT_OPTS_WITH_ARG:
            i += 2
            continue
        if a.startswith("-"):
            i += 1
            continue
        return a, args[i + 1:]
    return None, []


def _check_destructive(sub, args) -> bool:
    """Whether one git subcommand, with its arguments, throws away work or history."""
    a = set(args)
    if sub == "reset":
        return "--hard" in a
    if sub == "clean":
        return any(x == "--force" or (x.startswith("-") and not x.startswith("--") and "f" in x[1:])
                   for x in args)
    if sub == "push":
        return (bool(a & {"--force", "-f", "--mirror", "--delete", "-d"})
                or any(x.startswith("--force-with-lease") or (not x.startswith("-") and x[:1] in "+:")
                       for x in args if x))
    if sub == "branch":
        return "-D" in a or (bool(a & {"-d", "--delete"}) and bool(a & {"-f", "--force"}))
    if sub == "checkout":
        return bool(a & {"-f", "--force", "--", "."})
    if sub == "restore":
        return not (a & {"--staged", "-S"}) or bool(a & {"--worktree", "-W"})
    if sub == "stash":
        return bool(args) and args[0] in ("drop", "clear")
    if sub == "worktree":
        return bool(args) and args[0] == "remove" and bool(a & {"-f", "--force"})
    if sub == "update-ref":
        return "-d" in a
    return False


def _derive_segment(words: list) -> tuple:
    """`(class or None, destructive, verb, slug)` for one segment of a shell command, read off the
    word the segment runs and never off a word it merely names."""
    k = _derive_program(words)
    if k is None:
        return None, False, None, None
    base = _derive_basename(words[k])
    if base == DRIVER_SCRIPT:
        verb = slug = None
        for j in range(k + 1, len(words)):
            if VERB_RE.fullmatch(words[j]):
                verb = words[j]
                if j + 1 < len(words) and rl.SLUG_RE.fullmatch(words[j + 1]):
                    slug = words[j + 1]
                break
        return "driver", False, verb, slug
    if base in GIT_NAMES:
        sub, args = _derive_git_subcommand(words[k + 1:])
        return GIT_CLASSES.get(sub), _check_destructive(sub, args), None, None
    if base == BAR_SCRIPT:
        return "bar", False, None, None
    if base in TEST_NAMES or base.endswith(TEST_TAILS):
        return "test", False, None, None
    return None, False, None, None


#: The programs whose path words a shell read reads (TOOL-dLinkedLibrary-52 S51): the one list the read hook's
#: notes and the code replay's read files both take, lower-cased and without `.exe`.
READ_PROGRAMS = frozenset({"cat", "head", "tail", "sed", "awk", "less", "wc", "grep", "rg", "get-content",
                           "select-string"})
#: Those whose first plain word is a pattern or a script, never a path, unless an option below names it.
PATTERN_PROGRAMS = frozenset({"grep", "rg", "sed", "awk", "select-string"})
PATTERN_OPTIONS = frozenset({"-e", "--regexp", "-pattern"})


def resolve_read_path(at: str, word: str) -> str:
    """`word` under the directory `at` a `cd` or `git -C` set, forward-slashed; an absolute word as itself."""
    word = word.replace("\\", "/")
    if not at or word.startswith("/") or word[1:3] == ":/":
        return word
    return f"{at.rstrip('/')}/{word}"


def derive_read_paths(command: str) -> list:
    """The path words each shell read of `command` reads, in order, each once (TOOL-dLinkedLibrary-52 S51): the
    plain words of a READ_PROGRAMS segment, past the pattern of a PATTERN_PROGRAMS one, `git grep`'s likewise
    and `git show <rev>:<path>`'s path, each under the directory a `cd` before it or the segment's `git -C`
    names. A word is not checked to exist; a read inside `bash -c` is not seen, as `extract_segments` says."""
    out, at = [], ""
    for words, _sep in extract_segments(command):
        k = _derive_program(words)
        if k is None:
            continue
        head = _derive_basename(words[k]).lower().removesuffix(".exe")
        args, here = words[k + 1:], at
        if head == "cd":
            at = resolve_read_path(at, args[0]) if args else ""
            continue
        if head == "git":
            while len(args) > 1 and args[0] == "-C":
                here, args = resolve_read_path(here, args[1]), args[2:]
            if args[:1] == ["show"]:
                out += [w.split(":", 1)[1] for w in args[1:] if not w.startswith("-") and ":" in w[1:]]
                continue
            if args[:1] != ["grep"]:
                continue
            head, args = "grep", args[1:]
        if head not in READ_PROGRAMS:
            continue
        pattern = head in PATTERN_PROGRAMS
        named = next((i for i, w in enumerate(args) if w.lower() in PATTERN_OPTIONS), None)
        if named is not None:
            args, pattern = args[:named] + args[named + 2:], False
        plain = [w for w in args if w and not w.startswith("-")]
        out += [resolve_read_path(here, w) for w in (plain[1:] if pattern else plain)]
    return list(dict.fromkeys(out))


def derive_tool_class(name, tool_input) -> tuple:
    """`(cls, flags, verb, slug)` of one tool call, decided from its input IN MEMORY.

    Nothing of the input survives but these four. A shell command naming the driver is redacted
    before its tokens are read, so a verb or slug can never carry a value the table recognises.
    """
    # ponytail: restates ASK_TOOLS.mcp__ccd_turn__wrap_up of the unattended kit's gate-guard.js; two
    # kits, no shared runtime. A third reader of the rule moves it to one fixture both suites read.
    if name == WRAP_UP_TOOL:
        asks = isinstance(tool_input, dict) and (
            (isinstance(tool_input.get("ask"), str) and tool_input["ask"].strip() != "")
            or tool_input.get("blocked") is True)
        return ("ask" if asks else "other"), (), None, None
    if name not in SHELL_TOOLS:
        return TOOL_CLASSES.get(name, "other"), (), None, None
    command = tool_input.get("command") if isinstance(tool_input, dict) else None
    if not isinstance(command, str) or not command.strip():
        return "other", (), None, None
    if DRIVER_SCRIPT in command:
        command = rl.render_redacted(command)
    found, flags = set(), set()
    verb = slug = None
    for words, sep in extract_segments(command):
        cls, destructive, v, s = _derive_segment(words)
        if cls:
            found.add(cls)
        if destructive:
            flags.add("destructive")
        if cls == "driver":
            if sep in ("|", "|&"):
                flags.add("piped")
            if verb is None:
                verb, slug = v, s
    cls = next((c for c in SHELL_PRIORITY if c in found), "other")
    if cls != "driver":
        verb = slug = None
    return cls, tuple(sorted(flags)), verb, slug


def derive_orientation_class(name, tool_input) -> str:
    """The member of ORIENTATION_CLASSES one tool call was spent on, decided from its input IN MEMORY, of which
    nothing survives but the class (TOOL-dFurnishedOrders-10 S1): `state` for a shell segment running a git
    subcommand of ORIENTATION_GIT_STATE, else `locate`, else `method`, by where the call is pointed, else
    `content`. A shell call points at each segment's words, any other at its ORIENTATION_PATH_KEYS values, so the
    body a `Write` or a heredoc carries is never read."""
    if not isinstance(tool_input, dict):
        return "content"
    if name in SHELL_TOOLS:
        command = tool_input.get("command")
        if not isinstance(command, str):
            return "content"
        # `\\` escapes in bash and separates a path in PowerShell, where the segment reader would drop it
        segments = [words for words, _sep in extract_segments(command if name == "Bash" else command.replace("\\", "/"))]
        for words in segments:
            k = _derive_program(words)
            if (k is not None and _derive_basename(words[k]) in GIT_NAMES
                    and _derive_git_subcommand(words[k + 1:])[0] in ORIENTATION_GIT_STATE):
                return "state"
        pointed = [" ".join(words) for words in segments]
    else:
        pointed = [tool_input[k] for k in ORIENTATION_PATH_KEYS if isinstance(tool_input.get(k), str)]
    pointed = [text.replace("\\", "/") for text in pointed]
    for cls, pattern in (("locate", ORIENTATION_LOCATE_RE), ("method", ORIENTATION_METHOD_RE)):
        if any(pattern.search(text) for text in pointed):
            return cls
    return "content"


# ---------------------------------------------------------------------------------- one record

def _read_text(rec) -> str | None:
    """A user record's typed text: its string content or its text blocks joined; None for a result."""
    msg = rec.get("message")
    if not isinstance(msg, dict):
        return None
    content = msg.get("content")
    if isinstance(content, str):
        return content
    if not isinstance(content, list):
        return None
    parts = []
    for block in content:
        if not isinstance(block, dict):
            continue
        if block.get("type") == "tool_result":
            return None
        if block.get("type") == "text" and isinstance(block.get("text"), str):
            parts.append(block["text"])
    return "\n".join(parts) if parts else None


def _check_app_notice(text) -> bool:
    """Whether `text` is app notices whole: one or more APP_NOTICE_RE blocks and nothing but white space beside them
    (TOOL-aProppedDoor-6). A block quoting its own closing tag ends there and leaves a rest, so it is no notice."""
    at = 0
    while m := APP_NOTICE_RE.match(text, at):
        at = m.end()
    return 0 < at == len(text)


def _derive_owner_class(rec, text) -> str | None:
    """`interrupt`, `human` or `candidate` for a main-file text record, before the keepalive join."""
    if text.startswith(INTERRUPT_LEAD):
        return "interrupt"
    origin = rec.get("origin")
    kind = origin.get("kind") if isinstance(origin, dict) else origin
    if kind == "human":
        return "human"
    if kind is not None:
        return None
    if rec.get("isCompactSummary") is True:
        return None
    m = LEAD_TAG_RE.match(text)
    if m and (m.group(1).startswith("local-command-") or m.group(1) == "task-notification"):
        return None
    return None if _check_app_notice(text) else "candidate"


def derive_notices(text, value) -> list:
    """The harness notices opening `text`, the head of one returned result, as `(class, labels)` pairs, those
    `value` of the policy key `notices.record` admits (TOOL-dFurnishedOrders-3 S1, S2): the injection guard's
    match is `security`, labelled with the pattern names it lists; any other `[harness: ` bracket is `other`.
    Nothing of the text is kept but those names, each through `_derive_label` or left out. A list with no closing
    `.` was cut, so its last name may be half a name: it is left out and the label NOTICE_CUT closes the list
    (TOOL-dFurnishedOrders-29 S5)."""
    m = NOTICE_RE.match(text) if NOTICE_ADMITS[value] else None
    if m is None:
        return []
    if m.group("names") is None:
        pair = ("other", ())
    else:
        names = re.split(r",\s*", m.group("names"))
        if m.group("end") is None:
            names[-1] = NOTICE_CUT
        pair = ("security", tuple(filter(None, map(_derive_label, names))))
    return [pair] if pair[0] in NOTICE_ADMITS[value] else []


def derive_mcp_notices(attachment, value) -> list:
    """The MCP connection notices of one `deferred_tools_delta` attachment, as `derive_notices` answers
    (TOOL-dFurnishedOrders-3 S1): one `failure` per `failedMcpServers` entry, labelled `<name>:<errorCode>`, and
    one `other` per `needsAuthMcpServers` entry, labelled `<name>`. An entry's `error` text is never read.
    ValueError on a field that is no list of named entries, which the scan counts."""
    out = []
    for field, cls, keys in (("failedMcpServers", "failure", ("name", "errorCode")),
                             ("needsAuthMcpServers", "other", ("name",))):
        if cls not in NOTICE_ADMITS[value]:
            continue
        entries = attachment.get(field)
        if entries is None:
            continue
        if not isinstance(entries, list) or not all(isinstance(e, dict) and isinstance(e.get("name"), str)
                                                    for e in entries):
            raise ValueError(f"a {field} that is not a list of named servers")
        for entry in entries:
            label = _derive_label(":".join(str(entry[k]) for k in keys if entry.get(k) is not None))
            out.append((cls, (label,) if label else ()))
    return out


def derive_notification_notices(text, value) -> list:
    """`(tool_use_id or None, pairs)` per notification block of `text` whose `<result>` opens with a notice
    `value` admits: the block's first id is the call the result came back from."""
    out = []
    for block in NOTIFICATION_RE.findall(text) or [text]:
        result = RESULT_TAG_RE.search(block)
        pairs = derive_notices(result.group(1), value) if result else []
        if pairs:
            tid = TOOL_USE_ID_RE.search(block)
            out.append((tid.group(1) if tid else None, pairs))
    return out


def _derive_notifications(text) -> list:
    """`(tool_use_id, status, rc)` per notification block a text carries."""
    blocks = NOTIFICATION_RE.findall(text) or [text]
    out = []
    for block in blocks:
        status = STATUS_RE.search(block)
        summary = SUMMARY_RE.search(block)
        codes = EXIT_CODE_RE.findall(summary.group(1)) if summary else []
        rc = int(codes[-1]) if codes else None
        for tid in TOOL_USE_ID_RE.findall(block):
            out.append((tid, status.group(1) if status else None, rc))
    return out


def _read_result_text(block) -> str:
    content = block.get("content")
    if isinstance(content, str):
        return content[:RESULT_LEAD]
    if isinstance(content, list):
        for item in content:
            if isinstance(item, dict) and isinstance(item.get("text"), str):
                return item["text"][:RESULT_LEAD]
    return ""


def _scan_assistant(rec, src, t, key, items, usage, cron_out) -> None:
    msg = rec.get("message") if isinstance(rec.get("message"), dict) else {}
    content = msg.get("content")
    if isinstance(content, list):
        for sub, block in enumerate(content):
            if not isinstance(block, dict) or block.get("type") != "tool_use":
                continue
            name = block.get("name")
            inp = block.get("input") if isinstance(block.get("input"), dict) else {}
            cls, flags, verb, slug = derive_tool_class(name, inp)
            tid = block.get("id") if isinstance(block.get("id"), str) else None
            items.append((t, key[0], key[1], sub, "use",
                          (tid, _derive_token(name) or "other", cls, flags, verb, slug, src)))
            # A keepalive fires into the MAIN file, so only a main-loop CronCreate can arm one. The
            # restriction also keeps this join and `scan_owner_turns`, which reads the main file
            # alone, from ever disagreeing about the same record.
            if name == "CronCreate" and src == "main" and isinstance(inp.get("prompt"), str):
                cron_out.append((t, key[0], key[1], sub, "cron", _derive_hash(inp["prompt"])))
    if rec.get("isApiErrorMessage") is True:
        quota = rec.get("quotaLimits")
        if isinstance(quota, dict) and quota.get("status") == "rejected":
            items.append((t, key[0], key[1], 0, "limit",
                          (src, _derive_token(quota.get("rateLimitType")),
                           _derive_int(quota.get("resetsAt")))))
        else:
            items.append((t, key[0], key[1], 0, "api_error",
                          (src, _derive_status(rec.get("apiErrorStatus")),
                           _derive_token(rec.get("error")), None)))
        return
    use = msg.get("usage")
    if isinstance(use, dict):
        rid = rec.get("requestId")
        ukey = ("r", rid) if isinstance(rid, str) and rid else (
            ("m", msg.get("id")) if isinstance(msg.get("id"), str) else ("l", key))
        vals = tuple(_derive_int(use.get(f)) or 0 for f in (
            "input_tokens", "output_tokens", "cache_read_input_tokens",
            "cache_creation_input_tokens"))
        have = usage.get(ukey)
        if have is None:
            usage[ukey] = [t, key[0], key[1], src, _derive_token(msg.get("model")), *vals]
        else:
            if t < have[0]:
                have[0] = t
            for i, v in enumerate(vals, 5):
                if v > have[i]:
                    have[i] = v


def _scan_notification(text, src, t, key, items, notices) -> None:
    """The items of one text carrying task notifications: what each ended, then the notices they rode in."""
    items.append((t, key[0], key[1], 0, "notify", tuple(_derive_notifications(text))))
    for tid, pairs in derive_notification_notices(text, notices):
        items.append((t, key[0], key[1], 0, "notice", (src, tid, False, pairs)))


def _scan_user(rec, src, t, key, items, wf_runs, notices) -> None:
    msg = rec.get("message") if isinstance(rec.get("message"), dict) else {}
    content = msg.get("content")
    results = [b for b in content if isinstance(b, dict) and b.get("type") == "tool_result"] \
        if isinstance(content, list) else []
    if results:
        tur = rec.get("toolUseResult")
        tur = tur if isinstance(tur, dict) else {}
        is_async = len(results) == 1 and ("backgroundTaskId" in tur or tur.get("isAsync") is True
                                           or tur.get("status") == "async_launched")
        run_id = _derive_token(tur.get("runId"))
        if run_id:
            wf_runs.add(run_id)
        denial = _derive_token(rec.get("toolDenialKind"))
        for sub, block in enumerate(results):
            lead = _read_result_text(block)
            m = RESULT_RC_RE.match(lead)
            hook = HOOK_LEAD_RE.match(lead) is not None
            items.append((t, key[0], key[1], sub, "result",
                          (block.get("tool_use_id"), block.get("is_error") is True,
                           int(m.group(1)) if m else None, is_async,
                           denial if sub == 0 else None, hook, "toolDenialKind" in rec and sub == 0,
                           src)))
            pairs = derive_notices(lead, notices)
            if pairs and isinstance(block.get("tool_use_id"), str):
                items.append((t, key[0], key[1], sub, "notice", (src, block["tool_use_id"], True, pairs)))
        return
    text = _read_text(rec)
    if text is None:
        return
    if "<tool-use-id>" in text:
        _scan_notification(text, src, t, key, items, notices)
    if src != "main":
        return
    oclass = _derive_owner_class(rec, text)
    if oclass == "interrupt":
        items.append((t, key[0], key[1], 0, "owner", "interrupt"))
    elif oclass == "human":
        items.append((t, key[0], key[1], 0, "owner", "typed"))
    elif oclass == "candidate":
        items.append((t, key[0], key[1], 0, "text", (_derive_hash(text), rec.get("isMeta") is True)))


def _scan_record(rec, src, t, key, items, usage, wf_runs, cron, notices, cov) -> None:
    """One record's items. `notices` is the value of `notices.record`; a tools attachment whose servers do not
    read is skipped and counted in `cov`."""
    typ = rec.get("type")
    if typ == "assistant":
        _scan_assistant(rec, src, t, key, items, usage, cron)
    elif typ == "user":
        _scan_user(rec, src, t, key, items, wf_runs, notices)
    elif typ == "attachment":
        att = rec.get("attachment")
        if isinstance(att, dict) and att.get("type") == "deferred_tools_delta":
            try:
                pairs = derive_mcp_notices(att, notices)
            except ValueError:
                cov["bad_notices"] += 1
                return
            if pairs:
                items.append((t, key[0], key[1], 0, "notice", (src, None, False, pairs)))
            return
        if not isinstance(att, dict) or att.get("type") != "queued_command":
            return
        prompt = att.get("prompt")
        if isinstance(prompt, str) and "<tool-use-id>" in prompt:
            _scan_notification(prompt, src, t, key, items, notices)
        origin = att.get("origin")
        if (src == "main" and att.get("commandMode") == "prompt" and isinstance(origin, dict)
                and origin.get("kind") == "human"):
            items.append((t, key[0], key[1], 0, "owner", "queued"))
    elif typ == "queue-operation":
        text = rec.get("content")
        if isinstance(text, str) and "<tool-use-id>" in text:
            _scan_notification(text, src, t, key, items, notices)
    elif typ == "system":
        subtype = rec.get("subtype")
        if subtype == "compact_boundary":
            meta = rec.get("compactMetadata") if isinstance(rec.get("compactMetadata"), dict) else {}
            items.append((t, key[0], key[1], 0, "compact",
                          (src, _derive_token(meta.get("trigger")), _derive_int(meta.get("preTokens")))))
        elif subtype == "api_error":
            err = rec.get("error")
            status = _derive_int(err.get("status")) if isinstance(err, dict) else None
            label = _derive_token(err) if isinstance(err, str) else (
                _derive_token(err.get("type")) if isinstance(err, dict) else None)
            items.append((t, key[0], key[1], 0, "api_error",
                          (src, status, label, _derive_int(rec.get("retryAttempt")))))


# ---------------------------------------------------------------------------------- one session

def _build_coverage(tree: SessionTree) -> dict:
    return {"tree": "absent" if tree.main is None else "present", "files": 0, "records": 0,
            "torn": 0, "dup_uuids": 0, "unknown_types": {}, "untimed": 0, "wf_missing": 0,
            "escaped": tree.escaped, "unreadable": 0, "copies": tree.copies, "bad_notices": 0}


def _derive_agent_ids(items) -> set:
    """The tool-use id of every agent call among the compact `items`."""
    return {p[0] for *_key, tag, p in items if tag == "use" and p[2] == "agent" and p[0] is not None}


def build_notice_rows(items) -> list:
    """`(t, src, tool_use_id or None, class, labels)` per notice among the compact `items`, in event order. One a
    tool result opened with counts only where the call was an agent's, since any other tool's output is
    quoted text; a pair repeated for one call, or for none, by one `src` within one file is kept once, since a
    notification is queued, attached and delivered, and the servers' state is attached again and again."""
    agents = _derive_agent_ids(items)
    out, seen = [], set()
    for t, file_no, _l, _s, _tag, (src, tid, on_result, pairs) in sorted(
            (it for it in items if it[4] == "notice"), key=lambda it: it[:4]):
        if on_result and tid not in agents:
            continue
        for cls, labels in pairs:
            if (file_no, src, tid, cls, labels) not in seen:
                seen.add((file_no, src, tid, cls, labels))
                out.append((t, src, tid, cls, labels))
    return out


def _build_events(items, usage, cron_items) -> list:
    """Turn the sorted compact items into events. Order-dependent joins happen HERE, after the sort."""
    events = []
    calls, pending = {}, {}
    cron = set()
    call_no = 0
    for t, _f, _l, _s, tag, p in sorted(items + cron_items, key=lambda it: it[:4]):
        if tag == "cron":
            cron.add(p)
        elif tag == "use":
            tid, name, cls, flags, verb, slug, src = p
            call_no += 1
            ev = {"t": t, "kind": "tool", "src": src, "call": call_no, "tool": name, "cls": cls,
                  "flags": list(flags), "bg": False, "end": None, "dur": None, "err": None,
                  "rc": None}
            if cls == "driver":
                ev["verb"], ev["slug"] = verb, slug
            if tid is not None and tid not in calls:
                calls[tid] = len(events)
            events.append(ev)
        elif tag == "result":
            tid, err, rc, is_async, denial, hook, denied, src = p
            idx = calls.get(tid) if isinstance(tid, str) else None
            ev = events[idx] if idx is not None else None
            if ev is not None and ev["err"] is None:
                ev["err"] = err
                if is_async:
                    ev["bg"] = True
                    pending[tid] = idx
                else:
                    ev["end"] = t
                    ev["dur"] = round(t - ev["t"], 3)
                    if ev["tool"] in SHELL_TOOLS:
                        ev["rc"] = rc if rc is not None else (None if err else 0)
            if denied or hook:
                events.append({"t": t, "kind": "denial", "src": src,
                               "call": ev["call"] if ev is not None else None, "reason": denial,
                               "hook": hook})
        elif tag == "notify":
            for tid, status, rc in p:
                idx = pending.pop(tid, None)
                if idx is None:
                    continue
                ev = events[idx]
                ev["end"] = t
                ev["dur"] = round(t - ev["t"], 3)
                events.append({"t": t, "kind": "tool_end", "src": ev["src"], "call": ev["call"],
                               "status": _derive_token(status), "rc": rc})
        elif tag == "text":
            digest, is_meta = p
            if digest in cron:
                events.append({"t": t, "kind": "keepalive"})
            elif not is_meta:
                events.append({"t": t, "kind": "owner", "via": "typed"})
        elif tag == "owner":
            events.append({"t": t, "kind": "owner", "via": p})
        elif tag == "compact":
            src, trigger, pre = p
            events.append({"t": t, "kind": "compact", "src": src, "trigger": trigger,
                           "pre_tokens": pre})
        elif tag == "api_error":
            src, status, error, retry = p
            events.append({"t": t, "kind": "api_error", "src": src, "status": status, "error": error,
                           "retry": retry})
        elif tag == "limit":
            src, ltype, resets = p
            events.append({"t": t, "kind": "limit", "src": src, "limit_type": ltype, "resets": resets})
        elif tag == "workflow":
            events.append({"t": t, "kind": "workflow", **p})
        elif tag == "agent":
            src, label, depth = p
            events.append({"t": t, "kind": "agent", "src": src, "label": label, "depth": depth})
    for t, src, tid, cls, labels in build_notice_rows(items):
        idx = calls.get(tid)
        events.append({"t": t, "kind": "notice", "src": src, "class": cls, "labels": list(labels),
                       "call": events[idx]["call"] if idx is not None else None})
    for t, _f, _l, src, model, tin, tout, tcr, tcw in sorted(usage.values(), key=lambda u: u[:3]):
        events.append({"t": t, "kind": "usage", "src": src, "model": model, "in": tin, "out": tout,
                       "cache_read": tcr, "cache_write": tcw})
    events.sort(key=lambda e: e["t"])
    for ev in events:
        ev["t"] = round(ev["t"], 3)
    return events


def extract_session(tree: SessionTree, attribution="given", slugs=(), notices=NOTICES_DEFAULT) -> dict:
    """One session's structural extract: the data model the kit README states. Never raises on a
    transcript's contents: a torn line, an unknown type or a missing file lands in `coverage`.

    `extracted_at` is the integer epoch second at which this extraction STARTED, floored, read before
    the first file is opened (TOOL-dLoggedFlight-16 S1), so a stamp at or after a run's window end
    says every file was read after that window closed. It does not say the transcript was whole; the
    kit README's non-checks say so. The model's `check_extract_covers` is the one reader of the field.

    `notices` is the value of the policy key `notices.record`, `read_notices_value`'s; the session holds the
    `notice` events that value admits and no other (TOOL-dFurnishedOrders-3 S3)."""
    extracted_at = int(time.time())
    cov = _build_coverage(tree)
    versions: dict = {}
    items, cron_items = [], []
    usage: dict = {}
    seen: set = set()
    first_t: dict = {}
    wf_runs: set = set()
    tree_bytes = 0
    for _src, path in _build_file_list(tree):
        try:
            tree_bytes += path.stat().st_size
        except OSError:
            pass
    for src, file_no, lineno, rec in read_records(tree, cov):
        cov["records"] += 1
        uid = rec.get("uuid")
        if isinstance(uid, str):
            if uid in seen:
                cov["dup_uuids"] += 1
                continue
            seen.add(uid)
        typ = rec.get("type")
        if typ not in KNOWN_TYPES:
            name = _derive_token(typ) or "other"
            cov["unknown_types"][name] = cov["unknown_types"].get(name, 0) + 1
            continue
        version = _derive_token(rec.get("version"))
        if version:
            versions[version] = versions.get(version, 0) + 1
        if src == "main" and rec.get("isSidechain") is True:
            src = "agent"
        t = parse_time(rec.get("timestamp"))
        if t is None:
            # Scanned into throwaway lists, so a record that would have yielded an event is COUNTED
            # as untimed rather than silently dropped, and one that yields nothing is not counted.
            probe, probe_cron = [], []
            _scan_record(rec, src, 0.0, (file_no, lineno), probe, {}, set(), probe_cron, notices, cov)
            if probe or probe_cron:
                cov["untimed"] += 1
            continue
        if file_no > 0 and (file_no not in first_t or t < first_t[file_no]):
            first_t[file_no] = t
        _scan_record(rec, src, t, (file_no, lineno), items, usage, wf_runs, cron_items, notices, cov)
    files = _build_file_list(tree)
    for file_no, (src, path) in enumerate(files):
        if file_no == 0:
            continue
        if file_no not in first_t:
            cov["untimed"] += 1
            continue
        meta_path = path.with_name(path.name[:-len(".jsonl")] + ".meta.json")
        meta = (_read_json_file(meta_path, cov) if meta_path.exists() else None) or {}
        items.append((first_t[file_no], file_no, 0, 0, "agent",
                      (src, _derive_label(meta.get("agentType")), _derive_int(meta.get("spawnDepth")))))
    present = set()
    for flow_no, path in enumerate(tree.workflows, len(files)):
        present.add(path.stem)
        flow = _read_json_file(path, cov)
        if flow is None:
            continue
        t = parse_time(flow.get("startTime"))
        if t is None:
            t = parse_time(flow.get("timestamp"))
        if t is None:
            cov["untimed"] += 1
            continue
        items.append((t, len(files), 0, 0, "workflow",
                      {"label": _derive_label(flow.get("workflowName")),
                       "status": _derive_token(flow.get("status")),
                       "dur_ms": _derive_int(flow.get("durationMs")),
                       "agents": _derive_int(flow.get("agentCount")),
                       "tool_calls": _derive_int(flow.get("totalToolCalls")),
                       "tokens": _derive_int(flow.get("totalTokens"))}))
        # TOOL-dFurnishedOrders-29 S4: an agent's return a harness brings back is logged behind the agent's label.
        logs = flow.get("logs")
        for line_no, line in enumerate(logs if isinstance(logs, list) else []):
            m = LOG_NOTICE_RE.match(line) if isinstance(line, str) else None
            pairs = derive_notices(line[m.end():m.end() + RESULT_LEAD], notices) if m else []
            if pairs:
                items.append((t, flow_no, line_no, 0, "notice",
                              (_derive_label(m.group("label")) or "workflow", None, False, pairs)))
    cov["wf_missing"] = len(wf_runs - present)
    return {"schema": SCHEMA, "sid": tree.sid, "attribution": attribution, "slugs": sorted(set(slugs)),
            "extracted_at": extracted_at,
            "tree_bytes": tree_bytes, "engine_versions": dict(sorted(versions.items())),
            "coverage": cov, "events": _build_events(items, usage, cron_items)}


def read_transcript_notices(path, value) -> tuple:
    """`(rows, coverage)` of the ONE transcript at `path`, no file beside it read (TOOL-dFurnishedOrders-3 S4): one
    `{"call", "class", "labels"}` per notice `value` admits, `call` the tool-use id of the agent call it came
    back from, else None. An untimed record counts, since only the order of the rows rests on the time."""
    path = pathlib.Path(path)
    tree = SessionTree(sid=path.stem, main=path)
    cov, items = _build_coverage(tree), []
    for src, file_no, lineno, rec in read_records(tree, cov):
        _scan_record(rec, src, parse_time(rec.get("timestamp")) or 0.0, (file_no, lineno), items, {}, set(), [],
                     value, cov)
    agents = _derive_agent_ids(items)
    return [{"call": tid if tid in agents else None, "class": cls, "labels": list(labels)}
            for _t, _src, tid, cls, labels in build_notice_rows(items)], cov


def read_transcript_orientation(path) -> tuple:
    """`(counts, coverage)` of the ONE transcript at `path`, no file beside it read (TOOL-dFurnishedOrders-10 S2):
    each of ORIENTATION_CLASSES to the number of its tool calls `derive_orientation_class` puts there, zeros
    included. A call written again under its own id, as a replayed record is, counts once."""
    path = pathlib.Path(path)
    tree = SessionTree(sid=path.stem, main=path)
    cov, counts, seen = _build_coverage(tree), dict.fromkeys(ORIENTATION_CLASSES, 0), set()
    for kind, tid, name, value in read_result_bytes(rec for *_at, rec in read_records(tree, cov)):
        if kind != "use" or (isinstance(tid, str) and tid in seen):
            continue
        if isinstance(tid, str):
            seen.add(tid)
        counts[derive_orientation_class(name, value)] += 1
    return counts, cov


def build_usage(events) -> dict:
    """Token totals per split from a session's `usage` events: one request counts once, where it ran."""
    out = {src: {"requests": 0, "in": 0, "out": 0, "cache_read": 0, "cache_write": 0}
           for src in SOURCES}
    for ev in events:
        if ev.get("kind") != "usage" or ev.get("src") not in out:
            continue
        row = out[ev["src"]]
        row["requests"] += 1
        for f in ("in", "out", "cache_read", "cache_write"):
            row[f] += ev.get(f) or 0
    return out


def scan_owner_turns(tree: SessionTree) -> tuple:
    """`(events, untimed)` of a session's main file alone: its `owner` and `keepalive` events, and the count of its
    records that would yield an event, of any kind, but carry no readable time (TOOL-dFurnishedOrders-37 S10)."""
    session = extract_session(SessionTree(sid=tree.sid, main=tree.main))
    return [ev for ev in session["events"] if ev["kind"] in ("owner", "keepalive")], session["coverage"]["untimed"]


def write_session(session: dict, store) -> pathlib.Path:
    """Write one extract to `<store>/sessions/<sid>.json` through a temp file, contained under `store`."""
    sid = session.get("sid")
    if not isinstance(sid, str) or SID_RE.fullmatch(sid) is None:
        raise ValueError(f"runlog: refusing to write an extract for {str(sid)[:80]!r}, which is not a "
                         "session id")
    store = pathlib.Path(store)
    target = store / SESSIONS_DIR / f"{sid}.json"
    target.parent.mkdir(parents=True, exist_ok=True)
    if not _check_inside(target, store.resolve()):
        raise ValueError(f"runlog: the extract for {sid} would land outside its store")
    tmp = target.with_name(f".{sid}.{os.getpid()}.tmp")
    tmp.write_bytes((json.dumps(session, separators=(",", ":"), ensure_ascii=True) + "\n")
                    .encode("ascii"))
    os.replace(tmp, target)
    return target


# ---------------------------------------------------------------------------------- attribution

def read_session_ids(slug, journal_path) -> tuple:
    """`(candidates, refused)`: every UUID-shaped `sess.*` value in `slug`'s START lines, whatever the
    variable is called, and the count of `sess.*` values refused for their shape."""
    journal = rl.read_journal(journal_path)
    found, refused = set(), 0
    for line in journal.lines:
        f = line.fields
        if f.get("ev") != "start" or f.get("slug") != slug:
            continue
        for k, v in f.items():
            if not k.startswith("sess.") or not v:
                continue
            if SID_RE.fullmatch(v):
                found.add(v)
            else:
                refused += 1
    return sorted(found), refused


def scan_preflights(projects_root, slug=None) -> list:
    """`(sid, slug)` for every local session whose main file RUNS `unattended.sh` with one of `OPENING_VERBS`.

    Only a shell call's input counts: a mention in a tool's output or in narration is not a run.
    The attribution is a heuristic and every consumer is told so. The sessions read are
    `derive_main_transcripts`', so a transcript linked from outside the root is never read
    (KICK-dKeptSession-62 S18).
    """
    root = pathlib.Path(projects_root)
    if not root.is_dir():
        return []
    out, verbs = set(), [v.encode() for v in OPENING_VERBS]
    for path in derive_main_transcripts(root):
        sid = path.name[:-len(".jsonl")]
        try:
            fh = open(path, "rb")
        except OSError:
            continue
        with fh:
            for raw in fh:
                if not any(v in raw for v in verbs) or DRIVER_SCRIPT.encode() not in raw:
                    continue
                try:
                    rec = parse_record(raw)
                except ValueError:
                    continue
                msg = rec.get("message")
                if rec.get("type") != "assistant" or not isinstance(msg, dict):
                    continue
                for block in msg.get("content") or ():
                    if not isinstance(block, dict) or block.get("type") != "tool_use":
                        continue
                    cls, _flags, verb, found = derive_tool_class(block.get("name"), block.get("input"))
                    if cls == "driver" and verb in OPENING_VERBS and found and (
                            slug is None or found == slug):
                        out.add((sid, found))
    return sorted(out)


# ---------------------------------------------------------------------------------- narration

def extract_narration(tree: SessionTree, t_from: float, t_to: float) -> list:
    """`(t, who, text)` for the agent's own text blocks and the owner's turns inside `[t_from, t_to]`,
    main file only, EVERY text passed through the redaction table. Nothing here is written anywhere.

    `who` is `agent` or `owner`. A keepalive fire is neither and is left out, by the same join the
    extract uses — an EARLIER CronCreate in this file with the same prompt; thinking blocks, tool
    calls and tool output are never read as text.
    """
    if tree.main is None:
        return []
    cron: dict = {}
    found, seen = [], set()
    for _src, _no, lineno, rec in read_records(SessionTree(sid=tree.sid, main=tree.main)):
        uid = rec.get("uuid")
        if isinstance(uid, str):
            if uid in seen:
                continue
            seen.add(uid)
        if rec.get("isSidechain") is True:
            continue
        typ = rec.get("type")
        msg = rec.get("message") if isinstance(rec.get("message"), dict) else {}
        t = parse_time(rec.get("timestamp"))
        if typ == "assistant":
            for block in msg.get("content") or ():
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "tool_use" and block.get("name") == "CronCreate":
                    inp = block.get("input") if isinstance(block.get("input"), dict) else {}
                    if isinstance(inp.get("prompt"), str) and t is not None:
                        digest = _derive_hash(inp["prompt"])
                        cron[digest] = min(cron.get(digest, (t, lineno)), (t, lineno))
                elif (block.get("type") == "text" and isinstance(block.get("text"), str)
                      and t is not None and t_from <= t <= t_to):
                    found.append((t, lineno, "agent", block["text"], None))
        elif typ == "user" and t is not None and t_from <= t <= t_to:
            text = _read_text(rec)
            if text is None:
                continue
            oclass = _derive_owner_class(rec, text)
            if oclass in ("interrupt", "human"):
                found.append((t, lineno, "owner", text, None))
            elif oclass == "candidate":
                found.append((t, lineno, "owner", text, (_derive_hash(text), rec.get("isMeta") is True)))
        elif typ == "attachment" and t is not None and t_from <= t <= t_to:
            att = rec.get("attachment")
            origin = att.get("origin") if isinstance(att, dict) else None
            if (isinstance(att, dict) and att.get("type") == "queued_command"
                    and att.get("commandMode") == "prompt" and isinstance(origin, dict)
                    and origin.get("kind") == "human" and isinstance(att.get("prompt"), str)):
                found.append((t, lineno, "owner", att["prompt"], None))
    out = []
    for t, lineno, who, text, join in sorted(found, key=lambda f: f[:2]):
        if join is not None and (join[1] or cron.get(join[0], (t, lineno)) < (t, lineno)):
            continue
        out.append((t, who, rl.render_redacted(text)))
    return out


# ---------------------------------------------------------------------------------- measurement

def _read_peak_bytes() -> int | None:
    """This process's peak working set in bytes, or None where the platform gives no reading."""
    if sys.platform.startswith("win"):
        try:
            import ctypes
            from ctypes import wintypes

            class ProcessMemoryCounters(ctypes.Structure):
                _fields_ = [("cb", wintypes.DWORD), ("PageFaultCount", wintypes.DWORD),
                            ("PeakWorkingSetSize", ctypes.c_size_t),
                            ("WorkingSetSize", ctypes.c_size_t),
                            ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                            ("QuotaPagedPoolUsage", ctypes.c_size_t),
                            ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                            ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                            ("PagefileUsage", ctypes.c_size_t), ("PeakPagefileUsage", ctypes.c_size_t)]

            counters = ProcessMemoryCounters()
            counters.cb = ctypes.sizeof(counters)
            kernel = ctypes.WinDLL("kernel32")
            kernel.GetCurrentProcess.restype = wintypes.HANDLE
            psapi = ctypes.WinDLL("psapi")
            psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
            if psapi.GetProcessMemoryInfo(kernel.GetCurrentProcess(), ctypes.byref(counters),
                                          counters.cb):
                return int(counters.PeakWorkingSetSize)
        except (OSError, AttributeError):
            return None
        return None
    try:
        import resource
    except ImportError:
        return None
    peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return int(peak) if sys.platform == "darwin" else int(peak) * 1024


def derive_main_transcripts(root) -> list:
    """The main session transcripts under a projects root, sorted: each `<project>/<session id>.jsonl`
    whose stem `SID_RE` fullmatches, so an agent file or a stray name is never one (KICK-dKeptSession-56
    S21), and which `_check_inside` places under the resolved root, so a transcript linked from outside
    it is omitted (KICK-dKeptSession-62 S19). The one population `measure_tree`, `measure_ready_tree`,
    `derive_context_window` and `scan_preflights` read (S18), so each of the four, both measures
    included, counts a linked transcript out (KICK-dKeptSession-63 S23). Reads no file."""
    root = pathlib.Path(root)
    inside = root.resolve()
    return sorted(p for p in root.glob("*/*.jsonl")
                  if SID_RE.fullmatch(p.name[:-len(".jsonl")]) and _check_inside(p, inside))


def measure_tree(root) -> dict:
    """Stream every session under a projects root through the extractor and REPORT: bytes, records,
    events, the rate and this process's peak working set. Writes nothing and grades nothing."""
    root = pathlib.Path(root)
    mains = derive_main_transcripts(root)
    sessions = records = events = size = 0
    t0 = time.perf_counter()
    for main in mains:
        tree = build_session_tree(main)
        session = extract_session(tree)
        sessions += 1
        size += session["tree_bytes"]
        records += session["coverage"]["records"]
        events += len(session["events"])
    wall = time.perf_counter() - t0
    peak = _read_peak_bytes()
    return {"sessions": sessions, "bytes": size, "records": records, "events": events,
            "seconds": round(wall, 3), "rate_mb_s": round(size / 1e6 / wall, 2) if wall > 0 else None,
            "peak_mb": round(peak / 1e6, 1) if peak else None}


def derive_ready_point(tree: SessionTree) -> tuple | None:
    """`(t, witness, first)` for a session's first READY, or None: `witness` is `card` for a shell
    call carrying `--card` and `--append` as words, `text` for an assistant text line in the READY
    micro-format, the earlier winning; `first` is the main file's first timed record. MAIN file only,
    a sidechain record excluded, and nothing of either text is kept. Once `first` is known, a line
    holding neither witness's bytes is skipped unparsed, as `scan_preflights` does; a repeated uuid
    needs no join, because the earliest witness wins whichever copy carries it."""
    if tree.main is None:
        return None
    try:
        fh = open(tree.main, "rb")
    except OSError:
        return None
    first = best = None
    with fh:
        for lineno, raw in enumerate(fh, 1):
            if first is not None and b"READY" not in raw and b"--card" not in raw:
                continue
            try:
                rec = parse_record(raw)
            except ValueError:
                continue
            t = parse_time(rec.get("timestamp"))
            if t is None or rec.get("isSidechain") is True:
                continue
            first = t if first is None else first
            best = _derive_ready_witness(rec, t, lineno, best)
    return None if best is None else (round(best[0], 3), best[3], round(first, 3))


def _derive_ready_witness(rec, t, lineno, best) -> tuple | None:
    """`best`, or this record's earlier READY witness as `(t, lineno, sub, witness)`."""
    msg = rec.get("message")
    if rec.get("type") != "assistant" or not isinstance(msg, dict):
        return best
    for sub, block in enumerate(msg.get("content") if isinstance(msg.get("content"), list) else ()):
        if not isinstance(block, dict):
            continue
        witness = None
        if block.get("type") == "tool_use" and block.get("name") in SHELL_TOOLS:
            inp = block.get("input") if isinstance(block.get("input"), dict) else {}
            words = inp.get("command").split() if isinstance(inp.get("command"), str) else ()
            if all(w in words for w in READY_CARD_WORDS):
                witness = "card"
        elif (block.get("type") == "text" and isinstance(block.get("text"), str)
              and READY_TEXT_RE.search(block["text"])):
            witness = "text"
        if witness and (best is None or (t, lineno, sub) < best[:3]):
            best = (t, lineno, sub, witness)
    return best


def measure_ready_tree(root) -> dict:
    """What every session under a projects root spent before READY: per READY session its minutes,
    requests and summed tokens over every source, and the main context at its first request and its
    last before READY; plus the sessions scanned and the count per witness. Writes nothing."""
    root = pathlib.Path(root)
    mains = derive_main_transcripts(root)
    out = {"sessions": 0, "ready": 0, "card": 0, "text": 0, "rows": []}
    for main in mains:
        tree = build_session_tree(main)
        out["sessions"] += 1
        point = derive_ready_point(tree)
        if point is None:
            continue
        t_ready, witness, first = point
        out["ready"] += 1
        out[witness] += 1
        row = {"sid": tree.sid, "witness": witness, "minutes": round((t_ready - first) / 60, 2),
               "requests": 0, "in": 0, "out": 0, "cache_read": 0, "cache_write": 0,
               "context_first": None, "context_ready": None}
        # ponytail: extract_session runs only for a READY session, so a session without one costs one scan.
        for ev in extract_session(tree)["events"]:
            if ev["kind"] != "usage" or ev["t"] > t_ready:
                continue
            row["requests"] += 1
            for f in ("in", "out", "cache_read", "cache_write"):
                row[f] += ev[f]
            if ev["src"] == "main":
                context = derive_context_tokens(ev)
                if row["context_first"] is None:
                    row["context_first"] = context
                row["context_ready"] = context
        out["rows"].append(row)
    return out


# The windows a context share can be taken of, in tokens (KICK-dKeptSession-30 S1). No transcript
# record names the window an account runs, so `derive_context_window` rounds the largest context the
# node has observed for a model up to the smallest of these at or above it; 1000000 is the harness's
# own 1M figure. An observation past the top rung is its own window.
CONTEXT_WINDOW_RUNGS = (200000, 1000000)
# How many of the newest main transcripts under a projects root that observation reads.
CONTEXT_WINDOW_SCAN = 20


def derive_context_tokens(ev) -> int:
    """The context one `usage` event read: its `in`, `cache_read` and `cache_write` summed, the one
    such sum in the kit, which `measure_ready_tree`, `derive_context_fill`, `derive_context_window` and
    `derive_spent_tokens` call."""
    return ev["in"] + ev["cache_read"] + ev["cache_write"]


def derive_spent_tokens(ev) -> int:
    """The tokens one `usage` event or ready row spent: `derive_context_tokens` and its `out`, the one
    four-field sum in the kit (KICK-dKeptSession-44 S40), which `runlog.print_ready` and
    `measure_orient_tree` call."""
    return derive_context_tokens(ev) + ev["out"]


def derive_context_window(model, root=None, held=None) -> tuple:
    """`(tokens, source)`: the window a context share on `model` is taken of (KICK-dKeptSession-30 S1).
    The harness's `CLAUDE_CODE_MAX_CONTEXT_TOKENS` when it is a positive integer, source `env`; else
    the smallest rung at or above the largest context observed for `model` in the newest
    CONTEXT_WINDOW_SCAN main transcripts under `root` (when None, the projects root
    `resolve_projects_root` resolves from the process environment, as every transcript-reading verb
    does; KICK-dKeptSession-45 S1), source `observed <n> on <model>`; else the bottom rung, source
    `no observation`, or `no root: <why>` where no root resolves (S2), never a raise. A transcript's
    observation is its largest main `usage` sum on `model` and the largest integer `pre_tokens` of a
    main compaction whose newest earlier main usage in the same transcript is on `model`
    (KICK-dKeptSession-47 S1); a compaction with no main usage before it joins no model, and nor does one
    whose own `src` is not `main`, a sidechain record `extract_session` relabels `agent` (KICK-dKeptSession-62
    S12). Each is
    parsed as a tree holding its main file alone, and `held`, `(path, events)`, stands in for that
    path's parse where it is among them. An unreadable transcript is skipped. No transcript record
    names the window, so every session of a model observed past 200000 under the root reads the 1M
    rung, a 200k session of that model included; that session's override is
    `CLAUDE_CODE_MAX_CONTEXT_TOKENS=200000`, rung 1 (KICK-dKeptSession-48 S1). The harness honours that
    variable only where its own gate passes, never for a first-party model, so for a model id starting
    `claude-` rung 1 still answers, as the owner's declaration, and its source reads `env, advisory`: the
    window the session was declared to run, not one the harness enforces (KICK-dKeptSession-56 S14)."""
    # The harness's own variable for a model's real window: read here, never written.
    raw = os.environ.get("CLAUDE_CODE_MAX_CONTEXT_TOKENS", "").strip()
    if re.fullmatch(r"[0-9]+", raw) and int(raw) > 0:
        return int(raw), "env, advisory" if str(model or "").startswith("claude-") else "env"
    if root is None:
        try:
            root = resolve_projects_root()
        except ValueError as e:
            return CONTEXT_WINDOW_RUNGS[0], f"no root: {e}"
    root = pathlib.Path(root)
    held_path, held_events = held if held else (None, None)
    held_key = None if held_path is None else os.path.normcase(os.path.abspath(held_path))
    found = []
    for p in derive_main_transcripts(root):
        try:
            found.append((p.stat().st_mtime, p))
        except OSError:
            continue
    seen = None
    for _mtime, p in sorted(found, key=lambda row: row[0], reverse=True)[:CONTEXT_WINDOW_SCAN]:
        if held_key is not None and os.path.normcase(os.path.abspath(p)) == held_key:
            events = held_events
        else:
            try:
                events = extract_session(SessionTree(sid=p.stem, main=p))["events"]
            except (OSError, ValueError):
                continue
        # Events are sorted by `t`, so the last main usage walked is the newest before a compaction.
        on_model = False
        for ev in events:
            if ev["kind"] == "usage" and ev["src"] == "main":
                on_model = ev.get("model") == model
                if not on_model:
                    continue
                tokens = derive_context_tokens(ev)
            elif (ev["kind"] == "compact" and ev["src"] == "main" and on_model
                  and type(ev.get("pre_tokens")) is int):
                tokens = ev["pre_tokens"]
            else:
                continue
            seen = tokens if seen is None else max(seen, tokens)
    if seen is None:
        return CONTEXT_WINDOW_RUNGS[0], "no observation"
    window = next((rung for rung in CONTEXT_WINDOW_RUNGS if rung >= seen), seen)
    return window, f"observed {seen} on {model}"


def derive_context_fill(ev, *, window=None, root=None) -> float:
    """The share of a window one `usage` event's context used, for a reader that holds events already
    and takes the share of any of them without re-reading a transcript: over `window` when given, else
    over the one `derive_context_window` derives for the event's model under `root`, the projects root
    the caller resolved (KICK-dKeptSession-46 S1). With neither it raises `ValueError`: it never falls
    back to a default root, since a caller that forgot would read a tree it never named."""
    if window is None:
        if root is None:
            raise ValueError("derive_context_fill: pass window= or root=")
        window = derive_context_window(ev.get("model"), root=root)[0]
    return derive_context_tokens(ev) / window


def measure_context_fill(transcript, until=None) -> tuple:
    """`(share, window, source)`: the share of its model's window the transcript's last `usage` event
    with `src` `main` used, at or before `until` (an epoch second; the end when None), and that window
    as `derive_context_window` derives it under the transcript's own projects root, its parent's
    parent; `(None, None, None)` with no such event (KICK-dKeptSession-14 S1, KICK-dKeptSession-30 S2).
    The MAIN file alone is parsed: no agent file is listed, so a subagent's usage cannot decide the
    share, and a sidechain record inside the main file is read as `agent`, as `extract_session` reads it.
    That one parse stands in for the transcript's own in the window's scan. Only usage counts leave the
    transcript; no text is kept."""
    path = pathlib.Path(transcript)
    tree = SessionTree(sid=path.stem, main=path)
    events = extract_session(tree)["events"]
    last = None
    for ev in events:
        if ev["kind"] == "usage" and ev["src"] == "main" and (until is None or ev["t"] <= until):
            last = ev
    if last is None:
        return None, None, None
    window, source = derive_context_window(last.get("model"), root=path.parent.parent,
                                           held=(path, events))
    return derive_context_fill(last, window=window), window, source


# ---------------------------------------------------------------------------------- orientation

# The smallest population a stage's evidence ceiling is derived over (KICK-dKeptSession-9 S5): the
# smallest the orientation research graded a percentile over, its `new -> READY` row. Under it a stage
# has no ceiling and warns nothing.
ORIENT_CEILING_FLOOR = 20
# The tool classes whose first event ends a file's orientation: its first item action (S2).
ORIENT_ACTIONS = ("edit", "write", "git-commit")


def run_kit_verb(home, anchor, args, repo) -> tuple:
    """`(rc, stdout, why)` of `python <anchor> <args>` run in `repo`, the file found in the sibling kit
    `resolve_kit_dir` finds beside this one; `why` is the last stderr line. `(None, "", why)` where the
    kit does not resolve or the process does not start. Nothing is imported from the sibling."""
    try:
        kit = resolve_kit_dir(home, anchor, HERE)
    except LookupError as exc:
        return None, "", str(exc)
    try:
        proc = subprocess.run([sys.executable, str(kit / anchor), *args], cwd=str(repo), capture_output=True,
                              text=True, encoding="utf-8", errors="replace")
    except OSError as exc:
        return None, "", f"{anchor} did not run: {exc}"
    return proc.returncode, proc.stdout, (proc.stderr.strip().splitlines() or [""])[-1]


def read_notices_value(repo) -> str:
    """The value of the policy key `notices.record` in the repository `repo`, whatever its source, through the
    policy kit's `policy.py get` run there (TOOL-dFurnishedOrders-3 S2). Where that kit is absent, refuses, or
    answers a value this kit does not know, the answer is NOTICES_DEFAULT and one stderr line says why."""
    rc, out, why = run_kit_verb("policy", "policy.py", ["get", "notices.record", "--json"], repo)
    if rc == 0:
        try:
            value = json.loads(out)["value"]
            if value in NOTICE_ADMITS:
                return value
            why = f"it reads {value!r}, none of {', '.join(NOTICE_ADMITS)}"
        except (ValueError, KeyError, TypeError):
            why = "the policy reader printed no value"
    print(f"runlog: notices.record unread, so no notice is recorded: {why or 'exit %s' % rc}", file=sys.stderr)
    return NOTICES_DEFAULT


def _read_orient_git(repo, args) -> str | None:
    """One git call's stdout in `repo`, or None where git refuses it."""
    try:
        proc = subprocess.run(["git", "-C", str(repo), "-c", "core.quotepath=off", *args], capture_output=True,
                              text=True, encoding="utf-8", errors="replace")
    except OSError:
        return None
    return proc.stdout if proc.returncode == 0 else None


def _read_orient_moves(repo, slug) -> tuple:
    """`(moves, notes)`: `slug`'s stage transitions in `repo` as `[(committer epoch, step tag)]`, oldest
    first, read with git on the loop kit's channels (KICK-dKeptSession-9 S3). The channel set is
    `transitions.record`, read once through the policy kit's reader. With `trailer` selected, one
    `git log` over HEAD reads each commit's committer date and its `Gov-Transition` trailer, kept where
    it names `build=<slug>`; with `log` and no `trailer`, each of the build's transition records gives
    its `**To:**` field and the committer date of the commit that added it; with neither, nothing is
    stored. Each `to` state maps to its step through the loop kit's `--steps` verb, `none` where no step
    holds it. A channel or a step read that does not answer is one note, and no move."""
    rc, out, why = run_kit_verb("policy", "policy.py", ["get", "transitions.record"], repo)
    if rc != 0:
        return [], [f"transitions.record did not read ({why or 'exit %s' % rc}), so every stage reads none"]
    channels = out.split()
    if "trailer" not in channels and "log" not in channels:
        return [], [f"transitions.record is {' '.join(channels) or 'empty'}, which stores no move, so every "
                    "stage reads none"]
    rc, out, why = run_kit_verb("loop", "loop_lib.py", ["--steps"], repo)
    if rc != 0:
        return [], [f"the loop kit's steps did not read ({why or out.strip() or 'exit %s' % rc}), so every "
                    "stage reads none"]
    steps = {state: tag for tag, _tab, state in (ln.partition("\t") for ln in out.splitlines()) if _tab}
    found = []
    if "trailer" in channels:
        text = _read_orient_git(repo, ["log", "--format=%ct%x1f%(trailers:key=Gov-Transition,valueonly,"
                                       "separator=%x1f)%x1e", "HEAD"])
        for chunk in (text or "").split("\x1e"):
            stamp, *values = chunk.strip().split("\x1f")
            for value in values:
                parts = value.strip().split(" · ")
                head = parts[0].split(" -> ")
                if stamp.isdigit() and len(head) == 2 and f"build={slug}" in parts[1:]:
                    found.append((int(stamp), head[1].strip()))
    else:
        try:
            folder = f"{rl.resolve_memory_root(repo)}/builds/{slug}/build"
        except ValueError as exc:
            return [], [f"{exc}, so every stage reads none"]
        text = _read_orient_git(repo, ["log", "--diff-filter=A", "--format=%x1e%ct", "--name-only", "HEAD",
                                       "--", folder])
        for chunk in (text or "").split("\x1e"):
            stamp, *names = chunk.strip().splitlines() or [""]
            for name in names:
                if not re.search(r"-transition-[0-9]+\.md$", name) or not stamp.isdigit():
                    continue
                try:
                    record = (pathlib.Path(repo) / name).read_text(encoding="utf-8", errors="replace")
                except OSError:
                    continue
                to = re.search(r"^- \*\*To:\*\* (\S+)", record, re.M)
                if to:
                    found.append((int(stamp), to.group(1)))
    return sorted((t, steps.get(state, "none")) for t, state in found), []


def derive_orient_stage(t, moves) -> str:
    """The step tag of the newest move in `moves`, `[(epoch, step tag)]` oldest first, at or before `t`,
    the session's first timed record; `none` where no move precedes it (KICK-dKeptSession-9 S3)."""
    stage = "none"
    for at, tag in moves:
        if t is None or at > t:
            break
        stage = tag
    return stage


def derive_orient_ceiling(values) -> int | None:
    """The nearest-rank 90th percentile of a stage's `calls`, DERIVED from the population handed in, or
    None where it holds fewer than ORIENT_CEILING_FLOOR values (KICK-dKeptSession-9 S5)."""
    if len(values) < ORIENT_CEILING_FLOOR:
        return None
    ranked = sorted(values)
    return ranked[-(-9 * len(ranked) // 10) - 1]


def _read_first_time(path) -> float | None:
    """The epoch of a main file's first timed record that is not a sidechain's, or None."""
    try:
        fh = open(path, "rb")
    except OSError:
        return None
    with fh:
        for raw in fh:
            try:
                rec = parse_record(raw)
            except ValueError:
                continue
            t = parse_time(rec.get("timestamp"))
            if t is not None and rec.get("isSidechain") is not True:
                return t
    return None


def measure_orient_tree(root, repo, slug) -> dict:
    """What each session the two attributions name for `slug` spent before its first item action, one
    row per file (KICK-dKeptSession-9 S1, S2): `{"sessions", "rows", "notes"}`. The population is the
    sessions `scan_preflights` finds under `root` (`heuristic`) and those `read_session_ids` reads from
    the driver journal of `repo` (`driver`, which wins for a session both name); a session with no main
    file under `root` is not reported. Each row is the main file or one agent file of
    `build_session_tree`, its `source` `main` or the agent file's stem: `action` the class of its first
    tool event in ORIENT_ACTIONS, or `none`; `calls` the tool events before it; `tokens` the four
    counts of its usage events before it; `context` `derive_context_fill` of the main file's last main
    usage before it, over the window derived under `root`, or None; `stage` the session's,
    `derive_orient_stage` at its main file's first timed record. One scan per file; writes nothing."""
    root = pathlib.Path(root)
    attributed = {sid: "heuristic" for sid, _slug in scan_preflights(root, slug)}
    moves, notes = _read_orient_moves(repo, slug)
    try:
        sids, _refused = read_session_ids(slug, rl.resolve_journal_root(repo) / rl.PRODUCER_FILES["driver"])
        attributed.update((sid, "driver") for sid in sids)
    except ValueError as exc:
        notes.append(f"the driver journal did not resolve ({exc}), so only the heuristic attribution reads")
    out = {"sessions": 0, "rows": [], "notes": notes}
    windows: dict = {}
    for sid, attribution in sorted(attributed.items()):
        try:
            tree = resolve_session_tree(sid, root)
        except ValueError:
            continue
        if tree.main is None:
            continue
        out["sessions"] += 1
        stage = derive_orient_stage(_read_first_time(tree.main), moves)
        main_events = extract_session(SessionTree(sid=sid, main=tree.main))["events"]
        mains = [ev for ev in main_events if ev["kind"] == "usage" and ev["src"] == "main"]
        for source, path in [("main", tree.main)] + [(p.stem, p) for p in tree.agents + tree.workflow_agents]:
            events = main_events if source == "main" else extract_session(SessionTree(sid=sid, main=path))["events"]
            row = {"sid": sid, "attribution": attribution, "source": source, "stage": stage, "action": "none",
                   "calls": 0, "tokens": 0, "context": None}
            t_action = None
            for ev in events:
                if ev["kind"] == "tool" and ev["cls"] in ORIENT_ACTIONS:
                    row["action"], t_action = ev["cls"], ev["t"]
                    break
                if ev["kind"] == "tool":
                    row["calls"] += 1
                elif ev["kind"] == "usage":
                    row["tokens"] += derive_spent_tokens(ev)
            last = None
            for ev in mains:
                if t_action is not None and ev["t"] >= t_action:
                    break
                last = ev
            if last is not None:
                # ponytail: one window per model per run, derived under `root`, the dir this reader
                # reads (KICK-dKeptSession-46 S2); derive_context_fill(last, window=...) takes it.
                model = last.get("model")
                if model not in windows:
                    windows[model] = derive_context_window(model, root=root)[0]
                row["context"] = derive_context_fill(last, window=windows[model])
            out["rows"].append(row)
    return out
