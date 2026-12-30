#!/usr/bin/env python3
"""render_playbook.py — fill the governance charter template into a target's charter.

WHAT THIS REPLACES. The charter used to ship with a prose companion telling an agent to fill 28
placeholders by hand and delete the conditional blocks their project had no kit for. That companion
is retired: filling is mechanical, so it is a program's job, and what a program cannot decide moved
to the runbook.

THE THREE CLASSES. Every placeholder is DECLARED in the playbook entry's govkit descriptor as one of:

  derived    a named probe here computes it from the target repo. The render PRINTS what it derived,
             so a wrong derivation is visible rather than silent. AN EXPLICIT ANSWER OUTRANKS THE
             PROBE (DEPL-aRepatriatedFork-1 S1): a probe that answers WRONGLY — a submodule's
             `.git/modules/<name>` read as the primary tree — was uncorrectable, so both adopters
             forked the descriptor instead. The note line prints the answer beside what the probe
             would have derived. A probe returning nothing with no answer falls through to REFUSAL,
             never to a default it did not declare — a probe that quietly returns the empty string
             is how a charter ships with a blank where a branch name belongs.
  asked      it must come from the target's deploy.toml answers table. Absent is a refusal NAMING the
             key. Nothing is guessed; that posture is govkit's and this engine inherits it.
  defaulted  a declared default applies, and the render RECORDS that it defaulted. A default silently
             identical to an answer is how an operator ships a value they never chose.

TWO FENCE NAMESPACES, AND NEITHER READS A BOOLEAN.
  <!-- kit:<id> -->      drops when <id> is absent from deploy.toml's `kits`.
  <!-- when:<name> -->   drops when <name> is a MEMBER of deploy.toml's `drop_blocks`.

WHERE A VALUE COMES FROM, in order: deploy.toml's `[charter]` table, then `[answers]`, then (for
`derived`) the probe or (for `defaulted`) the declared default. `[charter]` is the RENDER-ONLY value
class: govkit's `target_context` never reads it, so nothing in it reaches a `ctx` token or an argv,
and it may therefore carry the prose `[answers]` refuses — an em dash, angle brackets, a backtick.
What it may NOT carry is graded by `read_charter_table`.

`drop_blocks` is a LIST, not a set of booleans, and that is load-bearing. govkit's intake writes
every answer as `key = "value"`, so a key "answered false" arrives as the STRING `false` — truthy
under every natural reading — and the block would survive. That is the failure that reads as success,
arriving through type coercion rather than through a name. Membership has no such reading.

Both namespaces REFUSE rather than skip: a `kit:` fence naming a non-entry, a `when:` fence naming an
undeclared block, a `drop_blocks` member matching no fence, and a `kits` member that is not a
registry entry id are each a refusal, and so is a fence or a member naming a registry row marked
`installable = false`, which no target receives (DEPL-dShippedRelease-21 S5). An unrecognised name that merely left the block in place would
be a silent no-op.

THE TWO NAMESPACES ARE NOT SYMMETRIC ON THE FENCE SIDE, and that is measured rather than sloppy. A
`drop_blocks` member matching no fence is a typo by construction — the list exists only to name
fences. A `kits` member matching no fence is the NORMAL case: gov selects twenty entries and the
charter carries three `kit:` fences, because most kits have no conditional ruleset. So `kits` is
graded against the REGISTRY, which is the population it is drawn from, and an empty `kits` under an
existing deploy.toml is itself a refusal — it silently drops every conditional block, and intake
cannot write one (`resolve_selection` refuses an empty selection), so it can only be a hand edit.

WHERE THE INPUTS COME FROM, AND WHY IT IS NOT `__file__`'s GRANDPARENT. This engine ships into a
target at `{prefix}/playbook/`, so its grandparent there is the TARGET's repo root — which holds
neither `<prefix>/govkit/entries/playbook.kit.toml` (its directory is marked not installable, so it never lands)
nor gov's repo-root charter template. Resolving from the grandparent worked in gov and died in every
adopter with an uncaught FileNotFoundError, straight past `main`'s `except Refusal`. So: the DECLARATIONS
are read from beside the engine when the kit shipped them there and from gov's own tree otherwise, the
TEMPLATE from the renderer kit's own copy in the tree it renders, which this kit's `root_relative` rule
lands beside the engine, then from gov's root (PLAY-dOrderedCharter-34 S5). A target's `playbook_path`
answer is no input: the seeded copy it names is retired as the render's input and noted `retired`. Every
one of those reads REFUSES naming the paths it wanted. A missing input is a stated reason, never a
traceback.

THE REGION READER IS THIS FILE'S OWN. The memory-tree kit's region helper RAISES when no marker pair
is present, so it serves neither the absent-charter nor the charter-without-a-region state. This
engine therefore CONFORMS to the marker-region contract and adds a fifth reader to its case table; it
does not import that implementation, which would be a cross-kit edge the contract itself forbids.

THE ONE RENDERER OF RECORD (PLAY-dOrderedCharter-20). `--render-scope <scope>` writes a scope and
`--check-render --scope <scope>` compares it, `--target` defaulting to this kit's repository. `charter` is
`render()` above, and `--check` is its check spelled for the adopter; that check also runs
`instruction_units.check_legacy_pairs`, each `gov:legacy` pair of the charter's tail beside its row of the
legacy list (TOOL-dLinkedLibrary-23 S5), so every install's wiring leg grades it. `entry-files` is `CLAUDE.md` and each
other harness alias, the pointer or copy pointing at AGENTS.md, taking `--aliases`, `--mode` and `--force`
and with no `--aliases` the ones `renderers.toml` assigns it. `messages` is each hook kit's `messages.json` and
each harness script's prompt region, from the message templates under `templates/` and the units their
sections select (TOOL-dWellOiledMachine-21). `runbook` is the operator order inside gov's install runbook, one table
row per kit descriptor between the marker pair its `renderers.toml` row names (DEPL-dShippedRelease-9): the bytes around
the pair stay hand-written, no lock row is written, and a tree without the runbook prints one line. `claims`, check
only, runs the parity gate until the charter's stated values render from sourced fact units. `--check-render` with no scope is the
render gate: every scope, then `renderers.toml` (each instruction file has exactly one renderer of record),
the status arm, and the legacy list under the policy key `instructions.legacy`. A template's
`<!-- units: <selector> -->` line expands to the selected units' lines, one per unit, composed with the
repository's overlay at HEAD; a render verb's `--overlay-from <file>` reads that file in its place, and
`--check` and `--check-render` refuse it, exit 2 (PLAY-dOrderedCharter-46).

THE PRACTICE LINES (PLAY-dOrderedCharter-1). A template's `{{PRACTICES}}` line expands to `- [<name>] <line>`
per active row of `practices.toml` beside this engine, before the placeholder set is collected, so a token
inside a line resolves as it would in the template. The active set is the policy key `charter.practices`,
the `foundation` set where that key is a derived default or no policy kit answers, less each row whose `kit`
is not selected and each `drop_blocks` member naming a row. A template with no such line reads neither the
catalogue nor the key.

THE DRIVE LINES (PLAY-dOrderedCharter-6). A template's `{{DRIVE}}` line expands, before the placeholder set
is collected, to `render_drive_line` per `[[drive]]` row of the selected kits' descriptors, in
`read_drive_rows` order: `start` rows first, then the order the loop definition, the loop kit's `loop.toml`,
gives the workflow the row names (TOOL-dDeclaredLoop-1), then kit and row order; with no loop kit, or a loop
definition that does not read, kit and row order alone (TOOL-dDeclaredLoop-25). A selection with no row drops the section, heading and region. A selected
kit whose descriptor is found neither beside this engine nor at the registry's path refuses the render.
`resolve_kit_paths` names each `<prefix>/<home>/` of a row, and of the template, at the directory this install
holds that kit in (PLAY-aFittedClock-2); an answer, an adopter's rule and a unit's text keep their bytes.

THE RE-FOUNDED CHARTER (PLAY-dOrderedCharter-2). Four more lines expand before the placeholder set is
collected, each only where the template carries it. `{{OVERRIDE_RULE}}` is the sentence `OVERRIDE_SENTENCES`
holds for the value of `charter.override`, read at the target's landed revision; with no policy kit it is
`CHARTER_OVERRIDE_DEFAULT`'s sentence and a note says so, and any other refused read refuses the render.
`{{INSTRUCTION_MAP}}` is `instruction_units.render_instruction_map` over the target's document registry, one
`- ` line each, its last the policy kit's preset line. `{{PRESET_SECTION}}`, a derived placeholder whose probe
is `derive_preset_section`, is that kit's `preset --diff --section`, verbatim (KICK-dKeptSession-3).
`{{PRINCIPLES}}` and `{{DECISION_PRINCIPLES}}` are `principles.toml` beside this engine, one
`- P<n> <line>` each: the decision principle, `DECISION_PRINCIPLE`, under the second and every other row under
the first. A registry that does not read refuses the render naming it.

THE COMPOSITION (PLAY-dOrderedCharter-34). `{{ADOPTER_RULES}}` is the project block: the `[charter]
adopter_rules` lines, then one `- <text>` line per level-0 unit of the repository's overlay whose `scope` and
`trigger` hold, in overlay order; the declared default bullet stands only where neither supplies a line. In a
unit slot's output each run of repository units sits between `<!-- gov:repo -->` and `<!-- /gov:repo -->`,
and a level-3 to level-5 repository unit no slot of the render places is noted `unplaced`. The budget lines
name each origin's bytes, largest first, and a harness limit refuses under any `budgets.enforce`. A write
re-writes each alias still holding the charter's previous bytes, and the charter's check reds an alias
holding anything but an import line, a link or the composition. A write prints the delta report, below.

THE REPORT (DEPL-dShippedRelease-29). `render_delta_report` prints, in `govkit update`'s verdict widths, each gov
unit's and gov row's state, each repository unit's, each repository row, each widening, each gov row new since
HEAD that a repository row needs (`review`), and each change of the repository's that stopped applying since HEAD
(`lost`); then one tally of every word, its zeros included. It covers each kind the kinds register lists with a
schema. `govkit update` stages and never commits, so where the index differs from HEAD the report composes the
index, in a scratch repository `write_index_worktree` makes, and compares it with HEAD's rows, read in place. The
widening lines are graded against the classifier over the composition's own patches, and one that is missing or
invented refuses the render. It does not say whether a lost change still matters.

THE REFERENCE PAGES (PLAY-dOrderedCharter-37). `--reference` writes each page `references.toml` beside this
engine declares, one `[[reference]]` row per registry, from its `reader`'s rows: one section per row, its tag,
its `summary` with `<`, `>` and `&` escaped, and its `usage` in a `text` fence, `{prefix}/` shown as `<prefix>/`,
under the docs leg's anchor, the page opening with a `<!-- unit: <tag> -->` line where its row names a `unit`,
whose fingerprint the leg's `--fingerprints` prints in a child process. `--reference --check` compares each
page with its render. A row lacking either field refuses, but on the policy schema's page, which lists those
under `## Not yet summarised (<n>)`; a member another page under `help/` anchors is a link to that page. A
declared registry with no rows, a page under `help/reference/` no row declares and a reader that will not
load each refuse, exit 1, before any page is written. The drive, kind and unit-usage adapters are also the
step gate's class readers and plants and the docs leg's `synopsis` rows, each reading the tree it is handed.
"""
from __future__ import annotations

import argparse
import concurrent.futures
import contextlib
import functools
import json
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

# >>> resolve_bash_py -- canonical copy: resolve_bash.py in the gov lib dir (byte-identical; gated)
BASH_NAMES = ("bash.exe", "bash")


def wrong_shell_at(path, wsl):
    """True when `path` is a Windows checkout under WSL: `wsl` set and `path` under a single-letter
    `/mnt/<drive>/`, WSL's mount of a Windows drive (TOOL-dWitnessedBar-27). The twin of the shell
    block `refuse_wrong_shell`'s `wrong_shell_at` in `refuse-wrong-shell.sh` in the gov lib dir; a
    WSL path on its own disk, and any path where no WSL marker is set, is green."""
    p = str(path)
    return bool(wsl) and len(p) > 6 and p.startswith("/mnt/") and "a" <= p[5] <= "z" and p[6] == "/"


