#!/usr/bin/env python3
"""check-arms.py — the harness meta-gate: every `fail` BRANCH is armed, or explicitly pinned.

    python <prefix>/memory-tree/check-arms.py --check        # the gate
    python <prefix>/memory-tree/check-arms.py --report       # what is armed, what is pinned, per gate
    python <prefix>/memory-tree/check-arms.py --emit-pin     # the pin file for the CURRENT unarmed set
    python <kit>/check-arms.py --emit-floors              # the ARMS_FLOORS line for the CURRENT census
    python <prefix>/memory-tree/check-arms.py --selftest

THE POPULATION IS DISCOVERED, never named. A gate is a tracked `*.sh` that DEFINES the helper
(`fail() {`) and has `fail <n> "` call sites; its test is the sibling `<stem>.test.sh`. A named pair
went stale the day a second gate landed — `manifest-check.sh` carried 16 branches behind six numbers
with no arm requirement at all — and that is the row this file drains.

WHY THE HELPER DEFINITION IS PART OF THE PREDICATE. With a call-site test alone, any `*.test.sh` that
QUOTES a fail line becomes a "gate" demanding a `<stem>.test.test.sh` that will never exist, and the
whole suite goes permanently red. `*.test.sh` is excluded outright as well: the fixture shape is one
heredoc away, and this module's own selftest already writes one.

WHY THE KEY CARRIES THE GATE. Not because one gate's arm could silence another's — it could not, the
arm scan reads each gate's own sibling test. Because the PIN's keys are global, and every discovered
gate numbers its checks from 1, so the same (number, ordinal) pair is claimed by several gates at
once — a two-field pin row raises false stale-signature reds against the other gate, or falsely
EXEMPTS it. The overlap COUNT is deliberately not written here: it moves with every gate that lands,
and the copy of it that used to sit in this docstring outlived the four-gate population by two.

WHY THE CAPTURE STOPS AT THE CLOSING QUOTE. `manifest-check.sh` writes five branches inline as
`{ fail 2 "…"; BLOCK_OK=0; }`. Capturing to end of line puts `"; BLOCK_OK=0; }` into the signature —
the gate's SOURCE, which no assertion can ever emit — so those rows would be permanently unarmable
inside a shrink-only pin, and `--check` would still pass because it compares the pin against a
signature from the same extractor. Measured: terminating at the first UNESCAPED closing quote changes
0 of 14 signatures in `check-memory-hygiene.sh` and exactly the 5 contaminated ones. A message with
no closing quote on its line is a run-on; it falls back to end-of-line.

WHAT COUNTS AS AN ARM. A POSITIVE assertion naming the branch's OWN failure text. A bare `check N`
mention, an ABSENCE assertion and a COMMENT all fail to arm: each is "something in the file mentions
it", which is not "something exercises it".

WHERE ARMS AND PINS ARE READ (TOOL-aRepatriatedFork-18). Arms come from `<stem>.test.sh` AND, when
it exists, `<stem>.local.test.sh`: a kit ships the first with its gate, so an adopter that forks the
gate arms its OWN branches in the second and the shipped suite stays gov's bytes. Pins come from
`<MEMORY_ROOT>/project/unarmed-branches.txt` AND every tracked `unarmed-branches.txt` elsewhere, a
SIDECAR whose gate column is relative to its own directory, so gov's pins for a shipped gate travel
with it at any prefix. A branch pinned in two files is refused. `--report` names the file that armed
or pinned each branch.

FLOORS ARE PER-GATE. An aggregate total lets one gate's DELETED guard be masked by another gate's
added one, and it goes slack by a whole gate's branch count the day a third gate lands — a guard that
gets quieter as the population grows.

AND THEY ARE REQUIRED, once a single gate is discovered (TOOL-aRepatriatedFork-9, ported from
adopter nc). `ARMS_FLOORS` defaulted to the empty string, so a tree that never declared it had both
floor arms iterating an EMPTY mapping and neither could ever fire — a guard whose population is
supplied by a key nobody set, which is the could-not-fail shape this file exists to detect, one level
up. `--check` refuses an empty or undeclared value while any gate is discovered, and `--emit-floors`
prints the declaration to paste. A tree with NO discovered gate is not refused. That is NOT the fresh
adopter of this kit, whatever the port's source said: installing the kit installs
`check-memory-hygiene.sh`, which defines the helper, so a fresh adopter has a gate on day one and is
refused on day one — owner-resolved (section 8 F2 of the unit), and `adopt-memory-tree.sh --scaffold`
prints the `--emit-floors` command in its next steps for that reason.

CEILINGS, FAMILIES AND RETIREMENTS (TOOL-aSparedSpawn-14). `REFUSAL_CEILINGS` puts a dated,
attributed upper bound on the floor's own census, per gate; a `<stem>.families.txt` sidecar beside a
gate prices a FAMILY of variant refusals by a pattern over their messages; and the registry
`<MEMORY_ROOT>/project/refusal-retirements.txt` records each retired refusal with the survivor that
still refuses its condition. All three read the walk `--check` already makes, every ceiling and family
prints with its date and decision id on every run, and every decision id must be one the decision
log carries. The review that lowers a floor and the rules each row obeys are the memory-tree README's.

SIGNATURE 2 — A REFUSAL THAT IS NOT A FAIL CALL (TOOL-aGraftedHelix-47, closing TOOL-aDeferredBar-8).
An adopter's `--check` that prints a reason and exits 1, and a gate's delegated block that prints a
module's capture and sets `status=1`, were invisible to the predicate above. With
`ARMS_REFUSALS="graded"` in `.memory-tree.conf`, every tracked `*.sh` that is not `*.test.sh` and does
not sit under MEMORY_ROOT is read for REFUSAL SITES: a line whose code, with quoted spans, comments and
here-document bodies blanked, carries `exit 1` as a word or assigns `status=1`. A line holding a
`fail <n> "` call, and the helper's definition, stay signature 1's. A script holding a site is a gate
beside the helper-defined ones, with the same sibling-test rule. Its reason is decided in order:
  (a) the last `echo`/`printf` before the exit in the same statement — its first argument's literal,
      cut by `message_of`, signed by `signature` (a printf conversion counts as an interpolation); a
      signature under 12 characters makes the site DELEGATED instead;
  (b) that print carrying no literal (`printf '%s\n' "$capture"; status=1`): DELEGATED;
  (c) `<command> || exit 1` or `|| { …; exit 1; }` whose left side is not a `[`/`[[`/`test`
      condition: DELEGATED, because the callee prints the reason;
  (d) otherwise the BLOCK is walked upward — lines at the statement's indentation or deeper,
      comments, here-document bodies and quote-continuation lines skipped, stopping at the first
      blank or shallower line — and its TOPMOST print decides as in (a) or (b);
  (e) no print: UNREASONED, counted and listed, and not a site.
A DELEGATED site is signed by the nearest `# arm-signature: <text>` comment above it inside its
block (at least 12 characters, and no other site between them): the text its callee prints on that
refusal path. An arm asserting that text arms it. Unmarked, it cannot be armed and its pin key is its
own source line, whitespace-squeezed. A marker above a REASONED site is refused, because a declared
signature beside a derived one is two answers to one question, and a marker no delegated site reads
is refused, so a marker cannot outlive its site silently. A script this module's quote reader leaves
inside an unterminated quote or here-document is refused by name rather than read as clean.

Keys and pins. A site is keyed (gate, kind, signature): kind `exit` or `status`. THE CENTRAL PIN FILE
IS A LEDGER POPULATION (TOOL-dWitnessedBar-16), read through the factory beside this module: one row
per `gate<TAB>check<TAB>signature`, `check` a fail number or `exit` or `status`, then the count of
unarmed branches or sites of that key, its sha and disposition. The ordinal left the key, so an
inserted refusal re-keys nothing, and a row's reason is the conversion record's, never the row's. A
tracked SIDECAR keeps its legacy rows, `gate<TAB>check<TAB>ordinal<TAB>signature`, read and counted per
key the same way. Each waived site prints `check-arms: waived <gate>:<line> <kind>` on every run. Every
pin rule above holds, graded through the factory's `compare_counts`: shrink-only, a pinned key that is
armed reds, a row naming no live site reds, a count above or below the live one reds, and a key pinned
in two files is refused. A script found only by signature 2 with no sibling test is not an error while
every one of its sites is pinned.

THE SWITCH. Blank or absent is OFF, `graded` is ON, anything else is refused by name. It ships OFF,
because this file ships to every adopter as `engine` and turning it on reds their unarmed exits on
upgrade. Discovery runs in BOTH states, because the OFF line's count is that state's liveness
assertion: OFF prints how many sites go ungraded and how many exit/status pin rows were not read; ON
prints a census line (sites, scripts, armed, waived, unreasoned) on every run. Under ON the per-gate
floors count sites beside fail branches, so `--emit-floors` is re-run when the switch moves.

WHAT SIGNATURE 2 DOES NOT CHECK. A reason is prose and nothing checks that it is true. A marker's text
is trusted until the suite holding its arm runs. Python refusals, exit codes other than 1,
`return 1`, and hooks without a `.sh` suffix are outside the population. Unreasoned exits are listed
and never graded. The walk reads indentation, so a block indented against its own nesting can end
early or late, and a false association reads as a reasoned site with the wrong signature: `--report`
prints the line each signature was read from, and that column is the only defence.
"""
from __future__ import annotations

import glob
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import legacy_ledger as LL  # noqa: E402  the ledger factory this kit carries (TOOL-dWitnessedBar-13)
PIN = "project/unarmed-branches.txt"
# The central pin file's ledger key and the retirement registry's (TOOL-dWitnessedBar-16): the
# positions a line-number refusal skips are those of the fields holding a number or quoted text.
PIN_FIELDS = ("path", "check", "signature")
PIN_VERBATIM = (1, 2)
RETIREMENT_FIELDS = ("unit", "path", "check", "r1", "r2", "r3", "r4", "survivor", "signature", "replay")
RETIREMENT_VERBATIM = (2, 3, 4, 5, 6, 8, 9)

FAIL_RE = re.compile(r'\bfail (\d+) "(.*)$')
HELPER_RE = re.compile(r"^\s*fail\(\)\s*\{")
# A COMMAND SUBSTITUTION is an interpolation too (TOOL-aRepatriatedFork-18): `repair with
# $(derive_index_repair)` kept the call's SOURCE in the signature, which no run can ever print.
INTERP_RE = re.compile(r'\$\([^()]*\)|\$\{?[A-Za-z_][A-Za-z0-9_]*\}?')
# A NEGATIVE assertion. `miss` is this kit's absence helper; the `&&` form is the inline one.
NEGATIVE_RE = re.compile(r"^\s*(miss\b|.*grep -qF .* <<<.*\s&&\s)")
# A STRANDED prefix: an unarmed branch whose test holds a line carrying the signature's first
# STRAND_MIN characters but not the whole of it. It is a DIAGNOSIS beside the refusal, never an
# arm — a prefix that armed would let any fragment satisfy the leg. A shorter quote is
# indistinguishable from prose about the message, so below this bound nothing is named; a signature
# shorter than this cannot strand by prefix, because a line holding all of it arms the branch.
STRAND_MIN = 24
# Signature 2 (TOOL-aGraftedHelix-47). Every pattern below runs over a line's CODE, the text left
# once scan_shell_lines has blanked its quoted spans, comments and here-document bodies.
EXIT_RE = re.compile(r"(?<![\w$-])exit\s+1(?!\w)")
STATUS_RE = re.compile(r"(?<![\w$-])status=1(?!\w)")
PRINT_RE = re.compile(r"(?<![\w$./-])(echo|printf)(?![\w-])")
HEREDOC_RE = re.compile(r"<<(-?)\s*\\?(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\2")
MARKER_RE = re.compile(r"^\s*#\s*arm-signature:(.*)$")
TEST_COND_RE = re.compile(r"!?\s*(\[\[?|test)(\s|$)")
PRINTF_CONV_RE = re.compile(r"%[-+ #0-9.*]*[a-zA-Z%]|\\[a-z\\]")
REFUSAL_KINDS = ("exit", "status")
# RETIRED with the pin rows' reason column (TOOL-dWitnessedBar-16 S4): `REASON_OWED`, the `REASON-OWED`
# placeholder `--emit-pin` once wrote in a refusal row's reason field, and the refusal of an empty one.
# A pin row carries no reason now, so neither has anything left to grade.


class Problem(Exception):
    """A named, user-facing failure. Never a traceback."""


def run(*argv, cwd=None):
    return subprocess.run(argv, cwd=cwd, capture_output=True, text=True, encoding="utf-8", check=True).stdout


def read(p):
    with open(p, "rb") as fh:
        return fh.read().decode("utf-8", "replace").replace("\r\n", "\n")


# TOOL-aWeldedTribunal-5 -- ONE `.memory-tree.conf` parser for the whole kit. Six readers held an
# identical naive body while the shell gate SOURCES the same file, so a legal spelling bash accepts
# and the python half mis-read REMOVED coverage with the gate still green. TOOL-aRepatriatedFork-9
# moved it into `tree_lib.py`: importing it from `corpus_ids.py` made that ENGINE a prerequisite of
# this one, and at an adopter whose `corpus_ids.py` is its own program this gate died on import.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tree_lib import kit_rel, parse_conf  # noqa: E402  the kit's shared helpers

