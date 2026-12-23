"""prose.py — a transcript measure of narration, interjections and BUILD/SPEC pair emission. gov:kit runlog@1.25

Contract: the spec for TOOL-aHeardState-2 under the build folder of that slug.

A TURN opens at any main-file user record whose typed text `extract._read_text` returns, whatever its
origin; a tool result never opens one, and back-to-back openers are one turn. In a turn the
FINAL MESSAGE is the assistant text after the turn's last `tool_use` block, and every other assistant
message carrying text, counted once per `message.id`, is one INTERJECTION. Report-only: nothing here
writes, gates or prints message text.

THE PAIR PREDICATE mirrors `format-guard.js` (TOOL-aHeardState-1) step for step: the shapes derived
from the charter's `<!-- microformats -->` fence, rule r1, the adjacency of SPEC under BUILD, and the
derived field shape. A parity arm in that hook's suite feeds both the same messages and requires equal
verdicts, so the two spellings of one predicate cannot drift silently.

WHAT THIS DOES NOT MEASURE: whether a turn ran under a routed build (the transcript does not say, so
every final message counts), any other micro-format, any field value, sub-agent transcripts, and any
record marked `isSidechain`.
"""
import pathlib
import re

import extract as ex

FENCE_OPEN = "<!-- microformats -->"
FENCE_CLOSE = "<!-- /microformats -->"
CHARTER_FILE = "AGENTS.md"
NARRATION_ALARM = 0.40
INTERJECTION_ALARM = 3
FIELD = r"(?:(?! · ).)+?"
FENCE_LINE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


# The marker-region factory (TOOL-dLinkedLibrary-18 S6), INLINED byte-identically from the canonical
# copy named on its marker line and gated by the resolve-python self-test's parity table: the
# microformats fence is read through its `read_region`, as `format-guard.js` reads it through its twin.
# >>> region_py -- canonical copy: region.py in the gov lib dir (byte-identical; gated)
import collections


class RegionError(ValueError):
    """A marker region refused. `rule` is `absent`, `malformed`, `count`, `order`, `nesting`,
    `orphan`, `unclosed`, `crossed`, `mismatched` or `body`; the message names the marker and the rule, and a
    reader with a fallback for an absent region keeps it by catching the `absent` rule."""

    def __init__(self, message, rule):
        super().__init__(message)
        self.rule = rule


class Span(collections.namedtuple("Span", "family name open close depth")):
    """One span of a marker family: the family's index in the list given, its name, the 0-based
    open and close line indexes, and its depth, 1 for an outermost span."""
    __slots__ = ()


def check_marker_line(line, mark, labelled=False):
    """True when `line`, ONE trailing CR stripped, is the marker `mark`: equal to it, or, `labelled`,
    `mark`, one space and any text. One CR, never all of them: awk's `sub(/\\r$/, "")` removes one."""
    line = line[:-1] if line.endswith("\r") else line
    return line == mark or (labelled and line.startswith(mark + " "))


def scan_pair(lines, open_mark, close_mark, labelled=False):
    """`(o, c)`, the 0-based indexes of the one open and the one close marker line of `lines`, the
    close after the open; RegionError naming the marker and the rule otherwise."""
    found = {open_mark: [], close_mark: []}
    for i, line in enumerate(lines):
        hit = [m for m in found if check_marker_line(line, m, labelled)]
        if hit:
            found[hit[0]].append(i)
            continue
        bare = line[:-1] if line.endswith("\r") else line
        for m in found:
            if bare.startswith(m):
                raise RegionError("line %d: %r begins with the marker %r and is not it, so it is a "
                                  "malformed marker" % (i + 1, bare, m), "malformed")
    opens, closes = found[open_mark], found[close_mark]
    if not opens and not closes:
        raise RegionError("no %r / %r marker pair" % (open_mark, close_mark), "absent")
    if len(opens) != 1 or len(closes) != 1:
        raise RegionError("%d %r and %d %r marker line(s), where a pair is exactly one of each"
                          % (len(opens), open_mark, len(closes), close_mark), "count")
    if closes[0] < opens[0]:
        raise RegionError("the %r marker at line %d precedes its open %r at line %d"
                          % (close_mark, closes[0] + 1, open_mark, opens[0] + 1), "order")
    return opens[0], closes[0]