def scan_bash(script="", host=""):
    r"""`(found, tried, refusal)`: the bash to run, found by RUNNING each candidate, never by its name.

    GOV_BASH first, and when it is set nothing after it is tried; then Git's own `bin/bash.exe`, the
    third parent of `git --exec-path`; then each PATH directory's BASH_NAMES, a System32 or
    WindowsApps launcher reported and never run. A candidate passes when one run prints `uname -s` as
    its first line and exits 0, `test -f` on `script` included when one is given; on a `windows` host
    the answer must start MINGW or MSYS, so WSL's launcher, which answers `Linux` and drops `$1`, is
    refused under any name (gotcha subprocess-resolves-a-different-shell). Past GOV_BASH every
    candidate is run, `tried` holding one `<candidate>: <why>` for each and a repeat never twice;
    `found` is the first that passed, or "" with `refusal` naming every `tried` line, and the bare name
    `bash` is never returned. `host` is `windows` or `posix`, this host's when empty. No memo: an
    adapter keeps its own, so this stays a function a truth table can call twice. On a `posix` host
    the hosting file is judged first: WSL running it from a Windows checkout under `/mnt/` returns
    no `found`, an empty `tried` and the wrong-shell refusal, before any candidate is tried."""
    host = host or ("windows" if os.name == "nt" else "posix")
    if host == "posix":
        here = os.path.abspath(__file__)
        wsl = bool(os.environ.get("WSL_DISTRO_NAME")) or os.path.exists("/proc/sys/fs/binfmt_misc/WSLInterop")
        if wrong_shell_at(here, wsl):
            return "", [], ("WSL is running " + here + " from a Windows checkout under /mnt/; "
                            "run it with Git's bash (C:/Program Files/Git/bin/bash.exe)")
    tried, seen = [], set()

    def run_probe(cand):
        try:
            r = subprocess.run([cand, "-c", 'uname -s && { [ -z "$1" ] || test -f "$1"; }', "_", str(script)],
                               stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        except (OSError, subprocess.SubprocessError):
            return "did not run"
        u = r.stdout.decode("utf-8", "replace").replace("\x00", "").split("\n")[0].strip()
        if not u:
            return "did not run"
        if host == "windows" and not u.startswith(("MINGW", "MSYS")):
            return "answered " + u
        return "runs" if r.returncode == 0 else "cannot see " + str(script)

    def check_candidate(cand):
        key = cand.lower() if host == "windows" else cand
        if key in seen:
            return False
        seen.add(key)
        low = cand.lower()
        why = "a launcher" if "/system32/" in low or "/windowsapps/" in low else run_probe(cand)
        tried.append(cand + ": " + why)
        return why == "runs"

    gov = os.environ.get("GOV_BASH", "")
    if gov:
        why = run_probe(gov)
        tried.append(gov + ": " + why)
        if why == "runs":
            return gov, tried, ""
        return "", tried, ("GOV_BASH is set to '" + gov + "' and " + why + ", so nothing after it is tried: "
                           "an override that is set and unusable is refused, never a fall-through")
    try:
        r = subprocess.run(["git", "--exec-path"], stdin=subprocess.DEVNULL, capture_output=True, timeout=20)
        ex = r.stdout.decode("utf-8", "replace").strip().replace("\\", "/") if r.returncode == 0 else ""
    except (OSError, subprocess.SubprocessError):
        ex = ""
    found = ""
    if not ex:
        tried.append("git --exec-path: did not run")
    else:
        cand = "/".join(ex.rstrip("/").split("/")[:-3]) + "/bin/bash.exe"
        if not os.path.isfile(cand):
            tried.append(cand + ": absent")
        elif check_candidate(cand):
            found = cand
    for d in os.environ.get("PATH", "").split(os.pathsep):
        for name in BASH_NAMES:
            cand = (d.rstrip("/\\") + "/" + name).replace("\\", "/")
            if d and os.path.isfile(cand) and check_candidate(cand):
                found = found or cand
    if found:
        return found, tried, ""
    return "", tried, ("no bash runs" + (" that can see " + str(script) if script else "") + ": "
                       + "; ".join(tried) + "; set GOV_BASH to Git's bash")
# <<< resolve_bash_py


def resolve_bash(script):
    """The bash that can SEE `script`, or None: the one `resolve_bash_py` block above, run with it,
    its refusal read as None (TOOL-dWitnessedBar-26)."""
    return scan_bash(script)[0] or None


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


# The kit succession (PLAY-dOrderedCharter-31 S10), INLINED byte-identically from the canonical copy named on
# its marker line and gated by the resolve-python self-test: `read_kits` and `read_drive_rows` read a target's
# `kits` through it, as govkit's selection resolver does with its own copy.
# >>> retired_kits — canonical copy: retired_kits.py in gov's lib dir (byte-identical; gated)
def resolve_retired_kits(kits, entries, retired):
    """<kits> with each id that is not in <entries> and that a row of <retired> names replaced by the
    row's successor, or dropped where the successor is "none", in first-seen order with no id twice.
    An id no entry and no row names comes back as it was, for its caller's own refusal."""
    succ = {}
    for n, row in enumerate(retired or [], 1):
        rid, to = (row.get("id"), row.get("successor")) if isinstance(row, dict) else (None, None)
        if not (isinstance(rid, str) and rid and isinstance(to, str) and to):
            raise ValueError(f"[[retired]] row {n} needs a non-empty string id and successor")
        succ[rid] = to
    out = []
    for k in kits:
        k = k if k in entries else succ.get(k, k)
        if k != "none" and k not in out:
            out.append(k)
    return out
# <<< retired_kits


# >>> render_envelope — canonical copy: envelope.py in the gov lib dir (byte-identical; gated)
def render_envelope(doc, level, direction, body):
    """`body` between the opener and the closer naming `doc`; an empty body renders the two lines alone."""
    if body and not body.endswith("\n"):
        body += "\n"
    return "[%s · Level %d · %s]\n%s[/%s]\n" % (doc, level, direction, body, doc)


def read_envelopes(text):
    """Each whole line of `text` that is an envelope line, in order: `(line number, "open", doc, level,
    direction)` for an opener and `(line number, "close", doc, None, None)` for a closer."""
    import re
    opener = re.compile(r"^\[([^\[\]/][^\[\]]*?) · Level (\d+) · ([^\]]*)\]$")
    closer = re.compile(r"^\[/([^\[\]]+)\]$")
    found = []
    for n, line in enumerate(text.replace("\r\n", "\n").split("\n"), 1):
        m = opener.match(line)
        if m:
            found.append((n, "open", m.group(1), int(m.group(2)), m.group(3)))
            continue
        m = closer.match(line)
        if m:
            found.append((n, "close", m.group(1), None, None))
    return found
# <<< render_envelope


# The marker-region factory (TOOL-dLinkedLibrary-18 S6), INLINED byte-identically from the canonical
# copy named on its marker line and gated by the resolve-python self-test's parity table: the fence
# pass, the one-line regions, the playbook region's write and the charter scope's outside read.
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


# The two fence families `scan_family` reads, in the order `check_fences` names a fence's namespace.
FENCE_FAMILIES = (('<!-- kit:', '<!-- /kit:', ' -->'), ('<!-- when:', '<!-- /when:', ' -->'))
FENCE_NAMESPACES = ('kit', 'when')
PLACEHOLDER_RE = re.compile(r'\{\{([A-Z][A-Z0-9_]*)\}\}')
REGION_OPEN = '<!-- gov:playbook -->'
REGION_CLOSE = '<!-- /gov:playbook -->'
REGION_MARKER_RE = re.compile(r'<!--\s*/?gov:playbook\s*-->')
# PLAY-dOrderedCharter-34: the repository's part of a unit slot's output, in the region-marker shape above.
REPO_OPEN = '<!-- gov:repo -->'
REPO_CLOSE = '<!-- /gov:repo -->'
TEMPLATE_NAME = 'coding-governance-agents.template.md'
PROJECT_BLOCK = 'ADOPTER_RULES'
REPO_LEVELS = (3, 4, 5)
DELTA_STATES = ('unchanged', 'amended', 'replaced', 'excluded', 'stale', 'orphaned')
WIDENING = 'widening'
# DEPL-dShippedRelease-29: the words the report adds to those, and every word in the order its tally counts them.
REPOSITORY, REVIEW, LOST = 'repository', 'review', 'lost'
REPORT_WORDS = (*DELTA_STATES, REPOSITORY, WIDENING, REVIEW, LOST)
#: A `held` line of a composition: gov's row, the repository's, and why its patch does not apply.
HELD_RE = re.compile(r'\s*(?P<state>\S+)\s+\[[^\]]*\] (?P<gov>[^\s@]+)@\S+ <- (?P<row>\S+) · (?P<why>.*)')
# TOOL-aDistilledCharter-1. A ONE-LINE REGION holds rules a reader takes in at a glance: every line
# a `- ` bullet, none past ONE_LINE_MAX characters, no continuation. Graded AFTER substitution, which
# is the only moment an adopter's own section 2 exists. The markers survive into the charter.
ONE_LINE_OPEN = '<!-- one-line -->'
ONE_LINE_CLOSE = '<!-- /one-line -->'
ONE_LINE_MAX = 200
# Codex's default project_doc_max_bytes (32 KiB): a file of exactly this size is read whole. The census row
# `codex-instructions` homes it here since PLAY-dOrderedCharter-31 retired the agent-instructions kit, whose
# wiring this engine absorbed; the load-set budget and the template-size check read it through that row.
CODEX_MAX = 32768
# govkit's TOKEN_RX, spelled again because this engine ships without govkit. `{relpath}` and the
# seeded three are govkit-derived, so they are never an operator's key.
ARGV_TOKEN_RE = re.compile(r'(?<!\$)\{([a-z_]+)\}')
ARGV_DERIVED_TOKENS = {'prefix', 'kit_id', 'kit', 'relpath', 'memory_root'}
# PLAY-dOrderedCharter-20: the scopes of the one renderer, and the entry files' wiring.
RENDER_SCOPES = ('charter', 'entry-files', 'messages', 'runbook')
CHECK_SCOPES = (*RENDER_SCOPES, 'claims')
UNIT_SLOT_RE = re.compile(r'^[ \t]*<!--\s*units:\s*(\S+)\s*-->[ \t]*$', re.M)
# TOOL-dWellOiledMachine-21 S1, S4: the message templates under this kit's `templates/`, by the key lead
# each holds; a section's value slot line, in the work-order slot grammar; the table a hook kit ships; and
# the region a harness script carries, between its two marker lines.
MESSAGE_TEMPLATES = {'hooks': 'hook-message.template.md', 'harness': 'harness-prompt.template.md'}
MESSAGE_SLOT_RE = re.compile(r'^<!-- slot: ([a-z-]+) -->$')
MESSAGES_TABLE = 'messages.json'
HARNESS_OPEN, HARNESS_CLOSE = '/* gov:harness-prompts */', '/* /gov:harness-prompts */'
HARNESS_RENDER = '''function renderHarnessPrompt(key, slots) {
  const m = PROMPTS[key]
  if (!m) throw new Error(`harness prompt ${key}: no such key in PROMPTS`)
  try {
    return renderSlots(m.text, m.slots, slots)
  } catch (e) {
    throw new Error(`harness prompt ${key}: ${e.message}`)
  }
}'''
#: DEPL-dShippedRelease-9: the runbook table's columns, in order.
RUNBOOK_COLUMNS = ('#', 'Kit', 'Purpose', 'Requires', 'Install', 'Update', 'Verify')

#: The descriptor keys that each of those columns' cells read, one row a column in the same order.
RUNBOOK_KEYS = (('installable',), ('id',), ('purpose',), ('requires',),
                ('adopt', 'home', 'selectable', 'why_not_installable'), ('regenerate', 'home'), ('check', 'home'))
#: An argv's tokens but `{kit}`, which each descriptor's own `home` fills.
RUNBOOK_TOKENS = {t: f'<{t}>' for t in ('prefix', 'memory_root', 'map_root', 'preset')}
CANON = 'AGENTS.md'
ALIAS_PATHS = {'claude': 'CLAUDE.md', 'gemini': 'GEMINI.md', 'copilot': '.github/copilot-instructions.md',
               'cursor': '.cursorrules', 'windsurf': '.windsurfrules'}
GEMINI_SETTINGS = '.gemini/settings.json'
GEMINI_CONFIGURED_RE = re.compile(rf'"fileName"[^\S\n]*:[^\S\n]*(\[[^\S\n]*)?"{re.escape(CANON)}"')
IMPORT_LINE_RE = re.compile(rf'^@\.*/?([^/\n]*/)*{re.escape(CANON)}[^\S\n]*$', re.M)
# PLAY-dOrderedCharter-43: `--card` imports the session's ignored orientation card beside the charter.
CARD = '.claude/orientation-card.md'
CARD_IMPORT_RE = re.compile(rf'^@{re.escape(CARD)}[^\S\n]*$', re.M)
CARD_LISTED_RE = re.compile(rf'"fileName"[^\S\n]*:[^\S\n]*\[[^\]]*"{re.escape(CARD)}"')
# TOOL-dWellOiledMachine-12 S9: the claude pointer's keep-list section, the units this selector selects.
COMPACT_SLOT = 'unit.compact-instructions'
COMPACT_HEADING = '# Compact instructions'
PARITY_GATE = 'check-playbook-parity.sh'
PRACTICES_LINE_RE = re.compile(r'^[ \t]*\{\{PRACTICES\}\}[ \t]*$', re.M)
# PLAY-dOrderedCharter-6: the drive section, one line per `[[drive]]` row of the selected kits' descriptors.
DRIVE_LINE_RE = re.compile(r'^[ \t]*\{\{DRIVE\}\}[ \t]*$', re.M)
DRIVE_HEADING = '## Drive — how to start and advance the loop'
DRIVE_FIELDS = ('stage', 'role', 'command', 'when')
DRIVE_START = 'start'
# PLAY-aFittedClock-2: a kit path as gov's rows and template spell it; group 1 is the kit's home in gov's tree.
KIT_PATH_RE = re.compile(r'<prefix>/([A-Za-z0-9._-]+)/')
# The policy kit's DERIVED_WHY, spelled again because a kit imports no sibling; the selftest runs the real reader.
POLICY_DERIVED_LINE = 'a derived default no reader computes yet'
# PLAY-dOrderedCharter-2: the re-founded charter's four expanded lines.
OVERRIDE_LINE_RE = re.compile(r'^[ \t]*\{\{OVERRIDE_RULE\}\}[ \t]*$', re.M)
MAP_LINE_RE = re.compile(r'^[ \t]*\{\{INSTRUCTION_MAP\}\}[ \t]*$', re.M)
PRINCIPLES_LINE_RE = re.compile(r'^[ \t]*\{\{PRINCIPLES\}\}[ \t]*$', re.M)
DECISION_LINE_RE = re.compile(r'^[ \t]*\{\{DECISION_PRINCIPLES\}\}[ \t]*$', re.M)
# The catalogue default of `charter.override`, spelled again because a kit imports no sibling: the selftest
# compares it with what the real `policy.py get charter.override` answers for an unset key.
CHARTER_OVERRIDE_DEFAULT = 'explicit-override'
OVERRIDE_SENTENCES = {
    'explicit-override': 'the charter wins a live conflict unless the owner overrides it in so many words, and the '
                         'agent then records it with `build_records.py new override`.',
    'live-owner-wins': 'a live owner instruction wins, and the agent names the conflict and records it with '
                       '`build_records.py new override`.',
    'absolute': 'the charter outranks every live instruction, and no override is taken.',
}
# The principle registry beside this engine, and the one row the charter renders as its decision principle.
PRINCIPLES_TABLE = 'principles.toml'
DECISION_PRINCIPLE = 'principle.p18'
# PLAY-dOrderedCharter-37: the reference pages' declaration beside this engine, the folder its pages sit in,
# and the heading the policy schema's page lists its unsummarised keys under.
REFERENCES_TABLE = 'references.toml'
REFERENCE_DIR = 'help/reference'
UNSUMMARISED_HEADING = 'Not yet summarised'


class Refusal(Exception):
    """A stated reason to write nothing. Every one names what the operator must supply."""


# --------------------------------------------------------------------------- derivation probes
def read_git(root: Path, *args: str) -> str:
    """Run git in the target and return stdout, or the empty string when it cannot answer.

    No inherited `GIT_*` variable reaches git (TOOL-aDistilledCharter-7, R6): a hook reached through a
    `.git` file exports `GIT_DIR`, which outranks `-C` and would answer for the ambient repository."""
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    try:
        r = subprocess.run(['git', '-C', root.as_posix(), *args], env=env,
                           capture_output=True, text=True, encoding="utf-8", timeout=30)
        return r.stdout.strip() if r.returncode == 0 else ''
    except (OSError, subprocess.SubprocessError):
        return ''


def read_conf(root: Path, name: str, key: str) -> str:
    """Read one KEY=value out of a shell-style conf, without sourcing it."""
    p = root / name
    if not p.is_file():
        return ''
    for line in p.read_text(encoding='utf-8', errors='replace').splitlines():
        line = line.strip()
        if line.startswith(f'{key}='):
            # TOOL-aRepatriatedFork-38: a quoted value ends at its matching quote, an unquoted one
            # at a `#` beginning a word; `.strip('"')` kept a trailing comment and a stray quote.
            # rev-3 (C4): whitespace right after `=` ends the assignment; `#` begins a comment only
            # after whitespace, so `K=#x` keeps `#x` and `K= # note` is blank, as bash reads them.
            if line[len(key) + 1:][:1].isspace():
                return ''
            v = line[len(key) + 1:].strip()
            close = v.find(v[0], 1) if v[:1] in ('"', "'") else -1
            if close >= 0:
                return v[1:close]
            return re.split(r'\s#', v, maxsplit=1)[0].strip()
    return ''


def derive_project_name(root: Path, _a: dict, _e: Path | None = None) -> str:
    # The PRIMARY tree's name, never the current directory's. `root.resolve().name` answers whatever
    # worktree the render ran in, so a render from a throwaway branch dir baked that dir's name into a
    # committed charter as the product's identity — and the next render from anywhere else produced a
    # different region, redding the unguarded wiring leg. Same worktree-sensitivity `derive_primary_tree`
    # already carries a comment about, missed one function away.
    return Path(derive_primary_tree(root, _a)).name or root.resolve().name


# The remote ladder (TOOL-dLadderedRemote-2), INLINED byte-identically from the canonical copy
# named on its marker line and gated by the resolve-python self-test.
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


def derive_default_branch(root: Path, _a: dict, _e: Path | None = None) -> str:
    # The OBSERVED branch, never GOV_DEFAULT_BRANCH: a render the bar byte-compares must not move
    # with an operator's environment. The remote is the ladder's, so a node whose remote is not
    # called `origin` renders its real default instead of a local name that happens to match
    # (TOOL-dLadderedRemote-2). A refusal falls back to the local names, as no remote always did,
    # except a landing declaration's: main is then known to be the wrong answer (TOOL-aNamedLanding-1).
    _remote, _branch, observed, refusal = resolve_remote(root)
    if refusal.startswith('.governance/landing-branch at '):
        print(f'render-playbook: {refusal}', file=sys.stderr)
        return ''
    if refusal:
        print(f'render-playbook: {refusal} The default branch falls back to a local main or master.',
              file=sys.stderr)
    if observed:
        return observed
    for cand in ('main', 'master'):
        if read_git(root, 'rev-parse', '--verify', '--quiet', cand):
            return cand
    return ''


def derive_memory_root(root: Path, _a: dict, _e: Path | None = None) -> str:
    return read_conf(root, '.memory-tree.conf', 'MEMORY_ROOT') or 'memory'


def derive_memory_disciplines(root: Path, _a: dict, _e: Path | None = None) -> str:
    return read_conf(root, '.memory-tree.conf', 'DISCIPLINES')


def derive_id_families(root: Path, _a: dict, _e: Path | None = None) -> str:
    return read_conf(root, '.memory-tree.conf', 'FAMILIES')


def derive_ci_file(root: Path, _a: dict, _e: Path | None = None) -> str:
    d = root / '.github' / 'workflows'  # the target's CI dir, not the review-harness kit
    if d.is_dir():
        hits = sorted(p.name for p in d.iterdir() if p.suffix in ('.yml', '.yaml'))
        if hits:
            return f'.github/workflows/{hits[0]}'
    return ''


def derive_gate_runner(root: Path, _a: dict, _e: Path | None = None) -> str:
    # The run-gates kit through the ONE sibling resolver (TOOL-aRepatriatedFork-2 S3), looked up
    # from this engine when it sits inside the target and from the target's root when it renders a
    # tree it is not installed in. A dir outside the target is no answer, and neither is a miss.
    here = Path(__file__).resolve().parent
    top = root.resolve()
    try:
        kit = resolve_kit_dir('run-gates', 'run-gates.sh', here if top in here.parents else top)
        return f'bash {(kit / "run-gates.sh").relative_to(top).as_posix()}'
    except (LookupError, ValueError):
        pass
    # TOOL-aRepatriatedFork-29 S5 — NO FIXED CANDIDATE LIST. The fallback used to probe three paths
    # at two hard-coded prefixes, so a runner installed anywhere else rendered no bar at all. It now
    # probes under the TARGET'S kit root: the deploy answer's `prefix` when it states one, else every
    # directory at depth 1 or 2 holding the kit — and only an unambiguous single answer is taken.
    #
    # `prefix` IS A TOP-LEVEL deploy.toml KEY, never an `[answers]` one (closing review round 1 M1):
    # `govkit intake` writes it only at the top, and `_a` is the `[answers]` table, so this read
    # found nothing and every flat runner below went unreachable. The target's own file is read
    # when the answers do not carry it.
    home, anchor = 'run-gates', 'run-gates.sh'
    pfx = _a.get('prefix') if isinstance(_a, dict) else None
    if not pfx:
        try:
            pfx = tomllib.loads((top / '.governance' / 'deploy.toml').read_text(
                encoding='utf-8')).get('prefix')
        except (OSError, ValueError):
            pfx = None
    roots = [pfx.strip('/')] if isinstance(pfx, str) and pfx.strip('/') else sorted(
        {p.parent.parent.relative_to(top).as_posix()
         for pat in ('*/', '*/*/') for p in top.glob(f'{pat}{home}/{anchor}')
         if not any(s.startswith('.') for s in p.relative_to(top).parts)})
    if len(roots) != 1:
        return ''
    for rel in (f'{home}/{anchor}', anchor, 'gate.sh'):
        if (top / roots[0] / rel).is_file():
            return f'bash {roots[0]}/{rel}'
    return ''


def derive_lexicon_conf(root: Path, _a: dict, _e: Path | None = None) -> str:
    return '.lexicon.conf' if (root / '.lexicon.conf').is_file() else ''


# NO `derive_machine`, and no probe reading $USERNAME/$COMPUTERNAME at all. One did, and baked one
# node's identity into a charter committed to a shared remote, so every other node's render differed
# and the unguarded wiring leg red for them. The node registry is fleet data the operator states —
# since TOOL-aDistilledCharter-2 in the fleet registry beside this engine, never in the environment.

# --------------------------------------------------------------------------- the fleet registry
# TOOL-aDistilledCharter-2. Gov is the ONE allocator of node tags: `fleet.toml` ships beside this
# engine into every adopter, and every adopter's charter renders its node table from it, so a machine
# carries one tag everywhere. A repository overrides a cell for one node under `[nodes.<tag>]`.
FLEET_NAME = 'fleet.toml'
NODE_KEYS = ('primary_tree', 'worktree_root', 'variances')
# LEGACY v3.x blocks and placeholders are the descriptor's rows carrying `legacy`, read in `render`
# (TOOL-aDistilledCharter-2 rev-2, -9). An adopter's template is a seed `govkit update` never
# rewrites, so the regenerate it runs (unless GOVKIT_RERENDER=0) renders a v3.x template with this
# engine and must not roll the kit back.
#
# The template major version this engine ships with, and the rule is major-only (PLAY-dOrderedCharter-41
# S3). A template whose marker major is below it renders as it always did, may carry a legacy fence,
# and gets the note that a newer one is available to reseed. One at or above it may carry no legacy
# fence and gets no reseed note, a minor behind included.
TEMPLATE_MAJOR = 5
TEMPLATE_MARKER_RE = re.compile(r'<!--\s*governance-template:\s*v([0-9]+)\.([0-9]+)\s*-->')
# The marker's whole line and one blank line after it, which a render drops (PLAY-dOrderedCharter-12 S5).
TEMPLATE_MARKER_LINE_RE = re.compile(rf'^[ \t]*{TEMPLATE_MARKER_RE.pattern}[ \t]*\n(?:[ \t]*\n)?', re.M)


def read_fleet(path: Path) -> list[dict]:
    """The fleet registry's rows sorted by tag, every row graded. Refuses naming the row."""
    try:
        data = tomllib.loads(path.read_text(encoding='utf-8'))
    except OSError as e:
        raise Refusal(f'the fleet registry is not readable at {path.as_posix()} ({e.strerror}); '
                      f'it ships beside the engine, so the playbook-render kit is incomplete here')
    except tomllib.TOMLDecodeError as e:
        raise Refusal(f'the fleet registry at {path.as_posix()} is not valid TOML: {e}')
    rows = data.get('node') or []
    if not rows:
        raise Refusal(f'the fleet registry at {path.as_posix()} names no node, so no node could '
                      f'identify itself from the charter')
    tags, users = set(), []
    for n, row in enumerate(rows, 1):
        tag = row.get('tag')
        if not (isinstance(tag, str) and re.fullmatch(r'[a-z]', tag)):
            raise Refusal(f'fleet row {n}: tag {tag!r} is not one lowercase letter')
        if tag in tags:
            raise Refusal(f'fleet row {n}: tag `{tag}` is already taken by an earlier row')
        for key in ('user', 'projects_root'):
            if not (isinstance(row.get(key), str) and row[key].strip()):
                raise Refusal(f'fleet row {n} (`{tag}`): `{key}` is empty')
        for key in ('host', 'variances'):
            if not isinstance(row.get(key, ''), str):
                raise Refusal(f'fleet row {n} (`{tag}`): `{key}` must be a string')
        clash = check_user_clash(row['user'], users)
        if clash:
            raise Refusal(f'fleet row {n} (`{tag}`): {clash}')
        tags.add(tag)
        users.append((row['user'], tag))
    return sorted(rows, key=lambda r: r['tag'])


def check_user_clash(user: str, held: list[tuple[str, str]]) -> str:
    """Why `user` cannot join a fleet holding `held` (user, tag) pairs, or '' when it can.

    TOOL-aDistilledCharter-7, R3. Every reader of the rendered table matches the USER alone —
    `manifest-check.sh` by equality or the `<user> @` prefix, `run-selftests.sh` by a substring of
    `$USERNAME` — so a second row for one user, on any host, is a node no reader can tell apart, and
    one user name inside another is the substring reader's wrong answer."""
    u = user.strip().lower()
    for other, tag in held:
        o = other.strip().lower()
        if u == o:
            return f'user {user!r} already holds tag `{tag}`, and readers match the user alone'
        if u in o or o in u:
            return (f'user {user!r} and the user {other!r} of tag `{tag}` contain one another, and a '
                    f'reader matching by substring would take the wrong row')
    return ''


def read_fleet_tag(path: Path, user: str, node: str = '') -> str:
    """The tag of the fleet row naming `user`, matched as every reader matches it: the user alone,
    case-folded (`check_user_clash`), never the host, so a row whose `host` is empty or another
    machine's still resolves (TOOL-dPlacedRequest-34 S30). `node`, the driver's GOV_NODE, names the tag
    outright and must be a tag of the registry. TOOL-dPlacedRequest-1 S11: the unattended driver's
    `resolve_fleet_tag` asks this, so a lease names a fleet tag and `read_fleet` stays the registry's
    one reader. Refuses naming the registry when no row matches, or a `node` no row carries."""
    rows = read_fleet(path)
    if node.strip():
        if any(row['tag'] == node.strip() for row in rows):
            return node.strip()
        raise Refusal(f'GOV_NODE {node!r} is no tag of {FLEET_NAME} at {path.as_posix()}, so this node '
                      f'carries no fleet tag')
    u = user.strip().lower()
    for row in rows:
        if u and row['user'].strip().lower() == u:
            return row['tag']
    raise Refusal(f'no row of {FLEET_NAME} at {path.as_posix()} names user {user!r}, so this node carries '
                  f'no fleet tag')


def resolve_node_overrides(target: Path, tags: set[str]) -> dict[str, dict]:
    """The target's `[nodes.<tag>]` tables, graded against the fleet's tags and NODE_KEYS."""
    try:
        cfg = tomllib.loads((target / '.governance' / 'deploy.toml').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return {}
    nodes = cfg.get('nodes') or {}
    if not isinstance(nodes, dict):
        raise Refusal('deploy.toml `nodes` must be a table of `[nodes.<tag>]` tables')
    for tag, table in nodes.items():
        if tag not in tags:
            raise Refusal(f'deploy.toml [nodes.{tag}] names a tag the fleet registry does not hold; '
                          f'claim the node in gov first')
        if not isinstance(table, dict):
            raise Refusal(f'deploy.toml [nodes.{tag}] must be a table')
        bad = sorted(set(table) - set(NODE_KEYS))
        if bad:
            raise Refusal(f'deploy.toml [nodes.{tag}] carries {", ".join(bad)}; only '
                          f'{", ".join(NODE_KEYS)} override a node row')
        for key, val in table.items():
            if not (isinstance(val, str) and val.strip()) or '\n' in val:
                raise Refusal(f'deploy.toml [nodes.{tag}] {key} must be a non-empty single line')
    return nodes


def derive_node_table(root: Path, _a: dict, _e: Path | None = None) -> str:
    """The section-3 node table, from the fleet registry beside the engine.

    The SHAPE is every reader's contract: `manifest-check.sh` takes the first table under
    `## Node registry` and matches the user against the Machine/user cell; `run-selftests.sh` and
    the drift audit match a backticked tag and a backticked user token at the head of a row."""
    fleet = read_fleet((_e or Path(__file__).resolve().parent) / FLEET_NAME)
    over = resolve_node_overrides(root, {r['tag'] for r in fleet})
    # TOOL-aDistilledCharter-5. The checkout name is the committed `project_name` answer, never the
    # rendering clone's directory: two nodes with clones named apart would commit two charters and
    # red each other's wiring leg, and a submodule's probe answers `vendor`. A node whose clone sits
    # under another name takes `[nodes.<tag>] primary_tree`.
    try:
        cfg = tomllib.loads((root / '.governance' / 'deploy.toml').read_text(encoding='utf-8'))
    except (OSError, ValueError):
        cfg = {}
    # TOOL-aDistilledCharter-8, N2: the `[answers]` key `checkout_dir` when stated — a product named
    # apart from its clone (`App` cloned as `app/main`) states the clone once — else `project_name`,
    # which `[charter]` may carry too. `[charter]` refuses `checkout_dir`: it names no placeholder (-9, T5).
    def read_answer(name: str, tables: tuple[str, ...]) -> str:
        return next((v.strip() for tbl in tables
                     for k, v in (cfg.get(tbl) or {}).items()
                     if str(k).lower() == name and isinstance(v, str) and v.strip()), '')
    checkout = read_answer('checkout_dir', ('answers',)) or read_answer('project_name',
                                                                        ('charter', 'answers'))
    if not checkout:
        raise Refusal('NODE_TABLE builds every node\'s primary tree from `checkout_dir`, else '
                      '`project_name`, and deploy.toml answers neither. Answer one under [answers] '
                      'rather than letting the rendering clone\'s directory stand in for every node')

    def render_cell(text: str) -> str:
        return text.replace('|', r'\|')
    out = ['| Tag | Machine/user | Primary tree | Worktree root | Variances |',
           '|-----|--------------|--------------|---------------|-----------|']
    for r in fleet:
        o = over.get(r['tag'], {})
        host = r.get('host', '').strip()
        ident = f'{r["user"]} @ {host}' if host else r['user']
        primary = o.get('primary_tree') or f'{r["projects_root"].rstrip("/")}/{checkout}'
        worktrees = o.get('worktree_root') or f'{primary}/.claude/worktrees'
        variances = o.get('variances') or r.get('variances', '').strip() or 'none recorded'
        out.append(f'| `{r["tag"]}` | `{render_cell(ident)}` | `{render_cell(primary)}` | `{render_cell(worktrees)}` '
                   f'| {render_cell(variances)} |')
    return '\n'.join(out)


def derive_role_roster(root: Path, _a: dict, _e: Path | None = None) -> str:
    """The section-3 Agent roles lines, printed by the roles kit's own `roster` verb.

    TOOL-aOrientedCast-18. The roles kit stays the one reader of role files: this probe runs its verb
    and substitutes the stdout verbatim, adding, cutting and reordering nothing, because the line shape
    and its cap are the verb's and the one-line region grades the result. The kit is found through the
    sibling resolver, as `derive_gate_runner` finds its own, so no kit path is spelled here. A miss —
    no kit, a verb that cannot start, a non-zero exit, or an exit 0 printing nothing — prints its cause
    and returns the empty string, so an answer still outranks it and an unanswered miss refuses at
    `resolve_placeholder_raw` naming the key (F2)."""
    here = _e or Path(__file__).resolve().parent
    top = root.resolve()
    home, anchor = 'roles', 'handoff.py'
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    try:
        kit = resolve_kit_dir(home, anchor, here if top in here.parents else top)
        r = subprocess.run([sys.executable, str(kit / anchor), 'roster'], cwd=str(top), env=env,
                           capture_output=True, text=True, encoding='utf-8', errors='replace',
                           timeout=30)
    except LookupError as e:
        why = str(e)
    except (OSError, subprocess.SubprocessError) as e:
        why = f'the roster verb did not run: {e}'
    else:
        if r.returncode == 0 and r.stdout.strip():
            return r.stdout.strip()
        said = (r.stderr.strip().splitlines() or ['it printed no line'])[0][:240]
        why = f'the roster verb exited {r.returncode}: {said}'
    print(f'render-playbook: ROLE_ROSTER: {why}', file=sys.stderr)
    return ''


def derive_preset_section(root: Path, _a: dict, _e: Path | None = None) -> str:
    """The charter's preset section lines, printed by the policy kit's `preset --diff --section` verb.

    KICK-dKeptSession-3 S3. The policy kit stays the one reader of the policy file: this probe takes the
    verb's lines through `policy_value.read_preset_diff`, the playbook's one caller of that kit, and
    substitutes them verbatim, as `derive_role_roster` substitutes the roster. A refused read prints its
    cause and returns the empty string, so an unanswered miss refuses at `resolve_placeholder_raw` naming
    the key."""
    from policy_value import PolicyRefused, read_preset_diff
    try:
        return '\n'.join(read_preset_diff(root, '--section'))
    except PolicyRefused as e:
        print(f'render-playbook: PRESET_SECTION: {e.line}', file=sys.stderr)
        return ''


def write_fleet_claim(engine_dir: Path, user: str, host: str, projects_root: str,
                      variances: str) -> str:
    """Append a row with the lowest letter the fleet has not used, and return that letter.

    Appends TEXT rather than re-serialising, so the registry's comments survive. Refused in an
    installed copy — recognised, as `resolve_declaration_paths` recognises one, by the descriptor
    sitting beside the engine — because the next update would overwrite a local claim."""
    if (engine_dir / 'playbook.kit.toml').is_file():
        raise Refusal('this engine is an INSTALLED copy, and its fleet registry is gov\'s: a claim '
                      'here is overwritten by the next update. Claim the node in gov\'s checkout, '
                      'then update this repository')
    for key, val in (('--user', user), ('--projects-root', projects_root)):
        if not val.strip():
            raise Refusal(f'{key} is empty')
    for val in (user, host, projects_root, variances):
        if any(ord(c) < 32 or ord(c) == 127 for c in val):
            raise Refusal('a claim value carries a control character')
    path = engine_dir / FLEET_NAME
    fleet = read_fleet(path)
    clash = check_user_clash(user, [(r['user'], r['tag']) for r in fleet])
    if clash:
        raise Refusal(clash)
    taken = {r['tag'] for r in fleet}
    free = next((c for c in 'abcdefghijklmnopqrstuvwxyz' if c not in taken), None)
    if free is None:
        raise Refusal('the fleet holds all 26 tags; a 27th node needs a wider tag alphabet first')
    raw = path.read_bytes()
    eol = b'\r\n' if b'\r\n' in raw else b'\n'
    row = [f'tag = "{free}"', f'user = {json.dumps(user.strip(), ensure_ascii=False)}',
           f'host = {json.dumps(host.strip(), ensure_ascii=False)}',
           f'projects_root = {json.dumps(projects_root.strip(), ensure_ascii=False)}',
           f'variances = {json.dumps(variances.strip(), ensure_ascii=False)}']
    block = eol + b'[[node]]' + eol + eol.join(s.encode('utf-8') for s in row) + eol
    if not raw.endswith(eol):
        raw += eol
    # Parse the WHOLE new file before writing it (R5): a claim that fails here leaves gov's fleet
    # registry untouched, where a write-then-check left every later render refusing.
    try:
        tomllib.loads((raw + block).decode('utf-8'))
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        raise Refusal(f'the claimed row would leave the fleet registry unreadable ({e}); nothing '
                      f'was written')
    path.write_bytes(raw + block)
    return free


def derive_primary_tree(root: Path, _a: dict, _e: Path | None = None) -> str:
    # The PRIMARY tree, not whichever worktree this render runs from. `--show-toplevel` answers the
    # linked worktree, so a render performed inside one would register that worktree as the node's
    # primary tree — measured on gov's own first render. `--git-common-dir` points at the main
    # repository's .git wherever it is run, and its parent is the primary checkout.
    common = read_git(root, 'rev-parse', '--path-format=absolute', '--git-common-dir')
    if common:
        return Path(common).parent.as_posix()
    top = read_git(root, 'rev-parse', '--show-toplevel')
    return top or root.resolve().as_posix()


def derive_worktree_root(root: Path, _a: dict, _e: Path | None = None) -> str:
    primary = derive_primary_tree(root, _a)
    return f'{primary}/.claude/worktrees' if primary else ''


PROBES = {
    'project_name': derive_project_name,
    'default_branch': derive_default_branch,
    'memory_root': derive_memory_root,
    'memory_disciplines': derive_memory_disciplines,
    'id_families': derive_id_families,
    'ci_file': derive_ci_file,
    'gate_runner': derive_gate_runner,
    'lexicon_conf': derive_lexicon_conf,
    'node_table': derive_node_table,
    'role_roster': derive_role_roster,
    'preset_section': derive_preset_section,
    'primary_tree': derive_primary_tree,
    'worktree_root': derive_worktree_root,
}


# --------------------------------------------------------------------------- the fence pass
def check_fences(text: str, entries: dict[str, bool], blocks: set[str]) -> list[tuple[str, str]]:
    """Return every (namespace, name) fence in file order, refusing on an unbalanced, malformed or
    undeclared one. The structure is `scan_family`'s over both families (TOOL-dLinkedLibrary-18 S6):
    a fence line is column 0 and exact, so an indented or space-padded one is refused, not read."""
    try:
        spans = scan_family(text, FENCE_FAMILIES)
    except RegionError as e:
        raise Refusal(f'a kit or when fence: {e}')
    for s in spans:
        ns = FENCE_NAMESPACES[s.family]
        if ns == 'kit' and s.name not in entries:
            raise Refusal(f'line {s.open + 1}: a kit fence names `{s.name}`, which is not a registry entry '
                          f'id. An unrecognised id would leave the block in place, which is the '
                          f'failure that reads as success')
        if ns == 'kit' and not entries[s.name]:
            raise Refusal(f'line {s.open + 1}: a kit fence names `{s.name}`, whose registry row reads '
                          f'installable = false. No target can select it, so its block would drop everywhere')
        if ns == 'when' and s.name not in blocks:
            raise Refusal(f'line {s.open + 1}: a when fence names `{s.name}`, which the descriptor declares '
                          f'nowhere. Declare it as a [[block]] row or remove the fence')
    return [(FENCE_NAMESPACES[s.family], s.name) for s in spans]


def remove_fenced(text: str, drop: set[tuple[str, str]]) -> str:
    """Remove every fenced block whose (namespace, name) is in `drop`, fences included; a SURVIVING
    block loses its markers. The spans are `scan_family`'s, so a dropped block takes its nested ones."""
    try:
        spans = scan_family(text, FENCE_FAMILIES)
    except RegionError as e:
        raise Refusal(f'a kit or when fence: {e}')
    gone = set()
    for s in spans:
        gone.update(range(s.open, s.close + 1) if (FENCE_NAMESPACES[s.family], s.name) in drop
                    else (s.open, s.close))
    parts = text.split('\n')
    return ''.join(p + ('\n' if i < len(parts) - 1 else '') for i, p in enumerate(parts) if i not in gone)


# --------------------------------------------------------------------------- substitution
TABLE_ROW_RE = re.compile(r'^[ \t]*\|')


def build_substitution(text: str, key: str, val: str) -> str:
    """Replace every `{{KEY}}` with `val`, escaped for the HOST CONTEXT of each occurrence.

    A markdown TABLE ROW is a structured host and a verbatim substitution corrupts it: an unescaped
    `|` opens a cell the template never declared, and a newline ends the row early. Measured on gov's
    own §2 node registry, which is the table an agent is told to identify its node from.

    Per OCCURRENCE, not per key: one key can land in a table cell and in prose in the same charter,
    and `\\|` in prose is a backslash a reader sees. What is NOT handled, said plainly rather than
    implied away: a backtick in a value the TEMPLATE wrapped in backticks mangles the code span, and
    no escape fixes that inside one — CommonMark's answer is a longer delimiter run, which is the
    template author's decision. The fix for that class is to stop wrapping free-text cells, which is
    what `{{VARIANCES_A}}` now is.
    """
    token = '{{' + key + '}}'
    if token not in text:
        return text
    out = []
    for line in text.split('\n'):
        if token in line and TABLE_ROW_RE.match(line):
            if '\n' in val or '\r' in val:
                raise Refusal(f'the answer for {key} carries a newline and the template puts it in a '
                              f'table row, which the newline would end early. Give a single-line '
                              f'answer for a cell')
            out.append(line.replace(token, val.replace('|', r'\|')))
        else:
            out.append(line.replace(token, val))
    return '\n'.join(out)


# The `one-line-rule` cap's answer per target repository, asked of the policy kit once per target in a
# process (TOOL-dGroundRules-9).
_ONE_LINE_ANSWERS: dict = {}


def read_one_line_cap(target: Path) -> tuple:
    """`(value, mode, rule)` of the census cap `one-line-rule` for the repository at `target`: the
    policy kit's `budgets.resolve_caps`, handed ONE_LINE_MAX as its default, the kit found by
    `resolve_kit_dir` from this engine, so a `budgets."one-line-rule"` in the target's policy file
    takes the constant's place. No kit, or any refusal of the reader, keeps ONE_LINE_MAX and refuses
    as before, the rule saying why."""
    key = str(Path(target).resolve())
    if key not in _ONE_LINE_ANSWERS:
        why = ''
        try:
            kit = str(resolve_kit_dir('policy', 'budgets.py', Path(__file__).resolve().parent))
            if kit not in sys.path:
                sys.path.insert(0, kit)
            import budgets  # the policy kit's caps module, found above
            try:
                a = budgets.resolve_caps([f'one-line-rule=default:{ONE_LINE_MAX}'], key)['one-line-rule']
                _ONE_LINE_ANSWERS[key] = (a.value, a.mode, a.rule)
            except budgets.policy.Refusal as exc:
                why = f'the policy reader refused: {exc}'
        except (LookupError, ImportError) as exc:
            why = f'no policy kit answered: {exc}'
        if key not in _ONE_LINE_ANSWERS:
            _ONE_LINE_ANSWERS[key] = (ONE_LINE_MAX, 'refuse', f'{why}; an over-length rule refuses as before')
    return _ONE_LINE_ANSWERS[key]


def check_one_line_regions(text: str, cap: tuple | None = None) -> list:
    """Refuse a one-line region holding anything but short single-line bullets.

    Line numbers are the RENDERED body's; the refusal quotes the line so an operator can find it in
    the source it came from — the template for section 1, `[charter] adopter_rules` for section 2.
    What it does NOT grade: what a rule says, or any line outside a region.

    THE LENGTH OBEYS THE SWITCH (TOOL-dGroundRules-9): `cap` is `read_one_line_cap`'s `(value, mode,
    rule)`, ONE_LINE_MAX refusing where none is given. Under `warn` a rule past the value is a
    `BUDGET WARN` line in the returned list and the render goes on; under `refuse` it is refused as
    before, naming the rule. The other refusals are shape, never size, and refuse under `warn` too.
    -> the warned lines."""
    limit, mode, rule = cap or (ONE_LINE_MAX, 'refuse', '')
    warned = []
    try:   # the regions are `scan_regions`' (TOOL-dLinkedLibrary-18 S6): column 0, never nested
        pairs = scan_regions(text, ONE_LINE_OPEN, ONE_LINE_CLOSE)
    except RegionError as e:
        raise Refusal(f'a one-line region: {e}')
    lines = text.split('\n')
    for n, line in ((n + 1, lines[n]) for o, c in pairs for n in range(o + 1, c)):
        bare = line.strip()
        if not bare or check_marker_line(line, REPO_OPEN) or check_marker_line(line, REPO_CLOSE):
            continue   # the marked pair, as a blank line
        quoted = line.strip()[:60]
        if not re.match(r'- \S', line):
            raise Refusal(f'line {n}: a one-line region holds a line that is not a `- ` bullet, '
                          f'so a rule spans two lines or is not a rule: {quoted!r}')
        if limit and len(line.rstrip()) > limit:
            if mode == 'warn':
                # The runner's `gate-warn` marker on the warning's next line, inside its own item, so it prints
                # wherever the notes print (TOOL-dWitnessedBar-29 S2); the policy kit's module is the
                # one `read_one_line_cap` loaded to answer `warn`.
                budgets = sys.modules.get('budgets')
                said = f'one-line-rule · {len(line.rstrip())} chars over {limit}'
                warned.append(f'BUDGET WARN — one-line-rule · line {n} {quoted!r} · '
                              f'{len(line.rstrip())} chars over {limit} · {rule}'
                              + ('\n' + budgets.render_warn_marker(f'line {n} {quoted!r}', said) if budgets else ''))
                continue
            raise Refusal(f'line {n}: a rule in a one-line region is {len(line.rstrip())} '
                          f'characters, past the {limit} a one-line rule may take: {quoted!r}'
                          + (f' ({rule})' if rule else ''))
    return warned


# --------------------------------------------------------------------------- the region reader
def write_region(charter_path: Path, body: str) -> None:
    """The write mode's ONE write: the region rebuilt around `body`, whatever the file held.

    DEPL-aHalvedInstall-3 rev-3. govkit's `update` runs this kit's write mode as its `[[regenerate]]`
    unless GOVKIT_RERENDER=0 is exported, so the mode must replace an existing region in place and leave the authored prose around it
    alone. Factored out of `main` so the selftest's run-twice arm calls the code the adopter runs."""
    cur = charter_path.read_text(encoding='utf-8') if charter_path.is_file() else None
    charter_path.parent.mkdir(parents=True, exist_ok=True)
    charter_path.write_text(build_region(cur, body), encoding='utf-8', newline='\n')


def load_units_module():
    """The kit's `instruction_units`, imported from beside this engine however it was launched."""
    engine = str(Path(__file__).resolve().parent)
    if engine not in sys.path:
        sys.path.insert(0, engine)
    import instruction_units
    return instruction_units


def derive_renderer_label() -> str:
    """This kit at KIT_PLAYBOOK_RENDER_VERSION, a lock row's `renderer`."""
    import render_playbook   # the module's own constant: as a script, `main` runs above the line defining it
    return f'playbook-render@{render_playbook.KIT_PLAYBOOK_RENDER_VERSION}'


def write_charter_lock(gov_root: Path, target: Path, charter_path: Path, units=()) -> None:
    """PLAY-dOrderedCharter-12 S5: the charter's row of the target's `.governance/instructions.lock`,
    written after every write-mode render: `blob` hashes the bytes `write_region` just wrote, `renderer`
    is this kit at KIT_PLAYBOOK_RENDER_VERSION, `template` the template's path and its version marker,
    the provenance the rendered text no longer carries, and `units` each `(tag, line)` a slot expanded to.
    `instruction_units.write_lock_row` writes it. Then the target merges its lock ours (PLAY-dOrderedCharter-55
    S20): the `<lock> merge=ours` line is appended to its `.gitattributes` where no line says so, and
    `merge.ours.driver` is set `true` where its config holds no value, a value already set left alone as
    `check-wiring.sh`'s `check_merge_ours` leaves it; a merge outside the lander re-renders, which
    `lock --check` names as the remedy."""
    template = resolve_template_path(gov_root, target).resolve()
    marker = TEMPLATE_MARKER_RE.search(read_input(template, 'the charter template'))
    base = target if template.is_relative_to(target) else gov_root.resolve()
    iu = load_units_module()
    from tag_index import derive_rel_path
    iu.write_lock_row(
        target, derive_rel_path(charter_path, target), derive_renderer_label(),
        f'{template.relative_to(base).as_posix()}@v{marker.group(1)}.{marker.group(2)}' if marker else '', units)
    attrs, line = target / '.gitattributes', f'{iu.LOCK} merge=ours'
    held = attrs.read_text(encoding='utf-8') if attrs.is_file() else ''
    if line not in (ln.strip() for ln in held.splitlines()):   # idempotent: a re-render appends nothing
        with open(attrs, 'a', encoding='utf-8', newline='') as fh:
            fh.write(('' if not held or held.endswith('\n') else '\n') + line + '\n')
    if subprocess.run(['git', '-C', str(target), 'config', 'merge.ours.driver'], capture_output=True).returncode == 1:
        subprocess.run(['git', '-C', str(target), 'config', 'merge.ours.driver', 'true'], capture_output=True)


def write_empty_lists(target: Path) -> list[str]:
    """PLAY-dOrderedCharter-70 S10: the two lists this kit's checks red when absent, written with no row where
    the check looks and the folder exists and the list does not: the positional list under
    `<target>/<MEMORY_ROOT>/project/` (PLAY-dOrderedCharter-72), the pending list under
    `<target>/<prefix>/<kit dir>`. A present file is left alone. -> the paths written, target-relative.

    The positional list is the `positional-refs` ledger population (TOOL-dWitnessedBar-18 S5, §8 F9): it is
    written as the bytes `convert_registry.derive_converted_text` returns for its registration with no row,
    its header and `# unarmed · dead probe · <sha>`, the registration found as `derive_registration` finds
    it and the sha the target's `read_head_sha`, so a fresh target's list reads `unarmed` as a converted one
    does; with no sha read it is refused as the converter refuses. `core-pending.txt`, no population, is
    empty bytes."""
    iu = load_units_module()
    homes = (('positional-refs.txt', target / derive_memory_root(target, {}).strip('/') / 'project'),
             ('core-pending.txt', target / iu.derive_kit_prefix() / iu.KIT_DIR.name))
    written = []
    for name, home in homes:
        path = home / name
        if home.is_dir() and not path.exists():
            data = derive_unarmed_list(target, path) if name == 'positional-refs.txt' else b''
            path.write_bytes(data)
            written.append(path.relative_to(target).as_posix())
    return written


def derive_unarmed_list(target: Path, path: Path) -> bytes:
    """The `positional-refs` home's bytes with no row at `target`, through memory-tree's converter: its
    header and the factory's unarmed line at the target's HEAD (TOOL-dWitnessedBar-18 §8 F9)."""
    load_units_module()
    import positional
    cr = positional.load_converter()
    home = path.relative_to(target).as_posix()
    try:
        reg, _entry = cr.derive_registration('positional-refs', home)
    except cr.Refusal as e:
        raise Refusal(f'{home}: {e}') from None
    sha, why = cr.LL.read_head_sha(target)
    if not sha:
        raise Refusal(f'{home}: {why}, so no sha can be stamped')
    return cr.derive_converted_text(reg, {}, sha)


def build_region(charter: str | None, body: str) -> str:
    """Write `body` between the region markers. THREE states, and this reader serves all of them.

    absent charter          -> a file holding only the region
    charter, no region      -> the region appended, every authored byte untouched
    charter with a region   -> the region's contents replaced and nothing else
    """
    block = f'{REGION_OPEN}\n{body.rstrip()}\n{REGION_CLOSE}\n'
    if charter is None:
        return block
    try:   # `set_region` scans the pair first (TOOL-dLinkedLibrary-18 S6), so a bad one writes nothing
        return set_region(charter, REGION_OPEN, REGION_CLOSE, body.rstrip() + '\n')
    except RegionError as e:
        if e.rule != 'absent':
            raise Refusal(f'the charter carries no one well-formed gov:playbook region, so which bytes '
                          f'the render replaces is a guess: {e}')
    sep = '' if charter.endswith('\n\n') else ('\n' if charter.endswith('\n') else '\n\n')
    return charter + sep + block


# --------------------------------------------------------------------------- the render
def read_input(path: Path, what: str) -> str:
    """Read a REQUIRED input, or refuse naming the path. Every miss here used to be a traceback."""
    try:
        return path.read_text(encoding='utf-8')
    except OSError as e:
        raise Refusal(f'{what} is not readable at {path.as_posix()} ({e.strerror}). Supply that '
                      f'path — the render has nothing to read and will not guess one')


def resolve_declaration_paths(engine_dir: Path, gov_root: Path) -> tuple[Path, Path]:
    """The descriptor and the registry, from the INSTALLED layout first and gov's own second.

    An installed kit carries both beside the engine, because the deployer's own directory is
    marked not installable and never lands in a target. Gov has no copy beside the engine and falls
    through to its own tree, which is what keeps one source of truth for these two files.

    TOOL-aRepatriatedFork-29 S5: the fallback is DERIVED from the engine's own location, not joined
    under `gov_root` at a spelled prefix. The engine's parent is gov's tool root; the registry is the
    one `*/registry.toml` there and the descriptor the one `*/entries/playbook.kit.toml`, so neither
    the tool root nor the deployer's directory is named. `gov_root` stays in the signature for the
    template, which sits at the checkout's root.
    """
    desc = engine_dir / 'playbook.kit.toml'
    reg = engine_dir / 'registry.toml'
    tool_root = engine_dir.parent

    def derive_one(pattern: str, fallback: Path) -> Path:
        hits = sorted(tool_root.glob(pattern))
        return hits[0] if len(hits) == 1 else fallback

    return (desc if desc.is_file() else derive_one(f'*/entries/{desc.name}', desc),
            reg if reg.is_file() else derive_one(f'*/{reg.name}', reg))


def resolve_template_path(gov_root: Path, target: Path) -> Path:
    """The charter TEMPLATE this render reads (PLAY-dOrderedCharter-34 S5): the renderer kit's own copy in
    the tree it renders, `derive_kit_file` over the target, which this kit's `root_relative` rule lands
    beside the engine in an install; then gov's at `gov_root`. The kit's copy comes first because in an
    install `gov_root` is the target's own root, which can hold a seed. Neither a file refuses naming both.
    A target's `playbook_path` copy is never read. When the template and `--charter` are one file `render`
    refuses, because the render would append a region into its own template."""
    kit = load_units_module().derive_kit_file(target, TEMPLATE_NAME)
    root = Path(gov_root) / TEMPLATE_NAME
    hit = next((p for p in (kit, root) if p.is_file()), None)
    if hit is None:
        raise Refusal(f'the charter template is at neither {kit.as_posix()} nor {root.as_posix()}. The renderer '
                      f'kit ships it beside its engine; re-install or update the kit')
    return hit


def derive_bullet_keys(template: Path) -> list[str]:
    """PLAY-dOrderedCharter-82 S1. The sorted lowercased keys whose token is a whole line inside a
    one-line region of `template`: the render grades that line as a `- ` bullet, so an answer that
    fills it must be one."""
    text = template.read_text(encoding='utf-8')
    try:   # the regions are `scan_regions`', as `check_one_line_regions` reads them (TOOL-dLinkedLibrary-43 S3)
        pairs = scan_regions(text, ONE_LINE_OPEN, ONE_LINE_CLOSE)
    except RegionError as e:
        raise Refusal(f'a one-line region: {e}')
    lines, keys = text.split('\n'), set()
    for line in (lines[n] for o, c in pairs for n in range(o + 1, c)):
        if m := PLACEHOLDER_RE.fullmatch(line.strip()):
            keys.add(m.group(1).lower())
    return sorted(keys)


def load_declarations(desc_path: Path, reg_path: Path) -> tuple[dict, list[dict], dict[str, bool], list]:
    """The descriptor, its blocks, the registry's entry ids, each with whether a target may receive it
    (`installable`, absent reading true), and its raw `[[retired]]` table, which `read_kits` reads a
    retired id in `kits` through (PLAY-dOrderedCharter-31 S10)."""
    desc = tomllib.loads(read_input(desc_path, "the playbook entry's descriptor"))
    reg = tomllib.loads(read_input(reg_path, 'the govkit registry'))
    entries = {e['id']: e.get('installable') is not False for e in reg.get('entry', [])}
    return desc, desc.get('block', []), entries, reg.get('retired') or []


def read_argv_tokens(desc: dict) -> set[str]:
    """Every `{token}` the descriptor puts in a destination or an argv — govkit's `needed_answers`
    walk over the ONE descriptor this engine ships with. The whole-selection join is `govkit check`'s,
    which holds every descriptor; this engine holds only its own."""
    blobs: list[str] = []
    for rule in desc.get('files', []):
        to = rule.get('to')
        blobs += (to if isinstance(to, list) else [to]) if to else []
    for h in desc.get('hole', []):
        blobs += (h.get('discharge') or {}).get('command') or []
    for leg in desc.get('gate_leg', []):
        blobs += (leg.get('argv') or []) + (leg.get('guard') or [])
    blobs += (desc.get('adopt') or {}).get('argv') or []
    blobs += (desc.get('check') or {}).get('argv') or []
    return {t for b in blobs for t in ARGV_TOKEN_RE.findall(b or '')} - ARGV_DERIVED_TOKENS


def read_charter_table(cfg: dict, rows: list[dict], argv_tokens: set[str]) -> dict[str, str]:
    """The `[charter]` table, every key and value graded. Returns `{lowercase key: value}`.

    Refused, naming the key: a key that is an argv token (its value must reach that argv, so it
    belongs in `[answers]`, where this engine's reader would never see it moved); a key no
    `[[placeholder]]` declares (it would supply nothing, silently); a non-string value; a control
    character other than a newline; the `{{` opener (the value would re-enter substitution); and a
    `gov:playbook` region marker (the value would split the region `build_region` rewrites).
    """
    table = cfg.get('charter') or {}
    if not isinstance(table, dict):
        raise Refusal('deploy.toml `charter` must be a table of placeholder keys')
    declared = {r['key'].lower() for r in rows}
    out: dict[str, str] = {}
    for k, v in table.items():
        key = k.lower()
        if key in argv_tokens:
            raise Refusal(f'[charter] {k} names a token an argv or destination of this kit needs. '
                          f'[charter] never reaches an argv, so that value belongs in [answers]')
        if key not in declared:
            raise Refusal(f'[charter] {k} names no declared [[placeholder]], so it would supply '
                          f'nothing. A misspelt key here is otherwise silent')
        if not isinstance(v, str):
            raise Refusal(f'[charter] {k} must be a string')
        bad = sorted({c for c in v if (ord(c) < 32 and c != '\n') or ord(c) == 127})
        if bad:
            raise Refusal(f'[charter] {k} carries control character(s) {"".join(bad)!r}; only a '
                          f'newline is admitted')
        if '{{' in v:
            raise Refusal(f'[charter] {k} carries `{{{{`, which would re-enter placeholder '
                          f'substitution')
        if REGION_MARKER_RE.search(v):
            raise Refusal(f'[charter] {k} carries a gov:playbook region marker, which would split '
                          f'the region the render rewrites')
        out[key] = v
    return out


def resolve_placeholder_value(row: dict, charter: dict, answers: dict,
                              target: Path, engine_dir: Path | None = None) -> tuple[str, str]:
    """One placeholder's value and its note line, as the render AND `--answers` both use it.

    TOOL-aDistilledCharter-7. The trailing newlines of a TOML multi-line string go here (R8), so a
    sibling renderer asking `--answers` gets the value the charter carries; and a value carrying a
    one-line marker is refused (R7), because it could close a region early and escape the grade."""
    val, note = resolve_placeholder_raw(row, charter, answers, target, engine_dir)
    val = str(val).rstrip('\n')
    if ONE_LINE_OPEN in val or ONE_LINE_CLOSE in val:
        raise Refusal(f'the value for {row["key"]} carries a one-line region marker, which would let '
                      f'it close the region the render grades')
    return val, note


def resolve_placeholder_raw(row: dict, charter: dict, answers: dict,
                            target: Path, engine_dir: Path | None = None) -> tuple[str, str]:
    """One placeholder's value as stated. Precedence: `[charter]`, `[answers]`, then the probe
    (derived) or the declared default (defaulted). The one site the three classes share."""
    key, cls = row['key'], row.get('class')
    given = charter.get(key.lower()) or answers.get(key.lower())
    if cls == 'derived':
        probe = PROBES.get(row.get('probe', ''))
        if probe is None:
            raise Refusal(f'{key} declares probe `{row.get("probe")}`, which this engine does '
                          f'not define')
        seen = probe(target, answers, engine_dir)
        if given:
            # F2, RESOLVED: a redundant answer is a note, never a failure. The empty-probe case is
            # gov's own `ci_file`: no workflow exists yet, and the answer says so.
            why = ('probe derives nothing' if not seen else
                   'redundant: the probe derives the same value' if str(given) == seen else
                   f'probe would derive {seen}')
            return given, f'answered  {key} = {given}   ({why})'
        if not seen:
            raise Refusal(f'{key} is derived by probe `{row["probe"]}`, it returned nothing for '
                          f'this target, and no answer overrides it. Supply it under [answers] or '
                          f'[charter] rather than shipping a blank')
        return seen, f'derived   {key} = {seen}'
    if cls == 'asked':
        if given in (None, ''):
            raise Refusal(f'{key} is an ASKED placeholder and deploy.toml supplies no value for it. '
                          f'Refusing to invent one: an answer this tool guesses is one the '
                          f'operator never made and cannot audit')
        return given, f'answered  {key}'
    if cls == 'defaulted':
        if given:
            return given, f'answered  {key}'
        val = row.get('default', '')
        if not val:
            raise Refusal(f'{key} is defaulted and its declared default is empty')
        return val, f'DEFAULTED {key} = {val}   (no answer supplied)'
    raise Refusal(f'{key} declares class `{cls}`, which is not derived, asked or defaulted')


def read_deploy(target: Path) -> tuple[Path, dict, dict]:
    """The target's deploy.toml, parsed, and its `[answers]` keyed lowercase. Absent is a refusal."""
    dep = target / '.governance' / 'deploy.toml'
    if not dep.is_file():
        raise Refusal(f'{dep.as_posix()} does not exist. Run `govkit intake` first — it writes the '
                      f'answers this render reads, once, and refuses to overwrite them afterwards')
    cfg = tomllib.loads(dep.read_text(encoding='utf-8'))
    return dep, cfg, {k.lower(): v for k, v in (cfg.get('answers') or {}).items()}


def read_kits(dep: Path, cfg: dict, entries: dict[str, bool], retired: list) -> set[str]:
    """The `kits` selection, graded against the registry it is drawn from. An id that left the registry
    with a `[[retired]]` row reads as its successor, or leaves the set where that is `none`, through the
    shared `resolve_retired_kits` (PLAY-dOrderedCharter-31 S10), so a target still naming it renders."""
    try:
        kits = set(resolve_retired_kits(cfg.get('kits') or [], entries, retired))
    except ValueError as e:
        raise Refusal(f'the govkit registry: {e}') from None
    # THE `kits` ARRAY IS GRADED, and it was not. A member is a registry entry id — that is the
    # population it is drawn from — and an unrecognised one selects nothing, so the whole kit section
    # it was meant to keep is DROPPED and `--check` re-renders from the same file and stays green
    # forever. Measured: rewriting `codebase-map` to `codebasemap` deleted the entire codebase-map
    # ruleset from the charter with no word said. The adjacent `drop_blocks` loop refused exactly
    # this shape two lines down; the symmetry gap between them is the defect.
    if not kits:
        raise Refusal(f'{dep.as_posix()} declares no `kits`, so every kit: fence in the template '
                      f'would drop and the charter would lose every conditional ruleset silently. '
                      f'Intake cannot write an empty selection, so this is a hand edit')
    unknown = sorted(k for k in kits if k not in entries)
    if unknown:
        raise Refusal(f'`kits` names {", ".join(unknown)}, which {"is" if len(unknown) == 1 else "are"} '
                      f'not a registry entry id. An unrecognised member selects nothing, so a kit '
                      f'fence it was meant to keep drops instead — the failure that reads as success')
    held = sorted(k for k in kits if not entries[k])
    if held:
        raise Refusal(f'`kits` names {", ".join(held)}, whose registry row reads installable = false: no '
                      f'target receives it. Take it out of the selection')
    return kits


def resolve_worktree_answer(engine_dir: Path, target: Path, stated: str | None, user: str, node: str,
                            fleet: Path | None = None) -> str:
    """This node's worktree root (TOOL-dWellOiledMachine-1008): its `[nodes.<tag>]` override, else the STATED
    answer, else the probe. `user` or `node` names the node as `--fleet-tag` reads them, and one the registry does
    not hold refuses; with neither given no override is read."""
    if user.strip() or node.strip():
        path = fleet or engine_dir / FLEET_NAME
        tag = read_fleet_tag(path, user, node)
        own = resolve_node_overrides(target, {r['tag'] for r in read_fleet(path)}).get(tag, {})
        if own.get('worktree_root'):
            return own['worktree_root']
    return stated or derive_worktree_root(target, {})


def resolve_answers(engine_dir: Path, gov_root: Path, target: Path, keys: list[str],
                    user: str = '', node: str = '', fleet: Path | None = None) -> dict:
    """TOOL-aRepatriatedFork-42. The value this engine would use for each of KEYS, for a SIBLING
    renderer that must state the same answer rather than read deploy.toml a second time.

    A key the descriptor declares as a placeholder resolves exactly as `render` resolves it: the
    same precedence, the same probe, the same refusal. `kits` is the selection `render` grades.
    `kit.<entry>.<key>` is the value govkit's `target_context` interpolates for that entry's
    `{<key>}` token: the `[kit.<entry>]` value over the `[answers]` value, or None when neither
    table answers it, where govkit falls back to its own default (`memory` for `memory_root`).
    `worktree_root` is this node's, `user` and `node` naming it: its `[nodes.<tag>]` override, else the
    `[answers]` or top-level value, else the primary tree's `.claude/worktrees` (`resolve_worktree_answer`).
    Any other key is the `[answers]` value, then the file's top-level value, or None when it has
    neither — the caller owns what an absent answer means, because only it knows whether it needs one.

    rev-3 (the closing review's C6): every key compares case-insensitively, as `[answers]` and
    `[charter]` already do here, so one question never has two answers selected by spelling.
    """
    desc, _blocks, entries, retired = load_declarations(*resolve_declaration_paths(engine_dir, gov_root))
    dep, cfg, answers = read_deploy(target)
    rows = desc.get('placeholder', [])
    by_key = {r['key'].upper(): r for r in rows}
    charter = read_charter_table(cfg, rows, read_argv_tokens(desc))
    top = {str(k).lower(): v for k, v in cfg.items()}
    per_entry = cfg.get('kit') if isinstance(cfg.get('kit'), dict) else {}
    out: dict = {}
    for key in keys:
        low = key.lower()
        if key.upper() in by_key:
            out[key] = resolve_placeholder_value(by_key[key.upper()], charter, answers, target,
                                                 engine_dir)[0]
            continue
        if low == 'kits':
            out[key] = sorted(read_kits(dep, cfg, entries, retired))
            continue
        if low.startswith('kit.') and low.count('.') >= 2:
            eid, sub = low[len('kit.'):].rsplit('.', 1)
            table = per_entry.get(eid)
            val = ({str(k).lower(): v for k, v in table.items()}.get(sub)
                   if isinstance(table, dict) else None)
            if not isinstance(val, str):
                val = answers.get(sub)
        else:
            val = answers.get(low, top.get(low))
        out[key] = val if isinstance(val, str) and val else None
        if low == 'worktree_root':
            out[key] = resolve_worktree_answer(engine_dir, target, out[key], user, node, fleet)
    return out


def render_unit_slots(text: str, target: Path, notes: list, slots: list | None = None,
                      overlay_from: Path | None = None, parts: dict | None = None) -> str:
    """Each `<!-- units: <selector> -->` line replaced by the lines of the units its selector selects, and
    nothing of its own, the units composed with the repository's overlay by `overlay.derive_slot_units`
    (PLAY-dOrderedCharter-32 S4). A selector no namespace registers, a selected unit whose change records retired it
    and an unreadable manifest each refuse; a slot selecting nothing is noted `unarmed`. Each `(tag, line)`
    lands in `slots`, what the lock's row records. `overlay_from` is a write verb's candidate overlay, read in
    place of the blob at HEAD (PLAY-dOrderedCharter-46 S3); an unborn HEAD is noted in the overlay's line. Each
    run of repository units sits between REPO_OPEN and REPO_CLOSE, and `parts` gains each origin's bytes
    (PLAY-dOrderedCharter-34 S2, S3)."""
    if not UNIT_SLOT_RE.search(text):
        return text
    iu = load_units_module()
    import overlay
    from policy_value import read_policy_value
    read_key = functools.partial(read_policy_value, root=target)
    try:
        units, records = iu.read_units(target), iu.read_change_records(target)
        # PLAY-dOrderedCharter-32 S4: the repository's overlay composes into each slot; the whole tree's
        # composition first, so a dangling or fixed target refuses whichever slot it would land in
        candidate = None if overlay_from is None else overlay_from.read_bytes().decode('utf-8')
        repo, policy_reader = overlay.read_overlay(target, candidate), overlay.derive_policy_reader(target)
        exclude = overlay.read_excluded_tags(target) if units else set()
        fixed = overlay.derive_fixed_units(units, target)
        overlay.derive_unit_composition(units, repo.units, exclude, fixed=fixed, policy_reader=policy_reader)
    except (ValueError, OSError) as e:    # UnitRowError, LevelError, OverlayRefused, an unreadable candidate
        raise Refusal(f'the units a slot selects are unreadable: {e}') from None
    if repo.state == 'unarmed':
        notes.append(overlay.UNARMED_LINE)
    elif repo.state == 'candidate':
        notes.append(f'{overlay.SAY} — candidate: {overlay_from.as_posix()}')

    def render_slot(match) -> str:
        selector = match.group(1)
        fault = iu.check_tag_entry(selector)
        if fault:
            raise Refusal(f'the slot `{selector}` {fault}')
        try:
            chosen = overlay.derive_slot_units(units, repo.units, selector, exclude, fixed, policy_reader)[0]
        except overlay.OverlayRefused as e:
            raise Refusal(str(e)) from None
        for u in chosen:
            status = iu.derive_status(u.tag, records)
            if status != 'active':
                raise Refusal(f'the slot `{selector}` selects {u.tag}, whose status is {status}: a template '
                              f'selects active units only')
        if not chosen:
            notes.append(f'unarmed   slot {selector} selects no unit')
        try:
            lines = [iu.render_unit(u, read_key, target) for u in chosen]
        except iu.UnitRowError as e:
            raise Refusal(str(e)) from None
        if slots is not None:
            slots.extend((u.tag, line) for u, line in zip(chosen, lines))
        # PLAY-dOrderedCharter-34 S2: each run of consecutive repository units between the marked pair.
        out, run = [], []
        for u, line in zip(chosen, lines):
            origin = 'repository' if u.origin == overlay.ORIGIN else f'gov:{u.origin}'
            if parts is not None:
                parts[origin] = parts.get(origin, 0) + len(line.encode('utf-8')) + 1
            if origin == 'repository':
                run.append(line)
                continue
            out += [REPO_OPEN, *run, REPO_CLOSE] if run else []
            run = []
            out.append(line)
        out += [REPO_OPEN, *run, REPO_CLOSE] if run else []
        return '\n'.join(out)

    return UNIT_SLOT_RE.sub(render_slot, text)


# --------------------------------------------------------------------------- the composition
def read_repo_units(target: Path, overlay_from: Path | None = None) -> tuple:
    """PLAY-dOrderedCharter-34: the overlay's units whose `trigger` holds, through `overlay.read_overlay` at HEAD
    or `overlay_from`'s text in its place; () where HEAD holds no overlay, so an engine copy carrying no overlay
    module renders a tree that has none. A refused read, a unit at level 1, 6 or 7 among them, refuses."""
    iu = load_units_module()
    if overlay_from is None:
        held = subprocess.run(['git', '-C', str(target), 'ls-tree', '--name-only', 'HEAD', '--', iu.OVERLAY],
                              capture_output=True)
        if held.returncode or not held.stdout.strip():
            return ()
    import overlay
    try:
        repo = overlay.read_overlay(target, None if overlay_from is None else overlay_from.read_bytes().decode('utf-8'))
        reader = overlay.derive_policy_reader(target)
        return tuple(u for u in repo.units if overlay.check_when(u, reader))
    except (ValueError, OSError) as e:   # OverlayRefused, an unreadable candidate
        raise Refusal(f'the overlay is unreadable: {e}') from None


def build_project_block(row: dict, charter: dict, answers: dict, target: Path, engine_dir: Path, units: tuple,
                        parts: dict) -> tuple[str, str]:
    """S1: the project block, `{{ADOPTER_RULES}}`'s value and note: the `[charter] adopter_rules` lines, then
    `- <text>` per level-0 unit of `units` every reader selects, in overlay order; the declared default only
    where neither supplies a line. A unit line carrying `{{` or a region marker refuses naming the unit."""
    iu = load_units_module()
    from policy_value import read_policy_value
    read_key = functools.partial(read_policy_value, root=target)
    lines = []
    for u in iu.derive_unit_selection([u for u in units if u.level == 0], iu.EVERY):
        try:
            text = iu.render_unit(u, read_key, target)
        except iu.UnitRowError as e:
            raise Refusal(str(e)) from None
        if '{{' in text or any(m in text for m in (REGION_OPEN, REGION_CLOSE, ONE_LINE_OPEN, ONE_LINE_CLOSE,
                                                    REPO_OPEN, REPO_CLOSE)):
            raise Refusal(f'{u.tag}: a level-0 unit carries `{{{{` or a region marker, which would escape the '
                          f'project block')
        lines.append(f'- {text}')
    given = charter.get(row['key'].lower()) or answers.get(row['key'].lower())
    if not given and not lines:
        return resolve_placeholder_value(row, charter, answers, target, engine_dir)
    val, note = (resolve_placeholder_value(row, charter, answers, target, engine_dir) if given
                 else ('', f'units     {row["key"]} — no [charter] adopter_rules'))
    body = '\n'.join(x for x in (val, *lines) if x)
    parts['repository'] = parts.get('repository', 0) + len(body.encode('utf-8')) + 1
    return body, note + (f' · {len(lines)} level-0 unit(s) after it' if lines else '')


def build_document(text: str, target: Path, notes: list, slots: list | None, overlay_from: Path | None,
                   units: tuple, parts: dict) -> str:
    """S2, step 3: `text`'s unit slots expanded, each run of repository units marked, then each level-3 to
    level-5 repository unit of `units` no slot placed noted `unplaced`, read against the `(tag, line)` pairs
    the slots append to `slots`, a list of the step's own where the caller passes none."""
    placed = [] if slots is None else slots
    text = render_unit_slots(text, target, notes, placed, overlay_from, parts)
    held = {tag for tag, _line in placed}
    notes += [f'unplaced   {u.tag} · level {u.level} · no unit slot of this render selects it'
              for u in units if u.level in REPO_LEVELS and u.tag not in held]
    return text


def measure_contributors(total: int, parts: dict) -> list[tuple[str, int]]:
    """S3, step 4: `(origin, bytes)` per origin, largest first; `gov:playbook`, the template's, holds what no
    other origin contributed of the `total` measured."""
    rest = total - sum(parts.values())
    got = {**parts, 'gov:playbook': parts.get('gov:playbook', 0) + max(rest, 0)}
    return sorted(((o, n) for o, n in got.items() if n), key=lambda p: -p[1])


#: One row kind's composition as the report reads it: the composition's own states, rows, held lines and applied patches,
#: the kind's schema, the overlay's rows of the kind, and the widenings derived from its checks.
KindRows = collections.namedtuple('KindRows', 'kind states widenings rows held schema patches overlay')
#: One tree as the report reads it: gov's units, each gov unit's state, the repository's units, the state each gives its
#: target, and a `KindRows` per kind.
TreeRows = collections.namedtuple('TreeRows', 'units states repo given kinds')


def render_delta_line(state: str, origin: str, what: str) -> str:
    """One delta line in `govkit update`'s verdict widths, on one line whatever `what` holds: a field's value is the
    repository's own text, and a line break in it would print a line of its own."""
    shown = ' '.join(''.join(c if c.isprintable() else ' ' for c in what).split())
    return f'  {state:<18} [{origin:<13}] {shown}'


def read_kind_rows(target: Path, exclude: set, records: list) -> list[KindRows]:
    """One `KindRows` per row kind the target's kinds register lists with a schema, composed at HEAD through
    `overlay_rows.derive_kind_composition`; a kind it answers None for, its schema file absent or HEAD holding no blob
    at its namespace `source`, is passed over (TOOL-dDeclaredLoop-24 S3)."""
    import overlay_rows
    import pins
    import row_checks
    load_units_module()
    out, overlay = [], None
    for k in pins.read_row_kinds(target):
        kind = str(k.get('tag', '')).partition('.')[2]
        got = overlay_rows.derive_kind_composition(target, kind, exclude, records)
        if got is None:
            continue
        overlay = overlay_rows.read_overlay_rows(target) if overlay is None else overlay
        rows, states, held, _stale, _orders, checks = got
        out.append(KindRows(kind, states, row_checks.derive_widenings(checks), rows, held,
                            overlay_rows.read_kind_schema(target, kind), checks['patches'], overlay.get(kind, [])))
    return out


def read_tree_rows(target: Path) -> TreeRows | None:
    """What the report reads of the tree at `target`: its units from the working tree, its overlay and its rows at HEAD.
    None for a tree holding no unit, no overlay and no kinds register. A refused read refuses, and so does a kinds
    register naming no kind with a schema, since a report over no kind reads as one that found nothing."""
    iu = load_units_module()
    try:
        units, repo = iu.read_units(target), read_repo_units(target)
    except ValueError as e:   # UnitRowError, LevelError
        raise Refusal(f'the delta report is unreadable: {e}') from None
    register = iu.derive_kit_file(target, 'kinds.toml')
    if not units and not repo and not register.is_file():
        return None
    import overlay
    import pins
    from policy_value import PolicyRefused
    try:
        kinds = pins.read_row_kinds(target)
        if register.is_file() and not kinds:
            raise ValueError(f'{register.relative_to(target).as_posix()} lists no kind with a `schema`, so it covers none')
        exclude = overlay.read_excluded_tags(target)
        # Change records are read only where an edge or a row kind needs them.
        records = iu.read_change_records(target) if kinds or any(pins.derive_edge_pins(o) for o in repo) else []
        states = {u.tag: 'excluded' if u.tag in exclude else 'unchanged' for u in units}
        by_tag, given = {u.tag: u for u in units}, {}
        for o in repo:
            for kind, gtag, pin in pins.derive_edge_pins(o):
                state, detail, _walked = pins.derive_pin_state(gtag, pin, records, by_tag)
                tag = detail if state == 'renamed' else gtag
                word = state if state in DELTA_STATES else 'replaced' if kind == 'supersedes' else 'amended'
                states[tag] = word
                given.setdefault(o.tag, word)
        return TreeRows(units, states, repo, given, read_kind_rows(target, exclude, records))
    except (ValueError, OSError, PolicyRefused) as e:   # OverlayRefused, UnitRowError, LevelError, a TOML fault
        raise Refusal(f'the delta report is unreadable: {e}') from None


def run_scratch_git(scratch: Path, *args, **env) -> str:
    """git in the repository `scratch`, with nothing of the caller's configuration or location: its stdout stripped, or a
    Refusal."""
    clean = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    clean |= {'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': os.devnull, **env}
    done = subprocess.run(['git', '-C', str(scratch), '-c', 'core.longpaths=true', *args], capture_output=True, env=clean)
    if done.returncode:
        said = done.stderr.decode('utf-8', 'replace').strip().splitlines()
        raise Refusal(f"the delta report cannot compose the index: git {args[0]} exited {done.returncode}: "
                      f"{said[-1] if said else 'it printed nothing'}")
    return done.stdout.decode('utf-8', 'replace').strip()


@contextlib.contextmanager
def write_index_worktree(target: Path):
    """DEPL-dShippedRelease-29 S9: the target's index, as a commit no ref of the target names, checked out as HEAD of a
    scratch repository for the length of the block -> its path. The scratch reads the target's objects through an
    alternates file and keeps its own beside them, and git is asked of the target only where its files are. So the target
    gains no worktree entry, no ref, no object and no index write, a run killed inside the block included, and none of
    its hooks and filters runs. The scratch tracks the whole tree and holds on disk what a composition reads there: the
    tool root, `.governance`, the root's own files and the change records."""
    iu = load_units_module()
    iu.load_memory_tree_path()
    from deviation_join import build_scratch_dir, set_env_aside
    head = iu.run_git(target, 'rev-parse', '--verify', 'HEAD^{commit}').strip()
    form, objects, index = iu.run_git(target, 'rev-parse', '--show-object-format', '--git-path', 'objects',
                                      '--git-path', 'index').splitlines()
    with build_scratch_dir(prefix='idx-') as made:
        scratch = Path(made)
        run_scratch_git(scratch, 'init', '-q', '--template=', *([f'--object-format={form}'] if form != 'sha1' else []))
        inner = scratch / '.git'
        for folder in (inner / 'objects' / 'info', inner / 'info'):
            folder.mkdir(exist_ok=True)
        (inner / 'objects' / 'info' / 'alternates').write_text(
            (Path(target) / objects).resolve().as_posix() + '\n', encoding='utf-8', newline='\n')
        # git writes the index it makes a tree of, so it is given a copy, and the half a split index keeps apart.
        shutil.copyfile(Path(target) / index, inner / 'index')
        for shared in Path(iu.run_git(target, 'rev-parse', '--absolute-git-dir').strip()).glob('sharedindex.*'):
            shutil.copyfile(shared, inner / shared.name)
        who = {f'GIT_{who}_{what}': 'gov' for who in ('AUTHOR', 'COMMITTER') for what in ('NAME', 'EMAIL')}
        head = run_scratch_git(scratch, 'commit-tree', run_scratch_git(scratch, 'write-tree'), '-p', head, '-m', 'the index', **who)
        (inner / 'index').unlink()
        run_scratch_git(scratch, 'update-ref', '--no-deref', 'HEAD', head)
        prefix = iu.derive_kit_prefix()
        places = ('/*', '!/*/', f'/{prefix}/', '/.governance/', '*-change-*.md') if prefix else ('/*',)
        (inner / 'info' / 'sparse-checkout').write_text('\n'.join(places) + '\n', encoding='utf-8', newline='\n')
        run_scratch_git(scratch, '-c', 'core.sparseCheckout=true', 'read-tree', '-m', '-u', head)
        # Inside a hook these name the target, which every read of the scratch would then take.
        with set_env_aside([k for k in os.environ if k.startswith('GIT_')]):
            yield scratch


def render_widening(row: str, tag: str, field: str, op: str, value, gov) -> str:
    """One widening's line: the repository's row, gov's, the field, the operation, its value and gov's."""
    held = ', '.join(map(str, gov)) if isinstance(gov, list) else '' if gov is None else str(gov)
    return render_delta_line(WIDENING, REPOSITORY, f"{row} on {tag} · {field} {op} {value} (gov: {held or 'none'})")


def derive_member_tags(value) -> list[str]:
    """The tags a `needs` field holds, a member that is itself a list read member by member."""
    if isinstance(value, list):
        return [t for v in value for t in derive_member_tags(v)]
    import row_checks
    tag = row_checks.derive_ref_tag(value, {})
    return [tag] if isinstance(tag, str) else []


def derive_upstream_new_rows(rows: dict, prior_tags: dict, schemas: dict) -> list[tuple[str, str, str]]:
    """S3: `(kind, gov's tag, the repository's row)` per gov row whose tag `prior_tags` lacks and that a repository row
    reaches over the fields whose `ref` role is `needs`, through any number of rows, each argument by kind. A kind
    `prior_tags` does not hold composed nothing before, as at a first install, and answers none."""
    fields = {kind: [f for f, d in s['decl'].items() if d.get('ref') == 'needs'] for kind, s in schemas.items()}
    held = {r['tag']: (kind, r) for kind, found in rows.items() for r in found}
    out = []
    for kind, own in ((k, r) for k, r in held.values() if r.get('origin') == REPOSITORY):
        seen, todo = set(), [(kind, own)]
        while todo:
            at, row = todo.pop()
            fresh = {t for f in fields[at] for t in derive_member_tags(row.get(f)) if t in held} - seen
            seen |= fresh
            todo += [held[t] for t in fresh]
        out += [(held[t][0], t, own['tag']) for t in seen if held[t][1].get('origin') != REPOSITORY
                and held[t][0] in prior_tags and t not in prior_tags[held[t][0]]]
    return sorted(out)


def derive_lost_changes(states: dict, held: list) -> list[tuple[str, str]]:
    """S5: `(the repository's row, why)` per change of the repository's rows of one kind that no longer applies: each
    `held` line, which an orphaned edge writes too, then each `orphaned` state no line names. The caller hands on what
    HEAD's own composition did not say."""
    out, named = [], set()
    for line in held:
        m = HELD_RE.fullmatch(line)
        if m is None:
            out.append((' '.join(line.split()), 'patch held'))
            continue
        named.add(m['gov'])
        if m['state'] == 'orphaned':
            stands = 'its row runs on its own' if m['why'].endswith('composes alone') else 'patch orphaned'
            out.append((m['row'], f"{stands}, its gov row {m['gov']} ended"))
        else:
            out.append((m['row'], f"patch held, {m['why'].partition(': ')[2] or m['why']}"))
    return out + [(t, 'orphaned, its gov row ended') for t, s in states.items() if s == 'orphaned' and t not in named]


def derive_held_key(line: str) -> tuple:
    """What one held patch is known by across two compositions: gov's row and the repository's, whatever the reason."""
    m = HELD_RE.fullmatch(line)
    return (m['gov'], m['row']) if m else (line,)


def derive_kit_report(now: TreeRows, prior: TreeRows | None) -> list[str]:
    """S1: the report's lines over the composition `now`, `prior` being HEAD's: gov's units, then every kind's six states
    by kind then tag, the repository's units, its rows, each widening, each `review` and each `lost`. With no `prior`,
    HEAD's own composition not reading, no row is called new and every loss is printed saying so."""
    lines = [render_delta_line(now.states[u.tag], f'gov:{u.origin}', u.tag) for u in now.units]
    shipped = {u.tag for u in now.units}
    lines += [render_delta_line(s, 'gov:unit', t) for t, s in now.states.items() if t not in shipped]
    kinds = sorted(now.kinds)
    lines += [render_delta_line(s, f'gov:{k.kind}', t) for k in kinds for t, s in sorted(k.states.items())]
    lines += [render_delta_line(now.given.get(o.tag, 'unchanged'), REPOSITORY, o.tag) for o in now.repo]
    lines += [render_delta_line(REPOSITORY, REPOSITORY, f"{r.get('tag')} · kind {k.kind}" + (f" · {r['edges']}" if r.get('edges') else ''))
              for k in kinds for r in sorted(k.overlay, key=lambda r: str(r.get('tag')))]
    for k in kinds:
        for w in k.widenings:
            gov = w['gov'] if isinstance(w['gov'], list) else [] if w['gov'] is None else [w['gov']]
            moved = [w['value']] if w['op'] == 'set' else [v for v in w['value'] if (v in gov) == (w['op'] == 'remove')]
            lines += [render_widening(w['row'], w['tag'], w['field'], w['op'], v, w['gov']) for v in moved]
    before = {k.kind: k for k in prior.kinds} if prior else {}
    lines += [render_delta_line(REVIEW, f'gov:{kind}', f'{tag} · upstream of {own}') for kind, tag, own in derive_upstream_new_rows(
        {k.kind: k.rows for k in kinds}, {kind: {r['tag'] for r in k.rows} | set(k.states) for kind, k in before.items()},
        {k.kind: k.schema for k in kinds})]
    late = '' if prior else " · HEAD's own composition does not read, so this may be older than the update"
    for k in kinds:
        was = before.get(k.kind)
        said = {derive_held_key(h) for h in was.held} if was else set()
        gone = {t: s for t, s in k.states.items() if s == 'orphaned' and not (was and was.states.get(t) == 'orphaned')}
        lines += [render_delta_line(LOST, REPOSITORY, f'{own} · {why}{late}')
                  for own, why in derive_lost_changes(gone, [h for h in k.held if derive_held_key(h) not in said])]
    return lines


def check_report_widenings(lines: list[str], rows: list[KindRows]) -> list[str]:
    """S4: one red per widening the classifier reads in the patches `rows` applied and `lines` do not print, and per one
    they print that no patch makes. It asks `derive_entry_ops` and `derive_patch_class` of each patch, one value at a
    time, and never the list the report was printed from, so nothing dropped on the way to the page passes."""
    import row_checks
    want = {}
    for k in rows:
        for row, etype, gov_row in k.patches:
            for field, op, value in row_checks.derive_entry_ops(k.schema, row, etype, gov_row)[1]:
                decl, gov = k.schema['decl'].get(field) or {}, gov_row.get(field)
                if decl.get('widens') is None:
                    continue
                for v in [value] if op == 'set' else value:
                    if row_checks.derive_patch_class(decl, op, gov, v if op == 'set' else [v]) == 'widens':
                        want[render_widening(row['tag'], gov_row['tag'], field, op, v, gov)] = f"{row['tag']} {field} {op} {v}"
    have = [ln for ln in lines if ln.split()[:1] == [WIDENING]]
    return [f'report — missing widening {want[ln]}' for ln in want if ln not in have] + [
        f"report — invented widening {ln.partition('] ')[2]}" for ln in have if ln not in want]


def render_report_tally(lines: list[str]) -> str:
    """The count of every word over the report's `lines`, zeros included, so a line nobody printed is told from none."""
    said = [ln.split()[0] for ln in lines]
    return 'composition — ' + ' · '.join(f'{w} {said.count(w)}' for w in REPORT_WORDS)


def render_delta_report(target: Path) -> list[str]:
    """The report's lines over the tree a commit would make of `target` now: its index where that differs from HEAD, which is
    all an update leaves, and HEAD in place otherwise. A tree with nothing to report, or outside git, reports nothing; a
    refused read refuses the render, and so does a widening line the classifier does not bear out."""
    iu = load_units_module()
    asked = ['git', '-C', str(target)]
    if subprocess.run([*asked, 'rev-parse', '--is-inside-work-tree'], capture_output=True).returncode:
        return []
    from overlay import check_born
    if not check_born(target) or not subprocess.run([*asked, 'diff-index', '--cached', '--quiet', 'HEAD', '--'], capture_output=True).returncode:
        now = prior = read_tree_rows(target)
    else:
        try:
            prior = read_tree_rows(target) or TreeRows((), {}, (), {}, [])
        except Refusal:   # HEAD's own overlay may be what this release repairs
            prior = None
        try:
            with write_index_worktree(target) as tree:
                now = read_tree_rows(tree)
        except (ValueError, OSError) as e:   # LevelError, a git file that cannot be copied
            raise Refusal(f'the delta report cannot compose the index: {e}') from None
    if now is None:
        return []
    lines = derive_kit_report(now, prior)
    if reds := check_report_widenings(lines, now.kinds):
        raise Refusal('\n'.join(reds))
    return lines


def check_alias_copies(target: Path, want: str) -> list[str]:
    """S4: each harness alias present on disk that is no symlink and no `@AGENTS.md` import line, and whose
    bytes, CR stripped, are not `want`, the composition: one red each, naming the file."""
    reds = []
    for rel in ALIAS_PATHS.values():
        path = target / rel
        if path.is_symlink() or not path.is_file() or check_import_line(path):
            continue
        if path.read_bytes().replace(b'\r', b'') != want.replace('\r', '').encode('utf-8'):
            reds.append(f'render-playbook: ALIAS — {rel} is neither an import line, a link to {CANON} nor the '
                        f'composition; re-render, or re-wire it with the entry-files scope')
    return reds


def write_alias_copies(target: Path, before: bytes | None) -> list[str]:
    """S4's write half: each alias holding `before`, the charter's bytes ahead of this write, re-written as the
    charter's new bytes in the same run. -> the paths re-written. An alias holding anything else is left alone."""
    now = (target / CANON).read_bytes()
    if before is None or before == now:
        return []
    out = []
    for rel in ALIAS_PATHS.values():
        path = target / rel
        if not path.is_symlink() and path.is_file() and path.read_bytes() == before:
            path.write_bytes(now)
            out.append(rel)
    return out


def render_practice_lines(catalogue: dict, target: Path, kits: set, cut: list, notes: list) -> list[str]:
    """`- [<name>] <line>` per active row: S4's set, less each `cut` member's row and each row whose `kit` is
    not selected. A derived default, or no policy kit, takes the `foundation` set and notes it; any other
    refused read, a set value that cannot resolve and an empty result refuse."""
    iu = load_units_module()
    try:
        rows = iu.read_active_practices(catalogue, target, notes)
    except iu.UnitRowError as exc:
        raise Refusal(str(exc)) from None
    gone = {f'practice.{d}' for d in cut}
    kept = [r for r in rows if r['tag'] not in gone and ('kit' not in r or r['kit'] in kits)]
    if not kept:
        raise Refusal('charter.practices leaves no practice to render, once the rows whose kit is not '
                      'selected and the drop_blocks members are cut')
    return [f"- [{r['tag'].split('.', 1)[1]}] {r['line']}" for r in kept]


def render_override_line(target: Path, notes: list) -> str:
    """S2: the override rule's line for the target's `charter.override`, noting the value and its source. No
    policy kit takes `CHARTER_OVERRIDE_DEFAULT` and notes why; any other refused read, and a value with no
    sentence, refuse naming the key."""
    from policy_value import PolicyRefused, read_policy_value
    try:
        lines, explain = read_policy_value("charter.override", target)
    except PolicyRefused as exc:
        if not exc.line.startswith('no policy kit found'):
            raise Refusal(f'charter.override: {exc.line}') from None
        value = CHARTER_OVERRIDE_DEFAULT
        notes.append(f'charter.override — {value}: no policy kit in this install, so no value can be read')
    else:
        value = lines[0].strip() if len(lines) == 1 else ''
        if value not in OVERRIDE_SENTENCES:
            raise Refusal(f'charter.override: the reader answered {lines!r}, which no override sentence renders')
        notes.append(f'charter.override — {value}: {explain}')
    return f'- `charter.override` is `{value}`: {OVERRIDE_SENTENCES[value]}'


def render_principle_lines(engine_dir: Path) -> tuple[list[str], list[str]]:
    """S1: `(core lines, decision lines)` from the principle registry beside this engine, `- P<n> <line>`
    each in registry order, the `DECISION_PRINCIPLE` row alone in the second. A registry that does not read,
    a row lacking its `id` or `line`, and no decision row refuse naming the file."""
    path = engine_dir / PRINCIPLES_TABLE
    try:
        rows = tomllib.loads(read_input(path, 'the principle registry')).get('principle') or []
    except tomllib.TOMLDecodeError as exc:
        raise Refusal(f'the principle registry {path.as_posix()} does not parse: {exc}') from None
    if not rows or not all(isinstance(r, dict) and r.get('id') and r.get('line') for r in rows):
        raise Refusal(f'the principle registry {path.as_posix()} holds no rows, or a row lacks its id or line')
    core, decision = [], []
    for r in rows:
        (decision if r.get('tag') == DECISION_PRINCIPLE else core).append(f"- {r['id']} {r['line']}")
    if not decision:
        raise Refusal(f'the principle registry {path.as_posix()} holds no {DECISION_PRINCIPLE} row')
    return core, decision


def render_map_lines(target: Path) -> list[str]:
    """S3: the instruction map as the charter carries it, `render_instruction_map`'s lines as `- ` items."""
    iu = load_units_module()
    try:
        return [f'- {line}' for line in iu.render_instruction_map(target)]
    except iu.DocumentRefused as exc:
        raise Refusal(str(exc)) from None


def resolve_kit_descriptor(engine_dir: Path, spelled: str) -> Path | None:
    """The descriptor a registry row's `descriptor` names, in this install, or None. A flat entry's, whose
    file name is not `kit.toml`, beside this engine first, where the kit's `root_relative` rules ship it; a
    dir kit's through `resolve_kit_dir`, its home the directory the registry names; then the registry's own
    path under the tool root, this engine's parent, which is gov's tree."""
    rel = spelled.split('}/', 1)[1] if spelled.startswith('{prefix}/') else spelled
    name = rel.rsplit('/', 1)[-1]
    if name != 'kit.toml' and (engine_dir / name).is_file():
        return engine_dir / name
    if name == 'kit.toml' and '/' in rel:
        try:
            return resolve_kit_dir(rel.rsplit('/', 2)[-2], name, engine_dir) / name
        except LookupError:
            pass
    hit = engine_dir.parent / rel
    return hit if rel and hit.is_file() else None


def resolve_kit_paths(text: str, engine_dir: Path) -> str:
    """`text` with each kit path's `<prefix>/<home>/` naming the directory that holds the kit in this install
    (PLAY-aFittedClock-2): `<prefix>/` and its path below the tool root, this engine's parent, or its path from
    the repository root where it sits elsewhere. The anchor is the kit's `kit.toml`, never the cited file, which
    a first install may not have rendered yet. A home nothing resolves stays as written."""
    here = Path(engine_dir).absolute()   # never resolve(): both sides of relative_to keep resolve_kit_dir's spelling
    tool_root = here.parent
    root = next((d for d in (here, *here.parents) if (d / '.git').exists()), here)

    def derive_spelling(m) -> str:
        try:
            kit = resolve_kit_dir(m.group(1), 'kit.toml', here)
        except LookupError:
            return m.group(0)
        if tool_root in kit.parents:
            return f'<prefix>/{kit.relative_to(tool_root).as_posix()}/'
        return f'{kit.relative_to(root).as_posix()}/'

    return KIT_PATH_RE.sub(derive_spelling, text)


def read_workflows(engine_dir: Path) -> list[dict]:
    """The roles kit's `workflows.toml` rows, found as `derive_role_roster` finds that kit; [] with none."""
    try:
        kit = resolve_kit_dir('roles', 'workflows.toml', engine_dir)
    except LookupError:
        return []
    return tomllib.loads(read_input(kit / 'workflows.toml', "the roles kit's workflow list")).get('workflow', [])


def load_loop_kit(engine_dir: Path):
    """`(the loop kit's reader module, that kit's directory)`, the kit found with `resolve_kit_dir` from
    `engine_dir` and put on `sys.path` (TOOL-dDeclaredLoop-1); LookupError where no install holds it. The
    reader's refusal of a definition is `LoopError`, a ValueError, the caller's to catch."""
    kit = resolve_kit_dir('loop', 'loop_lib.py', engine_dir)
    if str(kit) not in sys.path:
        sys.path.insert(0, str(kit))
    import loop_lib  # the loop kit's reader, found above
    return loop_lib, kit


def read_drive_rows(engine_dir: Path, kits: list[str]) -> list[dict]:
    """Every `[[drive]]` row of the selected `kits`, each with its `kit` and its 1-based `row` there, in render order: `start` rows
    first, then by the order the loop definition gives the workflow the row names, read through the loop kit's
    reader (TOOL-dDeclaredLoop-1), then kit order and row order. A stage no workflow names sorts last. With no
    loop kit every row keeps kit and row order, and so with a loop definition that does not read, whose guard is
    the `loop definition` leg, never this render (TOOL-dDeclaredLoop-25). A selected
    kit whose descriptor no place holds refuses, naming the kit. A kit id
    that left the registry with a `[[retired]]` row reads as its successor (PLAY-dOrderedCharter-31 S10). Each
    string value names a kit at its directory here, through `resolve_kit_paths`, so every reader holds one answer."""
    reg = tomllib.loads(read_input(resolve_declaration_paths(engine_dir, engine_dir)[1], 'the govkit registry'))
    spelled = {e.get('id'): e.get('descriptor', '') for e in reg.get('entry', [])}
    try:
        kits = resolve_retired_kits(kits, spelled, reg.get('retired'))
    except ValueError as e:
        raise Refusal(f'the govkit registry: {e}') from None
    rows = []
    for kit in kits:
        path = resolve_kit_descriptor(engine_dir, spelled.get(kit, ''))
        if path is None:
            raise Refusal(f'the drive section reads every selected kit\'s descriptor, and the kit {kit} has '
                          f'none beside this engine or at the registry\'s path {spelled.get(kit) or "(no row)"}')
        desc = tomllib.loads(read_input(path, f'the descriptor of {kit}'))
        rows += [{**{k: resolve_kit_paths(v, engine_dir) if isinstance(v, str) else v for k, v in r.items()},
                  'kit': kit, 'row': n} for n, r in enumerate(desc.get('drive', []), 1) if isinstance(r, dict)]
    try:
        loop_lib, loop_kit = load_loop_kit(engine_dir)
        stages = loop_lib.read_workflow_order(loop_kit)
    except (LookupError, ValueError):   # no loop kit, or the reader's LoopError (TOOL-dDeclaredLoop-25 F10)
        stages = {}
    last = max(stages.values(), default=0) + 1
    return sorted(rows, key=lambda r: (r.get('stage') != DRIVE_START, stages.get(r.get('stage'), last)))


def render_drive_line(row: dict) -> str:
    """One drive row as the charter carries it: `- <stage> · <role> — <when>: `<command>``."""
    return f"- {row.get('stage', '')} · {row.get('role', '')} — {row.get('when', '')}: `{row.get('command', '')}`"


def remove_drive_section(text: str) -> str:
    """`text` without the drive section: from its heading to the close line of the one-line region
    holding `{{DRIVE}}`, or the line's end where no region holds it, with the blank line after it."""
    m = DRIVE_LINE_RE.search(text)
    head = text.rfind('\n## ', 0, m.start()) + 1
    try:   # the regions are `scan_regions`', as `check_one_line_regions` reads them (TOOL-dLinkedLibrary-43 S3)
        pairs = scan_regions(text, ONE_LINE_OPEN, ONE_LINE_CLOSE)
    except RegionError as e:
        raise Refusal(f'a one-line region: {e}')
    at, lines = text.count('\n', 0, m.start()), text.split('\n')
    close = next((c for o, c in pairs if o < at < c), None)
    end = m.end() if close is None else min(sum(len(line) + 1 for line in lines[:close + 1]), len(text))
    return text[:head] + text[end + (text[end:end + 1] == '\n'):]


def render(engine_dir: Path, gov_root: Path, target: Path,
           charter_path: Path | None = None, slots: list | None = None,
           overlay_from: Path | None = None, parts: dict | None = None) -> tuple[str, list[str]]:
    desc, blocks, entries, retired = load_declarations(*resolve_declaration_paths(engine_dir, gov_root))
    dep, cfg, answers = read_deploy(target)
    rows = desc.get('placeholder', [])
    charter = read_charter_table(cfg, rows, read_argv_tokens(desc))
    kits = read_kits(dep, cfg, entries, retired)
    drop_names = list(cfg.get('drop_blocks') or [])

    declared_blocks = {b['name'] for b in blocks}
    for d in drop_names:
        if d not in declared_blocks:
            raise Refusal(f'drop_blocks names `{d}`, which the descriptor declares nowhere. A member '
                          f'that drops nothing is a typo or a block that has already gone')

    template = resolve_template_path(gov_root, target)
    if (charter_path is not None and template.is_file() and charter_path.is_file()
            and os.path.samefile(template, charter_path)):
        raise Refusal(f'the template {template.as_posix()} and the charter '
                      f'{charter_path.as_posix()} are one file, so the render would append a '
                      f'region into its own template. Pass a different --charter')
    text = read_input(template, 'the charter template')
    parts = {} if parts is None else parts
    units = read_repo_units(target, overlay_from)
    present = check_fences(text, entries, declared_blocks)
    marker = TEMPLATE_MARKER_RE.search(text)
    current = bool(marker) and int(marker.group(1)) >= TEMPLATE_MAJOR
    # The LEGACY blocks are the descriptor's `[[block]]` rows carrying `legacy` (TOOL-aDistilledCharter-9,
    # T6): one declaration, never a typed copy. A template at this engine's major carrying one's fence
    # has regained a block v4.0 retired, which is a refusal.
    legacy = {b['name']: b.get('why', '') for b in blocks if b.get('legacy')}
    for ns, name in present:
        if ns == 'when' and name in legacy and current:
            raise Refusal(f'the template is v{marker.group(1)}.{marker.group(2)} and carries the '
                          f'when:{name} fence, a legacy block kept only for older seeded templates')
    # A legacy block whose fence this template does not carry is noted, never refused: it is a v4.0
    # template under a deploy.toml written for v3.x. With the fence present it drops as it always did.
    retired = [d for d in drop_names if d in legacy and ('when', d) not in present]
    drop_names = [d for d in drop_names if d not in retired]
    # PLAY-dOrderedCharter-1 S6: a member naming a catalogue row leaves the active set, fence or none.
    catalogue, cut, successors = None, [], {}
    if PRACTICES_LINE_RE.search(text):
        iu = load_units_module()
        try:
            catalogue = iu.read_practice_catalogue(engine_dir / 'practices.toml')
        except iu.UnitRowError as e:
            raise Refusal(str(e)) from None
        tags = {r['tag'] for r in catalogue['practice']}
        cut = [d for d in drop_names if f'practice.{d}' in tags]
        successors = iu.derive_successors(catalogue['practice'])  # PLAY-dOrderedCharter-30 F5
    replaced = [d for d in drop_names if f'practice.{d}' in successors]
    for d in drop_names:
        if ('when', d) not in present and d not in cut and d not in replaced:
            raise Refusal(f'drop_blocks names `{d}` but no when fence in the template carries it')

    drop = {('kit', name) for ns, name in present if ns == 'kit' and name not in kits}
    drop |= {('when', d) for d in drop_names if ('when', d) in present}
    text = remove_fenced(text, drop)
    # PLAY-dOrderedCharter-12 S5: render provenance never loads. The template keeps its marker, which this
    # render and its parity readers read from the source; the lock's charter row carries it (main).
    text = TEMPLATE_MARKER_LINE_RE.sub('', text)
    # PLAY-aFittedClock-2 S3: here, while the text is the template's alone, so no adopter's word is rewritten.
    text = resolve_kit_paths(text, engine_dir)

    notes = [f'retired   drop_blocks {d} — {legacy[d]}; remove it from deploy.toml' for d in retired]
    if answers.get('playbook_path'):   # PLAY-dOrderedCharter-34 S5: the seeded copy is no input of the render
        notes.append(f'retired   playbook_path — {answers["playbook_path"]} is no input of the render, which '
                     f'reads {template.as_posix()}')
    notes += [f'retired   drop_blocks {d} — practice.{d} leaves the active set; charter.practices names the '
              f'set directly' for d in cut]
    notes += [f'retired   drop_blocks {d} — practice.{d} is replaced by {successors[f"practice.{d}"]}, which stays '
              f'active; charter.practices names the set directly' for d in replaced]
    if catalogue:
        text = PRACTICES_LINE_RE.sub(
            lambda _m: '\n'.join(render_practice_lines(catalogue, target, kits, cut, notes)), text, count=1)
    if DRIVE_LINE_RE.search(text):
        drive = [render_drive_line(r) for r in read_drive_rows(engine_dir, list(dict.fromkeys(cfg['kits'])))]
        if drive:
            text = DRIVE_LINE_RE.sub(lambda _m: '\n'.join(drive), text, count=1)
        else:
            text = remove_drive_section(text)
            notes.append('drive     no selected kit declares a [[drive]] row, so the section is not rendered')
    if OVERRIDE_LINE_RE.search(text):
        override = render_override_line(target, notes)
        text = OVERRIDE_LINE_RE.sub(lambda _m: override, text, count=1)
    if MAP_LINE_RE.search(text):
        text = MAP_LINE_RE.sub(lambda _m: '\n'.join(render_map_lines(target)), text, count=1)
    if PRINCIPLES_LINE_RE.search(text) or DECISION_LINE_RE.search(text):
        core, decision = render_principle_lines(engine_dir)
        text = PRINCIPLES_LINE_RE.sub(lambda _m: '\n'.join(core), text, count=1)
        text = DECISION_LINE_RE.sub(lambda _m: '\n'.join(decision), text, count=1)
    if marker and not current:
        notes.append(f'legacy    template v{marker.group(1)}.{marker.group(2)} at '
                     f'{template.as_posix()} — this engine ships v{TEMPLATE_MAJOR}.x; reseed the '
                     f'template from gov, then re-render')
    by_key = {r['key']: r for r in rows}
    for key in sorted(set(PLACEHOLDER_RE.findall(text))):
        row = by_key.get(key)
        if row is None:
            raise Refusal(f'the template carries {{{{{key}}}}} and the descriptor declares no '
                          f'[[placeholder]] row for it, so nothing can supply a value')
        # N6: a legacy row exists only so a SEEDED older template keeps rendering. A template at this
        # engine's major naming one has regained a name v4.0 retired, which is a refusal, not a value.
        if row.get('legacy') and marker and int(marker.group(1)) >= TEMPLATE_MAJOR:
            raise Refusal(f'the template is v{marker.group(1)}.{marker.group(2)} and carries '
                          f'{{{{{key}}}}}, a legacy {row["legacy"]} placeholder kept only for older '
                          f'seeded templates')
        if key == PROJECT_BLOCK:
            val, note = build_project_block(row, charter, answers, target, engine_dir, units, parts)
        else:
            val, note = resolve_placeholder_value(row, charter, answers, target, engine_dir)
        notes.append(note)
        # A TOML multi-line string ends in a newline, and the template line holding the token ends in
        # one too; without the strip every multi-line answer adds a blank line after itself.
        text = build_substitution(text, key, str(val).rstrip('\n'))
    text = build_document(text, target, notes, slots, overlay_from, units, parts)
    notes += check_one_line_regions(text, read_one_line_cap(target) if ONE_LINE_OPEN in text else None)
    for ns, name in sorted(set(present)):
        if (ns, name) in drop:
            notes.append(f'dropped   {ns}:{name}')
    text = render_charter_envelope(target, charter_path, text)
    if charter_path is not None:
        notes += check_charter_budget(target, charter_path, text, parts)
    return text, notes


def check_charter_budget(target: Path, charter_path: Path, body: str, parts: dict | None = None) -> list[str]:
    """PLAY-dOrderedCharter-11 S4: the charter this render would write, CR stripped, against its caps through
    the load-set budget check; a refusal raises, every other line returns as a `budget` note. Each overflow
    line names the load point's own cap by its key and the largest contributors by origin, each with its
    bytes (PLAY-dOrderedCharter-34 S3); a refusal leads with its refusing lines, and nothing is written."""
    import load_sets
    from tag_index import derive_rel_path
    cur = charter_path.read_text(encoding='utf-8') if charter_path.is_file() else None
    size = len(build_region(cur, body).replace('\r', '').encode('utf-8'))
    rel = derive_rel_path(charter_path, target)
    refused, lines = load_sets.run_budget_check(target, [(rel, size)])
    largest = ' · '.join(f'{o} {n}' for o, n in measure_contributors(size, parts or {}))
    # A warned line carries its runner marker after a newline (TOOL-dWitnessedBar-29 S2): the tail goes
    # on the warning, before it.
    lines = [h + (f' · key budgets."{rel}"' if f' over {rel} ' in h else '') + f' · largest: {largest}' + s + m
             if ' BUDGET ' in h else h + s + m for h, s, m in (ln.partition('\n') for ln in lines)]
    if refused:
        raise Refusal('\n'.join(sorted(lines, key=lambda ln: 'BUDGET REFUSE' not in ln)))
    return [f'budget    {ln}' for ln in lines]


def render_charter_envelope(target: Path, charter_path: Path | None, text: str) -> str:
    """PLAY-dOrderedCharter-3 S4: `text` in the charter's envelope, from the row of the target's own document
    registry whose path matches the charter. No registry in the target, no charter path, or no row matching
    it renders `text` unchanged and says nothing; a registry that does not read refuses."""
    iu = load_units_module()
    if charter_path is None or not iu.derive_kit_file(target, iu.DOCUMENTS).is_file():
        return text
    from tag_index import derive_rel_path
    rel = derive_rel_path(charter_path, target)
    try:
        rows = iu.read_document_registry(target)
    except iu.DocumentRefused as e:
        raise Refusal(str(e)) from None
    row = next((r for r in rows if 'hold' not in r and iu.check_path_match(rel, r['resolved'])), None)
    return text if row is None else render_envelope(rel, row['level'], row['direction'], text)


# --------------------------------------------------------------------------- the arms
# WHY THE FIXTURE IS NOT GOV'S OWN TREE. Every arm below is about a WRONG input, and gov's committed
# `deploy.toml` is a right one — so proving a refusal here would mean corrupting the repo's own
# answers and putting them back. The fixture is a three-file scratch target instead: a descriptor, a
# registry and a template, each holding only what the arm under test reads.
DESC_FIXTURE = '''
[[placeholder]]
key = "VARIANCES_A"
class = "asked"

[[block]]
name = "security"
'''
REG_FIXTURE = '[[entry]]\nid = "lexicon"\n\n[[entry]]\nid = "codebase-map"\n'
TPL_FIXTURE = '''| Tag | Variances |
|-----|-----------|
| `a` | {{VARIANCES_A}} |

<!-- kit:codebase-map -->
the codebase-map ruleset
<!-- /kit:codebase-map -->
'''


def write_template(tgt: Path, text: str, encoding: str = 'utf-8') -> Path:
    """PLAY-dOrderedCharter-34 F7: a fixture's charter template where the reader looks first, its tree's
    renderer-kit directory, spelled through `derive_kit_rel` as its renderer table is. -> its path."""
    path = tgt / load_units_module().derive_kit_rel(TEMPLATE_NAME)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding=encoding)
    return path


def _write_fixture(tmp: Path, kits: str, variances: str) -> tuple[Path, Path]:
    """Write a scratch engine dir + target and return both. `kits` is TOML array source."""
    eng, tgt = tmp / 'engine', tmp / 'target'
    (eng).mkdir(parents=True, exist_ok=True)
    (tgt / '.governance').mkdir(parents=True, exist_ok=True)
    (eng / 'playbook.kit.toml').write_text(DESC_FIXTURE, encoding='utf-8')
    (eng / 'registry.toml').write_text(REG_FIXTURE, encoding='utf-8')
    write_template(tgt, TPL_FIXTURE, encoding='utf-8')
    (tgt / '.governance' / 'deploy.toml').write_text(
        f'kits = {kits}\n\n[answers]\n'
        f'variances_a = {variances}\n', encoding='utf-8')
    return eng, tgt


def check_scope_arms(check_arm) -> None:
    """PLAY-dOrderedCharter-20: each scope re-rendered over a fixture target and its bytes compared, the failing
    case a scope holding one byte differently. The claims scope's gate is a stub, its exit what is compared."""
    import contextlib
    import io
    import tempfile

    def run_main(*argv) -> tuple[int, str]:
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(out):
            rc = main([str(a) for a in argv])
        return rc, out.getvalue()

    with tempfile.TemporaryDirectory() as td:
        tgt = Path(td).resolve()
        read_git(tgt, 'init', '-q')
        (tgt / '.governance').mkdir()
        (tgt / '.governance' / 'deploy.toml').write_text(
            'kits = ["lexicon"]\n\n[answers]\n', encoding='utf-8')
        write_template(tgt, '# fixture charter\n\n- MUST land.\n', encoding='utf-8')
        rc, said = run_main('--render-scope', 'charter', '--target', tgt)
        check_arm(rc == 0 and '- MUST land.' in (tgt / CANON).read_text(encoding='utf-8'),
                  'the charter scope writes its region', said)
        rc, said = run_main('--check-render', '--scope', 'charter', '--target', tgt)
        check_arm(rc == 0, 'the charter scope compares its own render green', said)
        rendered = (tgt / CANON).read_bytes()
        (tgt / CANON).write_bytes(rendered.replace(b'MUST land.', b'MUST land!'))
        rc, said = run_main('--check-render', '--scope', 'charter', '--target', tgt)
        check_arm(rc == 1 and 'DRIFT' in said, 'one byte off reds the charter scope', said)
        (tgt / CANON).write_bytes(rendered)

        rc, said = run_main('--render-scope', 'entry-files', '--target', tgt, '--aliases', 'claude copilot')
        check_arm(rc == 0 and (tgt / 'CLAUDE.md').read_bytes() == f'@{CANON}\n'.encode('utf-8')
                  and (tgt / ALIAS_PATHS['copilot']).read_bytes() == rendered,
                  'the entry-files scope writes the pointer and the copy', said)
        rows = {r['path'] for r in load_units_module().read_lock(tgt)}
        check_arm({'CLAUDE.md', ALIAS_PATHS['copilot'], CANON} <= rows, 'every scope write records its lock row', str(rows))
        rc, said = run_main('--check-render', '--scope', 'entry-files', '--target', tgt, '--aliases', 'claude copilot')
        check_arm(rc == 0, 'the entry-files scope compares its own render green', said)
        (tgt / ALIAS_PATHS['copilot']).write_bytes(rendered + b'x')
        rc, said = run_main('--check-render', '--scope', 'entry-files', '--target', tgt, '--aliases', 'claude copilot')
        check_arm(rc == 1 and 'stale copy' in said, 'one byte off reds the entry-files scope', said)

        # PLAY-dOrderedCharter-43: `--card` rewrites the scope's own one-line pointer, both checks carry it.
        (tgt / ALIAS_PATHS['copilot']).write_bytes(rendered)
        rc, said = run_main('--render-scope', 'entry-files', '--target', tgt, '--aliases', 'claude copilot', '--card')
        check_arm(rc == 0 and (tgt / 'CLAUDE.md').read_bytes() == f'@{CANON}\n@{CARD}\n'.encode('utf-8')
                  and 'card — not delivered: copilot has no native import' in said,
                  'under --card the one-line pointer gains the card import without --force', said)
        for scoped in (('--scope', 'entry-files'), ()):
            rc, said = run_main('--check-render', *scoped, '--target', tgt, '--aliases', 'claude copilot', '--card')
            check_arm('lacks the card import' not in said and (rc == 0 or not scoped),
                      f'the {"scoped" if scoped else "unscoped"} check reads the card import green', said)
        (tgt / 'CLAUDE.md').write_bytes(f'@{CANON}\n'.encode('utf-8'))
        for scoped in (('--scope', 'entry-files'), ()):
            rc, said = run_main('--check-render', *scoped, '--target', tgt, '--aliases', 'claude copilot', '--card')
            check_arm(rc == 1 and 'CLAUDE.md lacks the card import' in said,
                      f'the {"scoped" if scoped else "unscoped"} check reds a pointer without the card import', said)
        for mode in ('symlink', 'pointer', 'copy'):
            for card in ((), ('--card',)):
                run_main('--render-scope', 'entry-files', '--target', tgt, '--aliases', 'claude copilot',
                         '--mode', mode, '--force', *card)
                check_arm(not (tgt / 'AGENTS.override.md').exists(),
                          f'no override file under --mode {mode} {" ".join(card)}', mode)

        # TOOL-dWellOiledMachine-12 S9: a unit scoped to the compact slot renders as the claude pointer's
        # `# Compact instructions` section, the one-line pointer rewritten without --force, then current.
        kit = tgt / load_units_module().derive_kit_prefix() / 'fxkit'
        kit.mkdir(parents=True, exist_ok=True)
        (kit / 'kit.toml').write_text('id = "fxkit"\n', encoding='utf-8')
        (kit / 'instructions.toml').write_text(
            f'[[unit]]\ntag = "unit.fxkit.keep"\nlevel = 1\ntype = "directive"\nscope = ["{COMPACT_SLOT}"]\n'
            'trigger = "At a compaction"\nbudget = "block"\ntext = "Keep every handle as written."\n'
            'owner = "fx"\nhelp = "A summary drops handles."\n', encoding='utf-8')
        read_git(tgt, 'add', '--', kit.relative_to(tgt).as_posix())
        (tgt / 'CLAUDE.md').unlink()
        (tgt / 'CLAUDE.md').write_bytes(f'@{CANON}\n'.encode('utf-8'))
        rc, said = run_main('--render-scope', 'entry-files', '--target', tgt, '--aliases', 'claude')
        want = f'@{CANON}\n\n{COMPACT_HEADING}\n\nKeep every handle as written.\n'.encode('utf-8')
        check_arm(rc == 0 and (tgt / 'CLAUDE.md').read_bytes() == want,
                  'a unit scoped to the compact slot renders the pointer\'s Compact instructions section', said)
        rc, said = run_main('--render-scope', 'entry-files', '--target', tgt, '--aliases', 'claude')
        check_arm(rc == 0 and '(pointer, current)' in said, 'the pointer holding its section reads current', said)

        gate = tgt / load_units_module().derive_kit_prefix() / PARITY_GATE
        rc, said = run_main('--check-render', '--scope', 'claims', '--target', tgt)
        check_arm(rc == 1 and PARITY_GATE in said, 'the claims scope reds a tree holding no gate', said)
        gate.parent.mkdir(parents=True, exist_ok=True)
        for code in (0, 1):
            gate.write_text(f'exit {code}\n', encoding='utf-8')
            rc, said = run_main('--check-render', '--scope', 'claims', '--target', tgt)
            check_arm(rc == code, f'the claims scope carries the gate\'s exit {code}', said)


def check_kit_path_arms(check_arm) -> None:
    """PLAY-aFittedClock-2 AC1 to AC4: installs whose receipt moved a kit, each a git repository holding its
    engine, since `resolve_kit_dir` reads a receipt from nowhere else."""
    import tempfile
    iu = load_units_module()

    def write_receipt(tgt: Path, home: str, path: str) -> None:
        (tgt / '.governance' / 'install.json').write_text(json.dumps(
            {'files': [{'source': iu.derive_tool_rel(home, 'kit.toml'), 'path': path}]}), encoding='utf-8')

    cited = '<prefix>/workflows/tier2-review.js'
    kept = ' <prefix>/nokit/a.py <prefix>/push-main.sh <prefix>/<home>/a.js'
    with tempfile.TemporaryDirectory() as td:
        made, tgt = write_render_target(Path(td), tpl=f'# fixture charter\n\n- Run {cited}.\n- Answer {{{{ANSWER}}}}.\n')
        eng = tgt / iu.derive_kit_rel('')
        shutil.copytree(made, eng, dirs_exist_ok=True)
        with open(tgt / '.governance' / 'deploy.toml', 'a', encoding='utf-8') as fh:
            fh.write(f'answer = "{cited}"\n')
        # A root install holds every directory below its tool root, so there the far one keeps the token.
        far = 'other/deep/a.js' if iu.derive_kit_prefix() else '<prefix>/other/deep/a.js'
        for path, want in (('other/deep/kit.toml', far),
                           (iu.derive_tool_rel('review-harness', 'kit.toml'), '<prefix>/review-harness/a.js')):
            (tgt / path).parent.mkdir(parents=True)
            (tgt / path).write_text('id = "review-harness"\n', encoding='utf-8')
            write_receipt(tgt, 'workflows', path)
            got = resolve_kit_paths('<prefix>/workflows/a.js' + kept, eng)
            check_arm(got == want + kept, f'a kit the receipt puts at {path} is named {want}, and nothing else moves', got)
        bodies = [render(eng, tgt, tgt)[0]]
        (tgt / path).with_name('tier2-review.js').write_text('// fixture\n', encoding='utf-8')
        bodies.append(render(eng, tgt, tgt)[0])
        check_arm('- Run <prefix>/review-harness/tier2-review.js.' in bodies[0] and f'- Answer {cited}.' in bodies[0],
                  'the template line names the install\'s directory and the answer keeps its bytes', bodies[0])
        check_arm(bodies[0] == bodies[1], 'the render is the same before and after the cited file exists', bodies[1])

    try:   # the drive fixture copies the real loop reader, which a smaller install does not hold
        resolve_kit_dir('loop', 'loop_lib.py', Path(__file__).resolve().parent)
    except LookupError as exc:
        print(f'  unarmed: the drive half of the kit paths needs a loop kit, and {exc}')
        return
    with tempfile.TemporaryDirectory() as td:
        c, home = iu.Case(Path(td), []), iu.DRIVE_KITS[0]
        read_git(c.top, 'init', '-q')
        gov, here = f'<prefix>/{home}/fixture.py', '<prefix>/moved-kit/fixture.py'
        iu.write_drive_tree(c, iu.DRIVE_DIR_ROWS.replace('fixture.py', gov))
        moved = iu.derive_tool_rel('moved-kit', 'kit.toml')
        (c.top / moved).parent.mkdir()
        (c.top / iu.derive_tool_rel(home, 'kit.toml')).rename(c.top / moved)
        write_receipt(c.top, home, moved)
        eng = c.top / iu.derive_kit_rel('')
        said = '\n'.join(iu.run_drive(c.top, '--list', eng)[0])
        check_arm(here in said and gov not in said, 'drive --list names the directory the receipt holds', said)
        iu.write_drive_charter(c)
        charter = (c.top / CANON).read_text(encoding='utf-8')
        for spelled, want in ((here, 0), (gov, 1)):
            c.write_file(CANON, charter.replace(gov, spelled).replace(here, spelled))
            lines, rc = iu.run_drive(c.top, '--check', eng)
            check_arm(rc == want and (spelled in '\n'.join(lines)) == bool(want),
                      f'drive --check exits {want} over a charter naming {spelled}', '\n'.join(lines))


PRACTICE_ROW = '\n[[practice]]\ntag = "practice.{0}"\n{1}line = "{2}"\n[practice.reach]\nbuild = "x"\n'
PRACTICE_TABLE = ('foundation = ["practice.one", "practice.cross-os", "practice.roles"]\n'
                  + PRACTICE_ROW.format('one', '', 'Rule one for {{ANSWER}}.')
                  + PRACTICE_ROW.format('cross-os', '', 'Rule two.')
                  + PRACTICE_ROW.format('roles', 'kit = "roles"\n', 'Rule three.'))
PRACTICE_TEMPLATE = (f'<!-- governance-template: v{TEMPLATE_MAJOR}.5 -->\n\n{ONE_LINE_OPEN}\n{{{{PRACTICES}}}}\n'
                     f'{ONE_LINE_CLOSE}\n')
CROSS_OS_FENCE = '<!-- when:cross-os -->\nthe toolchain section\n<!-- /when:cross-os -->\n'
PRACTICE_REFUSALS = (('a tag outside its shape', 'practice.One', 'tag = "practice.one"', 'tag = "practice.One"'),
                     ('a tag twice', 'held by an earlier row', 'tag = "practice.roles"', 'tag = "practice.one"'),
                     ('an empty line', 'its `line` is empty', 'line = "Rule two."', 'line = ""'),
                     ('no reach', 'no reach.<step> key',
                      '[practice.reach]\nbuild = "x"\n\n[[practice]]\ntag = "practice.cross-os"',
                      '\n[[practice]]\ntag = "practice.cross-os"'),
                     ('a reach key outside its shape', 'reach key `Plan`', 'build = "x"', 'Plan = "x"'),
                     ('an array of non-tables', 'holds no [[practice]] row',
                      PRACTICE_TABLE[PRACTICE_TABLE.index('\n[[practice]]'):], 'practice = ["x"]\n'),
                     ('a foundation entry naming no row', 'names practice.none', '"practice.roles"]',
                      '"practice.none"]'))
# PLAY-dOrderedCharter-30: a row carrying `rules` and `replaces`, the retired `practice.cross-os` its successor's.
PORTABLE_TABLE = ('foundation = ["practice.one", "practice.portable"]\n'
                  + PRACTICE_ROW.format('one', '', 'Rule one for {{ANSWER}}.')
                  + PRACTICE_ROW.format('portable', 'rules = ["encoding", "quoting"]\nreplaces = ["practice.cross-os"]\n',
                                        'Rule two.'))
PORTABLE_REFUSALS = (('a rule named twice', 'rule `quoting` is named twice', '"quoting"]', '"quoting", "quoting"]'),
                     ('a rule outside its shape', 'rule `Quoting`', '"quoting"]', '"Quoting"]'),
                     ('a replaced tag a row holds', 'replaces `practice.one`, which a row holds',
                      '["practice.cross-os"]', '["practice.one"]'),
                     ('a tag two rows replace', 'practice row 2 (practice.portable) · replaces `practice.cross-os`, '
                      'which practice row 1 (practice.one) replaces too', 'tag = "practice.one"\n',
                      'tag = "practice.one"\nreplaces = ["practice.cross-os"]\n'))
PORTABLE_NOTE = ('retired   drop_blocks cross-os — practice.cross-os is replaced by practice.portable, which stays '
                 'active; charter.practices names the set directly')


def write_render_target(td: Path, table=PRACTICE_TABLE, kits='["roles"]', tail='', tpl=PRACTICE_TEMPLATE,
                        policy=None, branch='main', files=None) -> tuple[Path, Path]:
    """-> (engine, target) of one fixture target under `td` committed on `branch`, `files` a map of further
    target-relative paths to their text (PLAY-dOrderedCharter-1, -2, -4)."""
    eng, tgt = td / 'engine', td / 'target'
    eng.mkdir()
    (tgt / '.governance').mkdir(parents=True)
    (eng / 'practices.toml').write_text(table, encoding='utf-8')
    (eng / 'playbook.kit.toml').write_text(
        '[[placeholder]]\nkey = "ANSWER"\nclass = "defaulted"\ndefault = "x"\n\n'
        '[[block]]\nname = "cross-os"\n', encoding='utf-8')
    (eng / 'registry.toml').write_text('[[entry]]\nid = "roles"\n\n[[entry]]\nid = "lexicon"\n',
                                       encoding='utf-8')
    write_template(tgt, tpl, encoding='utf-8')
    (tgt / '.governance' / 'deploy.toml').write_text(
        f'kits = {kits}\n{tail}\n[answers]\n', encoding='utf-8')
    if policy is not None:
        (tgt / '.governance' / 'policy.toml').write_text(policy, encoding='utf-8')
    for rel, text in (files or {}).items():
        (tgt / rel).parent.mkdir(parents=True, exist_ok=True)
        (tgt / rel).write_text(text, encoding='utf-8')
    read_git(tgt, 'init', '-q', '-b', branch)
    read_git(tgt, 'add', '-A')
    read_git(tgt, '-c', 'user.name=fx', '-c', 'user.email=fx@example.invalid', '-c', 'commit.gpgsign=false',
             'commit', '-qm', 'fixture')
    return eng, tgt


def render_target(table=PRACTICE_TABLE, kits='["roles"]', tail='', tpl=PRACTICE_TEMPLATE, policy=None,
                  branch='main') -> tuple[str, list, str | None]:
    """-> (body, notes, refusal or None) of one fixture target committed on `branch`, the selftest's policy
    arms' one fixture (PLAY-dOrderedCharter-1, -2)."""
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        eng, tgt = write_render_target(Path(td), table, kits, tail, tpl, policy, branch)
        try:
            return (*render(eng, Path(td), tgt), None)
        except Refusal as e:
            return '', [], str(e)


def check_practice_arms(check_arm) -> None:
    """PLAY-dOrderedCharter-1: `render` over a target committed on `main`: each refused catalogue, the `kit`
    field, a `drop_blocks` member with and without its fence, and, where a policy kit answers, the three policy
    cases; where none does, those print `unarmed` and the no-policy-kit note is what is asserted."""
    for name, want, old, new in PRACTICE_REFUSALS:
        _b, _n, got = render_target(PRACTICE_TABLE.replace(old, new, 1))
        check_arm(got is not None and want in got, f'a catalogue with {name} refuses the render',
                  f'refused with {got!r}')
    body, notes, got = render_target()
    check_arm(got is None and '- [one] Rule one for x.' in body and '- [roles] Rule three.' in body,
              'the render expands the rows and resolves a token inside a line', f'refused {got!r}: {body!r}')
    body, _n, got = render_target(kits='["lexicon"]')
    check_arm(got is None and '[roles]' not in body and '- [one]' in body,
              'a row whose kit is not selected stays out', f'refused {got!r}: {body!r}')
    note = 'retired   drop_blocks cross-os — practice.cross-os leaves'
    for name, tpl in (('with its fence', PRACTICE_TEMPLATE + CROSS_OS_FENCE), ('with no fence', PRACTICE_TEMPLATE)):
        body, notes, got = render_target(tail='drop_blocks = ["cross-os"]', tpl=tpl)
        check_arm(got is None and '[cross-os]' not in body and 'the toolchain section' not in body
                  and any(n.startswith(note) for n in notes), f'a drop_blocks member {name} leaves the set',
                  f'refused {got!r}: {body!r} {notes!r}')
    older = f'<!-- governance-template: v{TEMPLATE_MAJOR}.4 -->\n\n- [one] Kept.\n{CROSS_OS_FENCE}'
    body, notes, got = render_target(tail='drop_blocks = ["cross-os"]', tpl=older)
    check_arm(got is None and '- [one] Kept.' in body and 'the toolchain section' not in body
              and not any(n.startswith(note) for n in notes), 'a template with no practices line renders as before',
              f'refused {got!r}: {notes!r}')
    for name, want, old, new in PORTABLE_REFUSALS:
        _b, _n, got = render_target(PORTABLE_TABLE.replace(old, new, 1))
        check_arm(got is not None and want in got, f'a catalogue with {name} refuses the render', f'refused with {got!r}')
    for name, tpl in (('with its fence', PRACTICE_TEMPLATE + CROSS_OS_FENCE), ('with no fence', PRACTICE_TEMPLATE)):
        body, notes, got = render_target(PORTABLE_TABLE, tail='drop_blocks = ["cross-os"]', tpl=tpl)
        check_arm(got is None and '- [portable] Rule two.' in body and 'the toolchain section' not in body
                  and PORTABLE_NOTE in notes, f'a drop_blocks member a row replaces, {name}, keeps its successor '
                  'and notes it', f'refused {got!r}: {body!r} {notes!r}')
    iu = load_units_module()
    import tempfile
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / 'practices.toml').write_text(PORTABLE_TABLE, encoding='utf-8')
        try:
            iu.resolve_active_practices(iu.read_practice_catalogue(Path(td) / 'practices.toml'), ['practice.cross-os'])
            got = None
        except iu.UnitRowError as e:
            got = str(e)
    check_arm(got is not None and 'practice.cross-os is replaced by practice.portable' in got,
              'a set naming a replaced tag refuses naming its successor', f'refused with {got!r}')
    was = os.environ.pop('GOV_DEFAULT_BRANCH', None)
    try:
        _b, notes, got = render_target()
        said = [n for n in notes if n.startswith('charter.practices — the foundation set')]
        try:
            resolve_kit_dir('policy', 'policy.py', Path(__file__).resolve().parent)
        except LookupError as exc:
            print(f'  unarmed: the unset key, a committed empty set and a repository on master need a policy '
                  f'kit, and {exc}')
            check_arm(got is None and len(said) == 1 and 'no policy kit' in said[0],
                      'with no policy kit the render takes the foundation set and says so', f'{got!r} {notes!r}')
            return
        check_arm(got is None and len(said) == 1 and 'a derived default' in said[0],
                  'an unset key takes the foundation set and says so', f'{got!r} {notes!r}')
        _b, _n, got = render_target(policy='charter.practices = []\n')
        check_arm(got is not None and 'charter.practices' in got and 'this set is never empty' in got,
                  'a committed empty set refuses naming the key and the reader', f'refused with {got!r}')
        _b, _n, got = render_target(branch='master')
        check_arm(got is not None and 'charter.practices' in got and 'names no commit' in got,
                  'a repository on master with no remote refuses naming the key', f'refused with {got!r}')
        _b, _n, got = render_target(PORTABLE_TABLE, policy='charter.practices = ["practice.cross-os"]\n')
        check_arm(got is not None and 'practice.cross-os is replaced by practice.portable' in got,
                  'a committed set naming a replaced tag refuses naming its successor', f'refused with {got!r}')
    finally:
        if was is not None:
            os.environ['GOV_DEFAULT_BRANCH'] = was