def load_conf(root):
    conf = {"MEMORY_ROOT": "memory", "ARMS_FLOORS": "", "ARMS_REFUSALS": "", "REFUSAL_CEILINGS": ""}
    p = os.path.join(root, ".memory-tree.conf")
    if os.path.isfile(p):
        parse_conf(read(p), conf)
    return conf


def message_of(tail: str) -> str:
    """The message text, ending at the first UNESCAPED closing quote.

    Everything after that quote is shell, not output. A line with no closing quote is a run-on
    message that continues on the next line; the whole tail is the best available approximation and
    the signature is taken from it.
    """
    i = 0
    while i < len(tail):
        if tail[i] == "\\":
            i += 2
            continue
        if tail[i] == '"':
            return tail[:i]
        i += 1
    return tail


def signature(message: str) -> str:
    """A literal slice of the branch's own message that a test can assert on.

    Interpolations are dropped rather than guessed at, and the longest surviving literal run is the
    signature — short runs like ':' or ' — ' appear in every message and would arm every branch.

    FOR THE ARM AUTHOR: the run does not stop where the sentence does. A message ending
    `"... is not the remedy: refs/heads/$cur"` has the signature `... is not the remedy: refs/heads/`,
    trailing path fragment and all, because that text precedes the first interpolation. Only ':', '"'
    and spaces are trimmed. An arm that stops at the last WORD reads as UNARMED, and both --check's
    refusal and --report name it STRANDED at its test line; --report prints every row's signature
    WHOLE (it once cut rows at 72 characters, so the row it told the author to copy WAS the prefix
    that stranded the arm — TOOL-aWokenSentinel-25), so copy that row rather than the source.
    """
    parts = [p.strip() for p in INTERP_RE.split(message)]
    parts = [p.rstrip(':" ').strip() for p in parts]
    best = max(parts, key=len) if parts else ""
    return best


def discover(root: str) -> list:
    """Every (gate, test) pair in the tree. Derived, never listed."""
    tracked = [p for p in run("git", "ls-files", cwd=root).split("\n") if p.endswith(".sh")]
    pairs = []
    for rel in tracked:
        if rel.endswith(".test.sh"):
            continue                          # a fixture that quotes a fail line is not a gate
        try:
            text = read(os.path.join(root, rel))
        except OSError:
            continue
        if not any(HELPER_RE.match(l) for l in text.split("\n")):
            continue                          # quotes a fail line but does not own the protocol
        if not any(FAIL_RE.search(l) for l in text.split("\n")
                   if not l.lstrip().startswith("#") and "fail() {" not in l):
            continue
        pairs.append((rel, rel[:-3] + ".test.sh"))
    return sorted(pairs)


def branches(root: str, gate_rel: str) -> list:
    """Every `fail` call site in one gate, keyed on (number, ordinal-within-that-number)."""
    path = os.path.join(root, gate_rel)
    if not os.path.isfile(path):
        raise Problem(f"check-arms: {gate_rel} is missing — this meta-gate reads the gate's source, "
                      f"so a renamed or moved gate must be repointed here, not silently uncovered")
    seen = {}
    out = []
    for lineno, line in enumerate(read(path).split("\n"), 1):
        if line.lstrip().startswith("#") or "fail() {" in line:
            continue                          # a comment about a branch, and the helper's definition
        m = FAIL_RE.search(line)
        if not m:
            continue
        num = int(m.group(1))
        seen[num] = seen.get(num, 0) + 1
        sig = signature(message_of(m.group(2)))
        if len(sig) < 12:
            raise Problem(f"{gate_rel}:{lineno}: check {num} branch {seen[num]} has no literal run "
                          f"long enough to assert on ({sig!r}) — reword the message or the arm cannot "
                          f"name it")
        out.append({"gate": gate_rel, "num": num, "ord": seen[num], "line": lineno, "sig": sig,
                    "msg": message_of(m.group(2))})
    return out


def armed_signatures(root: str, test_rel: str) -> list:
    """(line number, text) for every line of the test file that could carry a POSITIVE assertion.

    A COMMENT is not an arm. The test file's prose explains what each arm covers and naturally quotes
    the messages, so a comment-blind scan would let a branch read as armed on the strength of a
    sentence describing it — the same shape as the bare-`check N` mention and the absence assertion
    this function already refuses. All three are "something mentions it", not "something exercises
    it". The numbers are kept so a STRANDED prefix can be named at its line, over EXACTLY the
    population the armed read walks: a comment quoting a message can no more be reported stranded
    than it can be counted as an arm.
    """
    path = os.path.join(root, test_rel)
    if not os.path.isfile(path):
        raise Problem(f"check-arms: {test_rel} is missing, but its gate has `fail` branches — with no "
                      f"test file EVERY branch is unarmed and there is nothing to arm them with")
    out = []
    for no, line in enumerate(read(path).split("\n"), 1):
        if line.lstrip().startswith("#"):
            continue
        if NEGATIVE_RE.match(line):
            continue
        out.append((no, line))
    return out


def check_refusal_switch(conf: dict) -> bool:
    """`ARMS_REFUSALS`: blank is OFF, `graded` is ON, and anything else is refused by name."""
    val = conf.get("ARMS_REFUSALS", "").strip()
    if val not in ("", "graded"):
        raise Problem(f"check-arms: ARMS_REFUSALS is {val!r} — only blank (signature 2 off) or `graded` "
                      f"is legal, and guessing which one was meant would grade a tree its owner did "
                      f"not ask for")
    return val == "graded"


def scan_shell_lines(text: str) -> list:
    """-> one (raw, code, continued, heredoc) per line of a shell script.

    `code` is `raw` with every quoted span, comment and `$'…'` blanked to spaces, so a pattern over it
    can only match shell. State carries ACROSS lines, because a message spanning two lines leaves its
    second line inside a quote (`continued`), and a here-document's body lines are `heredoc`. A
    command substitution inside double quotes is code again until its closing paren. A script that
    ENDS inside a quote or a here-document gets a trailing None row, which scan_refusal_sites refuses.
    """
    rows, stack, depth, queue, body = [], ["c"], [], [], None
    for raw in text.split("\n"):
        if body:
            rows.append((raw, " " * len(raw), False, True))
            if (raw.lstrip("\t") if body[0] else raw).strip() == body[1]:
                body = queue.pop(0) if queue else None
            continue
        continued, code, i, n = stack[-1] in "sad", list(raw), 0, len(raw)
        while i < n:
            ch, top = raw[i], stack[-1]
            if top in "sa":
                if top == "a" and ch == "\\":
                    code[i:i + 2] = " " * len(code[i:i + 2])
                    i += 2
                    continue
                if ch == "'":
                    stack.pop()
                code[i] = " "
                i += 1
                continue
            if top == "d":
                if ch == "\\":
                    code[i:i + 2] = " " * len(code[i:i + 2])
                    i += 2
                    continue
                if ch == '"':
                    stack.pop()
                elif raw.startswith("$(", i) and not raw.startswith("$((", i):
                    stack.append("p")
                    depth.append(0)
                    code[i:i + 2] = "  "
                    i += 2
                    continue
                code[i] = " "
                i += 1
                continue
            if ch == "\\":
                i += 2
                continue
            if ch == "#" and (i == 0 or raw[i - 1] in " \t;|&()"):
                code[i:] = " " * (n - i)
                break
            if raw.startswith("$'", i):
                stack.append("a")
                code[i:i + 2] = "  "
                i += 2
                continue
            if ch in "'\"":
                stack.append("s" if ch == "'" else "d")
                code[i] = " "
                i += 1
                continue
            if raw.startswith("$(", i) and not raw.startswith("$((", i):
                stack.append("p")
                depth.append(0)
                i += 2
                continue
            if raw.startswith("<<", i) and not raw.startswith("<<<", i):
                hm = HEREDOC_RE.match(raw, i)
                if hm:
                    queue.append((hm.group(1) == "-", hm.group(3)))
                    i = hm.end()
                    continue
            if top == "p":
                if ch == "(":
                    depth[-1] += 1
                elif ch == ")":
                    if depth[-1]:
                        depth[-1] -= 1
                    else:
                        stack.pop()
                        depth.pop()
            i += 1
        rows.append((raw, "".join(code), continued, False))
        if queue and body is None:
            body = queue.pop(0)
    if stack != ["c"] or body:
        rows.append(None)                     # unbalanced: the caller refuses the script by name
    return rows


def extract_print_message(raw: str, pm) -> str:
    """The signature a print at match `pm` of `raw` emits: its first argument's literal, or ''."""
    rest = raw[pm.end():].lstrip(" \t")
    while True:
        om = re.match(r"(-[neE]+|--|-v\s+\S+)\s+", rest)
        if not om:
            break
        rest = rest[om.end():]
    if rest.startswith('"'):
        msg = re.sub(r'\\([\\"`])', r"\1", message_of(rest[1:]))   # what the shell prints for \" \` \\
    elif rest.startswith("$'"):
        msg = rest[2:].split("'", 1)[0]
    elif rest.startswith("'"):
        msg = rest[1:].split("'", 1)[0]
    else:
        msg = re.split(r"[;|&<>)]", rest, 1)[0]
    # A positional or special parameter is an interpolation too: `run $0` prints the script's path,
    # never the two characters. INTERP_RE is signature 1's and stays as it is, so this is local.
    msg = re.sub(r"\$[0-9#?*@$!-]", "${_}", msg.split("\n", 1)[0])
    if pm.group(1) == "printf":
        msg = PRINTF_CONV_RE.sub("${_}", msg)     # a conversion is an interpolation: no run prints it
    return signature(msg)


def derive_refusal_reason(rows: list, start: int, k: int, pos: int, site_rows: set) -> tuple:
    """-> (class, signature, 1-based line it was read from) for the site at row `k`, offset `pos`.

    `start` is the row its statement began on (a site line that opens inside a quote belongs to the
    statement above it). Rules (a)-(e) of the module docstring, first match wins. The (d) walk also
    stops at another site, whose print is that site's reason and not this one's, and it prefers the
    topmost print at the statement's OWN indentation over one nested deeper in an earlier compound.
    """
    raw = "\n".join(r[0] for r in rows[start:k + 1])
    code = "\n".join(r[1] for r in rows[start:k + 1])
    off = sum(len(r[1]) + 1 for r in rows[start:k]) + pos

    def derive_from_print(text, pm, first_row):
        sig = extract_print_message(text, pm)
        line = first_row + text.count("\n", 0, pm.start()) + 1
        return ("reasoned", sig, line) if len(sig) >= 12 else ("delegated", None, line)

    prints = [pm for pm in PRINT_RE.finditer(code) if pm.start() < off]
    if prints:                                                        # (a), (b)
        return derive_from_print(raw, prints[-1], start)
    head = code[:off]
    bar = head.rfind("||")
    if bar >= 0 and re.fullmatch(r"\|\|\s*(\{[^{}]*)?", head[bar:]):  # (c)
        # Split on the CODE, read the RAW: a command whose words are all quoted is blank in `code`.
        cut = [sm.end() for sm in re.finditer(r"&&|\|\||;|\{|\(|\bthen\b|\bdo\b|\belse\b", head[:bar])]
        left = raw[cut[-1] if cut else 0:bar].strip()
        if left and not TEST_COND_RE.match(left):
            return ("delegated", None, k + 1)
    indent = len(rows[start][0]) - len(rows[start][0].lstrip())        # (d)
    top, deep = None, None
    for j in range(start - 1, -1, -1):
        r = rows[j]
        if r[3] or r[2]:
            continue
        if not r[0].strip() or j in site_rows:
            break
        if not r[1].strip() and r[0].lstrip().startswith("#"):
            continue
        ind = len(r[0]) - len(r[0].lstrip())
        if ind < indent:
            break
        if PRINT_RE.search(r[1]):
            if ind == indent:
                top = j
            else:
                deep = j
    top = deep if top is None else top
    if top is None:
        return ("unreasoned", None, None)                             # (e)
    end = top
    while end + 1 < len(rows) and rows[end + 1][2]:
        end += 1
    text = "\n".join(r[0] for r in rows[top:end + 1])
    codetext = "\n".join(r[1] for r in rows[top:end + 1])
    return derive_from_print(text, PRINT_RE.search(codetext), top)


def read_arm_marker(rows: list, start: int, site_rows: set):
    """-> (text, 1-based line) of the `# arm-signature:` comment nearest above a site, or None.

    The walk is the reason walk's — at the statement's indentation or deeper, stopping at a blank or
    shallower line — and it also stops at another site, so a marker belongs to exactly ONE site: the
    first one below it.
    """
    indent = len(rows[start][0]) - len(rows[start][0].lstrip())
    for j in range(start - 1, -1, -1):
        r = rows[j]
        if r[3] or r[2]:
            continue
        if not r[0].strip() or j in site_rows:
            return None
        mm = MARKER_RE.match(r[0])
        if mm and not r[1].strip():
            return (mm.group(1).strip(), j + 1)
        if r[0].lstrip().startswith("#"):
            continue
        if len(r[0]) - len(r[0].lstrip()) < indent:
            return None
    return None