def read_region(text, open_mark, close_mark, labelled=False):
    """The lines of `text` between its one marker pair, as split on newline; RegionError otherwise."""
    lines = text.split("\n")
    o, c = scan_pair(lines, open_mark, close_mark, labelled)
    return lines[o + 1:c]


def set_region(text, open_mark, close_mark, body, labelled=False):
    """`text` with `body` written between its one marker pair, both marker lines and every byte
    outside them kept; RegionError, before any write, otherwise. `body` is the text from the open
    line's newline to the close line: `""` writes no line, and a body not ending in a newline gets one.
    A body line that begins with either marker, the prefix `scan_pair` reads as a marker or a MALFORMED
    one, is refused under the rule `body`, naming it, since the write would leave a pair no later read
    accepts."""
    lines = text.split("\n")
    o, c = scan_pair(lines, open_mark, close_mark, labelled)
    for i, line in enumerate(body.split("\n")):
        for m in (open_mark, close_mark):
            if line.startswith(m):
                raise RegionError("body line %d: %r begins with the marker %r, so the written region would "
                                  "hold a marker line" % (i + 1, line, m), "body")
    if body and not body.endswith("\n"):
        body += "\n"
    return "\n".join(lines[:o + 1]) + "\n" + body + "\n".join(lines[c:])


def scan_regions(text, open_mark, close_mark, labelled=False):
    """`[(o, c), ...]`, every pair of a repeated, non-nested region in file order; RegionError on a
    malformed marker, an open inside another, a close with none open, or an open never closed."""
    pairs, at = [], None
    for i, line in enumerate(text.split("\n")):
        bare = line[:-1] if line.endswith("\r") else line
        if check_marker_line(line, open_mark, labelled):
            if at is not None:
                raise RegionError("line %d: %r opens inside another, opened at line %d"
                                  % (i + 1, open_mark, at + 1), "nesting")
            at = i
        elif check_marker_line(line, close_mark, labelled):
            if at is None:
                raise RegionError("line %d: %r closes with none open" % (i + 1, close_mark), "orphan")
            pairs.append((at, i))
            at = None
        elif bare.startswith(open_mark) or bare.startswith(close_mark):
            raise RegionError("line %d: %r begins with a marker and is not one, so it is a malformed "
                              "marker" % (i + 1, bare), "malformed")
    if at is not None:
        raise RegionError("line %d: %r is never closed" % (at + 1, open_mark), "unclosed")
    return pairs


def scan_family(text, families):
    """`[Span, ...]` in file order: every span of the marker families given, each family
    `(open_lead, close_lead, tail)`, a marker being its lead, a name of `[A-Za-z0-9_.-]`, then `tail`
    exactly, or with `tail` None nothing or a space and any text. Spans nest by depth across every
    family; RegionError on a malformed marker, an orphan close, an unclosed open, a crossed pair and a
    close naming another name."""
    allowed = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789_.-")
    stack, spans = [], []
    for i, line in enumerate(text.split("\n")):
        bare = line[:-1] if line.endswith("\r") else line
        for f, (open_lead, close_lead, tail) in enumerate(families):
            closing = bare.startswith(close_lead)
            if not closing and not bare.startswith(open_lead):
                continue
            rest = bare[len(close_lead if closing else open_lead):]
            n = 0
            while n < len(rest) and rest[n] in allowed:
                n += 1
            name, after = rest[:n], rest[n:]
            if tail is None:
                bad = after != "" and not after.startswith(" ")
            else:
                bad = after != tail
            if not name or bad:
                raise RegionError("line %d: %r begins with the marker %r and is not one, so it is a "
                                  "malformed marker" % (i + 1, bare, close_lead if closing else open_lead),
                                  "malformed")
            if not closing:
                stack.append((f, name, i))
            elif not stack:
                raise RegionError("line %d: %r closes with none open, an orphan close" % (i + 1, bare),
                                  "orphan")
            elif stack[-1][:2] != (f, name):
                held = [s for s in stack if s[:2] == (f, name)]
                if held:
                    raise RegionError("line %d: %r closes across %r opened at line %d, a crossed pair"
                                      % (i + 1, bare, families[stack[-1][0]][0] + stack[-1][1],
                                         stack[-1][2] + 1), "crossed")
                raise RegionError("line %d: %r closes, but the open one is %r at line %d, a close "
                                  "naming another name" % (i + 1, bare, families[stack[-1][0]][0]
                                                           + stack[-1][1], stack[-1][2] + 1),
                                  "mismatched")
            else:
                f0, name0, at = stack.pop()
                spans.append(Span(f0, name0, at, i, len(stack) + 1))
            break
    if stack:
        f, name, at = stack[-1]
        raise RegionError("line %d: %r is never closed, an unclosed open"
                          % (at + 1, families[f][0] + name), "unclosed")
    return sorted(spans, key=lambda s: s.open)