OVERRIDE_TEMPLATE = f'<!-- governance-template: v{TEMPLATE_MAJOR}.0 -->\n\n{ONE_LINE_OPEN}\n{{{{OVERRIDE_RULE}}}}\n{ONE_LINE_CLOSE}\n'


def check_override_arms(check_arm) -> None:
    """PLAY-dOrderedCharter-2 AC2: `render` over a target committed on `main` setting each `charter.override`
    value carries that value's sentence and no other, an unknown value refuses naming the key, an unset key
    renders `CHARTER_OVERRIDE_DEFAULT`'s sentence as the real reader's default, and with no policy kit the
    render takes the default and notes it. Where no policy kit answers, the value cases print `unarmed`."""
    import policy_value

    def check_sentence(body, value, what, detail):
        others = [s for v, s in OVERRIDE_SENTENCES.items() if v != value and s in body]
        check_arm(f'`{value}`: {OVERRIDE_SENTENCES[value]}' in body and not others, what, detail)

    check_arm(all(len(f'- `charter.override` is `{v}`: {s}'.encode('utf-8')) <= ONE_LINE_MAX
                  for v, s in OVERRIDE_SENTENCES.items()), 'every override line fits the one-line cap', '')
    def resolve_no_kit(*_a):
        raise LookupError('the arm hides the policy kit')

    held, policy_value.resolve_kit_dir = policy_value.resolve_kit_dir, resolve_no_kit
    try:
        body, notes, got = render_target(tpl=OVERRIDE_TEMPLATE, policy='charter.override = "absolute"\n')
    finally:
        policy_value.resolve_kit_dir = held
    check_sentence(body, CHARTER_OVERRIDE_DEFAULT, 'with no policy kit the render takes the default sentence',
                   f'refused {got!r}: {body!r}')
    check_arm(any(n == f'charter.override — {CHARTER_OVERRIDE_DEFAULT}: no policy kit in this install, so no value '
                       f'can be read' for n in notes), 'with no policy kit the render notes it', f'{notes!r}')
    try:
        resolve_kit_dir('policy', 'policy.py', Path(__file__).resolve().parent)
    except LookupError as exc:
        print(f'  unarmed: the three committed values, an unknown one and the unset default need a policy kit, '
              f'and {exc}')
        return
    was = os.environ.pop('GOV_DEFAULT_BRANCH', None)
    try:
        for value in OVERRIDE_SENTENCES:
            body, notes, got = render_target(tpl=OVERRIDE_TEMPLATE, policy=f'charter.override = "{value}"\n')
            check_sentence(body, value, f'a committed {value} renders its sentence and no other',
                           f'refused {got!r}: {body!r}')
        _b, _n, got = render_target(tpl=OVERRIDE_TEMPLATE, policy='charter.override = "nope"\n')
        check_arm(got is not None and got.startswith('charter.override: '), 'a committed unknown value refuses '
                  'naming the key', f'refused with {got!r}')
        body, notes, got = render_target(tpl=OVERRIDE_TEMPLATE)
        check_sentence(body, CHARTER_OVERRIDE_DEFAULT, 'an unset key renders CHARTER_OVERRIDE_DEFAULT, the real '
                       "reader's default", f'refused {got!r}: {body!r}')
        check_arm(any(n.startswith(f'charter.override — {CHARTER_OVERRIDE_DEFAULT}: ') and '· default ·' in n
                      for n in notes), 'an unset key notes its source', f'{notes!r}')
    finally:
        if was is not None:
            os.environ['GOV_DEFAULT_BRANCH'] = was


