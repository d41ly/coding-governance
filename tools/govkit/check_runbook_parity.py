#!/usr/bin/env python3
"""Runbook parity — the prose runbook and the registry describe the same population.

THE KEY IS THE ENTRY ID, carried as an HTML-comment anchor in the runbook. Keying on prose headings
is fragile in the wrong direction: a heading edited for readability reds a gate for nothing, and the
gate then gets waived. The entry id is stable, machine-comparable, and already the identifier both
sides use.

BOTH DIRECTIONS, and a LIVENESS half that is not presence. An anchor whose section body is EMPTY
satisfies a presence check and teaches nobody anything — it is worse than an absent one, because it
reads as covered. So the body is asserted non-empty, and that is the half this gate would be
pointless without.

TWO KINDS OF SECTION ANSWER FOR AN ENTRY (DEPL-dShippedRelease-9): an anchored one, and a row of the
rendered operator order, the table between the `gov:runbook-order` markers. A row outside the pair
answers for nothing, a row naming no entry or a second row of one is a problem, and a missing or
malformed pair is a red of its own, since the order would then be graded by nobody.

WHAT IT DOES NOT DO: grade the prose. It cannot tell a correct sentence from a wrong one, and saying
so here is cheaper than letting a reader assume otherwise. What it asserts is that every deployable
has a section and every section names a deployable — which is the claim the runbook's demotion to
narrative actually rests on. Nor does it compare a rendered row's cells or the rows' order with the
descriptors: render parity is the leg `instruction render (one renderer of record)`, which runs the
renderer's own `--check-render` over that region and reds an edit to one byte of it.

ITS GATE LEG CARRIES NO GUARD, deliberately. A guard scopes a run and would have to name BOTH the
registry and the runbook, since either side moving changes the verdict; the defect it exists to
catch is a new registry entry landing with no section, which is exactly the diff a too-narrow guard
would skip. It reads two files and costs a third of a second, so there is nothing to scope away.
"""

from __future__ import annotations

import pathlib
import re
import sys

try:
    import tomllib
except ModuleNotFoundError:  # pragma: no cover
    sys.stderr.write("runbook-parity: needs tomllib, which ships with every interpreter at the floor python-floor.txt in gov's lib dir declares\n")
    raise SystemExit(2)

HERE = pathlib.Path(__file__).resolve().parent
# The checkout root: the first directory above this file holding a `.git` entry, not a fixed
# number of parents, which is right at one install prefix only (TOOL-aRepatriatedFork-29 S1).
ROOT = next((p for p in HERE.parents if (p / ".git").exists()), HERE.parents[1])
RUNBOOK = ROOT / "WIRE-INTO-PROJECT.md"
ANCHOR = re.compile(r"<!--\s*govkit:entry\s+([a-z0-9-]+)\s*-->")

# The rendered operator order: its marker pair, the renderer's own, and a row of it, which opens with the kit's
# place, or a dash for a kit no target receives, and then its id.
RUNBOOK_REGION = ("<!-- gov:runbook-order -->", "<!-- /gov:runbook-order -->")
RENDERED_ROW = re.compile(r"\| (?:[0-9]+|—) \| `([a-z0-9-]+)` \|")

# The marker-region factory (TOOL-dLinkedLibrary-18 S6), INLINED byte-identically from the canonical copy
# named on its marker line, which `inline_blocks.py` writes and checks.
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

# THE PIN IS DRAINED (DEPL-dShippedRelease-9). It stood above zero while entries with no section were
# waited for, one hand-written section at a time, and it fell with each. Every entry has a row of the
# rendered order now, so a problem is a problem: a new entry is answered by one render. Raising the
# pin is not a remedy this gate prints, and nothing writes it.
PROBLEM_PIN = 0


def main() -> int:
    reg = tomllib.loads((HERE / "registry.toml").read_text(encoding="utf-8"))
    entries = {e["id"] for e in reg.get("entry", [])}
    exempt = {x.get("id") for x in reg.get("runbook_exempt", []) if x.get("id")}
    for x in reg.get("runbook_exempt", []):
        if not str(x.get("why", "")).strip():
            print(f"runbook-parity: runbook_exempt '{x.get('id')}' carries an empty reason")
            return 1
        if x.get("id") not in entries:
            print(f"runbook-parity: runbook_exempt '{x.get('id')}' names no registry entry — a "
                  f"stale exemption silently narrows what this gate covers")
            return 1

    if not RUNBOOK.is_file():
        print(f"runbook-parity: {RUNBOOK.name} is absent")
        return 1
    text = RUNBOOK.read_text(encoding="utf-8")
    lines = text.split("\n")

    anchored: dict[str, int] = {}
    problems: list[str] = []
    for i, ln in enumerate(lines):
        m = ANCHOR.search(ln)
        if m:
            if m.group(1) in anchored:
                problems.append(f"entry '{m.group(1)}' is anchored twice in the runbook")
            anchored[m.group(1)] = i

    try:
        region = read_region(text, *RUNBOOK_REGION)
    except RegionError as e:
        print(f"runbook-parity: the rendered operator order does not read: {e}")
        return 1
    rendered = [m.group(1) for ln in region if (m := RENDERED_ROW.match(ln))]
    problems += [f"entry '{eid}' has {rendered.count(eid)} rows in the rendered operator order"
                 for eid in sorted(set(rendered)) if rendered.count(eid) > 1]

    for eid in sorted(entries - set(anchored) - set(rendered) - exempt):
        problems.append(f"registry entry '{eid}' has no anchored runbook section and no rendered row")
    for eid in sorted(set(anchored) - entries):
        problems.append(f"runbook anchors '{eid}', which is not a registry entry")
    for eid in sorted(set(rendered) - entries):
        problems.append(f"the rendered operator order holds a row for '{eid}', which is not a registry entry")

    # The liveness half: an anchor whose body is empty reads as covered and is not.
    for eid, i in sorted(anchored.items()):
        body = []
        for ln in lines[i + 1:]:
            if ANCHOR.search(ln):
                break
            body.append(ln.strip())
        if not any(body):
            problems.append(f"the runbook section anchored '{eid}' has an EMPTY body — an anchor "
                            f"with nothing under it satisfies a presence check and is worse than "
                            f"an absent one, because it reads as covered")

    for p in problems:
        print(f"runbook-parity: {p}")
    print(f"runbook-parity: {len(anchored)} anchored section(s) · {len(rendered)} rendered row(s) · {len(entries)} registry "
          f"entr(y|ies) · {len(exempt)} exempt")
    if not anchored:
        print("runbook-parity: NO anchors at all — this gate would pass vacuously; the runbook has "
              "not been anchored yet")
        return 1
    n = len(problems)
    print(f"runbook-parity: {n} problem(s) · pin {PROBLEM_PIN}")
    if n > PROBLEM_PIN:
        print("runbook-parity: render the operator order again, with render_playbook.py --render-scope runbook, which "
              "writes one row per kit descriptor; a problem it leaves is an anchor or an entry to repair by hand")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