# <<< region_py


def build_shape_regex(definition: str):
    """One line regex from one charter definition, as `buildShapeRegex` in format-guard.js builds it."""
    def render_part(s):
        return "".join(FIELD if re.fullmatch(r"<[^>]*>", t) else re.escape(t)
                       for t in re.split(r"(<[^>]*>)", s))
    body, rest = "", definition
    while True:
        i = rest.find("[ · ")
        if i < 0:
            body += render_part(rest)
            break
        j = rest.find("]", i)
        if j < 0:
            body += render_part(rest)
            break
        body += render_part(rest[:i]) + "(?:" + render_part(rest[i + 1:j]) + ")?"
        rest = rest[j + 1:]
    body = re.sub(r"(?:\\ …|…)$", "(?: · .+)*", body)
    return re.compile("^- " + body + r"\s*$")


def read_charter_shapes(charter: pathlib.Path):
    """`(shapes, error)`: every fenced definition keyed by its head keyword, or why there are none."""
    try:
        text = charter.read_text(encoding="utf-8")
    except OSError:
        return None, f"no {charter.name} at {charter.parent.as_posix()}"
    except UnicodeDecodeError:
        return None, f"{charter.as_posix()} is not readable as UTF-8"
    try:
        held = read_region(text, FENCE_OPEN, FENCE_CLOSE)
    except RegionError as e:
        if e.rule == "absent":
            return None, f"no microformats fence in {charter.as_posix()}"
        return None, f"the microformats fence in {charter.as_posix()} is malformed: {e}"
    shapes = {}
    for line in held:
        m = re.fullmatch(r"- `(.*)`", line)
        if m:
            shapes[m.group(1).split(" — ")[0]] = (m.group(1), build_shape_regex(m.group(1)))
    for need in ("BUILD", "SPEC"):
        if need not in shapes:
            return None, f"{charter.as_posix()}'s microformats fence defines no {need} shape"
    return shapes, ""


def scan_message_lines(message: str) -> list:
    """`(text, fenced)` per line, a fence line counted as fenced, as `scanMessageLines` does."""
    rows, fenced = [], False
    for text in message.split("\n"):
        text = text.rstrip("\r")
        m = FENCE_LINE.match(text)
        # An inline backtick span closed on the same line is not a fence, as in scanMessageLines.
        fence = bool(m) and not (m.group(1)[0] == "`" and "`" in m.group(2))
        rows.append((text, fenced or fence))
        if fence:
            fenced = not fenced
    return rows


def check_pair(rows, shapes, want_spec=True) -> list:
    """The pair defects of one message, the same conditions in the same order as `checkPair`."""
    defects = []

    def check_bare(row, head):
        return not row[1] and row[0].startswith(f"- {head} — ")
    for head in ("BUILD", "SPEC") if want_spec else ("BUILD",):
        hits = [r for r in rows if check_bare(r, head)]
        if not hits:
            loose = next((r for r in rows if f"{head} — " in r[0]), None)
            defects.append(f"{head} not bare" if loose else f"no {head}")
            continue
        if not shapes[head][1].match(hits[-1][0]):
            defects.append(f"{head} off shape")
    if want_spec and not defects:
        idx = max(i for i, r in enumerate(rows) if check_bare(r, "BUILD"))
        if idx + 1 >= len(rows) or not check_bare(rows[idx + 1], "SPEC"):
            defects.append("not adjacent")
    return defects