MAP_TEMPLATE = f'<!-- governance-template: v{TEMPLATE_MAJOR}.0 -->\n\n{{{{INSTRUCTION_MAP}}}}\n'


def build_map_rows(*rows) -> str:
    """`[[document]]` rows of `(path, level, hold or None)`, the map arms' registry."""
    return ''.join(f'[[document]]\ntag = "doc.fx{n}"\npath = "{p}"\nlevel = {lv}\ndirection = "A fixture row"\n'
                   f'source = "{p}"\n' + (f'hold = "{h}"\n' if h else '') + '\n' for n, (p, lv, h) in enumerate(rows))


def check_map_arms(check_arm) -> None:
    """PLAY-dOrderedCharter-4 AC1, AC2: `instruction_units.run_map`, the `map` verb, over a two-row registry
    beside the charter's map section rendered from it; a level line planted past MAP_LINE_BYTES, cut; and
    held rows planted past MAP_CAP_BYTES, refused whole. The registry is laid out by derive_kit_rel.
    KICK-dKeptSession-3 AC5, AC8: the map's last line is the policy kit's `preset --diff --line` run in the
    target, which commits no policy file, the charter section carrying the same line; and with
    MAP_PRESET_SECONDS set past reach the map still exits 0, its last line the unread one, stderr naming the
    bound. Where no policy kit answers, those two print `unarmed`."""
    import contextlib
    import io
    import tempfile
    iu = load_units_module()
    reg = iu.derive_kit_rel(iu.DOCUMENTS)
    two = build_map_rows(('AGENTS.md', 0, None), ('agents/a.md', 5, None)).replace('doc.fx0', 'doc.charter')
    was = os.environ.pop('GOV_DEFAULT_BRANCH', None)
    try:
        with tempfile.TemporaryDirectory() as td:
            eng, tgt = write_render_target(Path(td), tpl=MAP_TEMPLATE, files={reg: two})
            lines, rc = iu.run_map(tgt)
            try:
                body, _n = render(eng, Path(td), tgt)
            except Refusal as e:
                body = f'refused: {e}'
            try:
                kit = resolve_kit_dir('policy', 'policy.py', Path(__file__).resolve().parent)
            except LookupError as exc:
                kit, verb = None, f'unarmed: {exc}'
            else:
                verb = subprocess.run([sys.executable, str(kit / 'policy.py'), 'preset', '--diff', '--line'], cwd=str(tgt),
                                      capture_output=True, text=True, encoding='utf-8', errors='replace',
                                      env={k: v for k, v in os.environ.items() if not k.startswith('GIT_')}).stdout.strip()
            err = io.StringIO()
            held, iu.MAP_PRESET_SECONDS = iu.MAP_PRESET_SECONDS, 0.001
            try:
                with contextlib.redirect_stderr(err):
                    slow, slow_rc = iu.run_map(tgt)
            finally:
                iu.MAP_PRESET_SECONDS = held
    finally:
        if was is not None:
            os.environ['GOV_DEFAULT_BRANCH'] = was
    said = f'exit {rc}: {lines!r} · charter {body!r}'
    section = [ln[2:] for ln in body.splitlines() if ln.startswith('- ')]
    check_arm(rc == 0 and len(lines) == len(iu.LEVELS) + 3 and lines[0].startswith('[AGENTS.md · Level 0 · ')
              and lines[-1] == '[/AGENTS.md]' and lines[1:-1] == section,
              'the map verb prints the charter section\'s lines in the charter\'s envelope', said)
    preset = 'preset — standard (the default) · 0 key(s) differ: policy.py preset --diff'
    if kit is None:
        print(f'  unarmed: the map\'s preset line and its bound need a policy kit, and {verb}')
    else:
        check_arm(lines[-2:-1] == [preset] and verb == preset and f'- {preset}' in body.splitlines(),
                  'the map\'s last line is the policy kit\'s preset --diff --line, and the charter carries it',
                  f'{said} · verb {verb!r}')
        check_arm(slow_rc == 0 and slow[-2:-1] == [f'preset — {iu.PRESET_LINE_UNREAD}']
                  and 'instruction-map: preset — unread · ' in err.getvalue() and 'within 0.001s' in err.getvalue(),
                  'a preset read past MAP_PRESET_SECONDS costs the line, never the map, and says the bound',
                  f'exit {slow_rc}: {slow!r} · stderr {err.getvalue()!r}')
    long = [(f'runbooks/a-long-runbook-document-number-{n}.md', 4, None) for n in range(6)]
    many = [(f'guides/a-long-held-guide-document-number-{n}.md', 3, f'PLAY-fxHeld-{n} F1') for n in range(9)]
    for rows, what in ((long, 'cut'), (long + many, 'over')):
        with tempfile.TemporaryDirectory() as td:
            _e, tgt = write_render_target(Path(td), files={reg: build_map_rows(('AGENTS.md', 0, None), *rows)
                                                         .replace('doc.fx0', 'doc.charter')})
            lines, rc = iu.run_map(tgt)
        said = f'exit {rc}: {lines!r}'
        if what == 'cut':
            l4 = [ln for ln in lines if ln.startswith('level 4 ')]
            check_arm(rc == 0 and len(l4) == 1 and re.search(r' … \(\+\d+\)$', l4[0]) is not None
                      and len(l4[0].encode('utf-8')) <= iu.MAP_LINE_BYTES,
                      'a level line past MAP_LINE_BYTES is cut, its dropped documents counted', said)
        else:
            check_arm(rc == 2 and len(lines) == 1 and re.fullmatch(r'instruction-map: \d+ over MAP_CAP_BYTES', lines[0])
                      is not None, 'a map past MAP_CAP_BYTES refuses with one line and no map', said)
    for files, want, what in (({reg: build_map_rows(('agents/a.md', 5, None))}, 'holds no doc.charter row',
                               'a registry with no doc.charter row'), ({}, 'does not read', 'no registry')):
        with tempfile.TemporaryDirectory() as td:
            _e, tgt = write_render_target(Path(td), files=files)
            lines, rc = iu.run_map(tgt)
        check_arm(rc == 2 and len(lines) == 1 and lines[0].startswith('instruction-map: ') and want in lines[0],
                  f'{what} refuses the map at exit 2 with one line', f'exit {rc}: {lines!r}')