def scan_refusal_sites(root: str, m: str) -> tuple:
    """Signature 2's population: ({gate: {"sites": [...], "unreasoned": [lines]}}, [errors]).

    Every tracked `*.sh` that is not `*.test.sh` and not under the memory root (a build record can hold
    a frozen repro script, which is no gate). Derived, never listed.
    """
    tracked = [p for p in run("git", "ls-files", cwd=root).split("\n")
               if p.endswith(".sh") and not p.endswith(".test.sh")
               and not p.startswith(m.rstrip("/") + "/")]
    out, errors = {}, []
    for rel in tracked:
        try:
            rows = scan_shell_lines(read(os.path.join(root, rel)))
        except OSError:
            continue
        if rows and rows[-1] is None:
            errors.append(f"check-arms: {rel} ends inside an unterminated quote or here-document by "
                          f"this module's reading, so its refusal sites cannot be read — bash and the "
                          f"reader disagree, and reading the rest as clean would hide every site in it")
            continue
        cands = []
        for k, (raw, code, _cont, here) in enumerate(rows):
            if here or "fail() {" in raw or HELPER_RE.match(raw) or FAIL_RE.search(raw):
                continue
            em, sm = EXIT_RE.search(code), STATUS_RE.search(code)
            if em or sm:
                cands.append((k, "exit" if em else "status", (em or sm).start()))
        site_rows = {k for k, _, _ in cands}
        sites, unreasoned, markers_read = [], [], set()
        for k, kind, pos in cands:
            start = k
            while start > 0 and rows[start][2]:
                start -= 1
            cls, sig, src = derive_refusal_reason(rows, start, k, pos, site_rows - {k})
            if cls == "unreasoned":
                unreasoned.append(k + 1)
                continue
            mk = read_arm_marker(rows, start, site_rows - {k})
            if mk:
                markers_read.add(mk[1])
                if cls == "reasoned":
                    errors.append(f"check-arms: {rel}:{mk[1]} carries an arm-signature marker above the "
                                  f"REASONED site at line {k + 1}, whose signature is derived from its "
                                  f"own message — a declared one beside it is two answers to one "
                                  f"question; delete the marker")
                elif len(mk[0]) < 12:
                    errors.append(f"check-arms: {rel}:{mk[1]} carries an arm-signature marker shorter "
                                  f"than 12 characters ({mk[0]!r}), too short to assert on")
                else:
                    sig, src = mk[0], mk[1]
            sites.append({"gate": rel, "kind": kind, "line": k + 1, "cls": cls, "sig": sig,
                          "src": src, "key_sig": sig or " ".join(rows[k][0].split())})
        for j, r in enumerate(rows):
            if not r[3] and MARKER_RE.match(r[0]) and not r[1].strip() and j + 1 not in markers_read:
                errors.append(f"check-arms: {rel}:{j + 1} carries an arm-signature marker no delegated "
                              f"site reads — its site was deleted or moved out of the block, and a "
                              f"marker that outlives its site would arm nothing; delete or re-place it")
        seen = {}
        for s in sites:
            key = (s["kind"], s["key_sig"])
            seen[key] = seen.get(key, 0) + 1
            s["occ"] = seen[key]
        if sites or unreasoned:
            out[rel] = {"sites": sites, "unreasoned": unreasoned}
    return out, errors


def parse_pin(root: str, m: str, graded: bool = False) -> tuple:
    """-> (fail pins, refusal pins, refusal pins not read), from the central file AND every SIDECAR.

    A pin is a dict: `gate`, `check` (a fail number, or `exit` or `status`), `sig`, `count`, and the
    `file` and `line` it was read from. The central file is a ledger population read through the
    factory (TOOL-dWitnessedBar-16): one row per key, its count the branches or sites of that key. A
    sidecar keeps its legacy grammar, one row per ordinal, and its rows of one key are counted into one
    pin. A pin whose check is `exit` or `status` is signature 2's: with the switch off it is not read
    at all and only counted, which the OFF line reports.

    TOOL-aRepatriatedFork-18 S5. A pin for a SHIPPED gate is a fact about gov's bytes, so it travels
    with them: a tracked `unarmed-branches.txt` in any directory other than the central one pins the
    gates of THAT directory, and its gate column is relative to it. So `unattended.sh<TAB>9<TAB>1…`
    means the same branch at `<prefix>/unattended/` and at `scripts/unattended/`, and no adopter re-keys
    gov's rows by hand. The sidecar set is every tracked file of that name, not the discovered gates'
    directories, so a sidecar whose gate vanished is still read and still reds as stale.
    """
    central = f"{m}/{PIN}"
    sidecars = sorted(p for p in run("git", "ls-files", cwd=root).split("\n")
                      if os.path.basename(p) == os.path.basename(PIN) and p != central)
    rows, rrows, unread = [], [], 0

    def add(pins, gate, check, sig, count, line, label):
        for pin in pins:
            if (pin["gate"], pin["check"], pin["sig"], pin["file"]) == (gate, check, sig, label):
                pin["count"] += count
                return
        pins.append({"gate": gate, "check": check, "sig": sig, "count": count, "line": line, "file": label})

    p = os.path.join(root, central)
    if os.path.isfile(p):
        keyed, bad = LL.read_rows(p, len(PIN_FIELDS), verbatim=PIN_VERBATIM)
        if bad:
            raise Problem(f"{central}: {LL.render_malformed(bad[0])}")
        for (gate, check, sig), (count, _values, line, _row) in keyed.items():
            if check in REFUSAL_KINDS and not graded:
                unread += 1
                continue
            add(rrows if check in REFUSAL_KINDS else rows, gate, check, sig, count, line, central)
    for label in sidecars:
        p = os.path.join(root, label)
        if not os.path.isfile(p):
            continue
        base = os.path.dirname(label)
        for i, line in enumerate(read(p).split("\n"), 1):
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            parts = line.split("\t")
            if len(parts) > 1 and parts[1].strip() in REFUSAL_KINDS:
                if not graded:
                    unread += 1
                    continue
                if len(parts) not in (4, 5):
                    raise Problem(f"{label}:{i}: a `{parts[1].strip()}` row takes 4 or 5 tab-separated fields "
                                  f"(gate<TAB>kind<TAB>occurrence<TAB>signature[<TAB>reason]), got {len(parts)}")
                add(rrows, f"{base}/{parts[0].strip()}", parts[1].strip(), parts[3].strip(), 1, i, label)
                continue
            if len(parts) != 4:
                raise Problem(f"{label}:{i}: expected 4 tab-separated fields "
                              f"(gate<TAB>check<TAB>ordinal<TAB>signature), got {len(parts)}")
            add(rows, f"{base}/{parts[0].strip()}", parts[1].strip(), parts[3].strip(), 1, i, label)
    return rows, rrows, unread


def render_pin_kind(check: str) -> str:
    """How a message names a pin's kind: `check <n> branch` for signature 1, `<kind> site` for signature 2."""
    return f"{check} site" if check in REFUSAL_KINDS else f"check {check} branch"


def derive_pin_index(pins: list, noun: str, bad: list) -> dict:
    """{(gate, check, sig): pin}, a key pinned in a second file refused by name. ONE key, ONE pin: two
    rows for it means two files can disagree about its count and each check would read only one."""
    keys = {}
    for r in pins:
        key = (r["gate"], r["check"], r["sig"])
        if key in keys:
            o = keys[key]
            bad.append(f"check-arms: {r['file']}:{r['line']} pins {r['gate']} {render_pin_kind(r['check'])} "
                       f"{r['sig']!r}, which {o['file']}:{o['line']} already pins — a {noun} is pinned in "
                       f"exactly one file; delete one of the two rows")
            continue
        keys[key] = r
    return keys


def check_pins(items: list, keyed: dict, unpinned, scanned: set, bad: list) -> list:
    """The pins of one signature against the live population, both ways through the factory's
    `compare_counts`: an unpinned unarmed item is `unpinned(item)`'s message, a count that rose or fell
    or a row no unarmed item carries is named over its key and count. -> the pinned unarmed items."""
    measured, armed, live = {}, set(), {}
    for it in items:
        key = it["key"]
        if it["armed"]:
            armed.add(key)
            continue
        measured[key] = measured.get(key, 0) + 1
        live.setdefault(key, []).append(it)
    waived = []
    for name, key, have, want in LL.compare_counts(measured, {k: r["count"] for k, r in keyed.items()},
                                                   "shrink-only"):
        gate, check, sig = key
        r, kind = keyed.get(key), render_pin_kind(key[1])
        if name == "undeclared site":
            bad.extend(unpinned(it) for it in live[key])
        elif name == "count rose":
            bad.append(f"check-arms: {gate} has {have} unarmed {kind} {sig!r} and "
                       f"{r['file']}:{r['line']} pins {want} — the new one has no POSITIVE assertion "
                       f"naming its own failure text; arm it")
        elif name == "count fell":
            why = "the others are armed now" if key in armed else "the others are gone"
            bad.append(f"check-arms: {r['file']}:{r['line']} pins {want} of {gate} {kind} {sig!r} "
                       f"and {have} remain unarmed — {why}; lower its count (the pin is shrink-only)")
        elif key in armed:
            bad.append(f"check-arms: {r['file']}:{r['line']} pins {gate} {kind} {sig!r}, which IS "
                       f"armed now — delete the row (the pin is shrink-only)")
        else:
            why = ("the gate is no longer in the population" if gate not in scanned
                   else "the guard was deleted or renumbered, or its message reworded")
            bad.append(f"check-arms: {r['file']}:{r['line']} pins {gate} {kind} {sig!r}, which no "
                       f"longer exists — {why}")
    for key, its in live.items():
        if key in keyed and measured[key] <= keyed[key]["count"]:
            waived.extend(its)
    return waived


def parse_floors(conf: dict) -> dict:
    """`ARMS_FLOORS="<gate>:<branches>:<armed> …"` — per gate, both one-sided upward."""
    out = {}
    for tok in conf.get("ARMS_FLOORS", "").split():
        parts = tok.rsplit(":", 2)
        if len(parts) != 3 or not parts[1].isdigit() or not parts[2].isdigit():
            raise Problem(f"check-arms: ARMS_FLOORS entry {tok!r} is not <gate>:<branches>:<armed>")
        out[parts[0]] = (int(parts[1]), int(parts[2]))
    return out


# ------------------------------------------------------------------- the growth budget (TOOL-aSparedSpawn-14)
# A floor stops a gate SHRINKING without a reason; nothing stopped one GROWING, and the unattended
# driver went from 168 refusal sites to 359 in seven weeks with about 8% of them ever seen firing.
# A ceiling is the floor's other half: per gate, for the floors' reason, counted on the same census
# the floor's first number counts, and raised only by a dated decision. A site joining a declared
# FAMILY is priced harder still: the family has a shared table, and a new per-verb site is the
# repetition the table exists to end.
# WHAT THESE DO NOT CHECK: that a decision id's row actually decided the number beside it (it only
# has to exist), that a family pattern means what its name says, or that a retired refusal's
# survivor refuses the same condition (it only has to still carry the signature it was recorded with).
from id_grammar import SlugPattern  # noqa: E402  the slug grammar, bound at first use (TOOL-dTotalRecall-5 S7)
ID_SHAPE_RE = SlugPattern(lambda g: r"[A-Z]+-(?:" + g.slug_class + r")-[0-9]+")
DATE_SHAPE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")
RETIREMENTS = "project/refusal-retirements.txt"
FAMILIES_SUFFIX = ".families.txt"


def read_decision_ids(root: str, m: str) -> str:
    """The decision log's text with its rotated archives' after it, or '' when the tree keeps none — every join
    below reads it once. A rotation moves rows byte-identical to `archive/DECISIONS.<date>.md`, and a ceiling
    a moved row raised stays recorded there (TOOL-dLinkedLibrary-1's routing)."""
    paths = [os.path.join(root, m, "DECISIONS.md")] + sorted(glob.glob(os.path.join(root, m, "archive", "DECISIONS.*.md")))
    return "".join(read(p) for p in paths if os.path.isfile(p))


def check_id_carried(ident: str, log: str) -> bool:
    """True when the decision log carries `ident` as a WHOLE id, never as a prefix of a longer one."""
    return re.search(r"(?<![A-Za-z0-9-])" + re.escape(ident) + r"(?![0-9])", log) is not None


def parse_ceilings(conf: dict) -> tuple:
    """`REFUSAL_CEILINGS="<gate>:<count>:<date>:<decision id> …"` -> ({gate: (count, date, id)}, [errors])."""
    out, bad = {}, []
    for tok in conf.get("REFUSAL_CEILINGS", "").split():
        parts = tok.split(":")
        gate, rest = parts[0], parts[1:]
        count = rest[0] if rest and rest[0].isdigit() else None
        date = next((p for p in rest if DATE_SHAPE_RE.fullmatch(p)), None)
        ident = next((p for p in rest if ID_SHAPE_RE.fullmatch(p)), None)
        why = ("its count is not an integer" if count is None else "it lacks its date (YYYY-MM-DD)"
               if date is None else "it lacks its decision id" if ident is None
               else "it carries more than four fields" if len(parts) != 4 else "")
        if why:
            bad.append(f"check-arms: REFUSAL_CEILINGS token {tok!r} is malformed — {why}; a token is "
                       f"<gate>:<count>:<date>:<decision id>, and a ceiling nobody dated or attributed "
                       f"is a number with no reason behind it")
            continue
        out[gate] = (int(count), date, ident)
    return out, bad