def resolve_charter(start: pathlib.Path) -> pathlib.Path:
    """`AGENTS.md` at the first directory at or above `start` that holds a `.git`, else beside `start`."""
    here = start.resolve()
    for d in (here, *here.parents):
        if (d / ".git").exists():
            return d / CHARTER_FILE
    return here / CHARTER_FILE


def scan_turns(tree) -> list:
    """Each turn's ordered items: `("text", message id, text)` or `("tool", message id, "")`.

    Any typed user record opens a turn, whatever its origin: an owner prompt, an idle-wake tick (which
    the harness marks `isMeta`), a task notification, a hook's feedback. A tool result never opens
    one, and an opener that follows another with nothing from the assistant between them joins its
    turn, so a slash command and the skill text it injects are one turn."""
    turns, cur = [], None
    for src, _, _, rec in ex.read_records(tree):
        if src != "main" or rec.get("isSidechain") is True:
            continue
        kind = rec.get("type")
        if kind == "user":
            if ex._read_text(rec) is not None and (cur is None or cur):
                cur = []
                turns.append(cur)
            continue
        if kind != "assistant" or cur is None:
            continue
        msg = rec.get("message") if isinstance(rec.get("message"), dict) else {}
        mid = msg.get("id")
        for block in msg.get("content") or ():
            if not isinstance(block, dict):
                continue
            if block.get("type") == "text" and str(block.get("text") or "").strip():
                cur.append(("text", mid, block["text"]))
            elif block.get("type") == "tool_use":
                cur.append(("tool", mid, ""))
    return turns


def measure_prose(turns, shapes) -> dict:
    """The figures over a list of turns. `pair` is None when `shapes` is None."""
    finals, interjections, narr_chars, final_chars, pairs = 0, [], 0, 0, 0
    for items in turns:
        last_tool = max((i for i, it in enumerate(items) if it[0] == "tool"), default=-1)
        before = [it for it in items[:last_tool + 1] if it[0] == "text"]
        after = [it for it in items[last_tool + 1:] if it[0] == "text"]
        narr_chars += sum(len(it[2]) for it in before)
        if not after:
            continue
        finals += 1
        interjections.append(len({it[1] for it in before}))
        final = "\n".join(it[2] for it in after)
        final_chars += len(final)
        if shapes is not None and not check_pair(scan_message_lines(final), shapes):
            pairs += 1
    total = narr_chars + final_chars
    return {
        "turns": len(turns), "finals": finals, "chars": total,
        "share": (narr_chars / total) if total else 0.0,
        "mean": (sum(interjections) / len(interjections)) if interjections else 0.0,
        "max": max(interjections, default=0),
        "above": sum(1 for n in interjections if n > INTERJECTION_ALARM),
        "pair": pairs if shapes is not None else None,
    }


def render_mark(alarm) -> str:
    return "ALARM" if alarm else "ok"


def render_prose_report(sid, fig, charter_error) -> list:
    mark = render_mark
    pair =(f"pair — {fig['pair']}/{fig['finals']} final messages carry the BUILD/SPEC pair"
            if fig["pair"] is not None else f"pair — unknown · {charter_error}")
    return [
        f"prose — {sid} · turns {fig['turns']} · final messages {fig['finals']}",
        f"narration — {fig['share'] * 100:.1f}% of {fig['chars']} assistant prose characters · "
        f"{mark(fig['share'] > NARRATION_ALARM)} above {NARRATION_ALARM * 100:.0f}%",
        f"interjections — mean {fig['mean']:.1f} · max {fig['max']} · turns above {INTERJECTION_ALARM} "
        f"{fig['above']} · {mark(fig['mean'] > INTERJECTION_ALARM)} above a mean of {INTERJECTION_ALARM}",
        pair,
    ]