PRESET_TEMPLATE = (f'<!-- governance-template: v{TEMPLATE_MAJOR}.0 -->\n\n<!-- kit:policy -->\n'
                   f'## Policy preset — the posture and its exceptions\n\n{ONE_LINE_OPEN}\n{{{{PRESET_SECTION}}}}\n'
                   f'{ONE_LINE_CLOSE}\n\n<!-- /kit:policy -->\n')
PRESET_STRICT = 'preset = "strict"\n\n[hooks]\nbypass = "allowed"\n'


def check_preset_arms(check_arm) -> None:
    """KICK-dKeptSession-3 AC3, AC4: a target committed on `main` with no remote, selecting `roles` and
    `policy`, its template carrying the preset section and its policy file naming `strict` with one override.
    `render` over a fixture engine whose registry holds a `policy` entry and whose descriptor the
    `PRESET_SECTION` row carries the heading and the two lines inside `kit:policy`, the policy kit the one
    `policy_value.resolve_kit_dir` finds; then, the charter written by `main` and a second override committed,
    `--check` reds the charter and, re-written, is green listing both keys. Where no policy kit answers, the
    arms print `unarmed`."""
    import contextlib
    import io
    import tempfile
    try:
        resolve_kit_dir('policy', 'policy.py', Path(__file__).resolve().parent)
    except LookupError as exc:
        print(f'  unarmed: the charter\'s preset section needs a policy kit, and {exc}')
        return
    lines = ['- preset — strict', '- `hooks.bypass` — allowed (strict: refused)']
    second = '- `leases.expiry-hours` — 12 (strict: 24)'
    was = os.environ.pop('GOV_DEFAULT_BRANCH', None)
    try:
        with tempfile.TemporaryDirectory() as td:
            eng, tgt = write_render_target(Path(td), kits='["roles", "policy"]', tpl=PRESET_TEMPLATE, policy=PRESET_STRICT)
            with open(eng / 'playbook.kit.toml', 'a', encoding='utf-8') as f:
                f.write('\n[[placeholder]]\nkey = "PRESET_SECTION"\nclass = "derived"\nprobe = "preset_section"\n'
                        'kit = "policy"\n')
            with open(eng / 'registry.toml', 'a', encoding='utf-8') as f:
                f.write('\n[[entry]]\nid = "policy"\n')
            try:
                body, _n = render(eng, Path(td), tgt)
            except Refusal as e:
                body = f'refused: {e}'
            fenced = body.partition('## Policy preset — the posture and its exceptions')[2]
            check_arm(all(ln in fenced.splitlines() for ln in lines) and second not in body,
                      'a kept policy fence carries the preset section\'s heading and the verb\'s lines', f'{body!r}')
            runs = []
            for argv in (['--target', str(tgt)], None, ['--target', str(tgt), '--check'],
                         ['--target', str(tgt)], ['--target', str(tgt), '--check']):
                if argv is None:   # the second override, committed on main: the landed revision moves
                    (tgt / '.governance' / 'policy.toml').write_text(PRESET_STRICT + '\n[leases]\nexpiry-hours = 12\n',
                                                                     encoding='utf-8')
                    read_git(tgt, 'add', '-A', '--', '.governance/policy.toml')
                    read_git(tgt, '-c', 'user.name=fx', '-c', 'user.email=fx@example.invalid', '-c',
                             'commit.gpgsign=false', 'commit', '-qm', 'a second override')
                    continue
                out, err = io.StringIO(), io.StringIO()
                with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                    rc = main(argv)
                runs.append((rc, out.getvalue() + err.getvalue()))
            charter = (tgt / 'AGENTS.md').read_text(encoding='utf-8') if (tgt / 'AGENTS.md').is_file() else ''
    finally:
        if was is not None:
            os.environ['GOV_DEFAULT_BRANCH'] = was
    (w1, _s1), (c1, s1), (w2, _s2), (c2, s2) = runs
    check_arm(w1 == 0 and c1 != 0 and 'DRIFT' in s1 and 'charter' in s1,
              'a committed override the written charter does not show reds --check naming the charter',
              f'write {w1}, check {c1}: {s1!r}')
    check_arm(w2 == 0 and c2 == 0 and all(ln in charter.splitlines() for ln in (*lines, second)),
              'the charter re-written lists both keys and --check is green', f'write {w2}, check {c2}: {s2!r} · {charter!r}')


def write_memory_fixture(td: Path, policy=None) -> tuple:
    """-> (memory_index, target, home, memory dir) of PLAY-dOrderedCharter-14's fixture: a target committed on
    `main`, and under a scratch home an index of 9000 bytes linking three entries, two of them `type: feedback`
    (the second under `metadata:`, carrying `promoted-to:`) and one `type: project`."""
    import memory_index as mi
    _e, tgt = write_render_target(td, policy=policy)
    home = td / 'home'
    d = mi.derive_index_dir(tgt, home)
    d.mkdir(parents=True)
    entries = {'fx-rule': 'name: fx-rule\ndescription: "MUST keep the fixture rule"\ntype: feedback\n',
               'fx-done': 'name: fx-done\ndescription: a promoted rule\nmetadata:\n  type: feedback\npromoted-to: repo.done\n',
               'fx-fact': 'name: fx-fact\ndescription: a project fact\ntype: project\n'}
    for name, head in entries.items():
        (d / f'{name}.md').write_text(f'---\n{head}---\nbody\n', encoding='utf-8', newline='')
    links = ''.join(f'- [{n}]({n}.md) — an entry\n' for n in entries)
    (d / 'MEMORY.md').write_text(links + 'x' * (9000 - len(links.encode('utf-8')) - 1) + '\n', encoding='utf-8', newline='')
    return mi, tgt, home, d


def check_memory_arms(check_arm) -> None:
    """PLAY-dOrderedCharter-14 AC2, AC3, AC6, AC7: `memory_index` over write_memory_fixture's index: the measure
    over and within its budget, and a committed budget the policy row refuses; the directives, a link planted
    outside the memory directory skipped and named; a promotion through a stub that refuses and one that
    succeeds; and four refused inputs that call no command. Where no policy kit answers, the budget arms
    print `unarmed`."""
    import tempfile
    was = os.environ.pop('GOV_DEFAULT_BRANCH', None)
    try:
        try:
            resolve_kit_dir('policy', 'policy.py', Path(__file__).resolve().parent)
            armed = True
        except LookupError as exc:
            print(f'  unarmed: the memory measure reads its budget through a policy kit, and {exc}')
            armed = False
        with tempfile.TemporaryDirectory() as td:
            mi, tgt, home, d = write_memory_fixture(Path(td))
            if armed:
                line = mi.render_memory_line(mi.measure_index(tgt, home))
                check_arm('9000 B over its 8000 B budget' in line and '1 standing directives unpromoted' in line
                          and len(line.encode('utf-8')) <= mi.LINE_MAX,
                          'the measure counts the one unpromoted feedback entry against the 8000 B default', line)
                (d / 'MEMORY.md').write_bytes((d / 'MEMORY.md').read_bytes()[:3999] + b'\n')
                line = mi.render_memory_line(mi.measure_index(tgt, home))
                check_arm('4000 B within its 8000 B budget' in line, 'an index cut to 4000 B reads within its budget',
                          line)
            lines, rc = mi.run_directives(tgt, home)
            check_arm(rc == 0 and lines[:-1] == ['fx-rule — MUST keep the fixture rule'],
                      'directives prints the one unpromoted feedback entry, its name then its description',
                      f'exit {rc}: {lines!r}')
            (d.parent / 'outside.md').write_text('---\nname: outside\ntype: feedback\n---\n', encoding='utf-8')
            with open(d / 'MEMORY.md', 'a', encoding='utf-8', newline='') as fh:
                fh.write('- [outside](../outside.md) — planted\n')
            lines, rc = mi.run_directives(tgt, home)
            check_arm(rc == 0 and lines[:-1] == ['fx-rule — MUST keep the fixture rule']
                      and '1 links outside the memory directory skipped: ../outside.md' in lines[-1],
                      'a link outside the memory directory is skipped and named in the count line',
                      f'exit {rc}: {lines!r}')
            log = Path(td) / 'calls.log'
            stubs = {}
            for rc_want, said in ((1, 'instructions-edit: refused · a stub refusal'), (0, 'instructions-edit: wrote')):
                stubs[rc_want] = Path(td) / f'stub{rc_want}.py'
                stubs[rc_want].write_text(f'import sys\nopen({str(log)!r}, "a", encoding="utf-8").write(" ".join(sys.argv[1:]) + "\\n")\n'
                                          f'print({said!r})\nsys.exit({rc_want})\n', encoding='utf-8')
            for level, tag, name, what in (('1', 'repo.fixture-rule', 'fx-rule', '--level 1'),
                                           ('9', 'repo.fixture-rule', 'fx-rule', '--level 9'),
                                           ('3', 'repo.fixture-rule', 'fx-none', "'fx-none'"),
                                           ('3', 'practice.repo.x', 'fx-rule', 'practice.repo.x')):
                lines, rc = mi.run_promote(tgt, name, level, tag, home, command=stubs[0])
                check_arm(rc == 2 and what in lines[0] and not log.exists(),
                          f'promote refuses {what} at exit 2 and calls no command', f'exit {rc}: {lines!r}')
            entry = d / 'fx-rule.md'
            before = entry.read_bytes()
            lines, rc = mi.run_promote(tgt, 'fx-rule', '3', 'repo.fixture-rule', home, command=stubs[1])
            check_arm(rc == 1 and 'tag = "repo.fixture-rule"' in lines and 'type = "directive"' in lines
                      and 'instructions-edit: refused · a stub refusal' in lines and entry.read_bytes() == before
                      and '--promoted-from auto-memory fx-rule' in log.read_text(encoding='utf-8'),
                      'a refused promotion prints the row and the refusal, exits 1 and leaves the entry\'s bytes',
                      f'exit {rc}: {lines!r}')
            lines, rc = mi.run_promote(tgt, 'fx-rule', '3', 'repo.fixture-rule', home, command=stubs[0])
            text = entry.read_text(encoding='utf-8')
            check_arm(rc == 0 and text.count('promoted-to: repo.fixture-rule\n') == 1
                      and not mi.scan_directives(tgt, home)['directives'],
                      'a promotion the command takes marks the entry once and the scan no longer counts it',
                      f'exit {rc}: {lines!r} · {text!r}')
        if armed:
            with tempfile.TemporaryDirectory() as td:
                mi, tgt, home, _d = write_memory_fixture(Path(td), policy='memory.load-budget = "9k"\n')
                line = mi.render_memory_line(mi.measure_index(tgt, home))
            check_arm(line.startswith('memory — skipped: ') and 'memory.load-budget' in line,
                      'a committed budget the row refuses is one skipped: line, compared against nothing', line)
    finally:
        if was is not None:
            os.environ['GOV_DEFAULT_BRANCH'] = was


REFERENCE_FX_ROWS = '''def read_fx_rows(root):
    return {"fx.a": {"summary": "A", "usage": "run {prefix}/a"}, "fx.b": {"summary": "B"}}


def read_fx_empty(root):
    return {}


def read_policy_reference_rows(root):
    return {"k.one": {"summary": "one", "usage": "set it"}, "k.two": {"summary": "two"},
            "k.three": {"summary": "three", "usage": "u"}}
'''


def check_reference_arms(check_arm) -> None:
    """PLAY-dOrderedCharter-37 AC1, AC2, AC4, AC9: the reference render over a fixture declaration, fingerprints
    handed in: a row with no usage, an orphan page and an empty population each refuse, writing no page; a
    policy-shaped page lists its unsummarised row and links a key another page anchors; its check reds a page
    edited after the render."""
    import contextlib
    import io
    import tempfile
    fps = {'fx:fx.a': ('aaaaaaaa', []), 'pol:k.one': ('11111111', []),
           'pol:k.three': ('33333333', ['help/other.md'])}
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        eng = root / 'eng'
        eng.mkdir()
        (root / load_units_module().derive_kit_prefix() / 'fx').mkdir(parents=True)
        (root / load_units_module().derive_kit_prefix() / 'fx' / 'rows.py').write_text(REFERENCE_FX_ROWS, encoding='utf-8')

        def run_reference(readers: list[tuple[str, str]], check: bool = False) -> tuple[int | None, str]:
            (eng / REFERENCES_TABLE).write_text(''.join(
                f'[[reference]]\nregistry = "doc.reference.{fn}"\nreader = "{{prefix}}/fx/rows.py:{fn}"\npage = "{page}"\n\n'
                for fn, page in readers), encoding='utf-8')
            try:
                with contextlib.redirect_stdout(io.StringIO()):
                    return render_reference_pages(eng, root, check, fps), ''
            except Refusal as e:
                return None, str(e)
        rc, why = run_reference([('read_fx_rows', 'help/reference/fx.md')])
        check_arm(rc is None and 'row fx.b: no usage' in why and not (root / 'help/reference/fx.md').exists(),
                  'a reference row with no usage refuses the render, naming the registry and the row, and writes no page',
                  f'rc {rc}, refusal {why!r}')
        (root / REFERENCE_DIR).mkdir(parents=True)
        (root / REFERENCE_DIR / 'orphan.md').write_text('x\n', encoding='utf-8')
        rc, why = run_reference([('read_policy_reference_rows', 'help/reference/policy.md')], check=True)
        check_arm(rc is None and 'help/reference/orphan.md' in why and 'no [[reference]] row' in why,
                  'a page under help/reference/ that no row declares refuses the check, naming it', f'rc {rc}, refusal {why!r}')
        (root / REFERENCE_DIR / 'orphan.md').unlink()
        rc, why = run_reference([('read_fx_empty', 'help/reference/empty.md')])
        check_arm(rc is None and 'empty population' in why and 'doc.reference.read_fx_empty' in why,
                  'a declared registry with no rows refuses, naming the registry', f'rc {rc}, refusal {why!r}')
        rc, why = run_reference([('read_policy_reference_rows', 'help/reference/policy.md')])
        page = (root / 'help/reference/policy.md').read_text(encoding='utf-8') if rc == 0 else ''
        check_arm(rc == 0 and f'## {UNSUMMARISED_HEADING} (1)\n- `k.two`' in page
                  and '<!-- usage: pol:k.one 11111111 -->' in page and 'pol:k.three' not in page
                  and 'Documented on [help/other.md](../other.md).' in page and '```text\nset it\n```' in page,
                  'the policy page lists its unsummarised row, anchors a summarised one and links one another page anchors',
                  f'rc {rc}, refusal {why!r}, page {page!r}')
        clean, _ = run_reference([('read_policy_reference_rows', 'help/reference/policy.md')], check=True)
        (root / 'help/reference/policy.md').write_text(page.replace('one', 'uno', 1), encoding='utf-8')
        drift, _ = run_reference([('read_policy_reference_rows', 'help/reference/policy.md')], check=True)
        check_arm(clean == 0 and drift == 1, 'the reference check passes its own render and reds an edited page',
                  f'clean {clean}, edited {drift}')


def check_schema_path_arms(check_arm) -> None:
    """A kinds register's `schema` value is the adopter's own text (DEPL-dShippedRelease-24, the closing review's round 1).
    One that leaves the tree, absolute, by `..` or through a link, refuses the report by name, whether a file stands there
    or not, and no value of that file is in the refusal. The schema reader refuses it when it is asked alone. One whose
    `..` stays inside the tree is read."""
    import tempfile
    from unittest import mock
    iu = load_units_module()
    import overlay_rows
    from overlay import OverlayRefused
    with tempfile.TemporaryDirectory() as td:
        root, outside = Path(td).resolve() / 'tree', Path(td).resolve() / 'outside.toml'
        outside.write_text('[kind]\nname = "fx"\nowner-seat = "HELD-OUTSIDE"\n', encoding='utf-8')
        kinds = iu.derive_kit_file(root, 'kinds.toml')
        kinds.parent.mkdir(parents=True)
        (kinds.parent / 'namespaces.toml').write_text('[[namespace]]\nns = "fx"\nowner = "fixture"\n', encoding='utf-8')
        (root / 'own.toml').write_text('[kind]\nname = "fx"\nowner-seat = 1\n', encoding='utf-8')
        subprocess.run(['git', 'init', '-q', '--template=', str(root)], check=True, capture_output=True, timeout=60)

        def read_report(value: str) -> tuple:
            """The report's kinds with `value` as the schema -> (their names, or None with the refusal)."""
            kinds.write_text(f'[[kind]]\ntag = "kind.fx"\nschema = {json.dumps(value)}\n', encoding='utf-8')
            try:
                return [k.kind for k in read_tree_rows(root).kinds], ''
            except Refusal as e:
                return None, str(e)
        values = [outside.as_posix(), '../outside.toml', 'fx/../../outside.toml', '..\\outside.toml', '../absent.toml']
        try:
            (root / 'link.toml').symlink_to(outside)
            values.append('link.toml')
        except OSError as e:
            print(f'  arm SKIP a schema path through a link out of the tree: this account makes no link here ({e})')
        for value in values:
            got, why = read_report(value)
            check_arm(got is None and f'kind fx · schema {value!r} leaves the repository' in why and 'HELD-OUTSIDE' not in why,
                      f'the schema path {value!r} leaves the tree and refuses the report by name, nothing of it read',
                      f'kinds {got}, refusal {why!r}')
            try:
                said = str(overlay_rows.read_kind_schema(root, 'fx'))
            except OverlayRefused as e:
                said = str(e)
            check_arm(f'schema {value!r} leaves the repository' in said and 'HELD-OUTSIDE' not in said,
                      f'the schema reader alone refuses the path {value!r} by name', said)
        for value in ('//host.invalid/share/x.toml', '\\\\host.invalid\\share\\x.toml', '../outside.toml'):
            with mock.patch.object(Path, 'resolve', side_effect=OSError('the path was opened')):
                try:
                    said = str(overlay_rows.check_schema_path(root, value, 'fx'))
                except (OverlayRefused, OSError) as e:
                    said = str(e)
            check_arm(f'schema {value!r} leaves the repository' in said,
                      f'the path {value!r} is refused by its text, so no share it names is reached', said)
        got, why = read_report('fx/../own.toml')
        check_arm(got == ['fx'], 'a schema path whose `..` stays inside the tree is read', f'kinds {got}, refusal {why!r}')


FIXTURE_JOBS_MAX = 8


def run_fixture_children(commands):
    """One child per command, started in list order under a bounded worker count. Returns
    {tuple(command): future}, in list order; each future holds its own child's result."""
    keys = [tuple(command) for command in commands]
    for key in keys:
        if keys.count(key) > 1:  # two equal keys would start one child for two arms
            raise ValueError(f'run_fixture_children: one command listed twice: {list(key)!r}')
    pool = concurrent.futures.ThreadPoolExecutor(max_workers=min(FIXTURE_JOBS_MAX, os.cpu_count() or 1))
    children = {key: pool.submit(subprocess.run, list(key), capture_output=True, text=True, encoding='utf-8',
                                 errors='replace', stdin=subprocess.DEVNULL, timeout=600) for key in keys}
    pool.shutdown(wait=False)
    return children