# >>> home_graded_py — canonical copy: home_graded.py in gov's lib dir (byte-identical; gated)
def derive_home_graded(root):
    """The set of tracked paths under `root` that a `.governance/install.json` `engine` row installed
    at gov's own bytes (`oid` == `gov_oid`) and that still hash to them. Empty when there is no
    receipt, it does not read, or the hash fails: the caller then grades every path, as before."""
    import json
    import pathlib
    import subprocess
    root = pathlib.Path(root)
    try:
        rows = json.loads((root / ".governance" / "install.json").read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        return set()
    want = {}
    for row in rows:
        if not isinstance(row, dict) or row.get("role") != "engine":
            continue
        path, oid = row.get("path"), row.get("oid")
        if isinstance(path, str) and isinstance(oid, str) and oid and oid == row.get("gov_oid") \
                and ".." not in path.split("/") and (root / path).is_file():
            want[path] = oid
    if not want:
        return set()
    paths = sorted(want)
    try:
        out = subprocess.run(["git", "hash-object", "--stdin-paths"], cwd=str(root),
                             input="".join(p + "\n" for p in paths), capture_output=True,
                             text=True, encoding="utf-8")
    except OSError:
        return set()
    got = out.stdout.split()
    if out.returncode != 0 or len(got) != len(paths):
        return set()
    return {p for p, oid in zip(paths, got) if oid == want[p]}
# <<< home_graded_py


def check_families(root: str, census: dict, log: str) -> tuple:
    """-> (problems, report lines) for every tracked `<stem>.families.txt` sidecar.

    A row is `<family><TAB><ceiling><TAB><date><TAB><decision id><TAB><ERE>`; the family's count is
    the gate's sites whose MESSAGE the ERE matches (a fail branch's whole message, a refusal site's
    signature). Over its ceiling is a red naming the family; a pattern matching nothing is a red too,
    because a pattern that cannot match cannot price anything.
    """
    bad, lines = [], []
    sidecars = sorted(p for p in run("git", "ls-files", cwd=root).split("\n") if p.endswith(FAMILIES_SUFFIX))
    # A SIDECAR GOV INSTALLED AT ITS OWN BYTES cites gov's decisions (TOOL-dHomeGraded-1 S3): its rows
    # were raised by gov's owner and recorded in gov's DECISIONS.md, which no adopter carries. Its
    # shape, patterns and ceilings are still graded here; only the decision join is gov's.
    home = derive_home_graded(root)
    for rel in sidecars:
        gate = rel[:-len(FAMILIES_SUFFIX)] + ".sh"
        if gate not in census:
            bad.append(f"check-arms: {rel} prices the families of {gate}, which is NOT in the discovered "
                       f"population — the gate moved or left, and its families price nothing now")
            continue
        for i, row in enumerate(read(os.path.join(root, rel)).split("\n"), 1):
            if not row.strip() or row.lstrip().startswith("#"):
                continue
            f = row.split("\t")
            if (len(f) != 5 or not f[1].isdigit() or not DATE_SHAPE_RE.fullmatch(f[2])
                    or not ID_SHAPE_RE.fullmatch(f[3]) or not f[4]):
                bad.append(f"check-arms: {rel}:{i} is not <family><TAB><ceiling><TAB><date><TAB><decision "
                           f"id><TAB><ERE>, so the family it meant to price is priced by nothing")
                continue
            name, ceil, date, ident, ere = f[0], int(f[1]), f[2], f[3], f[4]
            try:
                pat = re.compile(ere)
            except re.error as exc:
                bad.append(f"check-arms: {rel}:{i} family {name} carries a pattern that does not compile ({exc})")
                continue
            if rel not in home and not check_id_carried(ident, log):
                bad.append(f"check-arms: {rel}:{i} family {name} names {ident}, which no DECISIONS.md row "
                           f"carries — a family ceiling is raised by a recorded decision or not at all")
            got = sum(1 for msg in census[gate] if pat.search(msg))
            lines.append(f"check-arms: family {gate} {name} {got}/{ceil} · {date} · {ident}")
            if got == 0:
                bad.append(f"check-arms: {rel}:{i} family {name} matches no refusal site in {gate}, and a "
                           f"pattern that cannot match cannot refuse anything — re-measure it or delete the row")
            elif got > ceil:
                bad.append(f"check-arms: {gate} carries {got} site(s) in family {name} against its ceiling "
                           f"of {ceil} ({rel}:{i}) — a new per-verb site: extend the family's shared table "
                           f"instead")
    return bad, lines


def check_retirements(root: str, m: str, log: str) -> tuple:
    """-> (problems, report lines) for the retirement registry, one row per retired refusal.

    A LEDGER POPULATION (TOOL-dWitnessedBar-16 §8 F12), `append-only`, read through the factory: every
    field this check grades is a key field, `<decision id> TAB <gate> TAB <check> TAB <R1> … <R4> TAB
    <survivor file> TAB <its signature> TAB <replay line>`, then a count, sha and disposition. A row
    with too few fields is the factory's malformed line. A row is graded on its FIELDS and on one join:
    its survivor file still carries the signature recorded for it.
    """
    rel = f"{m}/{RETIREMENTS}"
    p = os.path.join(root, rel)
    if not os.path.isfile(p):
        return [], [f"check-arms: retirements — no registry at {rel}, so no retired refusal is joined to a survivor"]
    keyed, malformed = LL.read_rows(p, len(RETIREMENT_FIELDS), verbatim=RETIREMENT_VERBATIM)
    bad = [f"check-arms: {rel}: {LL.render_malformed(entry)}" for entry in malformed]
    for key, (_count, _values, i, _row) in keyed.items():
        f = dict(zip(RETIREMENT_FIELDS, key))
        ident = f["unit"]
        if not ID_SHAPE_RE.fullmatch(ident):
            bad.append(f"check-arms: {rel}:{i} names `{ident}` in its unit field, which is not a decision "
                       f"id, so nothing says which decision retired what")
            continue
        if not check_id_carried(ident, log):
            bad.append(f"check-arms: {rel}:{i} names {ident}, which no DECISIONS.md row carries — a "
                       f"retirement is the owner's decision, and one with no row is nobody's")
        for k in ("R1", "R2", "R3", "R4"):
            if not f[k.lower()]:
                bad.append(f"check-arms: {rel}:{i} ({ident}) lacks its {k} field, and the review admits a "
                           f"retirement only with all four criteria filled")
        if not f["survivor"] or not f["signature"]:
            bad.append(f"check-arms: {rel}:{i} ({ident}) lacks its survivor field, so nothing names where "
                       f"the retired condition still refuses")
        elif f["signature"] not in (read(os.path.join(root, f["survivor"]))
                                    if os.path.isfile(os.path.join(root, f["survivor"])) else ""):
            bad.append(f"check-arms: {rel}:{i} ({ident}) names the survivor {f['survivor']}, which no longer "
                       f"carries its signature {f['signature']!r} — the condition this retirement relied on "
                       f"surviving may be gone; restore it, or record a new survivor")
        if not f["replay"]:
            bad.append(f"check-arms: {rel}:{i} ({ident}) lacks its replay field, so nothing shows the "
                       f"retired condition was observed refusing after the retirement")
    return bad, [f"check-arms: retirements — {len(keyed) + len(malformed)} row(s) read from {rel}"]


def classify(root: str, conf: dict, pairs=None) -> dict:
    m = conf["MEMORY_ROOT"]
    graded = check_refusal_switch(conf)
    pairs = discover(root) if pairs is None else pairs
    brs, errors = [], []
    for gate_rel, test_rel in pairs:
        # A gate that raises does NOT abort the walk: for the duration of that red the gate would
        # otherwise enforce nothing else — every other gate's unarmed branches, every stale pin row
        # and both floors would go unchecked, and a second regression could land under cover.
        try:
            gb = branches(root, gate_rel)
            numbered = [(test_rel, no, l) for no, l in armed_signatures(root, test_rel)]
            # S6: an adopter that forks a gate arms ITS branches in `<stem>.local.test.sh`, which no
            # descriptor claims, so the shipped sibling stays byte-identical to gov's. Optional: an
            # absent or empty one arms nothing and is not an error.
            local_rel = test_rel[:-len(".test.sh")] + ".local.test.sh"
            if os.path.isfile(os.path.join(root, local_rel)):
                numbered += [(local_rel, no, l) for no, l in armed_signatures(root, local_rel)]
        except Problem as exc:
            errors.append(str(exc))
            continue
        lines = {l for _, _, l in numbered}
        for b in gb:
            b["armed"] = next((f for f, _, l in numbered if b["sig"] in l), None)
        # A STRANDED prefix: the first arm-shaped line holding the signature's opening run but not
        # the whole of it. Diagnosis only — the branch stays unarmed (TOOL-aWokenSentinel-25). A line
        # that arms SOME branch of this gate is that branch's arm, never a sibling's stranded prefix:
        # two messages of one gate opening with the same STRAND_MIN characters is a common shape, and
        # without this exclusion the row names a whole, working arm as the line to lengthen.
        arms = {l for l in lines if any(b["sig"] in l for b in gb)}
        for b in gb:
            b["stranded"] = None
            if not b["armed"] and len(b["sig"]) >= STRAND_MIN:
                head = b["sig"][:STRAND_MIN]
                for f, no, l in numbered:
                    if head in l and l not in arms:
                        b["stranded"] = (f, no)
                        break
        brs.extend(gb)
    pinned, rpinned, unread = parse_pin(root, m, graded)
    # SIGNATURE 2 is scanned in BOTH states: the OFF line's count is that state's liveness assertion.
    found, rerrors = scan_refusal_sites(root, m)
    sites = [s for g in sorted(found) for s in found[g]["sites"]]
    for gate_rel in sorted({s["gate"] for s in sites}):
        test_rel = gate_rel[:-3] + ".test.sh"
        numbered = []
        for rel in (test_rel, test_rel[:-len(".test.sh")] + ".local.test.sh"):
            if os.path.isfile(os.path.join(root, rel)):
                numbered += [(rel, l) for _, l in armed_signatures(root, rel)]
        for s in sites:
            if s["gate"] == gate_rel:
                s["test"] = test_rel
                s["test_missing"] = not os.path.isfile(os.path.join(root, test_rel))
                s["armed"] = next((f for f, l in numbered if s["sig"] and s["sig"] in l), None)
    if graded:
        errors.extend(rerrors)
    gates = sorted({g for g, _ in pairs} | ({s["gate"] for s in sites} if graded else set()))
    return {"branches": brs, "pinned": pinned, "errors": errors, "pairs": pairs, "m": m,
            "graded": graded, "sites": sites, "rpinned": rpinned, "unread": unread,
            "unreasoned": [(g, ln) for g in sorted(found) for ln in found[g]["unreasoned"]],
            "rerrors": rerrors, "gates": gates}


def check_refusal_sites(st: dict) -> tuple:
    """-> (problems, waived lines, census line) for signature 2, under the switch ON."""
    bad = []
    keyed = derive_pin_index(st["rpinned"], "site", bad)
    items = [dict(s, key=(s["gate"], s["kind"], s["key_sig"])) for s in st["sites"]]

    def render_unpinned(s):
        why = (f" — and {s['test']} is missing, so nothing can arm it" if s["test_missing"]
               else " — an unmarked DELEGATED site: mark its block with `# arm-signature: <text its "
                    "callee prints>` and assert that text, or pin it" if not s["sig"] else "")
        return (f"check-arms: {s['gate']}:{s['line']} {s['kind']} site ({s['cls']}) has no "
                f"POSITIVE assertion naming its own failure text ({s['key_sig']!r}) and is not "
                f"pinned in {st['m']}/{PIN} or a sidecar beside the gate{why}")

    scanned = {s["gate"] for s in st["sites"]}
    waived = [f"check-arms: waived {s['gate']}:{s['line']} {s['kind']}"
              for s in check_pins(items, keyed, render_unpinned, scanned, bad)]
    armed = sum(1 for s in st["sites"] if s["armed"])
    census = (f"check-arms: refusal signature — {len(st['sites'])} site(s) in "
              f"{len({s['gate'] for s in st['sites']})} script(s): {armed} armed, {len(waived)} "
              f"waived; {len(st['unreasoned'])} unreasoned line(s) not graded")
    return bad, waived, census


def cmd_check(root: str, conf: dict) -> int:
    st = classify(root, conf)
    brs, pinned, m = st["branches"], st["pinned"], st["m"]
    bad = list(st["errors"])
    # S5: ONE branch key, ONE pin, and the pins graded both ways over (gate, check, signature) and the
    # count of unarmed branches of that key (TOOL-dWitnessedBar-16).
    pin_keys = derive_pin_index(pinned, "branch", bad)
    scanned = {g for g, _ in st["pairs"]}

    def render_unpinned(b):
        hint = (f" — a STRANDED prefix at {b['stranded'][0]}:{b['stranded'][1]} stops short of "
                f"the signature; copy the whole row --report prints") if b["stranded"] else ""
        return (f"check-arms: {b['gate']}:{b['line']} check {b['num']} branch {b['ord']} has "
                f"no POSITIVE assertion naming its own failure text ({b['sig']!r}) and is not "
                f"pinned in {m}/{PIN} or a sidecar beside the gate{hint}")

    check_pins([dict(b, key=(b["gate"], str(b["num"]), b["sig"])) for b in brs], pin_keys,
               render_unpinned, scanned, bad)
    graded = st["graded"]
    sites = st["sites"] if graded else []
    # The signature-2 line prints LAST of the report lines, after the budget's, so it stays the line
    # directly above the verdict that every caller has always read it as.
    if graded:
        rbad, waived, sig2_line = check_refusal_sites(st)
        bad.extend(rbad)
        for line in waived:
            print(line)
    else:
        sig2_line = (f"check-arms: refusal signature OFF — ARMS_REFUSALS is not `graded`, so "
                     f"{len(st['sites'])} refusal site(s) outside fail() go ungraded and {st['unread']} pin "
                     f"row(s) of kind exit or status were not read")
    # PER-GATE floors. An aggregate would let one gate's deletion be masked by another's addition.
    floors = parse_floors(conf)
    # Under the switch ON a script holding a refusal site is a gate too, and its floor counts sites.
    floored = set(st["gates"])
    # NON-VACUITY. Both loops below draw their population from this mapping, so an empty or undeclared
    # `ARMS_FLOORS` leaves them iterating nothing and neither can fire. Refused ONLY when a gate is
    # actually discovered: a tree with no gate has nothing to floor. The remedy names this module by
    # its DERIVED path, never a literal prefix, because an adopter copies it verbatim.
    if not floors and floored:
        bad.append(f"check-arms: ARMS_FLOORS is empty or undeclared while {len(floored)} gate(s) are "
                   f"discovered, so both floor arms have an EMPTY population and neither can fire — a "
                   f"gate leaving discovery would be silent. Declare it in .memory-tree.conf, measured "
                   f"against this tree: `python {kit_rel()}/check-arms.py --emit-floors`. A tree with "
                   f"NO discovered gate is not refused")
    # A FLOOR NAMING A GATE THAT IS NOT IN THE POPULATION IS A FAILURE, not a skip. The count loop
    # further down walks the DISCOVERED gates and looks each floor up by key, so a floor whose gate
    # vanished was never consulted there at all: `cmd_check` returned 0 with no output. Measured —
    # reformatting one gate's helper from `fail() {` to `fail () {` drops it out of discovery
    # entirely, taking 14 branches and 14 arms with it, and every floor stayed green. The pin has
    # this guard already (above) but only for a gate some pin ROW names, so for every other
    # discovered gate the floors are the only backstop there is.
    for gate_rel in sorted(floors):
        if gate_rel not in floored:
            bad.append(f"check-arms: ARMS_FLOORS names {gate_rel}, which is NOT in the discovered "
                       f"population — the gate was renamed, moved, or stopped matching the "
                       f"`fail() {{` + call-site predicate. Its branches and arms are no longer "
                       f"counted by anything; fix the gate or remove the floor in a commit that "
                       f"says why")
    census = {}
    for gate_rel in sorted({b["gate"] for b in brs} | {s["gate"] for s in sites}):
        gb = [b for b in brs if b["gate"] == gate_rel] + [s for s in sites if s["gate"] == gate_rel]
        census[gate_rel] = [b.get("msg") or b.get("sig") or b.get("key_sig") or "" for b in gb]
        want = floors.get(gate_rel)
        if not want:
            continue
        got = (len(gb), sum(1 for b in gb if b["armed"]))
        for i, label in ((0, "fail branch(es) and refusal site(s)" if graded else "fail branch(es)"),
                         (1, "armed branch(es)")):
            if got[i] < want[i]:
                bad.append(f"check-arms: {gate_rel} has {got[i]} {label} against a floor of "
                           f"{want[i]} (ARMS_FLOORS) — a guard or an assertion was removed; lower "
                           f"the floor in a commit that says why")
    # THE CEILINGS, the floors' upper half, on the same census and printed on every run with the
    # date and decision that set each one, so a reader sees what the budget is without the conf.
    log = read_decision_ids(root, m)
    ceilings, cbad = parse_ceilings(conf)
    bad.extend(cbad)
    for gate_rel in sorted(ceilings):
        ceil, date, ident = ceilings[gate_rel]
        if gate_rel not in census:
            bad.append(f"check-arms: REFUSAL_CEILINGS names {gate_rel}, which is NOT in the discovered "
                       f"population, so its ceiling prices nothing — fix the gate or remove the token")
            continue
        got = len(census[gate_rel])
        print(f"check-arms: ceiling {gate_rel} {got}/{ceil} · {date} · {ident}")
        if not check_id_carried(ident, log):
            bad.append(f"check-arms: REFUSAL_CEILINGS token for {gate_rel} names {ident}, which no "
                       f"{m}/DECISIONS.md row carries — a ceiling is raised by a recorded decision or not at all")
        if got > ceil:
            bad.append(f"check-arms: {gate_rel} has {got} fail branch(es) and refusal site(s) against a "
                       f"ceiling of {ceil} (REFUSAL_CEILINGS, {date}, {ident}) — growth past the budget "
                       f"is raised only through the retirement review in the memory-tree README, with a "
                       f"dated decision id; retire or consolidate a site first")
    fbad, flines = check_families(root, census, log)
    rbad, rlines = check_retirements(root, m, log)
    for line in flines + rlines + [sig2_line]:
        print(line)
    bad.extend(fbad + rbad)
    for line in bad:
        print("HYGIENE " + line)
    return 1 if bad else 0


def cmd_report(root: str, conf: dict) -> int:
    st = classify(root, conf)
    floors = parse_floors(conf)
    pinned = {(r["gate"], r["check"], r["sig"]): r["file"] for r in st["pinned"]}
    for gate_rel, test_rel in st["pairs"]:
        gb = [b for b in st["branches"] if b["gate"] == gate_rel]
        want = floors.get(gate_rel, ("unset", "unset"))
        print(f"{gate_rel}  ->  {test_rel}")
        print(f"    branches {len(gb):>3} (floor {want[0]})   armed "
              f"{sum(1 for b in gb if b['armed']):>3} (floor {want[1]})")
        for b in gb:
            # The signature prints WHOLE: this row is what the arm author copies, and a row cut at
            # 72 characters was itself the prefix that stranded every arm over a long message.
            # ...and the FILE that armed or pinned it follows, since S5 and S6 made that one of several.
            pin = pinned.get((b["gate"], str(b["num"]), b["sig"]))
            tail = f"  STRANDED {b['stranded'][0]}:{b['stranded'][1]}" if b["stranded"] else ""
            src = (f"  by {b['armed']}" if b["armed"] else f"  in {pin}" if pin else "")
            flag = "ARMED " if b["armed"] else "PINNED" if pin else "      "
            print(f"      check {b['num']:>2} branch {b['ord']}  line {b['line']:>4}  "
                  f"{flag} {b['sig']}{tail}{src}")
    print(f"pinned rows   : {len(st['pinned'])}")
    # SIGNATURE 2, in both states. `from` is the line the signature was READ from — a reasoned site's
    # print, a delegated site's marker — and is the only defence against a walk's false association.
    rpin = {(r["gate"], r["check"], r["sig"]): r["file"] for r in st["rpinned"]}
    print(f"refusal signature {'graded' if st['graded'] else 'OFF'} — {len(st['sites'])} site(s)")
    for gate_rel in sorted({s["gate"] for s in st["sites"]}):
        gs = [s for s in st["sites"] if s["gate"] == gate_rel]
        print(f"{gate_rel}  ->  {gs[0]['test']}{'  (missing)' if gs[0]['test_missing'] else ''}")
        for s in gs:
            pin = rpin.get((s["gate"], s["kind"], s["key_sig"]))
            flag = "ARMED " if s["armed"] else "WAIVED" if pin else "      "
            src = f"  by {s['armed']}" if s["armed"] else f"  in {pin}" if pin else ""
            print(f"      {s['kind']:<6} site {s['occ']}  line {s['line']:>5}  {flag} {s['cls']:<9} "
                  f"from {s['src']:>5}  {s['key_sig']}{src}")
    for gate_rel, ln in st["unreasoned"]:
        print(f"UNREASONED {gate_rel}:{ln}")
    print(f"refusal pin rows : {len(st['rpinned'])} read, {st['unread']} not read")
    # THE BUDGET (TOOL-aSparedSpawn-14 S4): each gate's census against its ceiling, and the gates no
    # token budgets, named, so an omission reads as one rather than as a gate with room.
    ceilings, cbad = parse_ceilings(conf)
    sites = st["sites"] if st["graded"] else []
    unbudgeted = []
    for gate_rel in st["gates"]:
        got = (sum(1 for b in st["branches"] if b["gate"] == gate_rel)
               + sum(1 for s in sites if s["gate"] == gate_rel))
        if gate_rel in ceilings:
            ceil, date, ident = ceilings[gate_rel]
            print(f"ceiling {gate_rel}  {got}/{ceil} · {date} · {ident}")
        else:
            unbudgeted.append(gate_rel)
    print(f"unbudgeted gates ({len(unbudgeted)}, no REFUSAL_CEILINGS token): {' '.join(unbudgeted) or 'none'}")
    for e in st["errors"] + ([] if st["graded"] else st["rerrors"]) + cbad:
        print("ERROR " + e)
    return 0


def cmd_emit_pin(root: str, conf: dict) -> int:
    """Print the central pin file's measured rows for the CURRENT unarmed set — the measurement, not a
    guess: each key's fields and its count, TAB-joined, as the ledger factory's seed reads them
    (TOOL-dWitnessedBar-16). A row's sha and disposition are the factory's to stamp."""
    st = classify(root, conf)
    counts = {}
    for b in st["branches"]:
        if not b["armed"]:
            key = (b["gate"], str(b["num"]), b["sig"])
            counts[key] = counts.get(key, 0) + 1
    if st["graded"]:
        for s in st["sites"]:
            if not s["armed"]:
                key = (s["gate"], s["kind"], s["key_sig"])
                counts[key] = counts.get(key, 0) + 1
    for key, n in counts.items():
        print("\t".join([*key, str(n)]))
    return 0


def cmd_emit_floors(root: str, conf: dict) -> int:
    """Print the ARMS_FLOORS declaration for the CURRENT census — the measurement, not a guess.

    One token per DISCOVERED gate and never an aggregate, for the reason the module docstring gives.
    The declaration is the ONLY thing on stdout so it can be pasted into `.memory-tree.conf` verbatim;
    anything the walk could not measure goes to stderr, where a paste cannot swallow it.
    """
    st = classify(root, conf)
    toks = []
    sites = st["sites"] if st["graded"] else []
    for gate_rel in st["gates"]:
        gb = ([b for b in st["branches"] if b["gate"] == gate_rel]
              + [s for s in sites if s["gate"] == gate_rel])
        toks.append(f"{gate_rel}:{len(gb)}:{sum(1 for b in gb if b['armed'])}")
    print('ARMS_FLOORS="' + " ".join(toks) + '"')
    if not st["gates"]:
        # A skip announces itself: an empty emission is a declaration of nothing, and pasting it
        # would floor nothing while LOOKING like a declaration.
        print("check-arms: no gate is discovered in this tree, so the line above is EMPTY and floors "
              "nothing — re-emit once a gate lands", file=sys.stderr)
    for e in st["errors"]:
        print("ERROR " + e, file=sys.stderr)
    if st["errors"]:
        # An errored gate contributes no branches, so it would be emitted at 0:0 — a floor that can
        # never fire, declared under the name of a guard. Refuse rather than hand one over.
        print(f"check-arms: {len(st['errors'])} gate(s) errored above and are emitted at 0:0, which "
              f"is a floor that cannot fire — fix them and re-emit before declaring", file=sys.stderr)
        return 1
    return 0


# ----------------------------------------------------------------------------------------- selftest
def _w(path, text):
    d = os.path.dirname(path)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(path, "wb") as fh:
        fh.write(text.encode("utf-8"))


def derive_install_prefix() -> str:
    """The install prefix WITH its trailing slash, derived from where this file sits and empty at a
    root install. Every fixture and host path the self-test builds is spelled through it, never
    through a literal prefix (TOOL-aRepatriatedFork-28)."""
    import pathlib
    here = pathlib.Path(__file__).resolve().parent
    for anc in here.parents:
        if (anc / ".git").exists():
            rel = here.parent.relative_to(anc).as_posix()
            return "" if rel == "." else rel + "/"
    raise SystemExit(f"{pathlib.Path(__file__).name}: not inside a git repository, so there is no "
                     "install prefix to derive")


def cmd_selftest() -> int:
    PFX = derive_install_prefix()   # TOOL-aRepatriatedFork-28
    fails = []

    def arm(label, want, fn):
        import contextlib
        import io

        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                rc = fn()
            got = buf.getvalue() + f"[rc={rc}]"
        except Problem as exc:
            got = str(exc)
        except Exception as exc:  # noqa: BLE001
            got = f"UNEXPECTED {type(exc).__name__}: {exc}"
        ok = (want in got) if want else ("[rc=0]" in got)
        print(("arm ok    " if ok else "arm FAIL  ") + label
              + ("" if ok else f" — expected {want!r}, got: {got.strip()}"))
        if not ok:
            fails.append(label)

    HELPER = 'fail() { echo "HYGIENE check $1 FAILED — $2"; status=1; }\n'
    GATE_A = HELPER + \
        '[ -n "$a" ] && fail 1 "alpha branch message here:\n"\n' \
        '[ -n "$b" ] && fail 1 "beta branch message here:\n"\n' \
        '[ -n "$c" ] && fail 2 "gamma branch message here:\n"\n'
    # The INLINE form: a message followed by more shell on the same line. Capturing to end of line
    # would put `"; BLOCK_OK=0; }` into the signature, which no assertion can ever emit.
    GATE_B = HELPER + '[ -n "$d" ] && { fail 1 "delta branch message here"; BLOCK_OK=0; }\n'

    with tempfile.TemporaryDirectory() as base:
        root = os.path.join(base, "repo")
        os.makedirs(root)
        run("git", "init", "-q", "--template=", ".", cwd=root)
        _w(os.path.join(root, ".memory-tree.conf"),
           f'MEMORY_ROOT=memory\nARMS_FLOORS="{PFX}gate-a.sh:3:1"\n')
        _w(os.path.join(root, PFX, "gate-a.sh"), GATE_A)
        _w(os.path.join(root, PFX, "gate-a.test.sh"), "hit 'alpha branch message here'\n")
        _w(os.path.join(root, PFX, "gate-b.sh"), GATE_B)
        _w(os.path.join(root, PFX, "gate-b.test.sh"), "hit 'delta branch message here'\n")
        # A *.test.sh that QUOTES a fail line AND defines the helper — the shape that would make the
        # whole suite permanently red by demanding a <stem>.test.test.sh.
        _w(os.path.join(root, PFX, "decoy.test.sh"), HELPER + 'fail 1 "decoy message here"\n')
        _w(os.path.join(root, "memory", "project", ".keep"), "")
        run("git", "add", "-A", cwd=root)
        run("git", "commit", "-q", "-m", "f", "--no-verify", cwd=root)
        conf = load_conf(root)
        pin = os.path.join(root, "memory", "project", "unarmed-branches.txt")
        # A tracked tree with no `fail() {` gate at all: the non-vacuity refusal must stay silent
        # there, because an empty population has nothing to floor.
        empty = os.path.join(base, "empty")
        os.makedirs(empty)
        run("git", "init", "-q", "--template=", ".", cwd=empty)
        _w(os.path.join(empty, "README.md"), "no gates here yet\n")
        run("git", "add", "-A", cwd=empty)
        run("git", "commit", "-q", "-m", "e", "--no-verify", cwd=empty)

        arm("two gates are discovered, the decoy test is not",
            "[rc=0]",
            lambda: 0 if [g for g, _ in discover(root)] == [f"{PFX}gate-a.sh", f"{PFX}gate-b.sh"] else 1)
        arm("branches are keyed on the call site, not the check number", "[rc=0]",
            lambda: 0 if [(b["num"], b["ord"]) for b in branches(root, f"{PFX}gate-a.sh")]
            == [(1, 1), (1, 2), (2, 1)] else 1)
        arm("a command substitution is dropped from the signature like a variable", "[rc=0]",
            lambda: 0 if signature(message_of('substituted message here; repair with $(derive_x)"'))
            == "substituted message here; repair with" else 1)
        arm("the capture stops at the closing quote, not end of line", "[rc=0]",
            lambda: 0 if branches(root, f"{PFX}gate-b.sh")[0]["sig"] == "delta branch message here" else 1)

        # the PIN key carries the gate: both gates have a (1,1)
        _w(pin, f"{PFX}gate-a.sh\t1\tbeta branch message here\t1\tabcdef12\tseeded\n"
                f"{PFX}gate-a.sh\t2\tgamma branch message here\t1\tabcdef12\tseeded\n")
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "p", "--no-verify", cwd=root)
        arm("a fully pinned + armed population passes", None, lambda: cmd_check(root, conf))
        # gate A's (1,1) pinned must NOT exempt gate B's (1,1)
        _w(os.path.join(root, PFX, "gate-b.test.sh"), "# no arm here\n")
        _w(pin, f"{PFX}gate-a.sh\t1\talpha branch message here\t1\tabcdef12\tseeded\n"
                f"{PFX}gate-a.sh\t1\tbeta branch message here\t1\tabcdef12\tseeded\n"
                f"{PFX}gate-a.sh\t2\tgamma branch message here\t1\tabcdef12\tseeded\n")
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "p2", "--no-verify", cwd=root)
        out = []
        arm("a pin for gate A does not exempt gate B's same key",
            f"{PFX}gate-b.sh:2 check 1 branch 1 has no POSITIVE",
            lambda: _capture(cmd_check, root, conf, out))
        arm("...and raises no stale-signature line against gate B", "[rc=0]",
            lambda: 0 if not any("gate-b" in l and "reworded" in l for l in out) else 1)
        arm("...and gate A's own armed branch is reported as wrongly pinned",
            f"pins {PFX}gate-a.sh check 1 branch 'alpha branch message here', which IS armed now",
            lambda: _capture(cmd_check, root, conf, []))

        # a missing sibling test is a NAMED failure, and it does not abort the other gate
        _w(pin, f"{PFX}gate-a.sh\t1\tbeta branch message here\t1\tabcdef12\tseeded\n"
                f"{PFX}gate-a.sh\t2\tgamma branch message here\t1\tabcdef12\tseeded\n")
        os.remove(os.path.join(root, PFX, "gate-b.test.sh"))
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "rm", "--no-verify", cwd=root)
        arm("a gate with no sibling test is named", "gate-b.test.sh is missing, but its gate has",
            lambda: cmd_check(root, conf))
        out2 = []
        _w(pin, "")
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "e", "--no-verify", cwd=root)
        # line-agnostic on purpose: the assertion is about WHICH gate still gets scanned, not about
        # where in that gate the branch happens to sit.
        arm("one gate's error does not hide the other gate's branches",
            f"{PFX}gate-a.sh:4 check 1 branch 2 has no POSITIVE",
            lambda: _capture(cmd_check, root, conf, out2))

        # restore gate B, then the per-gate floors
        _w(os.path.join(root, PFX, "gate-b.test.sh"), "hit 'delta branch message here'\n")
        _w(pin, f"{PFX}gate-a.sh\t1\tbeta branch message here\t1\tabcdef12\tseeded\n"
                f"{PFX}gate-a.sh\t2\tgamma branch message here\t1\tabcdef12\tseeded\n")
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "r", "--no-verify", cwd=root)
        arm("restored population passes", None, lambda: cmd_check(root, conf))
        confh = dict(conf, ARMS_FLOORS=f"{PFX}gate-a.sh:4:1")
        arm("a per-gate branch floor catches a deleted guard",
            f"{PFX}gate-a.sh has 3 fail branch(es) against a floor of 4",
            lambda: cmd_check(root, confh))
        confa = dict(conf, ARMS_FLOORS=f"{PFX}gate-a.sh:3:2")
        arm("a per-gate armed floor catches a dropped assertion",
            f"{PFX}gate-a.sh has 1 armed branch(es) against a floor of 2",
            lambda: cmd_check(root, confa))
        # CROSS-GATE COMPENSATION: an aggregate floor would be satisfied here; a per-gate one is not.
        confc = dict(conf, ARMS_FLOORS=f"{PFX}gate-a.sh:4:1 {PFX}gate-b.sh:0:0")
        arm("a per-gate floor is not satisfied by another gate's growth",
            f"{PFX}gate-a.sh has 3 fail branch(es)",
            lambda: cmd_check(root, confc))

        # A FLOOR whose gate is gone. The floors loop walks the DISCOVERED gates and looks each floor
        # up by key, so before this guard a floor for a vanished gate was never consulted at all:
        # rc=0, no output, and a whole gate's branches and arms silently uncounted. The escape is not
        # hypothetical — reformatting `fail() {` to `fail () {` drops a gate out of discovery.
        confz = dict(conf, ARMS_FLOORS=f"{PFX}gate-a.sh:3:1 {PFX}gate-gone.sh:9:9")
        arm("a floor naming a gate outside the population is a failure",
            "which is NOT in the discovered population", lambda: cmd_check(root, confz))
        # ...and the same floor set with the gate PRESENT is silent, so the arm above is not passing
        # because cmd_check reds on everything.
        arm("...and a floor whose gate IS discovered stays silent", "[rc=0]",
            lambda: cmd_check(root, dict(conf, ARMS_FLOORS=f"{PFX}gate-a.sh:3:1")))

        # A GATE THAT LEAVES THE POPULATION — the measured escape itself, not a floor naming a gate
        # that never existed. Reformatting the helper from `fail() {` to `fail () {` drops a REAL
        # gate out of discovery, taking every branch and every arm with it. The PIN is emptied first
        # on purpose: a pinned gate is already covered by the vanished-gate arm above, and the gates
        # this escape actually threatens are the ones no pin row names, where the floor is the only
        # thing left watching.
        _w(pin, "")
        _w(os.path.join(root, PFX, "gate-a.sh"), GATE_A.replace("fail() {", "fail () {", 1))
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "s5", "--no-verify", cwd=root)
        arm("a gate whose helper is reformatted leaves the discovered population", "[rc=0]",
            lambda: 0 if [g for g, _ in discover(root)] == [f"{PFX}gate-b.sh"] else 1)
        arm("...and its floor is what catches that, with no pin row to help",
            f"ARMS_FLOORS names {PFX}gate-a.sh, which is NOT in the discovered population",
            lambda: cmd_check(root, dict(conf, ARMS_FLOORS=f"{PFX}gate-a.sh:3:1 {PFX}gate-b.sh:1:1")))
        # AC6: ONE discovered gate and an empty declaration. The refusal names the module by the
        # path DERIVED for this install, so the arm asserts the derivation rather than a literal.
        arm("...and an empty ARMS_FLOORS is refused while a gate is discovered",
            "ARMS_FLOORS is empty or undeclared while 1 gate(s) are discovered",
            lambda: cmd_check(root, dict(conf, ARMS_FLOORS="")))
        arm("...and the refusal's remedy names this module at its derived kit path",
            f"`python {kit_rel()}/check-arms.py --emit-floors`",
            lambda: cmd_check(root, dict(conf, ARMS_FLOORS="")))
        arm("--emit-floors prints one token per discovered gate, measured",
            f'ARMS_FLOORS="{PFX}gate-b.sh:1:1"\n[rc=0]',
            lambda: cmd_emit_floors(root, dict(conf, ARMS_FLOORS="")))
        # ...and the SAME floor set over the restored gate is silent, so the arms above are not
        # passing because cmd_check reds on everything.
        _w(os.path.join(root, PFX, "gate-a.sh"), GATE_A)
        _w(pin, f"{PFX}gate-a.sh\t1\tbeta branch message here\t1\tabcdef12\tseeded\n"
                f"{PFX}gate-a.sh\t2\tgamma branch message here\t1\tabcdef12\tseeded\n")
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "s5r", "--no-verify", cwd=root)
        arm("...and the restored gate passes the same floor set", "[rc=0]",
            lambda: cmd_check(root, dict(conf, ARMS_FLOORS=f"{PFX}gate-a.sh:3:1 {PFX}gate-b.sh:1:1")))
        # An EMPTY population is not refused.
        arm("an empty ARMS_FLOORS over a tree with no discovered gate is not refused", "[rc=0]",
            lambda: cmd_check(empty, dict(conf, ARMS_FLOORS="")))

        # a pin whose GATE is gone names that, not "the guard was deleted"
        _w(pin, f"{PFX}gate-z.sh\t1\tvanished gate message here\t1\tabcdef12\tseeded\n"
                f"{PFX}gate-a.sh\t1\tbeta branch message here\t1\tabcdef12\tseeded\n"
                f"{PFX}gate-a.sh\t2\tgamma branch message here\t1\tabcdef12\tseeded\n")
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "z", "--no-verify", cwd=root)
        arm("a pin for a gate outside the population says so",
            "the gate is no longer in the population", lambda: cmd_check(root, conf))

        # a signature present only in the PIN arms nothing
        arm("a signature present only in the PIN arms nothing", "[rc=0]",
            lambda: 0 if not [b for b in classify(root, conf)["branches"]
                              if (b["num"], b["ord"]) == (1, 2) and b["armed"]] else 1)

        # a comment and an absence assertion do not arm
        _w(os.path.join(root, PFX, "gate-a.test.sh"),
           "hit 'alpha branch message here'\n"
           "# this arm would cover: gamma branch message here\n"
           "miss 'beta branch message here'\n")
        _w(pin, "")
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "c", "--no-verify", cwd=root)
        outc = []
        _capture(cmd_check, root, conf, outc)
        arm("a comment naming the message does not arm", "[rc=0]",
            lambda: 0 if any("check 2 branch 1 has no POSITIVE" in l for l in outc) else 1)
        arm("an absence assertion does not arm", "[rc=0]",
            lambda: 0 if any("check 1 branch 2 has no POSITIVE" in l for l in outc) else 1)

        # a message with no assertable literal run is a named error, not a silent skip
        _w(os.path.join(root, PFX, "gate-a.sh"), HELPER + '[ -n "$a" ] && fail 1 "$X:\n"\n')
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "x", "--no-verify", cwd=root)
        arm("a message with no literal run is named", "no literal run long enough",
            lambda: cmd_check(root, conf))

        # A STRANDED prefix. `signature()` runs past the sentence to the first interpolation, so a
        # test quoting the readable head of a long message reads UNARMED with nothing saying the
        # line is there and short; --check and --report now name that line. The verdict does not
        # move, and the report row holds the signature to its last character — a row cut at 72 was
        # the prefix the gotcha told the author to copy (TOOL-aWokenSentinel-25).
        LONG = ("epsilon branch message here runs long enough that a readable prefix of it "
                "strands its arms")
        # The second branch opens with the first's 40 characters: once the test arms branch 1 with
        # the whole signature, that line holds branch 2's opening run and is NOT its stranded prefix.
        _w(os.path.join(root, PFX, "gate-c.sh"),
           HELPER + f'[ -n "$e" ] && fail 1 "{LONG}: $x"\n'
           f'[ -n "$f" ] && fail 2 "{LONG[:40]} but this sibling ends another way: $y"\n')
        _w(os.path.join(root, PFX, "gate-c.test.sh"), f"hit '{LONG[:40]}'\n")
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "s", "--no-verify", cwd=root)
        arm("a test quoting a prefix of a long message is named STRANDED at its line",
            f"STRANDED prefix at {PFX}gate-c.test.sh:1 stops short of the signature; copy the whole row",
            lambda: cmd_check(root, conf))
        arm("...and --report prints that row's signature whole, with the STRANDED line",
            f"{LONG}  STRANDED {PFX}gate-c.test.sh:1",
            lambda: cmd_report(root, conf))
        # the CONTROL: the same test quoting the whole signature arms it, and nothing says STRANDED
        _w(os.path.join(root, PFX, "gate-c.test.sh"), f"hit '{LONG}'\n")
        run("git", "add", "-A", cwd=root); run("git", "commit", "-q", "-m", "w", "--no-verify", cwd=root)
        outs = []
        _capture(cmd_report, root, conf, outs)
        arm("...and the same test quoting the whole signature reads ARMED with no STRANDED token",
            "[rc=0]",
            lambda: 0 if any("ARMED " in l and f"{LONG}  by {PFX}gate-c.test.sh" in l for l in outs)
            and not any("STRANDED" in l and "gate-c" in l for l in outs) else 1)

        # TOOL-aRepatriatedFork-18 S5 + S6, in a tree of their own: a SIDECAR pin beside the gate,
        # keyed relative to its directory, and an adopter's `<stem>.local.test.sh`. Both were
        # observed red against the a7c78ad2 reader, which read neither file.
        side = os.path.join(base, "side")
        os.makedirs(side)
        run("git", "init", "-q", "--template=", ".", cwd=side)
        _w(os.path.join(side, ".memory-tree.conf"),
           f'MEMORY_ROOT=memory\nARMS_FLOORS="{PFX}kit/g.sh:2:1"\n')
        _w(os.path.join(side, PFX, "kit", "g.sh"),
           HELPER + '[ -n "$a" ] && fail 1 "sidecar pinned branch here"\n'
                    '[ -n "$b" ] && fail 2 "local arm branch message here"\n')
        _w(os.path.join(side, PFX, "kit", "g.test.sh"), "# the shipped suite arms neither\n")
        _w(os.path.join(side, PFX, "kit", "g.local.test.sh"), "hit 'local arm branch message here'\n")
        _w(os.path.join(side, PFX, "kit", "unarmed-branches.txt"),
           "g.sh\t1\t1\tsidecar pinned branch here\n")
        _w(os.path.join(side, "memory", "project", ".keep"), "")
        run("git", "add", "-A", cwd=side)
        run("git", "commit", "-q", "-m", "s", "--no-verify", cwd=side)
        sconf = load_conf(side)
        spin = os.path.join(side, "memory", "project", "unarmed-branches.txt")
        arm("S5+S6: a sidecar pin and a local-suite arm leave the gate green", None,
            lambda: cmd_check(side, sconf))
        arm("...and --report names the sidecar that pinned the branch",
            f"PINNED sidecar pinned branch here  in {PFX}kit/unarmed-branches.txt",
            lambda: cmd_report(side, sconf))
        arm("...and --report names the local suite that armed the other",
            f"ARMED  local arm branch message here  by {PFX}kit/g.local.test.sh",
            lambda: cmd_report(side, sconf))
        _w(spin, f"{PFX}kit/g.sh\t1\tsidecar pinned branch here\t1\tabcdef12\tseeded\n")
        run("git", "add", "-A", cwd=side); run("git", "commit", "-q", "-m", "d", "--no-verify", cwd=side)
        arm("S5: a branch pinned in the central file AND a sidecar is refused, naming both",
            f"{PFX}kit/unarmed-branches.txt:1 pins {PFX}kit/g.sh check 1 branch 'sidecar pinned branch here', "
            "which memory/project/unarmed-branches.txt:1 already pins",
            lambda: cmd_check(side, sconf))
        _w(spin, "")
        _w(os.path.join(side, PFX, "kit", "unarmed-branches.txt"),
           "g.sh\t1\t1\tsidecar pinned branch here\ngone.sh\t1\t1\tvanished sidecar gate here\n")
        run("git", "add", "-A", cwd=side); run("git", "commit", "-q", "-m", "g", "--no-verify", cwd=side)
        arm("S5: a sidecar row whose gate left its directory is stale, named at the sidecar",
            f"{PFX}kit/unarmed-branches.txt:2 pins {PFX}kit/gone.sh check 1 branch 'vanished sidecar gate "
            "here', which no longer exists — the gate is no longer in the population",
            lambda: cmd_check(side, sconf))
        _w(os.path.join(side, PFX, "kit", "unarmed-branches.txt"),
           "g.sh\t1\t1\tsidecar pinned branch here\n")
        os.remove(os.path.join(side, PFX, "kit", "g.local.test.sh"))
        run("git", "add", "-A", cwd=side); run("git", "commit", "-q", "-m", "l", "--no-verify", cwd=side)
        arm("S6: without the local suite the same branch is named unarmed",
            f"{PFX}kit/g.sh:3 check 2 branch 1 has no POSITIVE",
            lambda: cmd_check(side, sconf))

        # SIGNATURE 2 (TOOL-aGraftedHelix-47). Every arm builds its own tree, with the switch set as
        # its label says, so no arm can pass on a sibling's fixture.
        G, T = f"{PFX}kit/adopt.sh", f"{PFX}kit/adopt.test.sh"
        PINF = os.path.join("memory", "project", "unarmed-branches.txt")

        def build_refusal_tree(name, files, refusals="graded", floors=""):
            t = os.path.join(base, name)
            os.makedirs(t)
            run("git", "init", "-q", "--template=", ".", cwd=t)
            _w(os.path.join(t, ".memory-tree.conf"), f'MEMORY_ROOT=memory\nARMS_REFUSALS="{refusals}"\n'
               f'ARMS_FLOORS="{floors}"\n')
            _w(os.path.join(t, "memory", "project", ".keep"), "")
            for rel, text in files.items():
                _w(os.path.join(t, rel), text)
            run("git", "add", "-A", cwd=t)
            run("git", "commit", "-q", "-m", "r", "--no-verify", cwd=t)
            return t, load_conf(t)

        def run_check_text(t, c):
            sink = []
            _capture(cmd_check, t, c, sink)
            return "\n".join(sink)

        def scan_one(t):
            return scan_refusal_sites(t, "memory")[0].get(G, {"sites": [], "unreasoned": []})

        one = '[ -n "$X" ] || { echo "adopt: a one-line refusal with its reason"; exit 1; }\n'
        t1, c1 = build_refusal_tree("r1", {G: one, T: 'hit "$o" "adopt: a one-line refusal with its reason"\n'},
                                    floors=f"{G}:1:1")
        arm("S1: a script with no fail() helper is discovered by a reasoned exit 1",
            "refusal signature — 1 site(s) in 1 script(s): 1 armed, 0 waived; 0 unreasoned line(s) "
            "not graded\n[rc=0]", lambda: cmd_check(t1, c1))
        t2, _c2 = build_refusal_tree("r2", {G: 'if [ ! -f "$CONF" ]; then\n'
                                            '  echo "adopt: the topmost line of the block is the reason"\n'
                                            '  echo "  remedy: a second line that is not the reason"\n'
                                            '  exit 1\nfi\n'})
        arm("S1: a multi-line block's reason is its topmost print", "[rc=0]",
            lambda: 0 if [(s["cls"], s["sig"], s["src"]) for s in scan_one(t2)["sites"]]
            == [("reasoned", "adopt: the topmost line of the block is the reason", 2)] else 1)
        cap3 = ('if ! out=$(python3 mod.py 2>&1); then\n  # arm-signature: and the module said no here\n'
                "  printf '%s\\n' \"$out\"; status=1\nfi\n")
        t3, c3 = build_refusal_tree("r3", {G: cap3, T: 'hit "$o" "and the module said no here"\n'},
                                    floors=f"{G}:1:1")
        arm("S1: a capture-print status=1 is a delegated site signed by its marker", "[rc=0]",
            lambda: 0 if [(s["kind"], s["cls"], s["sig"]) for s in scan_one(t3)["sites"]]
            == [("status", "delegated", "and the module said no here")]
            and "1 armed, 0 waived" in run_check_text(t3, c3) else 1)
        t4, _c4 = build_refusal_tree("r4", {G: '  echo "adopt: a message above the command here"\n'
                                            '  write_skill || exit 1\n'})
        arm("S1: a command-conditioned exit 1 is delegated, not reasoned", "[rc=0]",
            lambda: 0 if [(s["cls"], s["sig"], s["key_sig"]) for s in scan_one(t4)["sites"]]
            == [("delegated", None, "write_skill || exit 1")] else 1)
        t5, _c5 = build_refusal_tree("r5", {G: 'if [ -z "$X" ]; then\n  exit 1\nfi\n'})
        arm("S1: an exit 1 whose block prints nothing is counted unreasoned, not a site", "[rc=0]",
            lambda: 0 if scan_one(t5) == {"sites": [], "unreasoned": [2]} else 1)
        t6, _c6 = build_refusal_tree("r6", {G: 'echo "never exit 1 here, it is quoted"\n'
                                            "# exit 1 in a comment\ncat <<EOF\nexit 1\nstatus=1\nEOF\n"
                                            "x=1  # status=1 in a trailing comment\n"
                                            "msg='a single-quoted exit 1'\n"})
        arm("S1: exit 1 inside quotes, a comment or a here-document body is not a site", "[rc=0]",
            lambda: 0 if scan_one(t6) == {"sites": [], "unreasoned": []} else 1)
        t7, _c7 = build_refusal_tree("r7", {f"{PFX}kit/z.test.sh": one,
                                            os.path.join("memory", "builds", "x", "repro.sh"): one})
        arm("S1: a *.test.sh and a script under the memory root are not discovered", "[rc=0]",
            lambda: 0 if scan_refusal_sites(t7, "memory") == ({}, []) else 1)
        t8, _c8 = build_refusal_tree("r8", {G: HELPER + '[ -n "$a" ] && { fail 1 "alpha branch message '
                                            'here"; exit 1; }\n'})
        arm("S1: a line carrying a fail call is signature 1's alone", "[rc=0]",
            lambda: 0 if scan_one(t8) == {"sites": [], "unreasoned": []} else 1)
        t9, c9 = build_refusal_tree("r9", {G: "# arm-signature: a declared text beside a derived one\n"
                                           '[ -n "$X" ] || { echo "adopt: a reasoned refusal message here"; '
                                           "exit 1; }\n"})
        arm("S1: a marker on a reasoned site is refused",
            f"{G}:1 carries an arm-signature marker above the REASONED site at line 2",
            lambda: cmd_check(t9, c9))
        t10, c10 = build_refusal_tree("r10", {G: "# arm-signature: a marker with no site below it\n"
                                              'echo "nothing refuses here"\n'})
        arm("S1: a marker no delegated site reads is refused",
            f"{G}:1 carries an arm-signature marker no delegated site reads", lambda: cmd_check(t10, c10))

        lone = '[ -n "$X" ] || { echo "adopt: a refusal no fixture stages"; exit 1; }\n'
        row = f"{G}\texit\tadopt: a refusal no fixture stages\t1\tabcdef12\tseeded\n"
        t11, c11 = build_refusal_tree("r11", {G: lone, T: "# no arm\n", PINF: row}, floors=f"{G}:1:0")
        arm("S2: a waived site is printed on every run", "[rc=0]",
            lambda: 0 if f"check-arms: waived {G}:1 exit\n" in run_check_text(t11, c11)
            and cmd_check(t11, c11) == 0 else 1)
        # The count is graded both ways (TOOL-dWitnessedBar-16): a second unarmed site of a pinned key
        # reds as a count that rose, and a pin above the live count as one that fell.
        t12, c12 = build_refusal_tree("r12", {G: lone + lone, T: "# no arm\n", PINF: row}, floors=f"{G}:2:0")
        arm("S2: a second unarmed site of a pinned key reds over its key and count",
            f"{G} has 2 unarmed exit site 'adopt: a refusal no fixture stages' and "
            "memory/project/unarmed-branches.txt:1 pins 1", lambda: cmd_check(t12, c12))
        t12b, c12b = build_refusal_tree("r12b", {G: lone, T: "# no arm\n",
                                                 PINF: row.replace("\t1\tabcdef12", "\t2\tabcdef12")},
                                        floors=f"{G}:1:0")
        arm("S2: a pin above the live count reds, naming the count to lower",
            f"pins 2 of {G} exit site 'adopt: a refusal no fixture stages' and 1 remain unarmed",
            lambda: cmd_check(t12b, c12b))
        t13, c13 = build_refusal_tree("r13", {G: lone, T: 'hit "$o" "adopt: an inserted armed refusal"\n',
                                              PINF: row}, floors=f"{G}:2:1")

        def check_insert_keeps_key():
            _w(os.path.join(t13, G), '[ -f "$Y" ] || { echo "adopt: an inserted armed refusal"; exit 1; }\n'
               + lone)
            return cmd_check(t13, c13)
        arm("S2: a refusal inserted above a pinned site does not re-key its row", None,
            check_insert_keeps_key)
        NT = f"{PFX}kit/notest.sh"
        t14, c14 = build_refusal_tree("r14", {NT: lone, PINF: row.replace(G, NT)},
                                      floors=f"{NT}:1:0")

        def check_testless():
            clean = cmd_check(t14, c14) == 0
            _w(os.path.join(t14, NT), lone + '[ -f "$Y" ] || { echo "adopt: a second refusal unpinned"; '
               "exit 1; }\n")
            return 0 if clean and f"{PFX}kit/notest.test.sh is missing, so nothing can arm it" \
                in run_check_text(t14, c14) else 1
        arm("S2: a test-less script passes with every site pinned, and one unpinned site names the "
            "missing test", "[rc=0]", check_testless)
        t15, c15 = build_refusal_tree("r15", {G: lone, PINF: f"{G}\texit\tan unread row\t1\tabcdef12\tseeded\n"},
                                      refusals="")
        arm("S3: the switch off grades no site, reads no exit row, and prints the OFF line",
            "so 1 refusal site(s) outside fail() go ungraded and 1 pin row(s) of kind exit or status "
            "were not read\n[rc=0]", lambda: cmd_check(t15, c15))
        t16, c16 = build_refusal_tree("r16", {G: lone}, refusals="yes")
        arm("S7: a switch value other than blank or graded is refused by name",
            "ARMS_REFUSALS is 'yes'", lambda: cmd_check(t16, c16))

        # TOOL-aSparedSpawn-14 — the ceiling, the family sidecar and the retirement registry, each over
        # a tree of its own whose gate holds two armed branches and whose decision log carries one id.
        BG, BT = f"{PFX}kit/budget.sh", f"{PFX}kit/budget.test.sh"
        BF, BR = f"{PFX}kit/budget.families.txt", os.path.join("memory", "project", "refusal-retirements.txt")
        bgate = HELPER + ('[ -n "$a" ] && fail 1 "alpha refusal message here: $x"\n'
                          '[ -n "$b" ] && fail 2 "beta refusal message here"\n')
        barms = "hit 'alpha refusal message here'\nhit 'beta refusal message here'\nhit 'alpha refusal second site'\n"
        dlog = "# decisions\n\n- TOOL-tBudget-1 · a dated ceiling\n- TOOL-tBudget-12 · a longer id\n"

        def render_retirement_row(g, s, unit="TOOL-tBudget-1", blank=()):
            """A retirement row in the ledger grammar (TOOL-dWitnessedBar-16 §8 F12), `blank` the field
            positions left empty."""
            f = [unit, g, "3", "records", "none", "survives", "not security-shaped", g, s, "check 2 FAILED"]
            for i in blank:
                f[i] = ""
            return "\t".join(f + ["1", "abcdef12", "seeded"]) + "\n"

        def build_budget_tree(name, ceilings, families="", rows="", extra=""):
            t = os.path.join(base, name)
            os.makedirs(t)
            run("git", "init", "-q", "--template=", ".", cwd=t)
            _w(os.path.join(t, ".memory-tree.conf"), f'MEMORY_ROOT=memory\nARMS_FLOORS="{BG}:2:2"\n'
               f'REFUSAL_CEILINGS="{ceilings}"\n')
            _w(os.path.join(t, "memory", "DECISIONS.md"), dlog)
            _w(os.path.join(t, BG), bgate + extra)
            _w(os.path.join(t, BT), barms)
            if families:
                _w(os.path.join(t, BF), families)
            if rows:
                _w(os.path.join(t, BR), rows)
            run("git", "add", "-A", cwd=t)
            run("git", "commit", "-q", "-m", "b", "--no-verify", cwd=t)
            return t, load_conf(t)

        tb1, cb1 = build_budget_tree("b1", f"{BG}:2:2026-10-12:TOOL-tBudget-1")
        arm("AC3+AC4: a gate at its ceiling passes and prints the ceiling with its date and id",
            f"check-arms: ceiling {BG} 2/2 · 2026-10-12 · TOOL-tBudget-1", lambda: cmd_check(tb1, cb1))
        arm("...and the same tree is green", "[rc=0]", lambda: cmd_check(tb1, cb1))
        tb2, cb2 = build_budget_tree("b2", f"{BG}:1:2026-10-12:TOOL-tBudget-1")
        arm("AC3: a census one above its ceiling reds naming the gate and the review",
            f"{BG} has 2 fail branch(es) and refusal site(s) against a ceiling of 1 (REFUSAL_CEILINGS, "
            "2026-10-12, TOOL-tBudget-1) — growth past the budget is raised only through the retirement "
            "review", lambda: cmd_check(tb2, cb2))
        for label, tok, want in (("lacks its date", f"{BG}:2:TOOL-tBudget-1", "it lacks its date"),
                                 ("lacks its id", f"{BG}:2:2026-10-12", "it lacks its decision id")):
            tb, cb = build_budget_tree("b3" + label[-2:], tok)
            arm(f"AC4: a ceiling token that {label} reds naming the token",
                f"REFUSAL_CEILINGS token {tok!r} is malformed — {want}", lambda tb=tb, cb=cb: cmd_check(tb, cb))
        tb4, cb4 = build_budget_tree("b4", f"{BG}:2:2026-10-12:TOOL-tBudget-9")
        arm("AC4: a ceiling naming an id the decision log does not carry reds naming the token's id",
            f"REFUSAL_CEILINGS token for {BG} names TOOL-tBudget-9, which no memory/DECISIONS.md row "
            "carries", lambda: cmd_check(tb4, cb4))
        tb4r, cb4r = build_budget_tree("b4r", f"{BG}:2:2026-10-12:TOOL-tBudget-9")
        _w(os.path.join(tb4r, "memory", "archive", "DECISIONS.2026-10-13.md"),
           "# archive\n\n- TOOL-tBudget-9 · rotated\n")
        arm("...and a ceiling whose id a rotated archive carries is carried", "[rc=0]",
            lambda: 0 if "names TOOL-tBudget-9" not in run_check_text(tb4r, cb4r) else 1)
        tb4b, cb4b = build_budget_tree("b4b", f"{BG}:2:2026-10-12:TOOL-tBudget-12")
        arm("...and an id carried only as a prefix of a longer one is not carried", "[rc=0]",
            lambda: 0 if "names TOOL-tBudget-12" not in run_check_text(tb4b, cb4b)
            and check_id_carried("TOOL-tBudget-1", "- TOOL-tBudget-12 · x") is False else 1)

        fam = "alpha\t1\t2026-10-12\tTOOL-tBudget-1\t^alpha refusal\n"
        tb5, cb5 = build_budget_tree("b5", f"{BG}:3:2026-10-12:TOOL-tBudget-1", families=fam)
        arm("AC5 control: a family at its ceiling passes and prints with its date and id",
            f"check-arms: family {BG} alpha 1/1 · 2026-10-12 · TOOL-tBudget-1\n", lambda: cmd_check(tb5, cb5))
        tb6, cb6 = build_budget_tree("b6", f"{BG}:3:2026-10-12:TOOL-tBudget-1", families=fam,
                                     extra='[ -n "$c" ] && fail 3 "alpha refusal second site"\n')
        arm("AC5: one more site matching a family at its ceiling reds with the shared-table remedy",
            f"{BG} carries 2 site(s) in family alpha against its ceiling of 1 ({BF}:1) — a new per-verb "
            "site: extend the family's shared table instead", lambda: cmd_check(tb6, cb6))
        tb7, cb7 = build_budget_tree("b7", f"{BG}:2:2026-10-12:TOOL-tBudget-1",
                                     families="dead\t1\t2026-10-12\tTOOL-tBudget-1\t^no such refusal\n")
        arm("AC7: a family pattern matching no refusal site reds naming the family",
            f"{BF}:1 family dead matches no refusal site in {BG}", lambda: cmd_check(tb7, cb7))
        # HOME-GRADED (TOOL-dHomeGraded-1 S3): a sidecar naming a decision this log lacks reds, and the
        # same sidecar claimed by a receipt engine row at gov's bytes cites gov's log and is green.
        gfam = fam.replace("TOOL-tBudget-1", "TOOL-tBudget-9")
        for hn, homed in (("bh-control", False), ("bh-homed", True)):
            th, ch = build_budget_tree(hn, f"{BG}:3:2026-10-12:TOOL-tBudget-1", families=gfam)
            if homed:
                oid = run("git", "hash-object", BF, cwd=th).strip()
                _w(os.path.join(th, ".governance", "install.json"), '{"files": [{"path": "%s", "role": '
                   '"engine", "oid": "%s", "gov_oid": "%s"}]}' % (BF, oid, oid))
            arm("S3 home-graded: a gov-installed sidecar's decision is gov's, so this log is not asked"
                if homed else "S3 control: a sidecar naming a decision this log lacks reds",
                "" if homed else "family alpha names TOOL-tBudget-9, which no DECISIONS.md row carries",
                lambda th=th, ch=ch: cmd_check(th, ch))

        tb8, cb8 = build_budget_tree("b8", f"{BG}:2:2026-10-12:TOOL-tBudget-1",
                                     rows=render_retirement_row(BG, "beta refusal message here"))
        arm("AC1 control: a retirement row whose survivor carries its signature passes", "[rc=0]",
            lambda: cmd_check(tb8, cb8))
        tb9, cb9 = build_budget_tree("b9", f"{BG}:2:2026-10-12:TOOL-tBudget-1",
                                     rows=render_retirement_row(BG, "gamma refusal never written"))
        arm("AC1: a retirement row whose survivor lacks its signature reds naming the row's id",
            f"(TOOL-tBudget-1) names the survivor {BG}, which no longer carries its signature",
            lambda: cmd_check(tb9, cb9))
        for field, at in (("survivor", 7), ("replay", 9)):
            tb, cb = build_budget_tree("b10" + field, f"{BG}:2:2026-10-12:TOOL-tBudget-1",
                                       rows=render_retirement_row(BG, "beta refusal message here", blank=(at,)))
            arm(f"AC2: a retirement row lacking its {field} field reds naming the field",
                f"(TOOL-tBudget-1) lacks its {field} field", lambda tb=tb, cb=cb: cmd_check(tb, cb))
        tb11, cb11 = build_budget_tree("b11", f"{BG}:2:2026-10-12:TOOL-tBudget-1",
                                       rows=render_retirement_row(BG, "beta refusal message here", unit="TOOL-tBudget-7"))
        arm("S2: a retirement row naming an id the decision log does not carry reds",
            "names TOOL-tBudget-7, which no DECISIONS.md row carries", lambda: cmd_check(tb11, cb11))
        tb12, cb12 = build_budget_tree("b12", f"{BG}:2:2026-10-12:TOOL-tBudget-1",
                                       rows=render_retirement_row(BG, "beta refusal message here", unit="a-retirement"))
        arm("a retirement row whose unit field is not a decision id reds",
            "names `a-retirement` in its unit field, which is not a decision id", lambda: cmd_check(tb12, cb12))
        tb13, cb13 = build_budget_tree("b13", f"{BG}:2:2026-10-12:TOOL-tBudget-1",
                                       rows="TOOL-tBudget-1\tRETIRES a row of the old grammar\n")
        arm("a retirement row with too few fields is the factory's malformed line",
            "not the key's fields, a count and every trailing field", lambda: cmd_check(tb13, cb13))
        arm("S4: --report names a ceiling and lists the gates no token budgets",
            f"ceiling {BG}  2/2 · 2026-10-12 · TOOL-tBudget-1\nunbudgeted gates (0, no REFUSAL_CEILINGS "
            "token): none", lambda: cmd_report(tb1, cb1))
        arm("...and a tree with no ceiling lists its gate unbudgeted",
            f"unbudgeted gates (1, no REFUSAL_CEILINGS token): {BG}",
            lambda: cmd_report(tb1, dict(cb1, REFUSAL_CEILINGS="")))

    if fails:
        print(f"FAIL — {len(fails)} arm(s) failed")
        return 1
    print("PASS — check-arms: all arms held")
    return 0