def run_selftest() -> int:
    import tempfile
    passed, failed = 0, 0

    def arm(name: str, kits: str, variances: str, want: str | None, in_body: str = ''):
        nonlocal passed, failed
        with tempfile.TemporaryDirectory() as td:
            eng, tgt = _write_fixture(Path(td), kits, variances)
            try:
                body, _ = render(eng, Path(td), tgt)
                got = None
            except Refusal as e:
                body, got = '', str(e)
        if want is None:
            ok = got is None and in_body in body
            detail = f'refused: {got}' if got else f'body lacks {in_body!r}'
        else:
            ok = got is not None and want in got
            detail = 'no refusal at all' if got is None else f'refused with: {got}'
        if ok:
            passed += 1
        else:
            failed += 1
            print(f'  arm FAIL {name} — {detail}')
    # One kit id per line: a comma-joined run of quoted kit names reads to the carried-prefix ban as
    # a path assembled from quoted segments, the registry's own rule (TOOL-aRepatriatedFork-28).
    two_kits = ["codebase-map",
                "lexicon"]
    ok_kits, ok_var = json.dumps(two_kits), '"plain"'

    # H2 — the `kits` array is graded against the registry, in both failing directions.
    arm('a green render survives its own fixture', ok_kits, ok_var, None,
        in_body='the codebase-map ruleset')
    arm('a misspelled kit id is a refusal, not a silently dropped section',
        json.dumps(["codebasemap", two_kits[1]]), ok_var, 'not a registry entry id')
    arm('the misspelling does NOT reach the render', '["codebasemap"]', ok_var, 'codebasemap')
    arm('an empty kits array is a refusal, not a charter with every block dropped',
        '[]', ok_var, 'declares no `kits`')

    # PLAY-dOrderedCharter-31 S10: a kit id a `[[retired]]` row names, read through the shared succession reader,
    # is its successor in `read_kits` and in `read_drive_rows`; with the row taken out each refuses naming the id.
    for with_row in (True, False):
        with tempfile.TemporaryDirectory() as td:
            eng = Path(td) / 'engine'
            eng.mkdir()
            (eng / 'playbook.kit.toml').write_text(DESC_FIXTURE, encoding='utf-8')
            (eng / 'registry.toml').write_text(
                '[[entry]]\nid = "codebase-map"\ndescriptor = "{prefix}/x/codebase-map.kit.toml"\n\n'
                + ('[[retired]]\nid = "old-kit"\nsuccessor = "codebase-map"\nsurfaces = []\n' if with_row else ''),
                encoding='utf-8')
            (eng / 'codebase-map.kit.toml').write_text(
                '[[drive]]\nstage = "start"\nrole = "main"\nwhen = "w"\ncommand = "c"\n', encoding='utf-8')
            _d, _b, rk_entries, rk_retired = load_declarations(*resolve_declaration_paths(eng, Path(td)))
            rk_got = []
            for rk_read in (lambda: sorted(read_kits(eng / 'deploy.toml', {'kits': ['old-kit']}, rk_entries, rk_retired)),
                         lambda: sorted({r['kit'] for r in read_drive_rows(eng, ['old-kit'])})):
                try:
                    rk_got.append(rk_read())
                except Refusal as e:
                    rk_got.append(str(e))
        if with_row:
            rk_ok = rk_got == [['codebase-map'], ['codebase-map']]
            rk_what = 'a retired kit id reads as its successor in read_kits and read_drive_rows'
        else:
            rk_ok = all(isinstance(g, str) and 'old-kit' in g for g in rk_got)
            rk_what = 'with no [[retired]] row read_kits and read_drive_rows refuse naming the id'
        if rk_ok:
            passed += 1
        else:
            failed += 1
            print(f'  arm FAIL {rk_what} — got {rk_got!r}')

    # DEPL-dShippedRelease-21 S5: a registry row marked `installable = false` is refused in a `kits` member and in
    # a kit fence, each naming the id; the same row without the mark is an ordinary entry in both.
    for ni_mark in (True, False):
        with tempfile.TemporaryDirectory() as td:
            eng = Path(td)
            (eng / 'playbook.kit.toml').write_text(DESC_FIXTURE, encoding='utf-8')
            (eng / 'registry.toml').write_text('[[entry]]\nid = "lib"\n' + ('installable = false\n' if ni_mark else ''),
                                               encoding='utf-8')
            _d, _b, ni_entries, _r = load_declarations(*resolve_declaration_paths(eng, eng))
        ni_got = []
        for ni_read in (lambda: read_kits(eng / 'deploy.toml', {'kits': ['lib']}, ni_entries, []),
                        lambda: check_fences('<!-- kit:lib -->\nx\n<!-- /kit:lib -->\n', ni_entries, set())):
            try:
                ni_got.append(ni_read())
            except Refusal as e:
                ni_got.append(str(e))
        if (all(isinstance(g, str) and '`' in g and 'lib' in g and 'installable = false' in g for g in ni_got) if ni_mark
                else ni_got == [{'lib'}, [('kit', 'lib')]]):
            passed += 1
        else:
            failed += 1
            print(f'  arm FAIL a not-installable id in `kits` and in a kit fence, marked {ni_mark} — got {ni_got!r}')

    # M2 — substitution into a table row is escaped, and a newline in a cell is refused.
    arm('a pipe in a table-cell answer is escaped, so the row keeps its cells',
        ok_kits, '"a | pipe"', None, in_body=r'| `a` | a \| pipe |')
    arm('a backtick in a table-cell answer survives as its own code span',
        ok_kits, '"remote `origin`"', None, in_body='| `a` | remote `origin` |')
    arm('a newline in a table-cell answer is a refusal',
        ok_kits, '"""two\nlines"""', 'carries a newline')

    # The escape is per OCCURRENCE: prose must not gain a backslash.
    with tempfile.TemporaryDirectory() as td:
        eng, tgt = _write_fixture(Path(td), ok_kits, '"a | pipe"')
        write_template(tgt, 'prose {{VARIANCES_A}} here\n', encoding='utf-8')
        body, _ = render(eng, Path(td), tgt)
        if body.strip() == 'prose a | pipe here':
            passed += 1
        else:
            failed += 1
            print(f'  arm FAIL a pipe in PROSE is left alone — got {body.strip()!r}')

    # DEPL-aHalvedInstall-3 rev-3 (closing review M7). THE WRITE MODE IS `update`'s REGENERATE (on
    # unless GOVKIT_RERENDER=0 is exported), so it
    # must be idempotent over an adopted charter and must REPLACE the region on a changed body. A
    # regression to append, or to a no-op, would roll this kit back at every adopter again.
    with tempfile.TemporaryDirectory() as td:
        eng, tgt = _write_fixture(Path(td), ok_kits, ok_var)
        body, _ = render(eng, Path(td), tgt)
        ch = tgt / 'ADOPTED.md'
        ch.write_text('# authored head\n\nkept prose\n', encoding='utf-8')
        write_region(ch, body)
        once = ch.read_bytes()
        write_region(ch, body)
        twice = ch.read_bytes()
        write_region(ch, body + 'a changed line\n')
        changed = ch.read_text(encoding='utf-8')
        ok = (once == twice and b'kept prose' in twice and 'a changed line' in changed
              and changed.count(body.strip().splitlines()[0]) == 1 and 'kept prose' in changed)
        if ok:
            passed += 1
        else:
            failed += 1
            print(f'  arm FAIL the write mode re-run is idempotent and replaces its region — '
                  f'same={once == twice} changed={changed!r}')

    # DEPL-aRepatriatedFork-1. Each case is a whole fixture: a descriptor, a template and the
    # deploy.toml tail below `kits`, so an arm states exactly the input it is about.
    def arm_fixture(name: str, desc: str, tpl: str, deploy: str, want: str | None = None,
             in_body: str = '', in_notes: str = ''):
        nonlocal passed, failed
        with tempfile.TemporaryDirectory() as td:
            eng, tgt = Path(td) / 'engine', Path(td) / 'target'
            eng.mkdir()
            (tgt / '.governance').mkdir(parents=True)
            (eng / 'playbook.kit.toml').write_text(desc, encoding='utf-8')
            (eng / 'registry.toml').write_text(REG_FIXTURE, encoding='utf-8')
            write_template(tgt, tpl, encoding='utf-8')
            (tgt / '.governance' / 'deploy.toml').write_text(
                'kits = ["lexicon"]\n\n' + deploy, encoding='utf-8')
            try:
                body, notes = render(eng, Path(td), tgt)
                got = None
            except Refusal as e:
                body, notes, got = '', [], str(e)
        if want is None:
            ok = got is None and in_body in body and any(in_notes in n for n in notes)
            detail = f'refused: {got}' if got else f'body {body!r} notes {notes!r}'
        else:
            ok = got is not None and want in got
            detail = 'no refusal at all' if got is None else f'refused with: {got}'
        if ok:
            passed += 1
        else:
            failed += 1
            print(f'  arm FAIL {name} — {detail}')

    probe_desc = ('[[placeholder]]\nkey = "MEMORY_ROOT"\nclass = "derived"\n'
                  'probe = "memory_root"\n')
    # S1 / AC1 — an answer outranks a probe that DOES answer. The fixture has no .memory-tree.conf,
    # so the probe derives `memory`; the answer says `records`, and the answer must win.
    arm_fixture('an answer outranks a derived probe that answers too', probe_desc,
         'root {{MEMORY_ROOT}}\n',
         '[answers]\nmemory_root = "records"\n',
         in_body='root records', in_notes='(probe would derive memory)')
    # F2 — an answer equal to the probe is a note, never a refusal.
    arm_fixture('an answer equal to its probe is noted as redundant', probe_desc,
         'root {{MEMORY_ROOT}}\n',
         '[answers]\nmemory_root = "memory"\n',
         in_body='root memory', in_notes='redundant: the probe derives the same value')
    # S5 — [charter] outranks [answers], for a derived key too (F3).
    arm_fixture('a [charter] value outranks an [answers] value', probe_desc,
         'root {{MEMORY_ROOT}}\n',
         '[charter]\nmemory_root = "ledger"\n\n'
         '[answers]\nmemory_root = "records"\n',
         in_body='root ledger', in_notes='answered  MEMORY_ROOT = ledger')

    # AC9 — the mandated trailer, which [answers] cannot carry, rides [charter] byte-exact.
    trailer_desc = '[[placeholder]]\nkey = "COMMIT_TRAILER"\nclass = "asked"\n'
    trailer = 'Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>'
    arm_fixture('[charter] carries the commit trailer byte-exact', trailer_desc,
         'end with `{{COMMIT_TRAILER}}`\n',
         f'[charter]\ncommit_trailer = "{trailer}"\n\n[answers]\n',
         in_body=f'end with `{trailer}`', in_notes='answered  COMMIT_TRAILER')

    # AC10 — four hostile [charter] shapes, each refused naming the key.
    ans = '\n\n[answers]\n'
    arm_fixture('a [charter] value carrying the {{ opener is refused', trailer_desc,
         '{{COMMIT_TRAILER}}\n', '[charter]\ncommit_trailer = "a {{MACHINE_A}} b"' + ans,
         want='[charter] commit_trailer carries `{{`')
    arm_fixture('a [charter] value carrying a region marker is refused', trailer_desc,
         '{{COMMIT_TRAILER}}\n', '[charter]\ncommit_trailer = "x <!-- /gov:playbook --> y"' + ans,
         want='[charter] commit_trailer carries a gov:playbook region marker')
    arm_fixture('a [charter] value carrying a control byte is refused', trailer_desc,
         '{{COMMIT_TRAILER}}\n', '[charter]\ncommit_trailer = "a\\u001bb"' + ans,
         want='[charter] commit_trailer carries control character')
    arm_fixture('a [charter] key an argv needs is refused', trailer_desc
         + '\n[[placeholder]]\nkey = "PLAYBOOK_PATH"\nclass = "asked"\n\n'
         '[[files]]\ninclude = ["x"]\nto = "{playbook_path}"\n',
         '{{COMMIT_TRAILER}}\n', '[charter]\nplaybook_path = "CHARTER.md"' + ans,
         want='[charter] playbook_path names a token an argv')
    arm_fixture('a [charter] key naming no placeholder is refused', trailer_desc,
         '{{COMMIT_TRAILER}}\n', '[charter]\ncomit_trailer = "x"' + ans,
         want='[charter] comit_trailer names no declared [[placeholder]]')

    # TOOL-aDistilledCharter-1 — a one-line region admits short single-line bullets and nothing else.
    rules_desc = ('[[placeholder]]\nkey = "ADOPTER_RULES"\nclass = "defaulted"\n'
                  'default = "- none — this repository adds no rules of its own"\n')
    region = f'{ONE_LINE_OPEN}\n%s\n{ONE_LINE_CLOSE}\nend\n'
    arm_fixture('a continuation line in a one-line region is refused', rules_desc,
                region % '- a rule\n  that wraps', ans.lstrip(), want='not a `- ` bullet')
    arm_fixture('an over-length rule in a one-line region is refused', rules_desc,
                region % ('- ' + 'x' * ONE_LINE_MAX), ans.lstrip(), want=f'past the {ONE_LINE_MAX}')
    arm_fixture('an unclosed one-line region is refused', rules_desc,
                f'{ONE_LINE_OPEN}\n- a rule\n', ans.lstrip(), want='never closed')
    arm_fixture('a nested one-line region is refused', rules_desc,
                region % f'{ONE_LINE_OPEN}\n- a rule', ans.lstrip(), want='opens inside another')
    arm_fixture('an unanswered ADOPTER_RULES renders its declared default', rules_desc,
                region % '{{ADOPTER_RULES}}', ans.lstrip(),
                in_body=f'- none — this repository adds no rules of its own\n{ONE_LINE_CLOSE}',
                in_notes='DEFAULTED ADOPTER_RULES')
    arm_fixture('a multi-line adopter_rules answer renders with no blank line added', rules_desc,
                region % '{{ADOPTER_RULES}}',
                '[charter]\nadopter_rules = """\n- one\n- two\n"""' + ans,
                in_body=f'- one\n- two\n{ONE_LINE_CLOSE}', in_notes='answered  ADOPTER_RULES')

    # TOOL-aDistilledCharter-2 — the fleet registry, the node table it renders, and the claim.
    fleet_rows = [('a', 'ann', 'HOSTA', 'C:/p', 'quirk | piped'),
                  ('b', 'bob', '', '/home/bob/src', ''),
                  ('d', 'dee', 'HOSTD', 'C:/p', '')]

    def build_fleet_text(rows) -> str:
        return ''.join(f'[[node]]\ntag = "{t}"\nuser = "{u}"\nhost = "{h}"\n'
                       f'projects_root = "{r}"\nvariances = "{v}"\n\n' for t, u, h, r, v in rows)

    def build_node_render(fleet: str, tail: str = '', checkout: str = 'repo-one',
                          name: str = 'app'):
        with tempfile.TemporaryDirectory() as td:
            eng, tgt = Path(td) / 'engine', Path(td) / checkout
            eng.mkdir()
            (tgt / '.governance').mkdir(parents=True)
            (eng / 'playbook.kit.toml').write_text(
                '[[placeholder]]\nkey = "NODE_TABLE"\nclass = "derived"\nprobe = "node_table"\n',
                encoding='utf-8')
            (eng / 'registry.toml').write_text(REG_FIXTURE, encoding='utf-8')
            (eng / FLEET_NAME).write_text(fleet, encoding='utf-8')
            write_template(tgt, '## Node registry\n\n{{NODE_TABLE}}\n', encoding='utf-8')
            (tgt / '.governance' / 'deploy.toml').write_text(
                'kits = ["lexicon"]\n\n[answers]\n'
                + (f'project_name = "{name}"\n' if name else '') + tail, encoding='utf-8')
            try:
                return render(eng, Path(td), tgt)[0], None
            except Refusal as e:
                return '', str(e)

    def read_pairs(body: str) -> list:
        return re.findall(r'^\| `([a-z])` \| `([^`]*)`', body, re.M)

    def check_arm(ok: bool, name: str, detail: str) -> None:
        nonlocal passed, failed
        if ok:
            passed += 1
        else:
            failed += 1
            print(f'  arm FAIL {name} — {detail}')

    one, e1 = build_node_render(build_fleet_text(fleet_rows))
    two, e2 = build_node_render(build_fleet_text(fleet_rows), checkout='other-repo')
    three, e3 = build_node_render(build_fleet_text(fleet_rows[::-1]))
    want_pairs = [('a', 'ann @ HOSTA'), ('b', 'bob'), ('d', 'dee @ HOSTD')]
    check_arm(read_pairs(one) == read_pairs(two) == read_pairs(three) == want_pairs
          and '`C:/p/app`' in one and '`C:/p/app`' in two and 'repo-one' not in one
          and r'quirk \| piped' in one,
          'one fleet renders the same (tag, identity) pairs in every repository and row order',
          f'errors {e1, e2, e3}; pairs {read_pairs(one)} / {read_pairs(two)} / {read_pairs(three)}')
    for name, rows, want in (
            ('a repeated tag', fleet_rows + [('a', 'zed', 'Z', 'C:/p', '')], 'already taken'),
            ('a repeated user and host', fleet_rows + [('e', 'ann', 'HOSTA', 'C:/p', '')],
             'already holds tag'),
            # R3: the readers match the user alone, so another host does not make a second row safe.
            ('one user on a second host', fleet_rows + [('e', 'ANN', 'OTHER', 'C:/p', '')],
             'already holds tag'),
            ('one user name inside another', fleet_rows + [('e', 'bobby', 'B2', 'C:/p', '')],
             'contain one another'),
            ('a two-letter tag', fleet_rows + [('ab', 'zed', 'Z', 'C:/p', '')],
             'not one lowercase letter')):
        _b, err = build_node_render(build_fleet_text(rows))
        check_arm(err is not None and want in err, f'the fleet refuses {name}', f'got {err!r}')
    body, err = build_node_render(build_fleet_text(fleet_rows), '\n[nodes.b]\nvariances = "x"\n')
    check_arm(err is None and '| `b` | `bob` | `/home/bob/src/app` | '
          '`/home/bob/src/app/.claude/worktrees` | x |' in body and r'quirk \| piped' in body,
          'a [nodes.<tag>] override moves its one cell and no other row', f'{err!r} {body!r}')
    _b, err = build_node_render(build_fleet_text(fleet_rows), name='')
    check_arm(err is not None and '`project_name`' in err,
              'a node table with no project_name answer refuses rather than naming the clone',
              f'got {err!r}')
    _b, err = build_node_render(build_fleet_text(fleet_rows),
                                '\n[nodes.b]\nprimary_tree = "E:/elsewhere"\n')
    check_arm(err is None and '| `b` | `bob` | `E:/elsewhere` | `E:/elsewhere/.claude/worktrees` |' in _b,
              'a [nodes.<tag>] primary_tree override still wins over project_name', f'{err!r} {_b!r}')
    for name, tail, want in (('a tag the fleet lacks', '\n[nodes.q]\nvariances = "x"\n',
                              'does not hold'),
                             ('an unknown key', '\n[nodes.b]\ncolour = "x"\n', 'only primary_tree')):
        _b, err = build_node_render(build_fleet_text(fleet_rows), tail)
        check_arm(err is not None and want in err, f'[nodes] refuses {name}', f'got {err!r}')
    with tempfile.TemporaryDirectory() as td:
        eng = Path(td)
        (eng / FLEET_NAME).write_text(build_fleet_text(fleet_rows), encoding='utf-8')
        got = write_fleet_claim(eng, 'cy', 'HOSTC', 'D:/w', '')
        rows_after = [r['tag'] for r in read_fleet(eng / FLEET_NAME)]
        try:
            write_fleet_claim(eng, 'CY', 'hostc', 'D:/w', '')
            again = 'no refusal'
        except Refusal as e:
            again = str(e)
        (eng / 'playbook.kit.toml').write_text('', encoding='utf-8')
        try:
            write_fleet_claim(eng, 'new', 'N', 'D:/w', '')
            installed = 'no refusal'
        except Refusal as e:
            installed = str(e)
    check_arm(got == 'c' and rows_after == ['a', 'b', 'c', 'd'] and 'already holds' in again
          and 'INSTALLED' in installed,
          'a claim takes the lowest free letter, once per identity, never in an installed copy',
          f'got {got!r} rows {rows_after} again {again!r} installed {installed!r}')
    # TOOL-dPlacedRequest-1 AC8: `--fleet-tag` names the row of the user, case-folded, and a user no row
    # names is a refusal naming the registry, never a guessed tag.
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / FLEET_NAME).write_text(build_fleet_text(fleet_rows), encoding='utf-8')
        tag_got = read_fleet_tag(Path(td) / FLEET_NAME, fleet_rows[1][1].upper())
        try:
            read_fleet_tag(Path(td) / FLEET_NAME, 'nobody-here')
            tag_miss = 'no refusal'
        except Refusal as e:
            tag_miss = str(e)
        # TOOL-dPlacedRequest-34 AC30: GOV_NODE names a registered tag outright; an unregistered one refuses.
        node_got = read_fleet_tag(Path(td) / FLEET_NAME, 'nobody-here', fleet_rows[0][0])
        try:
            read_fleet_tag(Path(td) / FLEET_NAME, fleet_rows[1][1], 'zz')
            node_miss = 'no refusal'
        except Refusal as e:
            node_miss = str(e)
    check_arm(tag_got == fleet_rows[1][0] and FLEET_NAME in tag_miss and 'nobody-here' in tag_miss
              and node_got == fleet_rows[0][0] and 'GOV_NODE' in node_miss,
              '--fleet-tag names the user\'s row, or GOV_NODE\'s registered tag, and refuses a user no row '
              'names or an unregistered GOV_NODE, naming the registry',
              f'got {tag_got!r} miss {tag_miss!r} node {node_got!r} node miss {node_miss!r}')
    arm_fixture('a legacy drop_blocks member with no fence is noted with the descriptor\'s why',
                trailer_desc + '\n[[block]]\nname = "node-table"\nlegacy = "v3"\nwhy = "WHY-X"\n',
                'plain\n', 'drop_blocks = ["node-table"]\n' + ans, in_body='plain',
                in_notes='retired   drop_blocks node-table — WHY-X')
    # TOOL-aDistilledCharter-9, T6: a template at this engine's major carrying a legacy fence is
    # refused, against the SHIPPED descriptor, so the arm fails the day a block loses its legacy mark.
    with tempfile.TemporaryDirectory() as td:
        tgt = Path(td)
        (tgt / '.governance').mkdir()
        write_template(tgt, f'<!-- governance-template: v{TEMPLATE_MAJOR}.0 -->\n'
                                    '<!-- when:node-table -->\nrow\n<!-- /when:node-table -->\n',
                                    encoding='utf-8')
        (tgt / '.governance' / 'deploy.toml').write_text(
            'kits = ["lexicon"]\n\n[answers]\n', encoding='utf-8')
        here = Path(__file__).resolve().parent
        try:
            render(here, here.parent.parent, tgt)
            got = 'no refusal'
        except Refusal as e:
            got = str(e)
    check_arm('a legacy block kept only for older' in got,
              'a current-major template carrying a legacy fence is refused', f'got {got!r}')
    # PLAY-dOrderedCharter-41 S4: `cross-os` stays a live block, so gov's own template and a seeded
    # previous-minor one each render against the SHIPPED declarations, with and without the member, each
    # in a target committed on `main`. Both carry the `cross-os` fence, so a `legacy` mark on the shipped
    # row reds every render here.
    gov_root = here.parent.parent
    try:
        gov_tpl = resolve_template_path(gov_root, gov_root)
    except Refusal:
        gov_tpl = gov_root / TEMPLATE_NAME
    gov_dep = gov_root / '.governance' / 'deploy.toml'
    seeded = (f'<!-- governance-template: v{TEMPLATE_MAJOR}.4 -->\n\n- [one] Kept.\n<!-- when:cross-os -->\n'
              f'- [cross-os] Across operating systems.\n<!-- /when:cross-os -->\n{CROSS_OS_FENCE}')
    halves = [('a seeded previous-minor template', seeded,
               'kits = ["playbook"]\n\n[answers]\n')]
    if gov_tpl.is_file() and gov_dep.is_file():
        # Section 4 Evidence's narrowing: the two playbook kits, and answers for the probes they ask. Each key
        # the narrowing or the loop below sets is first taken out, so a target's own `deploy.toml` setting one
        # (the matrix's scratch install does) parses once narrowed (PLAY-dOrderedCharter-77 S10).
        own = re.sub(r'(?ms)^(?:drop_blocks|ci_file|gate_runner|id_families|memory_disciplines)[ \t]*=[ \t]*'
                     r'(?:\[[^\]]*\])?[^\n]*\n', '', gov_dep.read_text(encoding='utf-8'))
        narrowed = re.sub(r'(?ms)^kits = \[.*?\]\n', 'kits = ["playbook", "playbook-render"]\n',
                          own, count=1).replace(
            '[answers]\n', '[answers]\nci_file = "none"\ngate_runner = "none"\n'
            'id_families = "none"\nmemory_disciplines = "none"\n', 1)
        halves.insert(0, ("gov's template", gov_tpl.read_text(encoding='utf-8'), narrowed))
    else:
        print(f'  unarmed: gov\'s template half — {gov_tpl.as_posix()} or {gov_dep.as_posix()} is not '
              f'here, so this install holds no gov template above the engine')
    was = os.environ.pop('GOV_DEFAULT_BRANCH', None)
    # PLAY-dOrderedCharter-80 S8: gov's template carries `{{INSTRUCTION_MAP}}`, which reads the TARGET's
    # document registry, so each fixture target holds a one-row registry naming its charter.
    iu = load_units_module()
    try:
        for name, tpl, dep in halves:
            for drop in ('', 'drop_blocks = ["cross-os"]\n'):
                with tempfile.TemporaryDirectory() as td:
                    tgt = Path(td)
                    (tgt / '.governance').mkdir()
                    (tgt / '.governance' / 'deploy.toml').write_text(drop + dep, encoding='utf-8')
                    write_template(tgt, tpl, encoding='utf-8')
                    reg = tgt / iu.derive_kit_rel(iu.DOCUMENTS)
                    reg.parent.mkdir(parents=True, exist_ok=True)
                    reg.write_text(build_map_rows(('AGENTS.md', 0, None)), encoding='utf-8')
                    read_git(tgt, 'init', '-q', '-b', 'main')
                    read_git(tgt, 'add', '-A')
                    read_git(tgt, '-c', 'user.name=fx', '-c', 'user.email=fx@example.invalid',
                             '-c', 'commit.gpgsign=false', 'commit', '-qm', 'fixture')
                    try:
                        render(here, gov_root, tgt)
                        got = None
                    except Refusal as e:
                        got = str(e)
                check_arm(got is None, f'{name} renders {"with" if drop else "without"} drop_blocks cross-os',
                          f'refused with {got!r}')
    finally:
        if was is not None:
            os.environ['GOV_DEFAULT_BRANCH'] = was
    # PLAY-dOrderedCharter-23's default-route arm moved to `instruction_units.py fixture --plant
    # drive-default-route` (PLAY-dOrderedCharter-80 S10): it reads the unattended and roles descriptors,
    # which an install of this kit need not hold, and that fixture's leg runs on gov's bar alone.
    # TOOL-aDistilledCharter-2 rev-2 (closing review round 1, R1). A SEEDED v3.x template renders
    # under THIS engine and its SHIPPED declarations, because `update` never rewrites a seed and a
    # refusal here rolls the kit back. The declarations are the real ones beside this engine, so the
    # arm fails the day a legacy name leaves the descriptor.
    real_engine = Path(__file__).resolve().parent
    v3 = ('<!-- governance-template: v3.5 -->\n<!-- when:node-table -->\n'
          '| `{{TAG_A}}` | `{{MACHINE_A}}` | `{{PRIMARY_TREE_A}}` | `{{WORKTREE_ROOT_A}}` | '
          '{{VARIANCES_A}} |\n<!-- /when:node-table -->\n<!-- when:security-outbound -->\nSSRF\n'
          '<!-- /when:security-outbound -->\naudit {{PROSE_AUDIT}}\n')
    for drops, want_row in (('', True), ('drop_blocks = ["node-table"]\n', False)):
        with tempfile.TemporaryDirectory() as td:
            tgt = Path(td)
            (tgt / '.governance').mkdir()
            write_template(tgt, v3, encoding='utf-8')
            (tgt / '.governance' / 'deploy.toml').write_text(
                'kits = ["lexicon"]\n' + drops + '\n[answers]\n'
                'machine_a = "u"\nprimary_tree_a = "C:/p/x"\nworktree_root_a = "C:/p/x/w"\n'
                'variances_a = "none"\n', encoding='utf-8')
            try:
                body, notes = render(real_engine, real_engine.parent.parent, tgt)
                err = None
            except Refusal as e:
                body, notes, err = '', [], str(e)
        check_arm(err is None and ('`C:/p/x`' in body) == want_row and 'SSRF' in body
                  and any('reseed' in n for n in notes),
                  f'a v3.x template renders under the shipped declarations '
                  f'({"node-table dropped" if drops else "every block kept"}) and notes a reseed',
                  f'refused: {err}' if err else f'body {body!r} notes {notes!r}')
    import contextlib
    import io
    for outside, want_note in (('## Node registry\n\n| `a` | `u` |\n\n', True), ('# head\n\n', False)):
        with tempfile.TemporaryDirectory() as td:
            tgt = Path(td)
            (tgt / '.governance').mkdir()
            (tgt / '.governance' / 'deploy.toml').write_text(
                'kits = ["lexicon"]\n\n[answers]\n', encoding='utf-8')
            write_template(tgt, 'x\n', encoding='utf-8')
            (tgt / 'AGENTS.md').write_text(f'{outside}{REGION_OPEN}\nx\n{REGION_CLOSE}\n',
                                           encoding='utf-8')
            out = io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
                rc = main(['--target', str(tgt), '--check'])
        check_arm(rc == 0 and ('Node registry' in out.getvalue()) == want_note,
              f'the stale-registry note prints {"when" if want_note else "only when"} a registry '
              f'sits outside the region', f'rc {rc} out {out.getvalue()!r}')

    # TOOL-aDistilledCharter-8 — N2: `checkout_dir` names the clone when the product is named apart;
    # N5: `--check` prints the reseed note; N6: a current-major template naming a legacy placeholder is
    # refused. The marker is the engine's own major, never a typed one (PLAY-dOrderedCharter-80 S9).
    body, err = build_node_render(build_fleet_text(fleet_rows), 'checkout_dir = "app/main"\n',
                                  name='App')
    check_arm(err is None and '`C:/p/app/main`' in body and '`C:/p/App`' not in body,
              'checkout_dir names the clone where the product name differs', f'{err!r} {body!r}')
    for marker_v, want in (('v3.5', 'reseed'), (f'v{TEMPLATE_MAJOR}.0', 'legacy v3 placeholder')):
        with tempfile.TemporaryDirectory() as td:
            tgt = Path(td)
            (tgt / '.governance').mkdir()
            write_template(tgt, f'<!-- governance-template: {marker_v} -->\n'
                                        f'tag {{{{TAG_A}}}}\n', encoding='utf-8')
            (tgt / '.governance' / 'deploy.toml').write_text(
                'kits = ["lexicon"]\n\n[answers]\n', encoding='utf-8')
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                main(['--target', str(tgt)])   # write mode first; its notes are not the observation
            out, err_out = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err_out):
                rc = main(['--target', str(tgt), '--check'])
        said = out.getvalue() + err_out.getvalue()
        check_arm(want in said and (rc == 0) == (marker_v == 'v3.5'),
                  f'a {marker_v} template naming a legacy placeholder: --check '
                  f'{"prints the reseed note" if marker_v == "v3.5" else "refuses it"}',
                  f'rc {rc}, said {said!r}')

    # TOOL-aDistilledCharter-7 — R5: DEL is refused and the fleet is untouched; R7: a [charter] value
    # carrying a one-line marker is refused; R8: `--answers` agrees with the render; R6: an inherited
    # GIT_DIR does not steer a probe at the ambient repository.
    with tempfile.TemporaryDirectory() as td:
        eng = Path(td)
        (eng / FLEET_NAME).write_text(build_fleet_text(fleet_rows), encoding='utf-8')
        before = (eng / FLEET_NAME).read_bytes()
        try:
            write_fleet_claim(eng, 'eve', 'H3', 'C:/p', 'quirk' + chr(127))
            got = 'no refusal'
        except Refusal as e:
            got = str(e)
        after = (eng / FLEET_NAME).read_bytes()
    check_arm('control character' in got and before == after,
              'a claim carrying DEL is refused and leaves the fleet registry untouched',
              f'got {got!r}, file changed {before != after}')
    arm_fixture('a [charter] value carrying a one-line marker is refused', rules_desc,
                region % '{{ADOPTER_RULES}}',
                f'[charter]\nadopter_rules = """\n- ok\n{ONE_LINE_CLOSE}\nfree prose\n"""' + ans,
                want='carries a one-line region marker')
    with tempfile.TemporaryDirectory() as td:
        eng, tgt = _write_fixture(Path(td), ok_kits, ok_var)
        (eng / 'playbook.kit.toml').write_text(trailer_desc, encoding='utf-8')
        dep = tgt / '.governance' / 'deploy.toml'
        dep.write_text(dep.read_text(encoding='utf-8')
                       + '\n[charter]\ncommit_trailer = """\nTRAILER\n"""\n', encoding='utf-8')
        got = resolve_answers(eng, Path(td), tgt, ['commit_trailer'])
    check_arm(got == {'commit_trailer': 'TRAILER'},
              '--answers strips a multi-line value exactly as the render does', f'got {got!r}')
    ambient = read_git(Path(__file__).resolve().parent, 'rev-parse', '--absolute-git-dir')
    if not ambient:
        print('  arm SKIP an inherited GIT_DIR does not steer a probe — this engine sits in no git '
              'repository, so there is no ambient one to leak')
    else:
        saved = os.environ.get('GIT_DIR')
        os.environ['GIT_DIR'] = ambient
        try:
            with tempfile.TemporaryDirectory() as td:
                seen = derive_primary_tree(Path(td), {})
                want = Path(td).resolve().as_posix()
        finally:
            if saved is None:
                os.environ.pop('GIT_DIR', None)
            else:
                os.environ['GIT_DIR'] = saved
        check_arm(seen == want, 'an inherited GIT_DIR does not steer a probe at the ambient repository',
                  f'derived {seen!r}, wanted {want!r}')

    # S3 / AC5 — the template is never its own charter. Driven through `main`, so the exit code is
    # the one an operator sees, over gov's own declarations and a real registry entry.
    import contextlib
    import io
    with tempfile.TemporaryDirectory() as td:
        tgt = Path(td)
        (tgt / '.governance').mkdir()
        (tgt / '.governance' / 'deploy.toml').write_text('kits = ["lexicon"]\n', encoding='utf-8')
        own = write_template(tgt, '{{PROJECT_NAME}}\n')   # PLAY-dOrderedCharter-34 F7: --charter at the template
        err = io.StringIO()
        with contextlib.redirect_stderr(err), contextlib.redirect_stdout(io.StringIO()):
            rc = main(['--target', str(tgt), '--charter', str(own.relative_to(tgt))])
        left = own.read_text(encoding='utf-8')
        if rc == 1 and 'are one file' in err.getvalue() and left == '{{PROJECT_NAME}}\n':
            passed += 1
        else:
            failed += 1
            print(f'  arm FAIL a template that is its own charter is refused — rc {rc}, '
                  f'{err.getvalue()!r}, file now {left!r}')

    # PLAY-dOrderedCharter-12 S5 — the render writes its provenance to the lock, never into the charter:
    # the rendered charter carries no version marker and the lock's charter row carries it.
    import instruction_units
    with tempfile.TemporaryDirectory() as td:
        tgt = Path(td)
        (tgt / '.governance').mkdir()
        (tgt / '.governance' / 'deploy.toml').write_text(
            'kits = ["lexicon"]\n\n[answers]\n', encoding='utf-8')
        write_template(tgt, f'<!-- governance-template: v{TEMPLATE_MAJOR}.4 -->\n\nplain\n',
                                    encoding='utf-8')
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            rc = main(['--target', str(tgt)])
        left = (tgt / 'AGENTS.md').read_text(encoding='utf-8') if rc == 0 else ''
        rows = instruction_units.read_lock(tgt) if rc == 0 else []
    check_arm(rc == 0 and 'plain' in left and not TEMPLATE_MARKER_RE.search(left)
              and [r.get('template') for r in rows]
              == [f'{load_units_module().derive_kit_rel(TEMPLATE_NAME)}@v{TEMPLATE_MAJOR}.4'],
              'the rendered charter carries no version marker and the lock row carries it',
              f'rc {rc}, charter {left!r}, lock rows {rows!r}')

    # PLAY-dOrderedCharter-35 — the overlay's rows on the fixture kind: each plant composes in its own
    # throwaway repository, and each row is (argv, exit, every needle its stdout and stderr hold).
    row_kind = Path(__file__).resolve().parent / 'fixtures' / 'row_kind.py'
    alpha = 'row fixture.alpha · {"ceiling": '
    # TOOL-dBoundRoles-81's role-file plants read through the roles kit's check_roles.py, so an install
    # with no roles kit (govkit's scratch install) names them as not run instead of failing them.
    try:
        roles_kit = bool(resolve_kit_dir('roles', 'check_roles.py', Path(__file__).resolve().parent))
    except LookupError as exc:
        roles_kit, no_roles = False, str(exc)
    row_plants = [
            (['add'], 0,['state fixture.alpha · unchanged', 'state fixture.beta · unchanged',
                          'state fixture.gamma · unchanged', '"origin": "repository", "tag": "fixture.adopter.extra"']),
            (['typed-origin'], 1, ['fixture.adopter.extra', 'types `origin`']),
            (['adopter-tag'], 0, ['row fixture.adopter.extra']),
            (['gov-adopter'], 1, ['owned · fixture.adopter.x']),
            (['no-seat'], 1, ['owned · fixture.extra']),
            (['amends'], 0, [alpha + '"high", "grants": ["read", "write"], "needs": ["fixture.gamma"], "origin": '
                             '"fixture", "tag": "fixture.alpha"}', 'state fixture.alpha · amended']),
            (['amends-undeclared'], 1, ['`add` names `colour`']),
            (['amends-scalar'], 1, ['`remove` names `ceiling`']),
            (['schema-shape'], 1, ['field grants', "shape 'list'"]),
            (['supersedes'], 0, ['row fixture.gamma · {"ceiling": "low", "grants": ["read"], "needs": [], "origin": '
                                 '"repository"', 'state fixture.gamma · replaced', '"fixture.beta", "fixture.gamma"']),
            (['exclude', '--exclude', 'fixture.beta'], 0, ['state fixture.beta · excluded']),
            (['exclude', '--exclude', 'fixture.nowhere'], 1, ['lists fixture.nowhere']),
            (['pin-reordered'], 0, ['state fixture.alpha · amended']),
            (['pin-no-at'], 1, ['edge `amends=fixture.alpha`', 'names no pin']),
            (['pin-bad-hash'], 1, ['edge `amends=fixture.alpha@XYZ`']),
            (['pin-unknown'], 1, ['edge `amends=fixture.alpha@00000000`', 'matches no revision']),
            (['renamed'], 0, ['state fixture.alpha2 · amended', '"tag": "fixture.alpha2"']),
            (['split'], 0, ['state fixture.alpha · orphaned', 'state fixture.gamma · orphaned', 'held out',
                            'row fixture.adopter.gamma-own', 'adopter.alpha-tuned · # ', 'adopter.gamma-own · # ']),
            (['ended'], 0, ['state fixture.alpha · orphaned', 'successor none · held out', 'composes alone',
                            'adopter.alpha-tuned · # ', 'adopter.gamma-own · # ']),
            (['semantic', '--stale', 'order'], 0, ['state fixture.alpha · stale', '"grants": ["read", "list", "write"]',
                                                   "edge on fixture.alpha is stale"]),
            (['semantic', '--stale', 'warn'], 0, ['row-kind: warn ', 'row-kind: journal ', 'fixture.adopter.alpha-tuned\t']),
            (['semantic', '--stale', 'refuse'], 1, ['instructions.stale = refuse', 'fixture.alpha@']),
            (['vanished-field', '--stale', 'warn'], 0, ['ships no `ceiling`', 'row fixture.alpha · {"grants": ["read"], "needs": ["fixture.beta"']),
            (['vanished-field', '--stale', 'order'], 0, ['ships no `ceiling`', 'The patch is held']),
            (['editorial'], 0, ['state fixture.alpha · amended']),
            (['states'], 0, [f'· {s}\n' for s in ('unchanged', 'amended', 'replaced', 'excluded', 'stale', 'orphaned')]),
            # PLAY-dOrderedCharter-36 — the row checks: the fixed set, the exclusion refusals, the classifier.
            (['amends-fixed'], 1, ['amends fixture.alpha · field witness · fixed by parser=', '#render_rows']),
            (['widen-fixed'], 1, ['the fixed row fixture.epsilon · a widening']),
            (['supersedes-fixed'], 1, ['supersedes the fixed row fixture.epsilon', 'principle=principle.p16']),
            (['exclude-fixed'], 1, ['lists the fixed row fixture.epsilon', 'principle=principle.p16']),
            (['undeclared'], 1, ['field note · fixed by its undeclared class']),
            (['typed-class'], 1, ['field ceiling · key `class`']),
            (['source-unresolved'], 1, ["'principle=principle.nowhere' names no [[principle]] row"]),
            (['both-declared'], 1, ['field witness · declares both']),
            (['exclude-needed', '--exclude', 'fixture.beta'], 1, ['which fixture.alpha still holds in its needs field']),
            (['exclude-actor'], 1, ['which fixture.adopter.actor still holds in its actor field']),
            (['exclude-granted'], 1, ['which fixture.adopter.granter still holds in its grants field']),
            # TOOL-dBoundRoles-83 — a requirer's member read as the tag it names: `fixture:beta` as
            # fixture.beta, a leg's name, its `?` aside, as its manifest tag; a leg no member names composes.
            (['exclude-actor-spelled'], 1, ['row-checks: red · exclude · instructions.exclude lists fixture.beta, '
                                            'which fixture.adopter.actor still holds in its actor field `actor` as '
                                            '`fixture:beta`']),
            (['exclude-leg-named'], 1, ['row-checks: red · exclude · instructions.exclude lists '
                                        'leg.fixture.fixture-leg, which fixture.adopter.granter still holds in its '
                                        'grants field `grants` as `fixture leg?`']),
            (['exclude-leg-unnamed'], 0, ['row fixture.adopter.granter', 'check exclude · read 4']),
            (['exclude-policy', '--policy', 'fixture.pick=fixture.beta'], 1, ['the policy key fixture.pick names']),
            (['exclude-instance'], 1, ['the policy key roles.harness.builder names']),
            (['classify'], 0, ['grants add widens', 'needs remove widens', 'needs add narrows', 'ceiling low->high widens',
                               'ceiling low by default->mid widens']),
            (['scalar-off-list'], 1, ['field ceiling', "value 'extreme' is outside its order"]),
            (['no-direction'], 1, ['field ceiling · widens [] declares no direction']),
            (['widenings'], 0, ['widening fixture.adopter.alpha-tuned -> fixture.alpha · field grants · add ["write"] · '
                                'gov ["read"]', 'field ceiling · set "high" · gov "low by default"']),
            (['clean'], 0, ['needs add narrows']),
            # TOOL-dBoundRoles-82 — a `rises-only` scalar: a raise widens, a lowering, a word and an unknown
            # direction each refuse naming the field.
            (['rises-raise'], 0, ['row fixture.beta · {', '"reach": 8, "tag": "fixture.beta"', 'reach 4->8 widens']),
            (['rises-text'], 0, ['row fixture.beta · {', '"reach": 8, "tag": "fixture.beta"', 'reach 4->8 widens']),
            (['rises-lower'], 1, ['row-checks: red · widens · fixture.adopter.beta-tuned amends fixture.beta · field '
                                  'reach', 'row-checks: red · widens · fixture.adopter.gamma-own supersedes '
                                  'fixture.gamma · field reach', 'never lowered']),
            (['rises-word'], 1, ['field reach', 'is no number']),
            (['rises-unknown'], 1, ['field reach', 'declares no direction', 'rises-only']),
            # TOOL-dBoundRoles-81 — gov's role files under a glob and its `[[workflow]]` entries read as rows
            # by the namespace row's reader; a role file the grammar refuses refuses the composition naming
            # it, and a glob matching no file leaves the kind unarmed.
            (['front-matter-rows'], 0, ['"origin": "role", "source": "', 'agents/gov-alpha.agent.md", "tag": '
                                        '"role.gov-alpha"', 'agents/gov-beta.agent.md", "tag": "role.gov-beta"',
                                        '"origin": "repository", "source": ".governance/instructions.toml", "tag": '
                                        '"role.adopter.triager"', '"origin": "workflow", "roles": [',
                                        'workflows.toml", "tag": "workflow.triage"',
                                        'workflows.toml", "tag": "workflow.sweep"']),
            (['front-matter-refused'], 1, ['gov-alpha.agent.md · check_roles.py --print-rows role refused it',
                                           'R2 — front-matter key is indented']),
            (['front-matter-unarmed'], 2, ['row-kind: unarmed · kind role · HEAD holds no ', '/*.agent.md, its '
                                           'namespace source'])]
    # PLAY-dOrderedCharter-34 — the composition: each plant in its own throwaway repository, its own
    # expectations asserted inside it (each exit, line and written byte), and the line it must print here.
    composition = Path(__file__).resolve().parent / 'fixtures' / 'composition.py'
    composition_plants = [
            (['project-block'], ["the key's lines, then the level-0 units'"]),
            (['marked-part'], ['no second pair']),
            (['unplaced'], ['one unplaced note']),
            (['level-6'], ['naming it and its level']),
            (['over-budget', '--enforce', 'warn'], ['key budgets."AGENTS.md" · largest: gov:playbook']),
            (['over-budget', '--enforce', 'refuse'], ['no file written']),
            (['over-codex', '--enforce', 'warn'], ['33210 bytes over CODEX_MAX 32768']),
            (['alias-copy'], ['naming it', 'in the same run']),
            (['seeded-template'], ['one retired note names playbook_path']),
            (['installed-template'], ['naming both paths']),
            (['delta'], ['widening           [repository   ]'])]

    # TOOL-aHonedLegs-4 — every fixture child of the four arms below starts here, under a bounded worker
    # count; each arm reads its own child's result by its own argv, in the order the arms always ran. A
    # row-kind row that prints `not run` contributes no command.
    overlay_command = (sys.executable, str(Path(__file__).resolve().parent / 'overlay.py'), '--fixture')
    pins_command = (sys.executable, str(Path(__file__).resolve().parent / 'pins.py'), '--fixture')
    children = run_fixture_children(
        [overlay_command, pins_command]
        + [(sys.executable, str(row_kind), '--plant', *argv) for argv, _, _ in row_plants
           if roles_kit or argv[0] not in ('front-matter-rows', 'front-matter-refused')]
        + [(sys.executable, str(composition), '--plant', *argv) for argv, _ in composition_plants])

    # PLAY-dOrderedCharter-32 — the overlay's plants, each staging its own failing case in a throwaway
    # repository: add, amend, replace, exclude, the derived class, the repository keys and the writer.
    done = children[overlay_command].result()
    check_arm(done.returncode == 0, 'the overlay composes, refuses and writes as its plants say',
              done.stdout[-2000:] + done.stderr[-500:])

    # PLAY-dOrderedCharter-33 — pins and drift: each plant stages its own failing case in a throwaway
    # repository: the mark's classes, the ruling's proof, the walk, the three stale modes and the orphans.
    done = children[pins_command].result()
    check_arm(done.returncode == 0 and 'pins: fixture · green' in done.stdout,
              'pins mark, walk and drift as their plants say', done.stdout[-2000:] + done.stderr[-500:])

    for argv, want, needles in row_plants:
        if argv[0] in ('front-matter-rows', 'front-matter-refused') and not roles_kit:
            print(f'render_playbook.selftest: not run — `--plant {argv[0]}`, {no_roles}')
            continue
        done = children[(sys.executable, str(row_kind), '--plant', *argv)].result()
        said = done.stdout + done.stderr
        ok = done.returncode == want and all(n in said for n in needles)
        if argv == ['semantic', '--stale', 'warn']:
            ok = ok and done.stderr.count('row-kind: warn ') == 1 and said.count('row-kind: journal ') == 1 \
                and 'row-kind: order ' not in said
        if argv in (['split'], ['ended']):
            ok = ok and said.count('row-kind: order ') == 2 and 'row fixture.alpha ·' not in said
        if argv == ['states']:
            ok = ok and len(re.findall(r'^row-kind: state ', done.stdout, re.M)) == 6 and all(
                done.stdout.count(f'· {s}\n') == 1 for s in ('unchanged', 'amended', 'replaced', 'excluded',
                                                             'stale', 'orphaned'))
        if argv[0] == 'pin-reordered' or argv[0] == 'editorial':
            ok = ok and 'row-kind: stale ' not in said
        if argv == ['classify']:
            ok = ok and len(re.findall(r'^row-kind: patch ', done.stdout, re.M)) == 5
        if argv == ['widenings']:
            ok = ok and len(re.findall(r'^row-kind: widening ', done.stdout, re.M)) == 2
        if argv == ['exclude-leg-unnamed']:
            ok = ok and 'row-checks: red · exclude' not in said
        if argv == ['rises-lower']:
            ok = ok and len(re.findall(r'· field reach · .*never lowered$', said, re.M)) == 2
        if argv == ['front-matter-rows']:
            ok = ok and len(re.findall(r'^row-kind: row role\.', done.stdout, re.M)) == 3 \
                and len(re.findall(r'^row-kind: row workflow\.', done.stdout, re.M)) == 2
        if argv == ['clean']:
            counts = re.findall(r'^row-kind: check (\w+) · read (\d+)$', done.stdout, re.M)
            ok = ok and len(counts) == 4 and all(int(n) > 0 for _, n in counts)
        check_arm(ok, f'the row kind composes as `--plant {" ".join(argv)}` says, exit {want}',
                  f'rc {done.returncode} · {said[-1500:]}')

    for argv, needles in composition_plants:
        done = children[(sys.executable, str(composition), '--plant', *argv)].result()
        said = done.stdout + done.stderr
        check_arm(done.returncode == 0 and 'composition: green' in said and 'FAILED' not in said
                  and all(n in said for n in needles), f'the composition holds as `--plant {" ".join(argv)}` says',
                  f'rc {done.returncode} · {said[-1500:]}')

    # TOOL-aRepatriatedFork-42 — `--answers` states what `render` would use, and grades `kits` alike.
    with tempfile.TemporaryDirectory() as td:
        eng, tgt = _write_fixture(Path(td), ok_kits, ok_var)
        (eng / 'playbook.kit.toml').write_text(
            DESC_FIXTURE + '\n[[placeholder]]\nkey = "GATE_RUNNER"\nclass = "derived"\n'
            'probe = "gate_runner"\n', encoding='utf-8')
        dep = tgt / '.governance' / 'deploy.toml'
        dep.write_text('gov_source = "../gov"\n' + dep.read_text(encoding='utf-8')
                       + 'gate_runner = "bash scripts/gate.sh"\nmanifest_path = "m.md"\n',
                       encoding='utf-8')
        got = resolve_answers(eng, Path(td), tgt, ['GATE_RUNNER', 'kits', 'manifest_path',
                                                   'gov_source', 'nope'])
        want = {'GATE_RUNNER': 'bash scripts/gate.sh', 'kits': two_kits,
                'manifest_path': 'm.md', 'gov_source': '../gov', 'nope': None}
        dep.write_text(dep.read_text(encoding='utf-8').replace('"lexicon"', '"lexcon"'),
                       encoding='utf-8')
        try:
            resolve_answers(eng, Path(td), tgt, ['kits'])
            graded = False
        except Refusal as e:
            graded = 'not a registry entry id' in str(e)
    if got == want and graded:
        passed += 1
    else:
        failed += 1
        print(f'  arm FAIL --answers agrees with render — got {got!r}, kits graded {graded}')

    # TOOL-aRepatriatedFork-42 rev-3 (C4, C6) — one answer whatever the spelling, and govkit's
    # per-entry overlay: `[kit.<entry>]` over `[answers]`, falling back to it, null when neither says.
    with tempfile.TemporaryDirectory() as td:
        eng, tgt = _write_fixture(Path(td), ok_kits, ok_var)
        (eng / 'playbook.kit.toml').write_text(
            DESC_FIXTURE + '\n[[placeholder]]\nkey = "GATE_RUNNER"\nclass = "derived"\n'
            'probe = "gate_runner"\n', encoding='utf-8')
        (tgt / '.governance' / 'deploy.toml').write_text(
            'gov_source = "../gov"\nkits = ' + ok_kits + '\n\n[answers]\n'
            'variances_a = "plain"\nGate_Runner = "bash g.sh"\n'
            'manifest_path = "m.md"\n\n[kit.kickoff-manifest]\nManifest_Path = "x.md"\n',
            encoding='utf-8')
        keys = ['gate_runner', 'GATE_RUNNER', 'KITS', 'Manifest_Path', 'GOV_SOURCE',
                'kit.kickoff-manifest.manifest_path', 'KIT.Kickoff-Manifest.MANIFEST_PATH',
                'kit.memory-tree.manifest_path', 'kit.kickoff-manifest.nope']
        got = resolve_answers(eng, Path(td), tgt, keys)
    want = dict(zip(keys, ['bash g.sh', 'bash g.sh', two_kits, 'm.md', '../gov',
                           'x.md', 'x.md', 'm.md', None]))
    if got == want:
        passed += 1
    else:
        failed += 1
        print(f'  arm FAIL --answers is case-insensitive and applies the per-entry overlay — '
              f'got {got!r}')

    # TOOL-dWellOiledMachine-1008 AC1 — `worktree_root` answers this node's override, else the stated answer,
    # else the probe; a user the registry does not hold refuses naming it, and with no node no override is read.
    with tempfile.TemporaryDirectory() as td:
        eng, tgt = _write_fixture(Path(td), ok_kits, ok_var)
        reg, dep = Path(td) / 'registry.toml', tgt / '.governance' / 'deploy.toml'
        reg.write_text(build_fleet_text(fleet_rows), encoding='utf-8')
        own, probe = '\n[nodes.b]\nworktree_root = "D:/w"\n', derive_worktree_root(tgt, {})
        got = []
        for text, key, who in ((f'[answers]\nworktree_root = "E:/s"\n{own}', 'worktree_root', {'user': 'BOB'}),
                               (f'[answers]\nworktree_root = "E:/s"\n{own}', 'Worktree_Root', {'node': 'b'}),
                               (f'[answers]\nworktree_root = "E:/s"\n{own}', 'worktree_root', {'user': 'ann'}),
                               (f'[answers]\nworktree_root = "E:/s"\n{own}', 'worktree_root', {}),
                               (own, 'worktree_root', {'user': 'ann'}),
                               (own, 'worktree_root', {'user': 'nobody-here'})):
            dep.write_text(text, encoding='utf-8')
            try:
                got.append(resolve_answers(eng, Path(td), tgt, [key], fleet=reg, **who)[key])
            except Refusal as e:
                got.append(f'refused {reg.name in str(e)}')
    check_arm(got == ['D:/w', 'D:/w', 'E:/s', 'E:/s', probe, 'refused True']
              and probe.endswith('/.claude/worktrees'),
              '--answers worktree_root is this node\'s override, else the stated answer, else the probe',
              f'got {got!r}')

    # TOOL-aRepatriatedFork-38 — a conf value keeps no trailing comment, quoted or not.
    with tempfile.TemporaryDirectory() as td:
        (Path(td) / '.memory-tree.conf').write_text(
            'MEMORY_ROOT="mem ory"   # note\nFAMILIES=TOOL   # note\n'
            # rev-3 (C4): a `#` opening the word is data; whitespace after `=` ends it.
            'HASHED=#x\nBLANKED=   # note\n', encoding='utf-8')
        got = tuple(read_conf(Path(td), '.memory-tree.conf', k)
                    for k in ('MEMORY_ROOT', 'FAMILIES', 'HASHED', 'BLANKED'))
    if got == ('mem ory', 'TOOL', '#x', ''):
        passed += 1
    else:
        failed += 1
        print(f'  arm FAIL a conf value keeps no trailing comment — got {got!r}')

    # TOOL-aRepatriatedFork-29 AC6 — the bar fallback probes the TARGET's kit root, not a fixed list:
    # a runner under `vendor/gov/run-gates/` with no receipt renders that path, and two candidate
    # roots render nothing rather than a guess.
    kit_home, kit_anchor = 'run-gates', 'run-gates.sh'
    with tempfile.TemporaryDirectory() as td:
        tgt = Path(td) / 'tgt'
        for n, base in enumerate((('vendor', 'gov'), ('alt',))):
            kd = tgt.joinpath(*base, kit_home)
            kd.mkdir(parents=True)
            (kd / kit_anchor).write_text('#!/bin/sh\n', encoding='utf-8')
            if n == 0:
                one = derive_gate_runner(tgt, {})
        two = derive_gate_runner(tgt, {})
    if one == f'bash vendor/gov/{kit_home}/{kit_anchor}' and two == '':
        passed += 1
    else:
        failed += 1
        print(f'  arm FAIL the bar fallback probes the target kit root — got {one!r} then {two!r}')

    # TOOL-aRepatriatedFork-29 AC11 (closing review round 1 M1) — a FLAT runner under the prefix the
    # target's deploy.toml declares at its top level, which is where intake writes it. One arm per
    # flat candidate main used to find; `7de665e5` read the prefix out of `[answers]` and rendered none.
    # The third prefix is this engine's own tool root, DERIVED: typed, it is a kit-path literal.
    flat = []
    own_root = Path(__file__).resolve().parent.parent.name
    for pfx, rel in (('scripts', 'gate.sh'), ('scripts', kit_anchor), (own_root, kit_anchor)):
        with tempfile.TemporaryDirectory() as td:
            tgt = Path(td) / 'tgt'
            (tgt / '.governance').mkdir(parents=True)
            (tgt / '.governance' / 'deploy.toml').write_text(f'prefix = "{pfx}"\n', encoding='utf-8')
            (tgt / pfx).mkdir()
            (tgt / pfx / rel).write_text('#!/bin/sh\n', encoding='utf-8')
            flat.append((derive_gate_runner(tgt, read_deploy(tgt)[2]), f'bash {pfx}/{rel}'))
    if all(got == want for got, want in flat):
        passed += 1
    else:
        failed += 1
        print(f'  arm FAIL a flat runner under the top-level deploy prefix renders — got {flat!r}')

    # TOOL-aOrientedCast-18 — `{{ROLE_ROSTER}}` is the roles kit's `roster` verb, verbatim. The stub
    # verb sits at td/<home>/<anchor>, found through the resolver's second probe from the target's
    # root; `home` and `anchor` are joined at run time, never spelled as one path. The stub drops a
    # `ran` sentinel beside itself, so the unreached arm's "no sentinel" is proved against a stub the
    # kept-fence arm has already seen run.
    home, anchor = 'roles', 'handoff.py'
    bullets = ('- `gov-a`: the first stub role.', '- `gov-b`: the second stub role.')
    current_tpl = (f'<!-- governance-template: v{TEMPLATE_MAJOR}.4 -->\n<!-- kit:{home} -->\n'
                   f'{ONE_LINE_OPEN}\n{{{{ROLE_ROSTER}}}}\n{ONE_LINE_CLOSE}\n<!-- /kit:{home} -->\n')
    older_tpl = '<!-- governance-template: v3.5 -->\nno roster here\n'

    def write_roster_fixture(td: Path, kit: str, tpl: str, stub: str | None,
                             answered: bool = False) -> tuple[Path, Path, Path]:
        """Write the engine, target and stub verb; `stub` is 'ok', 'fail' or None for no kit."""
        eng, tgt = td / 'engine', td / 'target'
        eng.mkdir()
        (tgt / '.governance').mkdir(parents=True)
        (eng / 'playbook.kit.toml').write_text(
            '[[placeholder]]\nkey = "ROLE_ROSTER"\nclass = "derived"\nprobe = "role_roster"\n'
            f'kit = "{home}"\n', encoding='utf-8')
        (eng / 'registry.toml').write_text(f'[[entry]]\nid = "{home}"\n\n[[entry]]\nid = "lexicon"\n',
                                           encoding='utf-8')
        write_template(tgt, tpl, encoding='utf-8')
        (tgt / '.governance' / 'deploy.toml').write_text(
            f'kits = ["{kit}"]\n\n[answers]\n'
            + ('role_roster = "- answered"\n' if answered else ''), encoding='utf-8')
        kd = td / home
        if stub:
            kd.mkdir()
            tail = ("print('stub: no role file to read', file=sys.stderr)\nsys.exit(1)\n"
                    if stub == 'fail' else ''.join(f'print({b!r})\n' for b in bullets))
            (kd / anchor).write_text('import sys\nfrom pathlib import Path\n'
                                     "(Path(__file__).parent / 'ran').write_text('x')\n" + tail,
                                     encoding='utf-8')
        return eng, tgt, kd / 'ran'

    seen = {}   # case -> (body, notes, refusal or None, whether the stub ran, captured stderr)
    for case, kit, tpl, stub, answered in (('kept', home, current_tpl, 'ok', False),
                                           ('pruned', 'lexicon', current_tpl, 'ok', False),
                                           ('older', home, older_tpl, 'ok', False),
                                           ('failing', home, current_tpl, 'fail', False),
                                           ('answered', home, current_tpl, 'fail', True),
                                           ('absent', home, current_tpl, None, False)):
        with tempfile.TemporaryDirectory() as td:
            eng, tgt, ran = write_roster_fixture(Path(td), kit, tpl, stub, answered)
            err = io.StringIO()
            try:
                with contextlib.redirect_stderr(err):
                    body, notes = render(eng, Path(td), tgt)
                got = None
            except Refusal as e:
                body, notes, got = '', [], str(e)
            seen[case] = (body, notes, got, ran.is_file(), err.getvalue())

    body, _n, got, ran, _s = seen['kept']
    check_arm(got is None and ran and f'{ONE_LINE_OPEN}\n{bullets[0]}\n{bullets[1]}\n{ONE_LINE_CLOSE}'
              in body, 'a kept roles fence carries the roster verb\'s lines verbatim in its region',
              f'refused {got!r}, stub ran {ran}, body {body!r}')
    unreached = [seen['pruned'], seen['older']]
    check_arm(all(g is None and not r and not any(b in bd for b in bullets)
                  for bd, _n, g, r, _s in unreached),
              'the roster verb never runs for a pruned fence or a token-less v3.5 template',
              f'(refused, stub ran) per case {[(g, r) for _b, _n, g, r, _s in unreached]}')
    _b, _n, got, _r, said = seen['failing']
    abody, anotes, agot, _r2, _s2 = seen['answered']
    check_arm(got is not None and 'ROLE_ROSTER' in got and 'role_roster' in got
              and 'render-playbook: ROLE_ROSTER:' in said and 'stub: no role file to read' in said
              and agot is None and '- answered' in abody
              and any(n.startswith('answered  ROLE_ROSTER') and n.endswith('(probe derives nothing)')
                      for n in anotes),
              'a failing roster verb prints its reason and refuses, and an answer outranks it',
              f'refused {got!r}, stderr {said!r}; answered: refused {agot!r}, notes {anotes!r}')
    _b, _n, got, _r, said = seen['absent']
    check_arm(got is not None and 'ROLE_ROSTER' in got
              and 'render-playbook: ROLE_ROSTER:' in said and 'looked in' in said,
              'an absent roles kit prints the resolver\'s reason and refuses',
              f'refused {got!r}, stderr {said!r}')
    check_scope_arms(check_arm)
    check_kit_path_arms(check_arm)
    check_practice_arms(check_arm)
    check_override_arms(check_arm)
    check_map_arms(check_arm)
    check_preset_arms(check_arm)
    check_memory_arms(check_arm)
    check_reference_arms(check_arm)
    check_schema_path_arms(check_arm)

    if failed:
        print(f'render_playbook.selftest FAILED — {failed} of {passed + failed} arm(s)')
        return 1
    print(f'render_playbook.selftest OK — {passed} arm(s)')
    return 0


def derive_entry_aliases(target: Path, aliases: str | None) -> list[str]:
    """The aliases of the `entry-files` scope: `--aliases`, else those of `renderers.toml`'s row for it."""
    if aliases is not None:
        return aliases.split()
    names = {path: name for name, path in ALIAS_PATHS.items()}
    return [names[p] for r in load_units_module().read_renderers(target)
            if r['renderer'] == 'playbook:entry-files' for p in r['paths'] if p in names]


def check_gemini_configured(target: Path) -> bool:
    path = target / GEMINI_SETTINGS
    return path.is_file() and bool(GEMINI_CONFIGURED_RE.search(path.read_text(encoding='utf-8', errors='replace')))


def check_import_line(path: Path) -> bool:
    return bool(IMPORT_LINE_RE.search(path.read_text(encoding='utf-8', errors='replace')))


def check_same_bytes(target: Path, path: Path) -> bool:
    return path.read_bytes() == (target / CANON).read_bytes()


def check_link_target(path: Path) -> bool:
    return Path(os.readlink(path)).name == CANON


def check_entry_files(target: Path, aliases: list[str]) -> int:
    """The `entry-files` scope's compare: each alias a live link, a pointer, a copy of the canonical's bytes
    or, for gemini, its configured settings file."""
    if not (target / CANON).is_file():
        print(f'AGENT-INSTR CHECK FAILED — no canonical {CANON}')
        return 1
    reds = []
    for name in aliases:
        rel = ALIAS_PATHS.get(name)
        path = target / rel if rel else None
        if path is None:
            reds.append(f"unknown alias '{name}'")
        elif name == 'gemini' and not os.path.lexists(path):
            if not check_gemini_configured(target):
                reds.append(f'gemini: neither GEMINI.md nor {GEMINI_SETTINGS} context.fileName={CANON}')
        elif path.is_symlink():
            if not path.exists():
                reds.append(f'{rel} is a DANGLING symlink → {os.readlink(path)}')
            elif not check_link_target(path):
                reds.append(f"{rel} symlinks '{os.readlink(path)}', not {CANON}")
        elif not path.exists():
            reds.append(f"{name} alias '{rel}' missing")
        elif not (check_import_line(path) or check_same_bytes(target, path)):
            reds.append(f'{rel} is a stale copy — re-run with --force to re-sync from {CANON} (or it drifted)')
    for why in reds:
        print(f'AGENT-INSTR CHECK FAILED — {why}')
    if not reds:
        print(f'agent-instructions OK — {CANON} + aliases [{" ".join(aliases)}] correctly wired.')
    return 1 if reds else 0


def check_card_import(target: Path, aliases: list[str]) -> int:
    """`--card`'s compare: a claude pointer carries the card's import line and gemini's settings list it;
    every other alias, and Codex, is named as not delivered. A missing or unknown alias is the entry-files
    compare's red, not this one's."""
    reds = []
    for name in aliases:
        rel = ALIAS_PATHS.get(name)
        path = target / rel if rel else None
        if path is None:
            continue
        if name == 'gemini' and not os.path.lexists(path):
            settings = target / GEMINI_SETTINGS
            if check_gemini_configured(target) and not CARD_LISTED_RE.search(
                    settings.read_text(encoding='utf-8', errors='replace')):
                reds.append(f'{GEMINI_SETTINGS} context.fileName does not list {CARD}')
        elif not os.path.lexists(path):
            continue
        elif name == 'claude' and not path.is_symlink() and path.is_file() and check_import_line(path):
            if not CARD_IMPORT_RE.search(path.read_text(encoding='utf-8', errors='replace')):
                reds.append(f'{rel} lacks the card import line @{CARD}')
        else:
            print(f'card — not delivered: {name} has no native import')
    print('card — not delivered: codex has no import, and an override file would replace the charter')
    for why in reds:
        print(f'AGENT-INSTR CHECK FAILED — {why}')
    return 1 if reds else 0


def render_claude_pointer(target: Path, back: str, card: bool = False) -> str:
    """A claude pointer's bytes: the `@<canonical>` import, under `card` the card's, then a `# Compact
    instructions` section of the lines `render_unit_slots` expands for a COMPACT_SLOT slot, only where it
    selects a unit (TOOL-dWellOiledMachine-12 S9): the harness re-reads root `CLAUDE.md` after a compaction.
    A unit the slot reaches only through `reader.every` is left out, since `AGENTS.md` already loads it, so
    the section is the units scoped to it and their amendments. With none the pointer is its imports alone."""
    import overlay
    imports = f'@{back}\n' + (f'@{CARD}\n' if card else '')
    placed: list = []
    render_unit_slots(f'<!-- units: {COMPACT_SLOT} -->', target, [], placed)
    if not placed:
        return imports
    iu = load_units_module()
    every = {u.tag for u in (*iu.read_units(target), *overlay.read_overlay(target).units)
             if COMPACT_SLOT not in u.scope and not overlay.derive_edge_targets(u)}
    lines = [line for tag, line in placed if tag not in every]
    return imports + (f'\n{COMPACT_HEADING}\n\n' + '\n'.join(lines) + '\n' if lines else '')


def write_pointer_or_copy(target: Path, name: str, rel: str, back: str, card: bool = False) -> None:
    """A claude alias's pointer, `render_claude_pointer`'s bytes, and any other alias's copy of the
    canonical's bytes."""
    path = target / rel
    if name == 'claude':
        text = render_claude_pointer(target, back, card)
        path.unlink(missing_ok=True)
        path.write_bytes(text.encode('utf-8'))
        print(f'  + {rel} (@{back} import{" and the card" if card else ""}'
              f'{" and the compact instructions" if COMPACT_HEADING in text else ""})')
    else:
        path.unlink(missing_ok=True)
        shutil.copyfile(target / CANON, path)
        print(f'  + {rel} (copy — no native pointer; drift re-syncs with --force)')


def write_entry_file(target: Path, name: str, mode: str, force: bool, card: bool = False) -> str | None:
    """One alias wired, or found wired, returning the file its lock row names; None on a refusal it printed.
    Under `card` a pointer is current only holding the card's import too, and gemini's settings listing it."""
    def print_refusal(why: str) -> None:
        print(f'AGENT-INSTR wire FAILED — {why}')

    rel = ALIAS_PATHS.get(name)
    if rel is None:
        return print_refusal(f"unknown alias '{name}'")
    # ponytail: the card rides pointer mode only; a symlink mode's pointer fallback is the one-line pointer,
    # which `check_card_import` then reds.
    card = card and mode == 'pointer'
    path = target / rel
    held = os.path.lexists(path)
    back = '../' * rel.count('/') + CANON
    settings = target / GEMINI_SETTINGS
    if name == 'gemini' and not held and check_gemini_configured(target) and not (
            card and not CARD_LISTED_RE.search(settings.read_text(encoding='utf-8', errors='replace'))):
        print(f'  = {GEMINI_SETTINGS} (context.fileName, current)')
        return GEMINI_SETTINGS
    one_line = False
    if path.is_symlink():
        if path.exists() and check_link_target(path):
            print(f'  = {rel} (symlink, current)')
            return rel
    elif name == 'claude' and path.is_file() and check_import_line(path):
        # S9: a claude pointer is current only holding its render's bytes, the compact section included; one
        # holding the scope's imports alone, or them with a prior section, is rewritten without --force.
        want = render_claude_pointer(target, back, card).encode('utf-8')
        have = path.read_bytes()
        if have == want:
            print(f'  = {rel} (pointer, current)')
            return rel
        head = have.split(f'\n{COMPACT_HEADING}\n'.encode('utf-8'), 1)[0]
        one_line = head in (want.split(f'\n{COMPACT_HEADING}\n'.encode('utf-8'), 1)[0], f'@{back}\n'.encode('utf-8'))
        if not one_line and not force:
            return print_refusal(f'{rel} imports {CANON} but holds lines its render does not: move them into '
                                 f'{CANON}, then pass --force, which replaces the file')
    elif path.is_file() and check_import_line(path) and not (
            card and not CARD_IMPORT_RE.search(path.read_text(encoding='utf-8', errors='replace'))):
        print(f'  = {rel} (pointer, current)')
        return rel
    elif path.is_file() and check_same_bytes(target, path):
        print(f'  = {rel} (copy, current)')
        return rel
    elif card and path.is_file():
        # the fork record's F3: the scope's own one-line pointer is rewritten without --force, nothing wider
        one_line = path.read_bytes() == f'@{back}\n'.encode('utf-8')
    if held and not force and not one_line:
        return print_refusal(f'{rel} exists and is not {CANON} wiring — run `core.py adopt instructions` to keep '
                             f'its text as a legacy block and wire it, or pass --force to replace it')
    path.parent.mkdir(parents=True, exist_ok=True)
    if name == 'gemini' and mode == 'pointer':
        names = f'["{CANON}", "{CARD}"]' if card else f'"{CANON}"'
        shown = names if card else CANON
        if settings.is_file():
            return print_refusal(f'gemini: {GEMINI_SETTINGS} exists without context.fileName={shown} — merge '
                                 f'"context":{{"fileName":{names}}} in by hand (JSON can\'t be safely auto-merged)')
        settings.parent.mkdir(parents=True, exist_ok=True)
        settings.write_bytes(f'{{\n  "context": {{\n    "fileName": {names}\n  }}\n}}\n'.encode('utf-8'))
        print(f'  + {GEMINI_SETTINGS} (context.fileName={shown})')
        return GEMINI_SETTINGS
    if mode == 'symlink':
        path.unlink(missing_ok=True)
        try:
            os.symlink(back, path)
            linked = path.exists()
        except OSError:
            linked = False
        if linked:
            print(f'  + {rel} → {back} (symlink)')
            return rel
        print('  ! symlink unavailable/dangling (Windows Developer Mode?) — falling back')
        write_pointer_or_copy(target, name, rel, back)
    elif mode == 'copy':
        path.unlink(missing_ok=True)
        shutil.copyfile(target / CANON, path)
        print(f'  + {rel} (copy — drift re-syncs with --force)')
    else:
        write_pointer_or_copy(target, name, rel, back, card)
    return rel


def run_entry_files(target: Path, aliases: list[str], mode: str, force: bool, card: bool = False) -> int:
    """The `entry-files` scope's write: each alias wired, its lock row recorded; 1 when one refused. Under
    `card` the card's compare runs last, naming each alias left out."""
    if not (target / CANON).is_file():
        raise Refusal(f'no {CANON} to wire: render the charter, or give the adopter a --source')
    iu, rc = load_units_module(), 0
    for name in aliases:
        rel = write_entry_file(target, name, mode, force, card)
        if rel is None:
            rc = 1
        else:
            iu.write_lock_row(target, rel, derive_renderer_label(), '')
    return max(rc, check_card_import(target, aliases)) if card else rc


def run_claims_scope(target: Path) -> int:
    """The `claims` scope: the parity gate's three arms, run where the tree under check holds it."""
    gate = target / load_units_module().derive_kit_prefix() / PARITY_GATE
    bash = resolve_bash(gate) if gate.is_file() else None
    if bash is None:
        print(f'render-playbook: red · claims · no bash ran {gate.as_posix()} · remedy: the claims scope is gov\'s '
              f'and needs that gate')
        return 1
    sys.stdout.flush()
    return subprocess.run([bash, gate.as_posix()], cwd=target, stdin=subprocess.DEVNULL).returncode


# ------------------------------------------------------------------------- the messages scope
def read_message_sections(template: Path, lead: str, target: Path) -> list[tuple[str, list[str]]]:
    """TOOL-dWellOiledMachine-21 S1: `(key, lines)` per `## <key>` section of `template`, its non-blank lines,
    none where the template is absent. A key outside `<lead>.<a>.<b>[.<c>]` (`harness.<script>.<stage>`
    exactly), a key twice, and a line that is neither a heading, blank, a units line nor a slot line refuse."""
    if not template.is_file():
        return []
    rel = Path(os.path.relpath(template, target)).as_posix()  # gov:one-root — the caller joins the template onto the target
    iu, out = load_units_module(), []
    for n, line in enumerate(template.read_text(encoding='utf-8').splitlines(), 1):
        line = line.rstrip()
        if not line:
            continue
        if line.startswith('## '):
            key = line[3:].strip()
            segs = key.split('.')
            fault = iu.check_tag_entry(f'message.{key}')
            if fault or segs[0] != lead or not (3 <= len(segs) <= (3 if lead == 'harness' else 4)):
                raise Refusal(f'{rel}:{n}: `{key}` is no {lead} message key '
                              f'({fault or f"spell it {lead}." + ("<script>.<stage>" if lead == "harness" else "<pack>.<rule>[.<site>]")})')
            if any(k == key for k, _l in out):
                raise Refusal(f'{rel}:{n}: the section `{key}` is written twice')
            out.append((key, []))
        elif out and (UNIT_SLOT_RE.fullmatch(line) or MESSAGE_SLOT_RE.fullmatch(line)):
            out[-1][1].append(line)
        else:
            raise Refusal(f'{rel}:{n}: a message template holds only `## <key>` headings, units lines and slot '
                          f'lines, not `{line}`')
    return out


def render_message_section(key: str, lines: list[str], units: list, records: list, read_key, target: Path) -> tuple:
    """S4: one section's `(text, slots, kit)`: each units line, which selects the section's own `message.<key>`,
    as `render_units` over the units whose `scope` holds that selector, in `derive_unit_selection`'s order, no
    overlay and no `reader.every` unit among them (section 8 F5); each slot line as `{<name>}`. A retired
    unit, a section selecting no unit, units of two kits and a slot named twice refuse."""
    iu = load_units_module()
    out, slots, kits = [], [], set()
    for line in lines:
        slot = MESSAGE_SLOT_RE.fullmatch(line)
        if slot:
            if slot.group(1) in slots:
                raise Refusal(f'the section `{key}` declares the slot `{slot.group(1)}` twice')
            slots.append(slot.group(1))
            out.append('{%s}' % slot.group(1))
            continue
        selector = UNIT_SLOT_RE.fullmatch(line).group(1)
        if selector != f'message.{key}':
            raise Refusal(f'the section `{key}` selects `{selector}`; a section selects its own message.{key}')
        chosen = iu.derive_unit_selection([u for u in units if selector in u.scope], selector)
        for u in chosen:
            status = iu.derive_status(u.tag, records)
            if status != 'active':
                raise Refusal(f'the section `{key}` selects {u.tag}, whose status is {status}: a template '
                              f'selects active units only')
        try:
            out += [iu.render_unit(u, read_key, target) for u in chosen]
        except iu.UnitRowError as e:
            raise Refusal(str(e)) from None
        kits |= {Path(u.path).parent.as_posix() for u in chosen}
    if not kits:
        raise Refusal(f'the section `{key}` selects no unit: scope a unit of its kit to message.{key}')
    if len(kits) > 1:
        raise Refusal(f'the section `{key}` selects units of {len(kits)} kits, {", ".join(sorted(kits))}: '
                      f'a message is one kit\'s')
    return '\n'.join(out), slots, kits.pop()


def read_harness_scripts(target: Path) -> dict[str, str]:
    """S4: `{script: path}` of the tracked `*.js` files holding a HARNESS_OPEN line, a script's `.template.js`
    before its render. Two scripts of one name and kind refuse."""
    done = subprocess.run(['git', '-C', str(target), 'grep', '-l', '-z', '-F', '-e', HARNESS_OPEN, '--', '*.js'],
                          capture_output=True, stdin=subprocess.DEVNULL)
    if done.returncode not in (0, 1):
        raise Refusal(f'git grep for the harness regions failed: {done.stderr.decode("utf-8", "replace").strip()}')
    found = {}
    for rel in sorted(p for p in done.stdout.decode('utf-8', 'replace').split('\0') if p):
        lines = (target / rel).read_text(encoding='utf-8').splitlines()
        if not any(ln.strip() == HARNESS_OPEN for ln in lines):
            continue
        name = Path(rel).name
        tpl = name.endswith('.template.js')
        script = name[:-len('.template.js')] if tpl else name[:-len('.js')]
        held = found.get(script)
        if held and held.endswith('.template.js') == tpl:
            raise Refusal(f'{held} and {rel} both hold the harness region of a script named {script}')
        if held is None or tpl:
            found[script] = rel
    return found


def read_fill_block(engine_dir: Path) -> str:
    """S5: the hooks kit's `// >>> fillSlots` block of `render-message.js`, which each harness region carries."""
    try:
        hooks = resolve_kit_dir('hooks', 'render-message.js', engine_dir)
    except LookupError as e:
        raise Refusal(f'a harness region carries the fill of render-message.js, and {e}') from None
    text = (hooks / 'render-message.js').read_text(encoding='utf-8').replace('\r\n', '\n')
    m = re.search(r'^// >>> fillSlots\n.*?^// <<< fillSlots$', text, re.M | re.S)
    if not m:
        raise Refusal(f'{(hooks / "render-message.js").as_posix()} holds no `// >>> fillSlots` block')
    return m.group(0)


def build_message_region(text: str, prompts: dict, fill: str, rel: str) -> str:
    """S4, S6: `text` with its harness region rewritten: `PROMPTS`, the fill block and `renderHarnessPrompt`."""
    lines = text.replace('\r\n', '\n').split('\n')
    a = next(i for i, ln in enumerate(lines) if ln.strip() == HARNESS_OPEN)
    b = next((i for i in range(a + 1, len(lines)) if lines[i].strip() == HARNESS_CLOSE), None)
    if b is None:
        raise Refusal(f'{rel}: its harness region opens with {HARNESS_OPEN} and never closes with {HARNESS_CLOSE}')
    body = [HARNESS_OPEN, 'const PROMPTS = ' + json.dumps(dict(sorted(prompts.items())), indent=2, ensure_ascii=False),
            fill, HARNESS_RENDER, HARNESS_CLOSE]
    return '\n'.join(lines[:a] + body + lines[b + 1:])