def _capture(fn, root, conf, sink):
    """Run a check, echo its output (so `arm` can match), and keep the lines for a second assertion."""
    import contextlib
    import io

    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        rc = fn(root, conf)
    text = buf.getvalue()
    sink.extend(text.split("\n"))
    print(text, end="")
    return rc


def main(argv):
    mode = argv[1] if len(argv) > 1 else "--check"
    if mode == "--selftest":
        # TOOL-aSparedSpawn-9 S1: the fixtures' identity and line endings, once for every git the
        # selftest runs, in place of two to four `git config` processes per fixture repository.
        os.environ.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t.test", GIT_COMMITTER_NAME="t",
                          GIT_COMMITTER_EMAIL="t@t.test", GIT_CONFIG_COUNT="1",
                          GIT_CONFIG_KEY_0="core.autocrlf", GIT_CONFIG_VALUE_0="false")
        return cmd_selftest()
    try:
        root = run("git", "rev-parse", "--show-toplevel").strip()
    except Exception:  # noqa: BLE001
        print("check-arms: not a git repo")
        return 2
    conf = load_conf(root)
    try:
        if mode == "--check":
            return cmd_check(root, conf)
        if mode == "--report":
            return cmd_report(root, conf)
        if mode == "--emit-pin":
            return cmd_emit_pin(root, conf)
        if mode == "--emit-floors":
            return cmd_emit_floors(root, conf)
        print("usage: check-arms.py [--check|--report|--emit-pin|--emit-floors|--selftest]")
        return 2
    except Problem as exc:
        print(f"HYGIENE {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