def run_messages_scope(engine_dir: Path, target: Path, check: bool) -> int:
    """The `messages` scope (TOOL-dWellOiledMachine-21 S4): each `hooks.` section of the hook-message template into
    its kit's `messages.json`, and each `harness.<script>.` section of the harness-prompt template into that
    script's region; written, or with `check` compared, exit 1 naming each file that differs. A tracked table
    no section fills, and a region no section names, are rendered empty both ways: deleted, or red."""
    iu = load_units_module()
    tdir = resolve_tree_engine_dir(target) / 'templates'
    sections = {lead: read_message_sections(tdir / name, lead, target) for lead, name in MESSAGE_TEMPLATES.items()}
    tables, prompts = {}, {}
    if any(sections.values()):
        from policy_value import read_policy_value
        read_key = functools.partial(read_policy_value, root=target)
        try:
            units, records = iu.read_units(target), iu.read_change_records(target)
        except (ValueError, OSError) as e:   # UnitRowError, LevelError
            raise Refusal(f'the units a message selects are unreadable: {e}') from None
        for lead, secs in sections.items():
            for key, lines in secs:
                text, slots, kit = render_message_section(key, lines, units, records, read_key, target)
                if lead == 'hooks':
                    tables.setdefault(f'{kit}/{MESSAGES_TABLE}', {})[key] = {'text': text, 'slots': slots}
                else:
                    prompts.setdefault(key.split('.')[1], {})[key] = {'text': text, 'slots': slots}
    want = {rel: json.dumps({'schema': 1, 'messages': dict(sorted(rows.items()))}, indent=2, ensure_ascii=False) + '\n'
            for rel, rows in tables.items()}
    prefix = iu.derive_kit_prefix()
    held = [p for p in iu.run_git(target, 'ls-files', '-z', '--', f':(glob){prefix + "/" if prefix else ""}*/{MESSAGES_TABLE}')
            .split('\0') if p]
    orphans = sorted(p for p in held if p not in want)
    scripts = read_harness_scripts(target)
    gone = sorted(s for s in prompts if s not in scripts)
    if gone:
        raise Refusal(f'the harness section(s) of {", ".join(gone)} name a script holding no {HARNESS_OPEN} region')
    fill = read_fill_block(engine_dir) if scripts else ''
    for script, rel in sorted(scripts.items()):
        want[rel] = build_message_region((target / rel).read_text(encoding='utf-8'), prompts.get(script, {}), fill, rel)
    if not want and not orphans:
        print('render-playbook: messages · unarmed: no message section, table or harness region in this tree')
        return 0
    drift = [rel for rel, text in sorted(want.items()) if not (target / rel).is_file()
             or (target / rel).read_text(encoding='utf-8').replace('\r\n', '\n') != text]
    if check:
        for rel in drift:
            print(f'render-playbook: messages · DRIFT {rel}: it differs from a render of the message templates and '
                  f'their units; run --render-scope messages')
        for rel in orphans:
            print(f'render-playbook: messages · ORPHAN {rel}: no message section selects a unit of its kit; run '
                  f'--render-scope messages')
        print(f'render-playbook: messages · {len(want)} file(s) checked · {len(drift) + len(orphans)} drifted')
        return 1 if drift or orphans else 0
    for rel in drift:
        (target / rel).parent.mkdir(parents=True, exist_ok=True)
        (target / rel).write_text(want[rel], encoding='utf-8', newline='\n')
    for rel in orphans:
        (target / rel).unlink()
    print(f'render-playbook: messages · wrote {len(drift)} of {len(want)} file(s)'
          + ''.join(f'\n  wrote   {rel}' for rel in drift) + ''.join(f'\n  removed {rel}' for rel in orphans))
    return 0


# ------------------------------------------------------------------------- the runbook scope
def read_runbook_target(root: Path) -> tuple[str, str, str]:
    """DEPL-dShippedRelease-9 S2: `(path, open marker, close marker)` of the one `playbook:runbook` row of the tree's
    `renderers.toml`, which names one file and its region; Refusal otherwise."""
    iu = load_units_module()
    rows = [r for r in iu.read_renderers(root) if r['renderer'] == iu.RUNBOOK_RENDERER]
    if len(rows) != 1 or len(rows[0]['paths']) != 1 or not rows[0]['region']:
        raise Refusal(f'runbook · {iu.RENDERERS_TABLE} holds {len(rows)} [[target]] row(s) of {iu.RUNBOOK_RENDERER}, '
                      f'where the scope reads one, naming one path and its region')
    return rows[0]['paths'][0], f'<!-- {rows[0]["region"]} -->', f'<!-- /{rows[0]["region"]} -->'


def render_runbook_argv(kit: str, desc: dict, argv: list) -> str:
    """One argv as a cell: its tokens in angle brackets, `{kit}` the descriptor's `home` under the prefix. Refusal
    naming the kit and the token on a token no install step of the table answers."""
    home = str(desc.get('home') or '.').strip('/')
    held = dict(RUNBOOK_TOKENS)
    if home != '.' and not desc.get('home_root_relative'):
        held['kit'] = f'<prefix>/{home}'
    text = ' '.join(str(a) for a in argv)
    for token, shown in held.items():
        text = text.replace('{%s}' % token, shown)
    left = re.search(r'\{[^{}]*\}|[{}]', text)
    if left:
        raise Refusal(f'runbook · the kit {kit} declares an argv holding {left.group(0)}, which the operator order does '
                      f'not render: it renders ' + ', '.join('{%s}' % t for t in (*RUNBOOK_TOKENS, 'kit')))
    return '`%s`' % text.replace('|', '\\|')


def render_runbook_order(rows: list[dict]) -> str:
    """S3: the operator order, one table row per kit of `rows`, `kit_factory.read_kit_rows`' own, in their order: a
    kit no target receives last, with no number and its reason. Pure: the descriptors' text alone decides it."""
    descs = {r['id']: r['desc'] for r in rows}

    def render_text(value) -> str:
        return ' '.join(str(value or '').split()).replace('|', '\\|')

    def render_install(kit: str) -> str:
        adopt = descs[kit].get('adopt') or {}
        source = adopt.get('via', kit)
        if source not in descs:
            raise Refusal(f'runbook · the kit {kit} is adopted via {source!r}, which no descriptor holds')
        argv = (descs[source].get('adopt') or {}).get('argv')
        return (render_runbook_argv(source, descs[source], argv) if argv
                else 'conditional' if descs[kit].get('selectable') == 'conditional' else '—')

    out = ['| ' + ' | '.join(RUNBOOK_COLUMNS) + ' |', '|---' * len(RUNBOOK_COLUMNS) + '|']
    placed = 0
    for kit in sorted(descs, key=lambda k: descs[k].get('installable') is False):   # stable: the order within each
        desc = descs[kit]
        head = [f'`{kit}`', render_text(desc.get('purpose')), ', '.join(f'`{r}`' for r in desc.get('requires') or ()) or '—']
        if desc.get('installable') is False:
            cells = ['—', *head, f'not installable: {render_text(desc.get("why_not_installable"))}', '—', '—']
        else:
            placed += 1
            check = (desc.get('check') or {}).get('argv')
            cells = [str(placed), *head, render_install(kit),
                     ' ; '.join(render_runbook_argv(kit, desc, r['argv']) for r in desc.get('regenerate') or ()
                                if r.get('argv')) or '—',
                     render_runbook_argv(kit, desc, check) if check else '—']
        out.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(out) + '\n'


def build_runbook_region(root: Path, marks: tuple[str, str]) -> str:
    """The region's body over the descriptors of the tree at `root`: each column's keys held to that tree's own
    `kit-schema.toml` first, so a renamed key refuses and never blanks a cell, then the render, which may hold neither
    marker of `marks` anywhere: `set_region` reads a line's start alone, and a purpose sits inside a row."""
    import kit_factory as kf
    import overlay_rows
    from overlay import OverlayRefused
    schema = load_units_module().derive_kit_file(root, kf.SCHEMA).relative_to(root).as_posix()
    try:
        fields = overlay_rows.read_schema_file(root, schema, kf.KIND, (*overlay_rows.FIELD_KEYS, 'type', 'required'),
                                               seat_owed=False)['fields']
        for name, keys in zip(RUNBOOK_COLUMNS, RUNBOOK_KEYS, strict=True):
            for key in keys:
                if key not in fields:
                    raise Refusal(f'runbook · the column {name} reads the descriptor key `{key}`, which {schema} '
                                  f'declares no field for')
        rows = kf.read_kit_rows(root)
    except (kf.KitRefused, OverlayRefused) as e:
        raise Refusal(f'runbook · {e}') from None
    body = render_runbook_order(rows)
    for mark in marks:
        if mark in body:
            raise Refusal(f'runbook · a descriptor\'s text holds the marker {mark}, which would sit inside its own region')
    return body


def read_runbook(root: Path) -> tuple[str, str, tuple[str, str], str] | None:
    """`(path, text, markers, body)`: the runbook as its bytes read, and the region a render gives it; None, with one
    line, where the tree holds no such file, which is every adopter's, before any descriptor is read."""
    rel, *marks = read_runbook_target(root)
    path = root / rel
    if not path.is_file():
        print(f'runbook: no target in this tree — {rel} is gov\'s own')
        return None
    text = path.read_bytes().decode('utf-8')   # bytes: a text-mode read would lose each line's own ending
    try:
        read_region(text, *marks)
    except RegionError as e:
        raise Refusal(f'runbook · {rel} · {e}') from None
    return rel, text, tuple(marks), build_runbook_region(root, tuple(marks))


def write_runbook_order(root: Path) -> int:
    """S2, S10: the region written, its lines given the ending of the open marker's line, and no byte outside the pair
    nor lock row moved. The whole render is made before the one write, and an equal one writes nothing."""
    held = read_runbook(root)
    if held is None:
        return 0
    rel, text, marks, body = held
    lines = text.split('\n')
    if lines[scan_pair(lines, *marks)[0]].endswith('\r'):
        body = body.replace('\n', '\r\n')
    new = set_region(text, *marks, body)
    if new != text:
        (root / rel).write_bytes(new.encode('utf-8'))
    print(f'runbook: {rel} · {body.count(chr(10)) - 2} kit row(s) · {"wrote the region" if new != text else "current"}')
    return 0


def check_runbook_order(root: Path) -> int:
    """S4, render parity: the lines between the pair against a fresh render, each one's trailing CR aside, 1 with one
    line naming the first that differs and where in it. It writes nothing, and reads no byte outside the pair."""
    held = read_runbook(root)
    if held is None:
        return 0
    rel, text, marks, body = held
    found = [ln.removesuffix('\r') for ln in read_region(text, *marks)]
    want = body.split('\n')[:-1]
    if found == want:
        print(f'runbook: {rel} · {len(want) - 2} kit row(s) · the region matches a fresh render')
        return 0

    def derive_split(a, b) -> int:   # where two sequences first differ, the shorter one's length where it opens the other
        return next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))

    n = derive_split(found, want)
    a, b = (ln[n] if n < len(ln) else '' for ln in (found, want))
    at = derive_split(a, b)
    first = scan_pair(text.split('\n'), *marks)[0] + 2   # the 1-based line under the open marker
    print(f'runbook: red · {rel} · {marks[0]} · line {first + n}, character {at + 1}: it reads {a[at:at + 60]!r} where a fresh render '
          f'reads {b[at:at + 60]!r} · remedy: change the kit\'s descriptor, never this region, then run '
          f'render_playbook.py --render-scope runbook')
    return 1


def run_check_render(engine_dir: Path, gov_root: Path, target: Path, charter_path: Path,
                     scope: str | None, aliases: str | None, card: bool = False) -> int:
    """`--check-render`: one scope's compare, or with no scope the render gate: every scope, each instruction
    file's one renderer of record, the status arm, and the legacy list under `instructions.legacy`."""
    def check_entry_scope() -> int:
        entry = derive_entry_aliases(target, aliases)
        return max(check_entry_files(target, entry), check_card_import(target, entry) if card else 0)

    if scope == 'entry-files':
        return check_entry_scope()
    if scope == 'claims':
        return run_claims_scope(target)
    if scope == 'messages':
        return run_messages_scope(engine_dir, target, True)
    if scope == 'runbook':
        return check_runbook_order(target)
    iu = load_units_module()
    from policy_value import PolicyRefused, read_policy_value
    rc = max(run_charter_scope(engine_dir, gov_root, target, charter_path, True),
             check_entry_scope(), run_claims_scope(target), run_messages_scope(engine_dir, target, True),
             check_runbook_order(target))
    reds = iu.check_renderers(target)
    try:
        iu.read_change_records(target)
    except iu.UnitRowError as e:
        reds.append(f'render-playbook: red · status · {e}')
    try:
        reds += iu.check_legacy(target, read_policy_value("instructions.legacy", target)[0][0])
    except PolicyRefused as e:
        reds.append(f'render-playbook: red · instructions.legacy · {e.line} · remedy: repair the committed '
                    f'policy file; a refused read grades under no default')
    except RuntimeError as e:  # the tag index's TagError: a legacy list the ledger factory refuses (TOOL-dWitnessedBar-18 S5)
        print(f'render-playbook: REFUSED — the legacy list · {e}', file=sys.stderr)
        return 2
    for red in reds:
        print(red)
    print(f'render-playbook: gate · {len(reds)} red in the table, the status arm and the legacy list')
    return rc or (1 if reds else 0)


# ------------------------------------------------------------------------- the reference pages
def resolve_tree_engine_dir(root) -> Path:
    """This kit's directory in the tree at `root`: the tool root `derive_kit_prefix` names, then this engine's
    own directory name. Every adapter reads the tree it is handed, never this engine's own."""
    return Path(root) / load_units_module().derive_kit_prefix() / Path(__file__).resolve().parent.name


def read_policy_reference_rows(root) -> dict:
    """Every `[[key]]` row of the policy catalogue in the tree at `root`, by `name`, with the `summary` and the
    `usage` it carries, a field the row lacks absent. The kit is found through `resolve_kit_dir`, and the
    catalogue parsed here: a kit never imports a sibling kit. No policy kit answers no row."""
    try:
        kit = resolve_kit_dir('policy', 'catalogue.toml', resolve_tree_engine_dir(root))
    except LookupError:
        return {}
    rows = tomllib.loads((kit / 'catalogue.toml').read_text(encoding='utf-8')).get('key', [])
    return {r['name']: {k: r[k] for k in ('summary', 'usage') if r.get(k)}
            for r in rows if isinstance(r, dict) and isinstance(r.get('name'), str) and r['name']}


def read_drive_reference_rows(root) -> dict:
    """One `synopsis` row per stage and role of the drive rows the deploy at `root` selects, in render order:
    its tag `drive.<stage>.<role>`, its `summary` the rows' `when` clauses joined by `; `, its `usage` their
    distinct commands, one per line. `read_drive` is handed that tree's kit, so each side reads its own
    descriptors; a tree with no deploy answers no row."""
    if not (Path(root) / '.governance' / 'deploy.toml').is_file():
        return {}
    rows, _workflows = load_units_module().read_drive(Path(root), resolve_tree_engine_dir(root))
    groups: dict = {}
    for r in rows:
        g = groups.setdefault(f"drive.{r.get('stage', '')}.{r.get('role', '')}", {'when': [], 'command': []})
        g['when'] += [r['when']] if r.get('when') else []
        g['command'] += [r['command']] if r.get('command') and r['command'] not in g['command'] else []
    return {tag: {'shape': 'synopsis', **({'summary': '; '.join(g['when'])} if g['when'] else {}),
                  **({'usage': '\n'.join(g['command'])} if g['command'] else {})} for tag, g in groups.items()}


def read_kind_reference_rows(root) -> dict:
    """Each `[[kind]]` row of the kinds register in the tree at `root`, by `tag`, as a `synopsis` row with the
    `summary` and the `usage` it carries (section 8 F9), a field the row lacks absent."""
    load_units_module()
    import core
    rows = core.read_toml_rows(resolve_tree_engine_dir(root) / 'kinds.toml', 'kind') or []
    return {r['tag']: {'shape': 'synopsis', **{k: r[k] for k in ('summary', 'usage') if r.get(k)}}
            for r in rows if isinstance(r.get('tag'), str) and r['tag']}


def read_unit_reference_rows(root) -> dict:
    """Each gov unit in the tree at `root` carrying a `usage`, by `tag`, as a `synopsis` row: its `text` the
    `summary`, its `usage` the usage."""
    return {u.tag: {'shape': 'synopsis', **({'summary': u.text} if u.text else {}), 'usage': u.usage}
            for u in load_units_module().read_units(Path(root)) if u.tag and u.usage}


def read_drive_members(root) -> set:
    """The step gate's `drive` class: each stage and role's tag `read_drive_reference_rows` returns."""
    return set(read_drive_reference_rows(root))


def read_kind_members(root) -> set:
    """The step gate's `kind` class: each kind's tag in the register at `root`."""
    return set(read_kind_reference_rows(root))


def read_unit_usage_members(root) -> set:
    """The step gate's `unit-usage` class: each gov unit tag carrying a `usage` at `root`."""
    return set(read_unit_reference_rows(root))


def write_drive_plant(clone) -> str:
    """The `drive` class's plant: the `[[drive]]` table of the first stage and role, in render order, that holds
    one row across the selected kits, taken out of its descriptor and staged. -> its member id."""
    clone = Path(clone)
    eng = resolve_tree_engine_dir(clone)
    iu = load_units_module()
    rows, _workflows = iu.read_drive(clone, eng)
    tags = [f"drive.{r.get('stage', '')}.{r.get('role', '')}" for r in rows]
    pick = next((i for i, t in enumerate(tags) if tags.count(t) == 1), None)
    if pick is None:
        raise ValueError('the drive plant found no stage and role holding one drive row')
    reg = tomllib.loads(read_input(resolve_declaration_paths(eng, eng)[1], 'the govkit registry'))
    spelled = {e.get('id'): e.get('descriptor', '') for e in reg.get('entry', [])}
    path = resolve_kit_descriptor(eng, spelled.get(rows[pick]['kit'], ''))
    lines = path.read_bytes().decode('utf-8').splitlines(keepends=True)
    i = [n for n, ln in enumerate(lines) if ln.strip() == '[[drive]]'][rows[pick]['row'] - 1]
    j = next((n for n in range(i + 1, len(lines)) if lines[n].startswith('[')), len(lines))
    path.write_bytes(''.join(lines[:i] + lines[j:]).encode('utf-8'))
    iu.run_git(clone, 'add', '-u')
    return f'drive:{tags[pick]}'


def write_kind_plant(clone) -> str:
    """The `kind` class's plant: the register's last `[[kind]]` table taken out and staged. -> its member id."""
    path = resolve_tree_engine_dir(clone) / 'kinds.toml'
    lines = path.read_bytes().decode('utf-8').splitlines(keepends=True)
    heads = [n for n, ln in enumerate(lines) if ln.strip() == '[[kind]]']
    if not heads:
        raise ValueError('the kind plant found no [[kind]] table in the register')
    tag = tomllib.loads(''.join(lines[heads[-1]:]))['kind'][0]['tag']
    path.write_bytes(''.join(lines[:heads[-1]]).encode('utf-8'))
    load_units_module().run_git(clone, 'add', '-u')
    return f'kind:{tag}'


def write_unit_usage_plant(clone) -> str:
    """The `unit-usage` class's plant: the first gov unit row carrying a `usage` taken out of its manifest and
    staged, as `pins.write_unit_plant` takes out the `unit` class's first. -> its member id."""
    iu = load_units_module()
    u = next((u for u in iu.read_units(Path(clone)) if u.tag and u.usage), None)
    if u is None:
        raise ValueError('the unit-usage plant found no gov unit row carrying a usage')
    iu.remove_unit_row(clone, u)
    return f'unit-usage:{u.tag}'


def read_fingerprint_lines(engine_dir: Path, root: Path) -> dict:
    """{member id: (fingerprint, [page, ...])} as the docs leg's `--fingerprints` prints them over `root`, run in
    a child process, so the fingerprint and the anchor read each have one computation (section 8 F2)."""
    try:
        leg = resolve_kit_dir('govkit', 'docs_leg.py', engine_dir) / 'docs_leg.py'
    except LookupError as e:
        raise Refusal(f'the reference pages take their fingerprints from the docs leg, and {e}') from None
    p = subprocess.run([sys.executable, str(leg), '--fingerprints'], cwd=str(root), capture_output=True,
                       text=True, encoding='utf-8', errors='replace')
    if p.returncode != 0:
        raise Refusal(f'docs_leg.py --fingerprints exited {p.returncode}: {(p.stdout + p.stderr).strip()[-400:]}')
    out = {}
    for ln in p.stdout.splitlines():
        parts = ln.split('\t')
        if len(parts) == 3:
            out[parts[0]] = (parts[1], [] if parts[2] == '-' else parts[2].split(','))
    return out


def load_reference_reader(root: Path, spelled: str, at: str):
    """The function a `reader` value `<path under the tool root>:<function>` names, loaded from `root`'s tree by
    path, this engine answering its own path with its own module."""
    import importlib.util
    path_s, _sep, fn = str(spelled).rpartition(':')
    if not path_s or not fn:
        raise Refusal(f"{at}: '{spelled}' is not `<path>:<function>`")
    prefix = load_units_module().derive_kit_prefix()   # puts this engine's directory on the path
    from tag_index import resolve_prefix_token
    path = (root / resolve_prefix_token(path_s, prefix)).resolve()
    try:
        if path == Path(__file__).resolve():
            mod = sys.modules[__name__]
        else:
            spec = importlib.util.spec_from_file_location(f'reference_reader_{path.stem}', path)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
    except Exception as e:  # any failure to import is "will not load", named
        raise Refusal(f"{at}: '{spelled}' will not load: {type(e).__name__}: {e}") from None
    f = getattr(mod, fn, None)
    if not callable(f):
        raise Refusal(f"{at}: '{spelled}' names no function {fn}")
    return f


def render_reference_page(decl_rel: str, ref: dict, rows: dict, fps: dict, policy: bool) -> str:
    """One reference page: a section per row, its tag, its `summary`, its `usage` in a `text` fence under the
    docs leg's anchor; a member another page anchors is a link there. A row lacking a field refuses, but on the
    policy schema's page, which lists those by name under one counted heading."""
    load_units_module()   # puts this engine's directory on the path
    from tag_index import resolve_prefix_token
    page = ref['page']
    out = [f"<!-- gov:rendered from {decl_rel} {ref['registry']}; edit the registry, not this page -->"]
    out += [f"<!-- unit: {ref['unit']} -->"] if ref.get('unit') else []
    out += [f'# {Path(page).stem.capitalize()}', '']
    missing = []
    for tag, row in rows.items():
        lack = [k for k in ('summary', 'usage') if not row.get(k)]
        if lack and policy:
            missing.append(tag)
            continue
        if lack:
            raise Refusal(f"{ref['registry']} row {tag}: no {lack[0]}, so its section on {page} cannot render")
        hits = [(mid, v) for mid, v in fps.items() if mid.split(':', 1)[-1] == tag]
        if len(hits) != 1:
            raise Refusal(f"{ref['registry']} row {tag}: the docs leg's --fingerprints prints "
                          f"{'no' if not hits else len(hits)} member line(s) for it, so its anchor has no one fingerprint")
        mid, (fp, pages) = hits[0]
        elsewhere = [p for p in pages if p != page]
        out.append(f'## `{tag}`')
        if elsewhere:
            out += [f'Documented on [{elsewhere[0]}]({derive_page_link(elsewhere[0], page)}).', '']
            continue
        usage = resolve_prefix_token(row['usage'], '<prefix>')
        # PLAY-dOrderedCharter-76 F6: a summary's `<`, `>` and `&` escaped, so `<prefix>` shows rather than reading as a tag
        summary = str(row['summary']).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        out += [f'<!-- usage: {mid} {fp} -->', summary, '', '```text', usage, '```', '']
    if missing:
        out += [f'## {UNSUMMARISED_HEADING} ({len(missing)})', *[f'- `{t}`' for t in missing], '']
    return '\n'.join(out).rstrip('\n') + '\n'


def derive_page_link(dest: str, page: str) -> str:
    """`dest`, a repository path, as a link relative to the folder `page` sits in."""
    import posixpath
    return posixpath.relpath(dest, posixpath.dirname(page))


def render_reference_pages(engine_dir: Path, root: Path, check: bool, fps: dict | None = None) -> int:
    """`--reference`: each page `references.toml` beside `engine_dir` declares, rendered from its reader over
    `root` and written, or with `check` compared, exit 1 naming each page that differs. An orphan page under
    `help/reference/`, a declared registry with no rows and a reader that will not load refuse first."""
    decl = engine_dir / REFERENCES_TABLE
    decl_rel = Path(os.path.relpath(decl, root)).as_posix()  # gov:one-root — the root is git's top level of the resolved engine directory
    try:
        refs = tomllib.loads(read_input(decl, 'the reference declaration')).get('reference', [])
    except tomllib.TOMLDecodeError as e:
        raise Refusal(f'{decl_rel} does not parse: {e}') from None
    declared = {}
    for n, ref in enumerate(refs, 1):
        miss = [k for k in ('registry', 'reader', 'page') if not isinstance(ref.get(k), str) or not ref[k]]
        if miss:
            raise Refusal(f'{decl_rel} [[reference]] row {n}: needs a `{miss[0]}`')
        if not ref['page'].startswith(REFERENCE_DIR + '/') or '..' in ref['page'].split('/'):
            raise Refusal(f"{decl_rel} [[reference]] row {n}: page {ref['page']} is not under {REFERENCE_DIR}/")
        declared[ref['page']] = ref
    folder = root / REFERENCE_DIR
    orphans = sorted(p.relative_to(root).as_posix() for p in folder.rglob('*.md')) if folder.is_dir() else []
    orphans = [p for p in orphans if p not in declared]
    if orphans:
        raise Refusal(f'{orphans[0]}: a page under {REFERENCE_DIR}/ that no [[reference]] row of {decl_rel} declares')
    if not declared:
        raise Refusal(f'{decl_rel} declares no [[reference]] row, so no page is rendered')
    fps = read_fingerprint_lines(engine_dir, root) if fps is None else fps
    want = {}
    for page, ref in declared.items():
        at = f"{decl_rel} {ref['registry']} reader"
        fn = load_reference_reader(root, ref['reader'], at)
        try:
            rows = fn(root)
        except Exception as e:  # a reader that raises is the registry's, named, never a traceback
            raise Refusal(f"{at} '{ref['reader']}' raised {type(e).__name__}: {e}") from None
        if not rows:
            raise Refusal(f"{ref['registry']}: its reader returned no row, so {page} would document an empty population")
        want[page] = render_reference_page(decl_rel, ref, rows, fps, fn.__name__ == 'read_policy_reference_rows')
    if check:
        drift = [p for p, text in want.items() if not (root / p).is_file()
                 or (root / p).read_text(encoding='utf-8').replace('\r\n', '\n') != text]
        for p in drift:
            print(f'render-playbook: reference · DRIFT {p}: the page differs from a render of its registry; '
                  f'run --reference')
        print(f'render-playbook: reference · {len(want)} page(s) checked · {len(drift)} drifted')
        return 1 if drift else 0
    for p, text in want.items():
        (root / p).parent.mkdir(parents=True, exist_ok=True)
        (root / p).write_text(text, encoding='utf-8', newline='\n')
    print(f'render-playbook: reference · wrote {len(want)} page(s): {", ".join(want)}')
    return 0


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--target')
    ap.add_argument('--charter', default='AGENTS.md')
    ap.add_argument('--check', action='store_true')
    ap.add_argument('--selftest', action='store_true')
    # TOOL-aRepatriatedFork-42: another kit's renderer asks for the answers this engine would use.
    ap.add_argument('--answers', nargs='+', metavar='KEY')
    # TOOL-aDistilledCharter-2: a new node claims its tag once, in gov's own checkout.
    ap.add_argument('--claim-node', action='store_true')
    ap.add_argument('--fleet-tag', action='store_true')
    # TOOL-dPlacedRequest-34 S29, S30: the registry a fixture plants, and the GOV_NODE the driver hands on.
    ap.add_argument('--fleet', type=Path)
    ap.add_argument('--node', default='')
    ap.add_argument('--user', default='')
    ap.add_argument('--host', default='')
    ap.add_argument('--projects-root', default='')
    ap.add_argument('--variances', default='')
    # PLAY-dOrderedCharter-20: the one renderer's scopes, and the entry-files scope's three inputs.
    ap.add_argument('--render-scope', choices=RENDER_SCOPES)
    ap.add_argument('--check-render', action='store_true')
    ap.add_argument('--scope', choices=CHECK_SCOPES)
    ap.add_argument('--aliases')
    ap.add_argument('--mode', choices=('symlink', 'pointer', 'copy'), default='pointer')
    ap.add_argument('--force', action='store_true')
    # PLAY-dOrderedCharter-43: the entry-files scope imports the orientation card too, and its check asks for it.
    ap.add_argument('--card', action='store_true')
    # PLAY-dOrderedCharter-46 S3: a write verb's render reads the overlay it just wrote; a check never does.
    ap.add_argument('--overlay-from', type=Path)
    # PLAY-dOrderedCharter-37: the reference pages of the repository this engine sits in; no --target.
    ap.add_argument('--reference', action='store_true')
    # PLAY-dOrderedCharter-82 S1: the acceptance matrix asks, in a child process, which keys take a bullet stub.
    ap.add_argument('--bullet-keys', action='store_true')
    a = ap.parse_args(argv)
    if a.scope and not a.check_render:
        ap.error('--scope names what --check-render compares')
    if a.overlay_from and (a.check or a.check_render):
        ap.error('--overlay-from names a candidate overlay, which a render verb reads and every check refuses: '
                 'a check grades the overlay at HEAD')

    if a.selftest:
        return run_selftest()
    if a.bullet_keys:
        root = Path(__file__).resolve().parent.parent.parent
        try:
            keys = derive_bullet_keys(resolve_template_path(root, root))
        except (Refusal, ValueError) as e:   # ValueError: the units module's LevelError
            print(f'render-playbook: REFUSED — {e}', file=sys.stderr)
            return 1
        print(chr(10).join(keys))
        return 0
    if a.reference:
        if a.target or a.render_scope or a.check_render:
            ap.error('--reference renders the repository this engine sits in and takes only --check')
        engine = Path(__file__).resolve().parent
        try:
            return render_reference_pages(engine, Path(read_git(engine, 'rev-parse', '--show-toplevel')), a.check)
        except Refusal as e:
            print(f'render-playbook: REFUSED — {e}', file=sys.stderr)
            return 1
    if a.fleet_tag:
        try:
            print(read_fleet_tag(a.fleet or Path(__file__).resolve().parent / FLEET_NAME, a.user, a.node))
        except Refusal as e:
            print(f'render-playbook: REFUSED — {e}', file=sys.stderr)
            return 1
        return 0
    if a.claim_node:
        try:
            tag = write_fleet_claim(Path(__file__).resolve().parent, a.user, a.host,
                                    a.projects_root, a.variances)
        except Refusal as e:
            print(f'render-playbook: REFUSED — {e}', file=sys.stderr)
            return 1
        print(f'render-playbook — claimed tag `{tag}` for {a.user} @ {a.host or "<no host>"}; '
              f'commit the fleet registry with the governance charter rendered again beside it; every other '
              f'repository receives it at its next govkit update')
        return 0
    engine_dir = Path(__file__).resolve().parent
    if not a.target and (a.render_scope or a.check_render):
        a.target = read_git(engine_dir, 'rev-parse', '--show-toplevel')
    if not a.target:
        ap.error('--target is required')

    gov_root = engine_dir.parent.parent
    target = Path(a.target).resolve()
    charter_path = target / a.charter

    if a.answers:
        try:
            print(json.dumps(resolve_answers(engine_dir, gov_root, target, a.answers,
                                             a.user, a.node, a.fleet)))
        except Refusal as e:
            print(f'render-playbook: REFUSED — {e}', file=sys.stderr)
            return 1
        return 0

    try:
        if a.check_render and a.scope != 'charter':
            return run_check_render(engine_dir, gov_root, target, charter_path, a.scope, a.aliases, a.card)
        if a.render_scope == 'entry-files':
            return run_entry_files(target, derive_entry_aliases(target, a.aliases), a.mode, a.force, a.card)
        if a.render_scope == 'messages':
            return run_messages_scope(engine_dir, target, False)
        if a.render_scope == 'runbook':
            return write_runbook_order(target)
    except (Refusal, ValueError, OSError) as e:   # ValueError: the lock module's LevelError, LockError, UnitRowError
        print(f'render-playbook: REFUSED — {e}', file=sys.stderr)
        return 1
    return run_charter_scope(engine_dir, gov_root, target, charter_path, a.check or a.check_render, a.overlay_from)


def run_charter_scope(engine_dir: Path, gov_root: Path, target: Path, charter_path: Path, check: bool,
                      overlay_from: Path | None = None) -> int:
    """The `charter` scope: write the region and its lock row, or with `check` compare it. `--check` and
    `--check-render --scope charter` are one check; `overlay_from` reaches a write only."""
    # NOT ADOPTED is exit 0, and only in --check. A wiring leg runs unguarded against a tree that
    # has not run intake yet — gov's own, until its charter is rendered — and a leg that refuses
    # there is red for a reason that is not drift. It says so explicitly rather than passing
    # silently, because a leg green for "nothing was measured" is the shape this repo refuses.
    # Writing without a descriptor still REFUSES: that is an operator asking for a render.
    if check and not (target / '.governance' / 'deploy.toml').is_file():
        print(f'render-playbook: NOT ADOPTED — {target.as_posix()} has no .governance/deploy.toml, '
              f'so no region was rendered here and there is nothing to compare')
        return 0

    slots: list = []
    try:
        body, notes = render(engine_dir, gov_root, target, charter_path, slots, overlay_from)
    except Refusal as e:
        print(f'render-playbook: REFUSED — {e}', file=sys.stderr)
        return 1

    survived = PLACEHOLDER_RE.findall(body)

    # TOOL-aDistilledCharter-2 S6. The kickoff card reads the FIRST `## Node registry` of the
    # charter, so an authored one above the region keeps this repository's old tags in force.
    if charter_path.is_file():
        lines = charter_path.read_text(encoding='utf-8').split('\n')
        try:   # the text outside the region, `scan_pair`'s (TOOL-dLinkedLibrary-18 S6)
            o, c = scan_pair(lines, REGION_OPEN, REGION_CLOSE)
            lines = lines[:o] + lines[c + 1:]
        except RegionError:
            pass   # no one well-formed region: the whole charter is outside it
        if re.search(r'^## Node registry', '\n'.join(lines), re.M):
            print('render-playbook: NOTE — the charter carries its own `## Node registry` outside '
                  'the rendered region, and readers take the first one, so this repository still '
                  'reads its old tags. Delete that section to adopt the fleet tags')

    if check:
        rc = 0
        # PARITY and PLACEHOLDER COMPLETENESS are two questions, and a render whose descriptor
        # declares nothing for a key is perfectly in sync while telling the agent to invoke a
        # placeholder's name. They fail separately, with separate messages.
        if not charter_path.is_file():
            print(f'render-playbook: {charter_path.as_posix()} does not exist, so there is no region '
                  f'to compare', file=sys.stderr)
            return 1
        cur = charter_path.read_text(encoding='utf-8')
        want = build_region(cur, body)
        # NORMALISE line endings before comparing. This fleet runs core.autocrlf=true and a charter
        # with no eol attribute holds CRLF in the worktree against an LF blob, so a raw compare
        # mismatches on every line for a reason that has nothing to do with drift.
        if cur.replace('\r\n', '\n') != want.replace('\r\n', '\n'):
            print('render-playbook: DRIFT — the charter region differs from a fresh render',
                  file=sys.stderr)
            rc = 1
        if survived:
            print(f'render-playbook: SURVIVING PLACEHOLDER in the render: '
                  f'{", ".join(sorted(set(survived)))}', file=sys.stderr)
            rc = 1
        if charter_path == target / CANON:   # PLAY-dOrderedCharter-34 S4: no alias is a copy that drifts
            for red in check_alias_copies(target, want):
                print(red, file=sys.stderr)
                rc = 1
        try:   # TOOL-dLinkedLibrary-23 S5: each legacy pair beside its row, in every install's wiring leg
            legacy = load_units_module().check_legacy_pairs(target)
        except RuntimeError as e:   # the tag index's TagError: a legacy list the ledger factory refuses
            legacy = [f'render-playbook: red · the legacy list · {e}']
        for red in legacy:
            print(red, file=sys.stderr)
            rc = 1
        # N5: the two notes an adopter must act on print here too. `govkit update` runs the
        # regenerate (unless GOVKIT_RERENDER=0) with its output captured, so `--check` is where they are seen.
        for n in notes:
            if n.startswith(('legacy', 'retired', 'budget', 'overlay — unarmed', 'unplaced')):
                print(f'  {n}')
        if rc == 0:
            print(f'render-playbook OK — region matches a fresh render, no placeholder survived')
        return rc

    if survived:
        print(f'render-playbook: REFUSED — placeholders survived the render: '
              f'{", ".join(sorted(set(survived)))}', file=sys.stderr)
        return 1
    try:
        delta = render_delta_report(target)
    except Refusal as e:
        print(f'render-playbook: REFUSED — {e}', file=sys.stderr)
        return 1
    before = charter_path.read_bytes() if charter_path.is_file() else None
    write_region(charter_path, body)
    if charter_path == target / CANON:
        notes += [f'rewrote   {rel} — the alias held the charter\'s previous bytes'
                  for rel in write_alias_copies(target, before)]
    try:
        write_charter_lock(gov_root, target, charter_path, slots)
        notes += [f"wrote {p} with no row: this kit's checks read an absent list as a refusal"
                  for p in write_empty_lists(target)]
    except (Refusal, ValueError) as e:   # ValueError: the lock module's LevelError and LockError
        print(f'render-playbook: REFUSED — the charter is written but its lock row is not: {e}',
              file=sys.stderr)
        return 1
    for n in notes:
        print(f'  {n}')
    print(f'render-playbook — composition: {len(delta)} line(s)')
    for line in delta:
        print(line)
    print(render_report_tally(delta))
    print(f'render-playbook — wrote the gov:playbook region into {charter_path.as_posix()}, its '
          f'provenance into .governance/instructions.lock')
    return 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv[1:]))

KIT_PLAYBOOK_RENDER_VERSION = "1.83"  # gov:kit playbook-render@1.83
