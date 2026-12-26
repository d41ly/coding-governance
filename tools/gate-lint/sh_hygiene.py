#!/usr/bin/env python3
"""Shell source-hygiene scan — a loop reader fed by a command substitution, which can block forever,
and, as a second mode, a location probe asked from a moved directory, which answers wrong in a hook.

Project-agnostic. Run over any repo:

    python <this file> [registry-path] [root]     # scan; exit 0 clean, 1 on an undeclared site
    python <this file> --location-probes [registry-path] [root] [pathspec ...]   # the second class
    python <this file> --spawn-idioms [registry-path] [root] [pathspec ...]      # the third class
    python <this file> --temp-names [registry-path] [root] [pathspec ...]        # the fourth class
    python <this file> --path-literals [registry-path] [root] [pathspec ...]     # a backslashed path
    python <this file> --quoting [registry-path] [root] [pathspec ...]           # two quoting hazards
    python <this file> --shell-role [ledger-path] [root] [pathspec ...]          # shell only shrinks
    python <this file> --stage-commits [registry-path] [root] [pathspec ...]     # the fifth class
    python <this file> <mode> --measure [root] [pathspec ...]   # each key's fields, its count; grades nothing
    python <this file> --selftest                 # prove every predicate in BOTH directions

THE PORTABILITY MODES (TOOL-dWitnessedBar-24), each over every tracked `*.sh` and extensionless shell
shebang file, reading code halves only, so a comment and a quoted heredoc's body are never a site.
`--path-literals` counts a word holding a drive letter followed by a backslash (`C:\\`), class
`backslash-path`: bash reads the backslash as an escape. `--quoting` counts a heredoc whose
redirection target, quoted or not, ends `.sh`, `.py` or `.js` (`heredoc-source`), and a `read` under
the prefix `IFS=$'\\t'` (`tab-ifs-read`), where a tab is IFS whitespace and collapses an empty field.
Both key on (path, class) in a shrink-only registry. WHAT THEY DO NOT CHECK: a path split across a
line continuation or built in a variable; a source written by `tee` or `printf` rather than a
heredoc redirection; an IFS set on an earlier line or spelled any other way than `$'\\t'`.
`--shell-role` holds each shell file's code lines, every line neither blank nor a comment, on one
ledger row per file, graded `shrink-only`: a new file, a grown file and a row whose file is gone are
red, and so is a file that shrank (`count fell`) until its row is lowered in the same commit, so shell
outside a shim only shrinks and a trim cannot regrow unrecorded. A file with no code line takes no row.

THE FIFTH CLASS, `--stage-commits` (TOOL-dSettledStage-2). A commit placed after a `git add` with
nothing between them testing that the stage left a diff. Staging can normalise a dirty file back to
its committed bytes, a tree dirty by line endings alone, and then the commit fails on an empty stage:
landing 12764ec21 aborted before its bar that way. A git event is `add`, `commit`, `commit-tree`,
`diff` or `diff-index` after `git` or `GIT` and any run of the literal global options git reads before
its verb: `-c <word>`, `-C <word>`, `-p`, `-P`, `--<name>` or `--<name>=<word>`, and `--git-dir`,
`--work-tree`, `--namespace` or `--config-env` with a separate `<word>` (TOOL-dSettledStage-4). It is
read where the line with its quoted text blanked leaves it as code, a `$( )` inside double quotes kept
as code, and its arguments step over every `$( … )` in them. In one scope, the innermost function
holding the line or the top level, a commit after a stage with a `--cached` or `--staged` diff
between them is admitted, and after a stage with none is `unchecked`, the one gated class. A call to
a same-file function whose body stages, directly or through another stager, is a stage, followed at
once by a test when that body ends with its stage tested. A commit with no stage above it in
its scope is unpaired, and one carrying `--allow-empty` is empty-ok; both are counted and printed,
never gated. The registry counts sites per (path, `unchecked-stage`) and shrinks only. What the mode
does not check is `STAGE_BOUNDARY`, named on `run_stage_scan` beside the mode it bounds.

THE FOURTH CLASS, `--temp-names` (TOOL-dRedressedBar-24). A file written at a fixed temp name and
renamed over its destination: a process that can write the directory plants a link at that name
before the write, and the write goes through the link into whatever it names. A `fixed-temp` site is
an `mv` whose source names a temp no unpredictable part names. The source is admitted when it holds
`$(mktemp`, when it is one expansion whose binding one hop up in its scope does, or when that binding
is a call to a binder: a function of the same file whose body sets `printf -v "$1"`, holds `mktemp`,
and expands `SRANDOM` only beside the test `${SRANDOM:-`. A bare `SRANDOM` name is FIXED: on a bash
before 5.1 the variable is unset and `"$f.$SRANDOM.tmp"` expands to `<f>..tmp` (TOOL-dRedressedBar-26).
A source that is one positional parameter, one expansion with no binding in its scope, or one whose
binding is itself one expansion or one positional, is UNFOLLOWED, counted and printed, never gated.
The registry counts sites per (path, `fixed-temp`) and shrinks only. What the mode does not check is
`TEMP_BOUNDARY`, named on `run_temp_scan` beside the mode it bounds.

THE THIRD CLASS, `--spawn-idioms` (TOOL-aSparedSpawn-8). A command substitution forks a subshell, 89 to
315 ms under MSYS, and the idioms below fork for work bash does in-process. Four are BANNED on the
product population with no registry escape. The first three cannot red falsely: `$(date [-u] +%s)`
and its `%N` form, `$(cat <<…`, and `$(<f …)` carrying a second redirection, which reads EMPTY and
still forks. The fourth, `awk-listing`, is an awk `-v` value bound from a whole-repo listing, which at
megabytes hangs the MSYS spawn (TOOL-aNamedWedge-1). It is the one that can red falsely, and its
remedy, the list handed to awk as a file operand, costs the script nothing. Six are counted per
(path, class) in a shrink-only registry, the tracked `*.test.sh` included:
`$(f …)` of a function whose body runs only builtins, `$(printf …)`, `$(cat <one word>)`,
`$(basename`/`$(dirname`, `$(date +FMT)` that `printf %(…)T` spells, and a `printf`/`echo` of one
expansion piped into a one-shot filter. A QUOTED heredoc's body is data and never graded, and a `$(`
the shell never expands, in single quotes or after a backslash, is a near miss. What it does not check is listed
on `run_spawn_scan`, beside the mode it bounds.

THE SECOND CLASS, `--location-probes`. With `GIT_DIR` set and no `GIT_WORK_TREE`, git takes the
CURRENT directory for the top of the work tree. So `git -C <dir> rev-parse --show-prefix`, and the
`cd <dir> && git rev-parse --show-*` spelling of it, answer about `<dir>` as if it were the root.
Git exports `GIT_DIR` into a linked worktree's hooks and merge drivers, so every such probe is
right in a shell and silently wrong under one. Whether a hook can REACH a given probe is a question
about callers, which no line predicate decides, so this is a BAN on the spelling: every probe opens
its own substitution with `unset GIT_DIR GIT_WORK_TREE;`, or carries a registry row whose reason is
printed on every run. The population is every tracked `*.sh` plus every tracked extensionless file
whose first line is a shell shebang, narrowed by the pathspecs. The registry is the grammar below,
keyed on the probe AS WRITTEN, `-C <word> --show-<x>` or `cd <word> --show-<x>`, never a line.
Three near-miss counts are printed and not gated: a `-C` probe asking the git dir or the common dir,
which an inherited `GIT_DIR` answers correctly from inside its own repository; `--show-*` asked
with no move, which asks the caller's directory; and the gated spelling inside a comment.

WHAT `--location-probes` DOES NOT CHECK, each a MISS and never a false red: reachability; a probe
split across a line continuation; a probe built in a variable, through `eval`, or behind any wrapper
but `GIT`; a `cd` carrying an option or a redirect before its `&&`; Python and JavaScript callers;
other subcommands run with `-C` into a subdirectory, such as `ls-files`, whose answers move the
same way; quoting carried across lines; and a scrub that unsets the variables for a whole function
rather than inside the substitution, which grades BARE — one spelling is accepted on purpose, so the
other order, a third variable and an earlier top-level `unset` all grade bare and name the remedy.

THE CLASS. `while read … done <<TAG` with `$(cmd)` in the heredoc body, or `done <<< "$(cmd)"`.
The substitution reads until EOF, and EOF arrives when the LAST inherited write end of its pipe
closes — not when the direct child exits. Where the substituted command is a shell FUNCTION the
substitution forks a subshell which forks the real program, so the reader depends on a grandchild's
write end; under MSYS that is not reliably the one that closes. Measured in this repository on
2026-09-10: a merge-bar leg sat at zero CPU for 63 minutes with the forked subshell holding both
ends of its own pipe and no descendant alive. The remedy is a file — redirect the walk to a scratch
file and read the file — which keeps the loop in the current shell, so a `return` inside it still
returns from the enclosing function.

AND THE SAME CLASS ONE ASSIGNMENT AWAY, which is the widening and the reason it exists. A body
spelled `$var`, where `var` took its value from a command substitution earlier in the file, is the
identical defect written over two lines: the fork, the EOF dependency and the stall are all at the
assignment, and the loop is only the shape that tells a reader the value had to be carried whole.
The narrow predicate graded such a body as a substitution-free heredoc — a NEAR MISS — and on
2026-09-18 that blind spot was found holding a live instance in this tree, in a reader called once
per commit, which had already cost four runs of its own driver. A check that cannot fail for the one
shape it most needed to reach is the failure this leg was written about. So a plain expansion in a
loop-feeding body is now followed back ONE assignment, and a hit there is gated like any other.

WHY THE LOOP-FEEDING FORMS ALONE. A command substitution that is an ARGUMENT (`x=$(cmd)`,
`f "$(cmd)"`) has the same EOF dependency but a bounded consumer, and banning those would red every
assertion helper in every test file here. Run over this tree before the ban was wired, the four
near-miss populations separated cleanly from the failing one — the counts are printed on every run,
green included, and they are DERIVED, never authored.

WHAT THIS DOES NOT CHECK, said here because a structural check reads as a semantic one to everyone
who did not write it:

  * `done < <(cmd)`, the process-substitution form. It has the same EOF dependency and it is NOT
    banned: a NUL stream cannot ride a heredoc, because command substitution strips NUL bytes, so
    process substitution is the only form left for those consumers. It is COUNTED and its count is
    PRINTED, so a green line is never read as covering it.
  * `out=$(timeout N cmd)` and every other non-loop command substitution. Out of the failing
    population by construction, and gated — partially — somewhere else.
  * Whether a substitution can ACTUALLY hang. This reads shape. A `$(printf …)` in a heredoc body
    is a hit because the shape is what a later edit turns dangerous, not the command of the day.
  * Anything a quoted delimiter disables. `<<'TAG'` performs no expansion, so it cannot hold a
    substitution and is graded as a substitution-free loop heredoc.
  * A feed the shell honours but this reader cannot see on ONE line: a second heredoc on the
    same line (`cmd <<A <<B` — only the first is classified) and a redirect split across a line
    continuation. Neither exists in the tree this landed against. A repo that writes them gets a
    silent MISS rather than a refusal, and it is written down because a heuristic with an
    unstated blind spot is how the sibling scanner in this kit got its first one.
  * Quoting carried ACROSS lines. `extract_code` cuts the comment half of each line on its own,
    so an unterminated quote opened on a previous line leaves this one's tail reading as code.
    The failure direction is a MISS and never a false RED, which is the way round this leg needs
    it: it is `subject = repo` with no guard, so a red on an innocent file blocks every push.
  * MORE THAN ONE assignment, and every scope rule a shell has. The follow is one hop, over a FLAT
    per-file table keyed on the name: the latest assignment textually above the loop wins, an
    assignment from anything but a substitution CLEARS the name, and a function boundary, a
    subshell, a branch not taken and a same-name local are all invisible. Two directions, both
    written down because a heuristic with an unstated blind spot is how the sibling scanner here
    got its first one. A value that arrives through two hops (`a=$(cmd); b=$a`) is a MISS. A name
    assigned from a substitution in one function and expanded in a loop in another is a false HIT,
    and the registry is where one lands until someone drains it — so the widening is kept to one
    hop deliberately, because each further hop buys misses back at a worse rate than it costs.
  * `read var`, `mapfile`, `printf -v`, array elements and `${var:=$(cmd)}`. None of them is an
    assignment this reader sees, so each is a MISS.
  * A `;` inside quotes, which splits a line into segments the shell would not. The anchored
    assignment pattern makes that mostly a miss, and the residue is a possible false HIT on a
    fragment such as `msg="a; b=$(cmd)"`. It costs a registry row and never a wrong verdict about
    behaviour, and the population this landed against was checked by hand and holds none.

THE REGISTRY is a shrink-only declaration of the sites that predate the gate, a ledger population
read through the factory (TOOL-dWitnessedBar-16): one row per
`<path>\t<delimiter>\t<count>\t<sha>\t<disposition>`, keyed on the delimiter and NEVER on a line number — a
line-keyed registry reds on unrelated edits, and a gate whose steady state is red gets bypassed.
Set equality in both directions: a measured site with no row fails, and a row the scan no longer
finds fails, so draining a site forces its row out instead of leaving a widened exemption behind.

THE REGISTRY ARGUMENT IS OPTIONAL, and omitting it is a POSTURE rather than a mistake. With no
argument the run grades against an empty declaration and reports every measured site as undeclared
— a RED leg, which is the honest first reading of a tree nobody has graded yet, and byte-identically
what an empty registry file produces. An argument that WAS supplied and does not resolve is a typo
and refuses: `resolve_declaration` keeps those two apart, because collapsing them would let a
mis-spelled path grade silently against nothing while reading exactly like a first install.
"""
from __future__ import annotations

import ast
import contextlib
import inspect
import io
import json
import os
import pathlib
import re
import subprocess
import sys
import tempfile

KIT_GATE_LINT_VERSION = "1.0"  # gov:kit gate-lint@1.0

# The baseline ledger factory, this kit's own inline copy (TOOL-dWitnessedBar-13 S9): the registry's
# rows are read by `read_rows` and graded by `compare_counts`, and the two adapters below keep this
# scanner's signatures, messages and four-field grammar.
from legacy_ledger import compare_counts, read_rows, render_malformed

# A command substitution, arithmetic expansion excluded — `$((` is not a fork.
SUBSTITUTION = re.compile(r"\$\((?!\()|`")
# `done` as a word. The hyphen guard keeps `well-done` and `done-with` out.
DONE = re.compile(r"(?<![\w-])done(?![\w-])")
# `< <(` — process substitution feeding a redirect. Spelled with the gap because `<<(` is not it.
PROCESS_SUB = re.compile(r"<[ \t]+<\(")
# `<<TAG`, `<<-TAG`, `<<'TAG'`. The `(?!<)` is what keeps a here-string out of this branch.
HEREDOC = re.compile(r"<<(-?)[ \t]*(?!<)(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\2")
HERESTRING = "<<<"
# A registry delimiter is a heredoc tag or the here-string operator. A line number matches neither,
# which is what makes AC6's malformed-key arm a shape test rather than a convention.
DELIMITER = re.compile(r"\A(<<<|[A-Za-z_][A-Za-z0-9_]*)\Z")
# `name=value`, through any number of declaration keywords. Anchored at the start of a `;`-split
# segment, so `a=$1; b=$(cmd)` is two assignments and a `foo --flag x=1` argument is none.
ASSIGNMENT = re.compile(
    r"\A[ \t]*(?:(?:local|export|declare|readonly|typeset)[ \t]+)*([A-Za-z_][A-Za-z0-9_]*)\+?=(.*)\Z",
    re.S)
# A parameter expansion's NAME. `${x#y}` and `$x` both yield `x`; `$1` and `$@` yield nothing, which
# is right — a positional is not a name this scan can follow to an assignment.
EXPANSION = re.compile(r"\$\{?([A-Za-z_][A-Za-z0-9_]*)")

# The taxonomy, in report order. The first two are the failing population; the rest are printed so
# the reader can tell "no hits" from "nothing was looked at", and so the process-substitution count
# is never mistaken for coverage.
CLASSES = [
    ("loop-heredoc-sub", "loop fed by a heredoc holding a command substitution", True),
    ("loop-herestring-sub", "loop fed by a here-string holding a command substitution", True),
    ("loop-var-sub", "loop fed by a heredoc or here-string over a VARIABLE assigned from a "
                     "command substitution — the same defect, one assignment away", True),
    ("loop-heredoc-plain", "loop fed by a heredoc with NO command substitution", False),
    ("heredoc-sub", "non-loop heredoc holding a command substitution", False),
    ("herestring-sub", "non-loop here-string holding a command substitution", False),
    ("procsub", "loop fed by a process substitution, `done < <(...)` — REPORTED, NOT GATED", False),
]
GATED = [key for key, _label, gated in CLASSES if gated]

# ---- the LOCATION-PROBE class, `--location-probes` ----------------------------------------------
# One level of `$( )` holding plain text and quoted strings. A probe's `-C` operand is often one,
# `"$(dirname -- "$0")"`, and a `[^ ]+` operand reads that as two words and misses the probe.
_PROBE_SUB = r"\$\((?:[^()\"']|\"[^\"]*\"|'[^']*')*\)"
# A shell WORD: double-quoted, single-quoted and unquoted runs, concatenated.
PROBE_WORD = (r"(?:\"(?:[^\"\\$]|\\.|" + _PROBE_SUB + r"|\$(?!\())*\"|'[^']*'|" + _PROBE_SUB
              + r"|\\.|\$(?!\()|[^\s\"'`();&|$\\])+")
_PROBE_GIT = r"(?<![\w$.-])(?:git|GIT)(?:[ \t]+-c[ \t]+" + PROBE_WORD + r")*"
_PROBE_FLAG = r"[ \t]+--[A-Za-z][\w-]*(?:=" + PROBE_WORD + r")?"
_PROBE_TAIL = r"[ \t]+rev-parse(?:" + _PROBE_FLAG + r")*[ \t]+--"
_PROBE_ASKS = r"(show-(?:prefix|toplevel|cdup))(?![\w-])"
_PROBE_MOVE = (_PROBE_GIT + r"[ \t]+-C[ \t]+(" + PROBE_WORD + r")(?:[ \t]+-c[ \t]+" + PROBE_WORD
               + r"|" + _PROBE_FLAG + r")*" + _PROBE_TAIL)
# The two gated forms. Group 1 is the moved-to word and group 2 the flag asked, in both.
PROBE_C = re.compile(_PROBE_MOVE + _PROBE_ASKS)
PROBE_CD = re.compile(r"(?<![\w$.-])cd[ \t]+(" + PROBE_WORD + r")[ \t]*(?:&&|;)[ \t]*" + _PROBE_GIT
                      + _PROBE_TAIL + _PROBE_ASKS)
# Two of the near misses: the git dir asked from a moved directory, and `--show-*` with no move.
PROBE_IDENTITY = re.compile(_PROBE_MOVE + r"((?:absolute-)?git-dir|git-common-dir)(?![\w-])")
PROBE_CWD = re.compile(_PROBE_GIT + _PROBE_TAIL + _PROBE_ASKS)
# The one scrub accepted: the probe is the FIRST command of the substitution that opens with it.
PROBE_SCRUB = "unset GIT_DIR GIT_WORK_TREE; "
SCRUBBED = re.compile(r"\(unset GIT_DIR GIT_WORK_TREE;[ \t]+\Z")
# A shell shebang on an extensionless file — sh, bash, dash, ksh or zsh, direct or through `env`.
SHELL_SHEBANG = re.compile(rb"\A#![^\n]*?[/ \t](?:ba|da|k|z)?sh(?:[ \t\r]|\Z)")
# A probe registry key. A line number matches neither form, which is AC3's malformed-key arm.
PROBE_KEY = re.compile(r"\A(?:-C|cd) \S.* --show-(?:prefix|toplevel|cdup)\Z")
# The registry key shapes: the pattern, what a malformed key is not, and what the key is.
DELIMITER_SHAPE = (DELIMITER, "a heredoc tag or `<<<`", "DELIMITER")
PROBE_KEY_SHAPE = (PROBE_KEY, "a probe as written, `-C <word> --show-<x>` or `cd <word> --show-<x>`",
                   "PROBE as written")
# The probe taxonomy, in report order: (key, mark, label).
PROBE_CLASSES = [
    ("bare", "GATED", "a location probe asked from a moved directory with no scrub"),
    ("scrubbed", "scrubbed", "the same probe, first in a substitution opening `(unset GIT_DIR GIT_WORK_TREE;`"),
    ("identity", "near miss", "`-C <dir> rev-parse` asking the git dir or the common dir"),
    ("cwd", "near miss", "`rev-parse --show-*` with no `-C` and no `cd` — it asks the caller's directory"),
    ("comment", "near miss", "a comment carrying the gated spelling — it never runs"),
]

#: The executed-assertion floor for `--selftest`, compared against the count it prints.
#: A printed count nothing reads is the same nothing as no count: this repository has shipped
#: nine arms stranded past an unconditional exit while the suite printed a total and every
#: other gate held. Raise it with the arms; it may never be lowered to fit a regression.
#: RAISED 55 -> 81 by TOOL-aSparedSpawn-8: the spawn-idiom arms, 26 executed, every one unconditional.
#: RAISED 81 -> 92 by TOOL-dRedressedBar-24: the temp-name arms, ten fixture cases and the registry
#: arm, 11 executed, every one unconditional, counted off the arms.
#: RAISED 92 -> 125 by TOOL-dRedressedBar-26: eight temp rows, the ten-word lead arm, the 13-row
#: boundary arm and the two one-line-per-key rows, 33 executed, every one unconditional.
#: RAISED 125 -> 137 by TOOL-dWitnessedBar-24: the portability modes, three path rows, three quoting
#: rows, the code-line count and five shell-role ledger rows, 12 executed, every one unconditional.
#: RAISED 137 -> 163 by TOOL-dSettledStage-2, merged over TOOL-dWitnessedBar-24: the stage-commit arms,
#: the 15 fixture rows, the 10-row boundary arm and the registry arm, 26 executed, every one
#: unconditional, counted off the arms.
#: RAISED 163 -> 177 by TOOL-dSettledStage-4: the 13 new stage fixture rows and the one new boundary
#: row, 14 executed, every one unconditional, counted off the arms.
#: RAISED 179 -> 184 by TOOL-aNamedWedge-1: the five awk-listing rows of `spawn_cases`, 5 executed,
#: every one unconditional.
#: RAISED 184 -> 189 by the TOOL-aNamedWedge-1 fix pass: two scalar-tie rows, the `echo x=$(…)` lead
#: row and the `-F SEP` and attached `-vNAME=` rows of `spawn_cases`, 5 executed, every one unconditional.
#: RAISED 189 -> 190 by the TOOL-aNamedWedge-1 second fix pass: the `head -n -1` site row of
#: `spawn_cases`, 1 executed, unconditional.
#: RAISED 190 -> 194 by the TOOL-aNamedWedge-1 third fix pass: the `head -c -1`, `head --lines -1`
#: and `git rev-list --max-count -1` site rows and the `git log -c -1` near-miss row of `spawn_cases`,
#: 4 executed, every one unconditional.
#: RAISED 194 -> 197 by the TOOL-aNamedWedge-1 fourth fix pass: the `head --bytes -1` and
#: `git log -n -1` site rows and the `head --lines 1` near-miss row of `spawn_cases`, 3 executed,
#: every one unconditional.
#: RAISED 197 -> 209 by TOOL-dGradedGrowth-4: the eleven rows of `quoting_cases` and the run that names a
#: source whose quoting does not close, 12 executed, every one unconditional.
#: RAISED 209 -> 253 by TOOL-dGradedGrowth-10: the rows of `quoting_cases` from the one after a comment
#: glued to a subshell down, 44 executed, every one unconditional.
#: RAISED 253 -> 404 by TOOL-dGradedGrowth-17: the rows of `quoting_cases` from the first `case` that is no
#: keyword down, and the two arms over `read_silent_cuts`, 151 executed, every one unconditional.
FLOOR_ASSERTIONS = 404


def check_substitution(text: str) -> bool:
    """True when the text holds a command substitution rather than a plain expansion."""
    return bool(SUBSTITUTION.search(text))


def extract_code(line: str) -> str:
    """The CODE half of one line: everything before the `#` that opens an unquoted comment.

    A line that is code with a trailing comment used to be classified WHOLE, so `# … <<EOF` in the
    comment was matched as a real heredoc opener, the rest of the file became its body, and an
    innocent file was reported under a GATED key. This leg is `subject = repo` with no guard, so it
    runs at the push boundary — a false RED here blocks every push with no remedy the registry can
    supply, and a gate whose steady state is red gets bypassed.

    A `#` opens a comment only where the shell says it does: outside quotes, and at the start of a
    word. `x=a#b` and `${x#y}` keep their `#`, and a quoted one is data. The backslash escape is
    honoured everywhere but inside single quotes, where bash does not honour it either.

    WHAT THIS DOES NOT DO: track quoting ACROSS lines. An unterminated quote makes this line's tail
    look like code; that direction can only cost a hit, never invent one, and a heredoc body is
    read by `extract_heredoc_body` and never by this.
    """
    quote = ""
    i = 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and quote != "'":
            i += 2
            continue
        if quote:
            if ch == quote:
                quote = ""
        elif ch in "'\"":
            quote = ch
        elif ch == "#" and (i == 0 or line[i - 1] in " \t;&|("):
            return line[:i]
        i += 1
    return line


def extract_heredoc_body(lines: list[str], start: int, dash: str, tag: str) -> tuple[list[str], int]:
    """The body after line `start`, and the index of its terminator (or -1 when unterminated).

    An unterminated heredoc returns the rest of the file and -1. The caller must then NOT skip
    ahead: swallowing the remainder of a file on one malformed tag is how a scan goes dark over
    everything below it, which is worse than reporting the tail twice.

    THE TERMINATOR IS EXACT, because bash's is: for an unquoted `<<TAG` the body ends only on a line
    that is the tag and nothing else, and tabs are stripped only for `<<-`. A `.strip()` here ended
    the body at an INDENTED line bash reads as body — so the scanner resumed at a fake terminator
    and graded the real body as code, missing the gated class outright. The `\\r` is the one
    tolerance the strip was actually buying: on a CRLF checkout every terminator carries one, and
    a naive column-0 match flips innocent sites into GATED hits.
    """
    body = []
    for i in range(start + 1, len(lines)):
        probe = lines[i].lstrip("\t") if dash else lines[i]
        if probe.rstrip("\r") == tag:
            return body, i
        body.append(lines[i])
    return body, -1


def scan_file(text: str) -> dict[str, list[tuple[int, str]]]:
    """Classify every heredoc, here-string and process substitution in one shell source.

    Returns `{class-key: [(1-based line, delimiter), ...]}`. A heredoc BODY is skipped once its
    terminator is known, so a fixture that writes a shell script through a heredoc is graded as the
    data it is rather than as code this repository runs.

    EVERY CLASSIFIER READS THE CODE HALF of the line and never the comment — `extract_code` says
    why. The BODY is read from `lines` untouched: a body is data, and a `#` in it is a character.

    THE ONE-HOP FOLLOW is `forked`: the names whose latest assignment above this line took its value
    from a command substitution. It is updated BEFORE the line is classified, so an opener sharing a
    line with its own feeding assignment is graded — and a heredoc BODY never reaches it, because
    the walk skips to the terminator, so a shell script written inside a fixture heredoc cannot
    seed the table of the file that carries it.
    """
    lines = text.split("\n")
    found: dict[str, list[tuple[int, str]]] = {key: [] for key, _l, _g in CLASSES}
    forked: set[str] = set()
    i = 0
    while i < len(lines):
        # A whole-line comment strips to its own indentation and matches no classifier, so the
        # skip that used to sit here is this call's tail case rather than a second predicate.
        line = extract_code(lines[i])
        for segment in line.split(";"):
            assigned = ASSIGNMENT.match(segment)
            if not assigned:
                continue
            # A re-assignment from anything else CLEARS the name. Leaving it set would credit every
            # later expansion of a common name to one long-dead substitution, which is the shape
            # that makes a widened predicate red innocent files.
            if check_substitution(assigned.group(2)):
                forked.add(assigned.group(1))
            else:
                forked.discard(assigned.group(1))
        loop = bool(DONE.search(line))
        if loop and PROCESS_SUB.search(line):
            found["procsub"].append((i + 1, "<("))
        if HERESTRING in line:
            tail = line.split(HERESTRING, 1)[1]
            if check_substitution(tail):
                found["loop-herestring-sub" if loop else "herestring-sub"].append((i + 1, HERESTRING))
            elif loop and forked.intersection(EXPANSION.findall(tail)):
                found["loop-var-sub"].append((i + 1, HERESTRING))
            i += 1
            continue
        match = HEREDOC.search(line)
        if not match:
            i += 1
            continue
        dash, quote, tag = match.group(1), match.group(2), match.group(3)
        body, end = extract_heredoc_body(lines, i, dash, tag)
        text_body = "\n".join(body)
        carries = not quote and check_substitution(text_body)
        if loop and carries:
            found["loop-heredoc-sub"].append((i + 1, tag))
        elif loop and not quote and forked.intersection(EXPANSION.findall(text_body)):
            # A QUOTED DELIMITER EXPANDS NOTHING, so `$var` in it is four characters of data and the
            # `not quote` guard is what keeps this from reading them as a feed.
            found["loop-var-sub"].append((i + 1, tag))
        elif loop:
            found["loop-heredoc-plain"].append((i + 1, tag))
        elif carries:
            found["heredoc-sub"].append((i + 1, tag))
        i = end if end > i else i + 1
    return found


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


_HOME_TOLD: set = set()


def remove_home_graded(root: pathlib.Path, rels: list[str]) -> list[str]:
    """`rels` less the files gov installed here at its own bytes (TOOL-dHomeGraded-1 S2). Those are
    gov's code, graded on gov's bar against gov's registries; grading them here against this tree's
    declaration lists sites nobody in this tree wrote. Said once per root, with the count, on stderr:
    a `--measure` run's stdout is a ledger seed's rows (TOOL-aFlattenedSeed-2)."""
    home = derive_home_graded(root)
    kept = [rel for rel in rels if rel not in home]
    if len(kept) != len(rels) and str(root) not in _HOME_TOLD:
        _HOME_TOLD.add(str(root))
        print(f"sh-hygiene: {len(home)} file(s) .governance/install.json installed at gov's own bytes "
              f"are gov's to grade and are not graded here; an edited one is graded", file=sys.stderr)
    return kept


def scan_tree(root: pathlib.Path) -> tuple[dict[str, list[tuple[str, int, str]]], int]:
    """Every tracked `*.sh` under `root`, classified. Returns (findings, files scanned).

    The population is DERIVED from the index, never from a list somebody maintains: a scan that
    graded a hand-kept set would go quiet on the file that arrives without being added to it.
    """
    listing = subprocess.run(
        ["git", "ls-files", "-z", "*.sh"],
        cwd=str(root), capture_output=True, text=True, encoding="utf-8",
    )
    if listing.returncode != 0:
        # A DEAD PROBE, and it must not be spelled the same way as an empty tree. Both yield
        # zero files; only one of them means "there is nothing here to grade".
        raise OSError("git ls-files failed, so the population could not be derived at all: "
                      + (listing.stderr or "").strip())
    paths = remove_home_graded(root, [p for p in listing.stdout.split("\0") if p])
    total: dict[str, list[tuple[str, int, str]]] = {key: [] for key, _l, _g in CLASSES}
    scanned = 0
    for rel in sorted(paths):
        full = root / rel
        if not full.is_file():
            continue
        scanned += 1
        for key, sites in scan_file(full.read_bytes().decode("utf-8", "replace")).items():
            total[key].extend((rel, line, delim) for line, delim in sites)
    return total, scanned


def build_measured(findings: dict[str, list[tuple[str, int, str]]]) -> dict[tuple[str, str], int]:
    """The failing population as `{(path, delimiter): count}` — the registry's own key."""
    measured: dict[tuple[str, str], int] = {}
    for key in GATED:
        for rel, _line, delim in findings[key]:
            measured[(rel, delim)] = measured.get((rel, delim), 0) + 1
    return measured


def resolve_declaration(arg: str | None, shape: tuple = DELIMITER_SHAPE) -> tuple[dict[tuple[str, str], int], list[str]]:
    """The declared sites for the OPTIONAL registry argument, plus every malformed row, or a refusal.

    THE REGISTRY IS A LEDGER POPULATION (TOOL-dWitnessedBar-16 S4), read through the factory's
    `read_rows`: `path TAB key TAB count TAB sha TAB disposition`, the key `shape`'s pattern, the
    pattern with the two phrases a malformed key is refused in. A row's reason is the conversion
    record's or its widen record's, never the row's. The factory's line-number refusal is skipped on
    both key fields, because `shape` is the stricter test here and the one whose words this registry
    has always printed; each line the factory read or refused is graded in line order, the shape first.

    Three states.

    ABSENT is the posture this scanner ships in, and it used to be the one state it refused. An
    empty declaration grades every measured site as undeclared, which is byte-identically what an
    empty registry file produces and what a first install is documented to see — so the refusal
    forbade the state the kit hands a new adopter, and did it at the leg the adopter runs first.

    SUPPLIED AND UNRESOLVABLE raises. The two must not collapse into one: a mis-spelled path that
    graded against an empty declaration would report the whole population as new and read exactly
    like an honest first install, which is a typo wearing a posture's clothes.
    """
    if arg is None:
        return {}, []
    path = pathlib.Path(arg)
    if not path.is_file():
        raise OSError(f"no registry at {path} — the argument was SUPPLIED and does not resolve to "
                      f"a file, which is a typo and not a posture; OMIT it to grade against an "
                      f"empty declaration")
    pattern, label, keyname = shape
    rows, refused = read_rows(path, 2, verbatim=(0, 1))
    graded = sorted([(number, None, row) for _count, _tail, number, row in rows.values()] + refused)
    declared: dict[tuple[str, str], int] = {}
    malformed: list[str] = []
    for number, kind, row in graded:
        fields = row.split("\t")
        if kind == "fields":
            malformed.append(f"line {number}: not <path> TAB <{keyname.lower()}> TAB <count> TAB <sha> TAB "
                             f"<disposition>: {row}")
            continue
        rel, key = fields[0].strip(), fields[1].strip()
        if not pattern.match(key):
            malformed.append(
                f"line {number}: {key!r} is not {label} — the key is the {keyname}, "
                f"never a line number, because a line number moves on an unrelated edit: {row}")
        elif kind == "duplicate":
            malformed.append(f"line {number}: ({rel}, {key}) is declared twice: {row}")
        elif kind is not None:
            malformed.append(render_malformed((number, kind, row)))
        else:
            declared[(rel, key)] = rows[(rel, key)][0]
    return declared, malformed


def derive_default_registry(root: pathlib.Path, name: str) -> str | None:
    """The registry a mode reads when no argument names one: `<MEMORY_ROOT>/project/<name>` under
    `root`, when that file exists (TOOL-dHomeGraded-1 S7). gov's own rows pass the same path. An
    adopter's leg row is gov's emission and carries no registry argument, and editing the row is
    drift govkit reports, so the default path is where an adopter declares its own sites. Absent, the
    run grades against an empty declaration as before. MEMORY_ROOT is read from `.memory-tree.conf`,
    one `KEY=value` line, `memory` when the conf or the key is absent."""
    memory_root = "memory"
    try:
        for line in (root / ".memory-tree.conf").read_text(encoding="utf-8").splitlines():
            if line.startswith("MEMORY_ROOT="):
                memory_root = line.split("=", 1)[1].strip().strip("\"'").strip("/") or "memory"
    except OSError:
        pass
    path = root / memory_root / "project" / name
    return str(path) if path.is_file() else None


def print_registry_posture(args: list[str], default: str | None) -> None:
    """One line saying which declaration this run grades against, when no argument named one."""
    if args:
        return
    if default:
        print(f"sh-hygiene: no registry argument, so this run reads the default registry {default}")
    else:
        print("sh-hygiene: no registry argument, so this run grades against an EMPTY declaration")


def check_registry(measured: dict[tuple[str, str], int],
                   declared: dict[tuple[str, str], int],
                   explained: dict[tuple[str, str], str] | None = None,
                   listing: dict[tuple[str, str], str] | None = None) -> list[str]:
    """Set equality in both directions, with the counts. Returns one line per violation.

    `explained` carries the undeclared-site text for a key, where the caller's class needs its own
    words; a key it does not carry gets the loop scan's. `listing` carries a key's site lines, which
    its count-mismatch line ends with, so a drifted key is ONE finding that names its sites.

    A thin adapter over the factory's `compare_counts` (TOOL-dWitnessedBar-13 S9), whose four findings
    map onto this registry's three messages; `shrink-only` reports a count that fell as well as one
    that rose, so the equality this check has always held is unchanged.
    """
    problems = []
    for finding, key, have, want in compare_counts(measured, declared, "shrink-only"):
        rel, delim = key
        if finding == "undeclared site" and explained and key in explained:
            problems.append(explained[key])
        elif finding == "undeclared site":
            problems.append(
                f"{rel}: a loop is fed by `{delim}` holding a command substitution, and no registry "
                f"row declares it ({have} site(s)) — feed the loop from a scratch FILE instead")
        elif finding == "unmeasured row":
            problems.append(
                f"{rel}: the registry declares `{delim}` and the scan no longer finds it — delete "
                f"the row, or a drained site leaves a widened exemption behind")
        else:
            problems.append(
                f"{rel}: the registry declares {want} site(s) at `{delim}` and the scan measures "
                f"{have} — the count may fall with the sites and may not rise"
                + (listing.get(key, "") if listing else ""))
    return problems


def print_populations(findings: dict[str, list[tuple[str, int, str]]], scanned: int) -> None:
    print(f"sh-hygiene: {scanned} tracked *.sh scanned")
    for key, label, gated in CLASSES:
        sites = findings[key]
        files = len({rel for rel, _l, _d in sites})
        mark = "GATED" if gated else "near miss"
        print(f"sh-hygiene:   [{mark}] {len(sites)} site(s) in {files} file(s) — {label}")


def check_probe_scrubbed(code: str, start: int) -> bool:
    """True when the probe at `start` is the first command of a `(` opening with the scrub."""
    return bool(SCRUBBED.search(code[:start]))


def scan_probe_file(text: str) -> dict[str, list[tuple[int, str, str]]]:
    """Classify every location probe in one shell source: `{class-key: [(line, key, remedy), ...]}`.

    Only the gated forms carry a key, and only a bare one a remedy: the line with the scrub put in,
    after the `(` the probe opens, or around the probe in a subshell of its own where none does.
    """
    found: dict[str, list[tuple[int, str, str]]] = {key: [] for key, _m, _l in PROBE_CLASSES}
    for number, raw in enumerate(text.split("\n"), 1):
        line = raw.rstrip("\r")
        code = extract_code(line)
        if PROBE_C.search(line[len(code):]) or PROBE_CD.search(line[len(code):]):
            found["comment"].append((number, "", ""))
        moved: list[tuple[int, int]] = []
        for pattern, form in ((PROBE_C, "-C"), (PROBE_CD, "cd")):
            for match in pattern.finditer(code):
                key = f"{form} {match.group(1)} --{match.group(2)}"
                moved.append(match.span())
                if check_probe_scrubbed(code, match.start()):
                    found["scrubbed"].append((number, key, ""))
                    continue
                head = code[:match.start()].rstrip()
                remedy = (head + PROBE_SCRUB + code[match.start():] if head.endswith("(") else
                          head + " (" + PROBE_SCRUB + match.group(0) + ")" + code[match.end():])
                found["bare"].append((number, key, remedy.strip()))
        found["identity"].extend((number, "", "") for _m in PROBE_IDENTITY.finditer(code))
        found["cwd"].extend((number, "", "") for match in PROBE_CWD.finditer(code)
                            if not any(start <= match.start() < end for start, end in moved))
    return found


def scan_probe_tree(root: pathlib.Path, pathspecs: list[str]
                    ) -> tuple[dict[str, list[tuple[str, int, str, str]]], int]:
    """Every tracked shell source under `root` and the pathspecs, classified. Returns (found, files).

    A shell source is a `*.sh`, or an extensionless file whose first line is a shell shebang — which
    reaches a repository's git hooks without this kit naming where it keeps them.
    """
    total: dict[str, list[tuple[str, int, str, str]]] = {key: [] for key, _m, _l in PROBE_CLASSES}
    sources = read_shell_sources(root, pathspecs)
    for rel, data in sources:
        for key, sites in scan_probe_file(data.decode("utf-8", "replace")).items():
            total[key].extend((rel, line, probe, remedy) for line, probe, remedy in sites)
    return total, len(sources)


def build_probe_measured(found: dict[str, list[tuple[str, int, str, str]]]) -> dict[tuple[str, str], int]:
    """The bare sites as `{(path, probe key): count}` — the registry's own key."""
    measured: dict[tuple[str, str], int] = {}
    for rel, _line, key, _remedy in found["bare"]:
        measured[(rel, key)] = measured.get((rel, key), 0) + 1
    return measured


def print_probe_populations(found: dict[str, list[tuple[str, int, str, str]]], scanned: int) -> None:
    print(f"sh-hygiene: location probes — {scanned} tracked shell source(s) scanned")
    for key, mark, label in PROBE_CLASSES:
        sites = found[key]
        files = len({site[0] for site in sites})
        print(f"sh-hygiene:   [{mark}] {len(sites)} site(s) in {files} file(s) — {label}")


def run_probe_scan(args: list[str]) -> int:
    """`--location-probes [registry] [root] [pathspec ...]`: 0 clean, 1 findings, 2 refusal."""
    root = pathlib.Path(args[1] if len(args) > 1 else ".").resolve()
    if not root.is_dir():
        print(f"sh-hygiene: not a directory: {root}", file=sys.stderr)
        return 2
    try:
        declared, malformed = resolve_declaration(
            args[0] if args else derive_default_registry(root, "location-probe-waivers.txt"), PROBE_KEY_SHAPE)
        found, scanned = scan_probe_tree(root, args[2:])
    except OSError as exc:
        print(f"sh-hygiene: {exc}", file=sys.stderr)
        return 2
    if scanned == 0:
        print("sh-hygiene: no tracked shell source under the root and pathspecs, so this run graded "
              "NOTHING — that is a refusal and not a pass", file=sys.stderr)
        return 2
    print_registry_posture(args, derive_default_registry(root, "location-probe-waivers.txt"))
    print_probe_populations(found, scanned)
    measured = build_probe_measured(found)
    # A WAIVED SITE IS NAMED ON EVERY RUN, green included; its reason is the record its row cites.
    for key in sorted(set(measured) & set(declared)):
        print(f"sh-hygiene: waived — {key[0]}: `{key[1]}` × {declared[key]}")
    explained: dict[tuple[str, str], str] = {}
    for rel, line, key, remedy in found["bare"]:
        explained.setdefault((rel, key), f"{rel}: the location probe `{key}` is asked bare and no "
                                         f"registry row declares it — scrub each site in place:")
        explained[(rel, key)] += f"\n    {rel}:{line}: {remedy}"
    problems = malformed + check_registry(measured, declared, explained)
    if not problems:
        print(f"sh-hygiene: OK — {sum(declared.values())} declared site(s) in {len(declared)} row(s), "
              f"no undeclared location probe asked from a moved directory")
        return 0
    print(f"sh-hygiene: {len(problems)} finding(s). With GIT_DIR set and no GIT_WORK_TREE, which git "
          f"exports into a linked worktree's hooks and merge drivers, git takes the current directory "
          f"for the top of the work tree, so a probe asked from a moved directory answers about that "
          f"directory as if it were the root.")
    for problem in problems:
        print(f"  {problem}")
    return 1


# ---- the SPAWN-IDIOM classes, `--spawn-idioms` --------------------------------------------------
# Under MSYS a fork costs 89 to 315 ms, and each class below forks for work bash does in-process. The
# taxonomy, in report order: (key, BANNED, label). A BANNED class takes no registry row at all.
SPAWN_CLASSES = [
    ("epoch-date", True, "`$(date [-u] +%s)` or `+%s%N)` — `$EPOCHSECONDS`, or `${EPOCHREALTIME/[.,]/}` scaled, "
                         "is the same answer with no fork"),
    ("cat-heredoc", True, "`$(cat <<…` — read the heredoc with `IFS= read -r -d '' v <<'TAG' || :` instead"),
    ("redirected-read", True, "`$(<f …)` with another redirection inside — bash's no-fork read is defeated, "
                              "so it reads EMPTY and still forks"),
    ("awk-listing", True, "awk `-v NAME=` bound from a whole-repo listing — at megabytes the MSYS spawn "
                          "never returns; hand awk the list as a file operand"),
    ("pure-fn-subst", False, "`$(f …)`, `f` defined in the file or a library it sources, its body spawning nothing"),
    ("printf-subst", False, "`$(printf FMT ARGS)` with no pipe or redirect, FMT not ending `\\n` — `printf -v`"),
    ("cat-file", False, "`$(cat <one word> [2>/dev/null])` — `$(<file)`"),
    ("path-subst", False, "`$(basename …)` or `$(dirname …)` — parameter expansion"),
    ("date-fmt", False, "`$(date [-u] +FMT)` with no `-d`/`-r` and a FMT `printf %(…)T` spells"),
    ("var-pipe", False, "`printf`/`echo` of one expansion piped into `grep -q/-c`, `wc -l`, `tr`, `sed s///`, "
                        "`head -1` or `cut` — a parameter expansion or a `[[ =~ ]]`"),
]
SPAWN_BANNED = [key for key, banned, _l in SPAWN_CLASSES if banned]
SPAWN_REGISTERED = [key for key, banned, _l in SPAWN_CLASSES if not banned]
# The remedy each BANNED site prints beside it.
SPAWN_REMEDY = {
    "epoch-date": "use $EPOCHSECONDS, or ${EPOCHREALTIME/[.,]/} scaled for %s%N",
    "cat-heredoc": "read the heredoc first: IFS= read -r -d '' v <<'TAG' || :",
    "redirected-read": "redirect the enclosing command, or test the file first and keep $(<f) bare",
    "awk-listing": "hand awk the list as a file: awk 'FNR == NR { l[++n] = $0; next } …' "
                   "<(printf '%s\\n' \"$VAR\") -",
}
# A registry key is one of the registry classes; a BANNED class name is refused as a row by name.
SPAWN_KEY = re.compile(r"\A(?:" + "|".join(re.escape(key) for key, _b, _l in SPAWN_CLASSES) + r")\Z")
SPAWN_KEY_SHAPE = (SPAWN_KEY, "a spawn-idiom class name", "CLASS")
EPOCH_DATE = re.compile(r"date(?:[ \t]+-u)?[ \t]+['\"]?\+%s(?:%N)?['\"]?")
DATE_FMT = re.compile(r"date(?:[ \t]+-u)?[ \t]+(\+[^\s'\"]+|'\+[^']*'|\"\+[^\"$`]*\")")
CAT_FILE = re.compile(r"cat[ \t]+(?:\"[^\"]*\"|'[^']*'|[^\s\"'|<>;&()]+)(?:[ \t]+2>[ \t]*/dev/null)?")
VAR_PIPE = re.compile(
    r"(?<![\w-])(?:printf[ \t]+(?:'%s(?:\\n)?'|\"%s(?:\\n)?\")|echo(?:[ \t]+-[neE]+)?)[ \t]+"
    r"(?:\"\$\{?[A-Za-z_][A-Za-z0-9_]*(?:\[[^\]\"]*\])?(?:[#%/:][^}\"]*)?\}?\"|\$\{?[A-Za-z_][A-Za-z0-9_]*\}?)"
    r"[ \t]*\|[ \t]*(?:grep[ \t]+-[A-Za-z]*[qc]|wc[ \t]+-l(?![\w-])|tr(?![\w-])|sed[ \t]+(?:-e[ \t]+)?['\"]?s"
    r"|head[ \t]+-(?:n[ \t]*)?1(?!\d)|cut(?![\w-]))")
# `name() {`, `function name {` — a function definition. Group 1 the indent, 2 the name, 3 the rest.
FUNCTION_DEF = re.compile(r"\A([ \t]*)(?:function[ \t]+)?([A-Za-z_][A-Za-z0-9_]*)[ \t]*\(\)[ \t]*\{(.*)\Z")
# `. <path>.sh` or `source <path>.sh` — a library sourced by a literal file name.
SOURCED = re.compile(r"(?:^|[;&|{ \t])(?:\.|source)[ \t]+\"?[^\"\s;]*?([A-Za-z0-9_.-]+\.sh)\"?", re.M)
# The commands a pure body may run: every one is a builtin or a keyword, so none of them forks.
PURE_COMMANDS = frozenset(
    ": true false printf echo local declare typeset export readonly unset return read shift break continue "
    "test [ [[ let case esac for in do done if then elif else fi while until set cd trap exit getopts "
    "mapfile readarray pushd popd shopt".split())


def read_substitution(code: str, start: int) -> str:
    """The text inside the `$(` at `start`, balanced over quotes and nested substitutions.

    An unbalanced one — a substitution that continues on the next line — returns the rest of the line,
    which is enough for every predicate here: each reads only the command's first words.
    """
    depth, i, quote = 1, start + 2, ""
    while i < len(code):
        ch = code[i]
        if ch == "\\" and quote != "'":
            i += 2
            continue
        if quote:
            if ch == quote:
                quote = ""
        elif ch in "'\"":
            quote = ch
        elif ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
            if depth == 0:
                return code[start + 2:i]
        i += 1
    return code[start + 2:]


def build_unquoted(text: str) -> str:
    """The text with every quoted string, `${…}`, `$(…)` and `$((…))` replaced by `Q`."""
    out, i = [], 0
    while i < len(text):
        ch = text[i]
        if ch == "\\":
            out.append("Q")
            i += 2
        elif ch in "'\"":
            end = text.find(ch, i + 1)
            end = len(text) if end < 0 else end + 1
            out.append("Q")
            i = end
        elif text.startswith("${", i):
            depth, j = 0, i + 1
            while j < len(text):
                depth += {"{": 1, "}": -1}.get(text[j], 0)
                if depth == 0:
                    break
                j += 1
            out.append("Q")
            i = j + 1
        elif text.startswith("$(", i):
            inner = read_substitution(text, i)
            out.append("Q")
            i += len(inner) + 3
        else:
            out.append(ch)
            i += 1
    return "".join(out)


def check_pure_body(body: str) -> bool:
    """True when a function body runs only builtins and keywords, so a `$(f …)` call buys only a fork.

    A body that calls another function is graded impure: that is a MISS, never a false red. So are a
    pipeline, a substitution, a process substitution and any external command.
    """
    if check_substitution(body) or "<(" in body or ">(" in body:
        return False
    text = build_unquoted(body)
    text = re.sub(r"\(\([^()]*\)\)", ":", text)
    text = re.sub(r"\[\[.*?\]\]", "[[", text)
    # A case pattern, after `in` or `;;` or at a line's start, is not a command and its `|` no pipe.
    text = re.sub(r"(?m)(?:\bin\b|;;|^)[ \t]*\(?[^\s;()|]*(?:\|[^\s;()|]*)*\)", ";", text)
    if re.search(r"(?<!\|)\|(?![|&])", text) or re.search(r"(?<![&>])&(?![&>])", text):
        return False
    for segment in re.split(r"\n|;;|;|&&|\|\||[{}()]", text):
        words = segment.split()
        while words and words[0] in ("!", "if", "elif", "while", "until", "then", "do", "else", "time"):
            words.pop(0)
        while words and re.match(r"\A[A-Za-z_][A-Za-z0-9_]*(?:\[[^\]]*\])?\+?=", words[0]):
            words.pop(0)
        if words and words[0] not in PURE_COMMANDS and not re.match(r"\A[0-9]*[<>]", words[0]):
            return False
    return True


def read_code_lines(text: str) -> list[tuple[int, str, str]]:
    """Each line as (1-based number, code half, comment half), a QUOTED heredoc's body dropped.

    A quoted delimiter expands nothing, so its body is data — embedded Python, a written specimen —
    and never a site. An unquoted body expands, so it is read as code.
    """
    lines = text.split("\n")
    out: list[tuple[int, str, str]] = []
    i = 0
    while i < len(lines):
        raw = lines[i].rstrip("\r")
        code = extract_code(raw)
        out.append((i + 1, code, raw[len(code):]))
        match = None if HERESTRING in code else HEREDOC.search(code)
        if match and match.group(2):
            _body, end = extract_heredoc_body(lines, i, match.group(1), match.group(3))
            i = end + 1 if end > i else len(lines)
            continue
        i += 1
    return out


def read_function_bodies(code_lines: list[tuple[int, str, str]]) -> dict[str, str]:
    """Every function defined in one source, `{name: body code}`; a later definition wins."""
    bodies: dict[str, str] = {}
    i = 0
    while i < len(code_lines):
        match = FUNCTION_DEF.match(code_lines[i][1])
        if not match:
            i += 1
            continue
        indent, name, rest = match.groups()
        if rest.rstrip().endswith("}"):
            bodies[name] = rest.rstrip()[:-1]
            i += 1
            continue
        body = [rest]
        j = i + 1
        while j < len(code_lines) and not re.match(re.escape(indent) + r"\}", code_lines[j][1]):
            body.append(code_lines[j][1])
            j += 1
        bodies[name] = "\n".join(body)
        i = j + 1
    return bodies


def read_function_spans(code_lines: list[tuple[int, str, str]]) -> list[tuple[int, int]]:
    """Each function's `(first, last)` index into `code_lines`, in definition order.

    `first` is the definition line and `last` the line whose code opens with a `}` at the definition's
    indent, as `read_function_bodies` finds a body's end, else the source's last line. A definition
    that closes on its own line is `(i, i)`. The temp-name and stage-commit modes read a line's scope
    as the innermost span holding it.
    """
    spans: list[tuple[int, int]] = []
    for i, (_number, code, _comment) in enumerate(code_lines):
        head = FUNCTION_DEF.match(code)
        if head and head.group(3).rstrip().endswith("}"):
            spans.append((i, i))
        elif head:
            close = re.compile(re.escape(head.group(1)) + r"\}")
            spans.append((i, next((j for j in range(i + 1, len(code_lines)) if close.match(code_lines[j][1])),
                                  len(code_lines) - 1)))
    return spans


def build_blanked(code: str, keep_substitutions: bool = False) -> str:
    """The code half of one line with every quoted character blanked to `_` and its length kept.

    So a `;`, an `mv` or a `git` inside quotes is data, and an offset into the result is an offset into
    the line. The quote characters stay, and a backslash pair outside single quotes is blanked whole.
    With `keep_substitutions`, a `$( … )` inside double quotes stays code, its own quoting tracked inside
    it, so `"$(git diff --cached)"` is read and `"run git add"` is not; one that does not close on the
    line keeps the rest of the line as code. Quoting carried across lines is not tracked.
    """
    flat, quote, k = [], "", 0
    while k < len(code):
        ch = code[k]
        if ch == "\\" and quote != "'":
            flat.append("_" * len(code[k:k + 2]))
            k += 2
            continue
        if keep_substitutions and quote == '"' and code.startswith("$(", k):
            inner = read_substitution(code, k)
            closed = code.startswith(")", k + 2 + len(inner))
            flat.append("$(" + build_blanked(inner, True) + (")" if closed else ""))
            k += 2 + len(inner) + (1 if closed else 0)
            continue
        if quote:
            flat.append(ch if ch == quote else "_")
            quote = "" if ch == quote else quote
        else:
            quote = ch if ch in "'\"" else ""
            flat.append(ch)
        k += 1
    return "".join(flat)


def check_spawn_substitution(inner: str, pure: set[str], impure: set[str]) -> tuple[str, bool]:
    """Classify the text inside one `$( )`: (class key, is-site). A near miss is (class, False)."""
    text = inner.strip()
    word = text.split()[0] if text.split() else ""
    flat = build_unquoted(text)
    redirected = bool(re.search(r"[<>|]", flat))
    if word == "date":
        if EPOCH_DATE.fullmatch(text):
            return "epoch-date", True
        fmt = DATE_FMT.fullmatch(text)
        return "date-fmt", bool(fmt and not re.search(r"%N|%:z|%-|%_|%s", fmt.group(1)))
    if re.match(r"cat[ \t]*<<", text):
        return "cat-heredoc", True
    if text.startswith("<"):
        return "redirected-read", bool(re.search(r"[0-9]*[<>]", flat[1:]))
    if word == "cat":
        return "cat-file", bool(CAT_FILE.fullmatch(text))
    if word in ("basename", "dirname"):
        return "path-subst", True
    if word == "printf":
        fmt = text.split()[1] if len(text.split()) > 1 else ""
        return "printf-subst", not redirected and not re.search(r"\\n['\"]?\Z", fmt)
    if word in pure:
        return "pure-fn-subst", True
    if word in impure:
        return "pure-fn-subst", False
    return "", False


# A whole-repo listing: `git` with any `-C`/`-c` operands then a listing subcommand, or `find`.
AWK_LISTING = re.compile(r"(?<![\w$.-])(?:git(?:[ \t]+-[Cc][ \t]+\S+)*[ \t]+"
                         r"(?:ls-files|log|ls-tree|grep|rev-list|diff)|find)(?![\w-])")
# A reduction of that listing to a scalar, each form tied to its command: a count, or the first line
# alone through `head` or through `git log`/`rev-list`'s own limit of exactly one. Each command's
# word walk never steps over a bare flag of its own that takes an operand, so that operand is never
# read as the `-1`: `head` refuses `-n`, `-c`, `--lines` and `--bytes`, and `git` refuses `-n` and
# `--max-count` alone, since its `-c` is the combined-diff flag and takes no operand.
AWK_WALK = r"(?:[ \t]+(?!(?:{})(?![^\s|;&]))[^\s|;&]+)*?"
AWK_SCALAR = re.compile(r"(?<![\w-])(?:grep[ \t]+-[A-Za-z]*c|wc[ \t]+-[lc](?![\w-])"
                        r"|head" + AWK_WALK.format(r"-[nc]|--lines|--bytes") +
                        r"[ \t]+(?:-1|-n[ \t]*1|--lines[= \t]1)(?!\d)"
                        r"|git(?:[ \t]+-[Cc][ \t]+\S+)*[ \t]+(?:log|rev-list)" +
                        AWK_WALK.format(r"-n|--max-count") +
                        r"[ \t]+(?:-1|-n[ \t]+1|--max-count[= \t]1)(?!\d))")


def read_listing(inner: str) -> bool | None:
    """One substitution's text: None when no listing runs, False when it is reduced to a scalar."""
    flat = build_blanked(inner)
    if not AWK_LISTING.search(flat):
        return None
    return not AWK_SCALAR.search(flat)


def read_listing_bindings(code_lines: list[tuple[int, str, str]]) -> dict[str, bool]:
    """Every name a code half binds to a listing: True when any binding is unreduced, else False.

    A binding is `NAME=$(` or `NAME="$(` led by the line start, a `; & | ( {` separator, or
    `local`/`declare`/`readonly`/`export`/`typeset` with optional `-flags`, so `echo x=$(…)` binds nothing.
    """
    bindings: dict[str, bool] = {}
    for _number, code, _comment in code_lines:
        for match in re.finditer(r"(?:^|[;&|({])[ \t]*(?:(?:local|declare|readonly|export|typeset)"
                                 r"(?:[ \t]+-[A-Za-z]+)*[ \t]+)?([A-Za-z_][A-Za-z0-9_]*)=\"?(\$\()(?!\()",
                                 build_blanked(code, True)):
            verdict = read_listing(read_substitution(code, match.start(2)))
            if verdict is not None:
                bindings[match.group(1)] = bindings.get(match.group(1), False) or verdict
    return bindings


def read_awk_values(half: str, bindings: dict[str, bool]) -> list[bool]:
    """One verdict per `-v` value of each `awk` on the half that is a listing, inline or bound."""
    verdicts: list[bool] = []
    next_word = re.compile(r"[ \t]+(" + PROBE_WORD + r")")
    for match in re.finditer(r"(?<![^\s;&|({])awk(?![\w.-])", build_blanked(half, True)):
        at, assignments = match.end(), []
        while word := next_word.match(half, at):
            at, text = word.end(), word.group(1)
            if text in ("-v", "-F", "-f"):
                operand = next_word.match(half, at)
                if not operand:
                    break
                at = operand.end()
                if text == "-v":
                    assignments.append(operand.group(1))
            elif text.startswith("-v"):
                assignments.append(text[2:])
            elif not text.startswith("-") or text == "--":
                break
        for assignment in assignments:
            value = assignment.partition("=")[2] if "=" in assignment else ""
            if value.startswith(("$(", '"$(')):
                verdict = read_listing(read_substitution(value, value.index("$(")))
            else:
                # Exactly one expansion: `$N`, `${N}`, `"$N"` or `"${N}"`.
                single = re.fullmatch(r"(\"?)\$(?:\{([A-Za-z_][A-Za-z0-9_]*)\}|([A-Za-z_][A-Za-z0-9_]*))\1",
                                      value)
                verdict = bindings.get(single.group(2) or single.group(3)) if single else None
            if verdict is not None:
                verdicts.append(verdict)
    return verdicts


# What can change a shell source's context: in code, in text that still expands, in a `${…}` and in a
# subscript. In code that is a command's end, the words `case`, `esac` and `trap`, and a `[[ … ]]` too.
QUOTE_DOLLAR = r"\$(?:\(\(?|[{$\[])"
QUOTE_ANY = r"\\|\$?'|\"|`|" + QUOTE_DOLLAR
QUOTE_CODE = re.compile(QUOTE_ANY + r"|[?*+@!]\(|\(\(?|\)|<<<|<<-?|\n|(?<![^ \t\n;&|()])#"
                        r"|(?<![\w$./=-])(?:case|esac|trap)(?![\w./=-])|;|(?<!>)\||(?<![<>])&(?!>)"
                        r"|\[\[|(?<=\s)\]\](?![^\s;&|)])|(?:[A-Za-z_]\w*)?\[")
QUOTE_TEXT = re.compile(r"\\|\"|`|" + QUOTE_DOLLAR)
QUOTE_PARAM = re.compile(QUOTE_ANY + r"|\}|[<>]\(")
QUOTE_INDEX = re.compile(QUOTE_ANY + r"|[][\n;&|()<]|(?<=\s)#")
QUOTE_TOKENS = {"code": QUOTE_CODE, "substitution": QUOTE_CODE, "arithmetic": QUOTE_CODE, "index": QUOTE_INDEX,
                "double": QUOTE_TEXT, "heredoc": QUOTE_TEXT, "parameter": QUOTE_PARAM}
# The rest of a `'…'`, of a `$'…'` and of a backtick substitution after its opening character. The last
# matches only where nothing inside quotes, escapes or comments, so any other is refused.
SINGLE_REST = re.compile(r"[^']*'")
ANSI_REST = re.compile(r"[^'\\]*(?:\\.[^'\\]*)*'", re.S)
BACKTICK_REST = re.compile(r"[^'\"\\#`]*`")
# A heredoc's delimiter word, matched only where it is read whole and its quoting is plain.
HEREDOC_WORD = re.compile(r"[ \t]*((?:\\.|'[^'\n\\]*'|\"[^\"\n\\]*\"|[^\s;&|<>()'\"\\`$]|\$(?!['\"(]))+)"
                          r"(?=[\s;&|<>()]|\Z)")
# The head of a `${NAME`, then the operators whose operand a quote quotes in: a pattern's, inside double
# quotes too, and with a default's, outside them. Any other operand is a subscript's or an offset's arithmetic.
PARAM_HEAD = r"\$\{[!#]?(?:\w+|[-@*?$!#])(?:\[(?:[^\[\]]|\[[^\[\]]*\])*\])?"
PATTERN_PARAM = re.compile(PARAM_HEAD + r"[#%/^,]")
QUOTED_PARAM = re.compile(PARAM_HEAD + r"(?:[#%/^,]|:?[-=+?])")
# A `${NAME[` whose subscript is still open where the match ends: a `}` there is text.
OPEN_PARAM = re.compile(r"\$\{[!#]?\w+\[(?:[^\[\]]|\[[^\[\]]*\]|\[)*\Z")
# The keywords a command word may follow at a segment's start: ONE list, read by three predicates.
TEMP_KEYWORDS = ("if", "then", "else", "elif", "do", "while", "until")
# What stands between a command line's start and a `case` or an `esac` that is surely the keyword, and what
# follows a `case`: its subject and an `in`. Here a doubt refuses the source.
CASE_LEAD = re.compile(r"[ \t]*(?:(?:" + "|".join(TEMP_KEYWORDS) + r")[ \t]+)*")
CASE_SUBJECT = re.compile(r"[ \t]+" + PROBE_WORD + r"[ \t]+in")


def derive_literal_map(text: str) -> tuple[bytearray, bool]:
    """One mark per character: 0 code the shell runs, 1 text it expands nothing in, 2 text it expands a
    `$(` in but reads no command from; and whether the whole source was read with certainty.

    Quoting is carried from the first character to the last, so the middle of a many-line awk program is
    text and the argument after its closing quote is code. The walk jumps between the characters that can
    change the context and never visits the others. Every quoted text after a bare word `trap` is taken for
    its handler, up to the end of the simple command: code, marked 0.

    Where the second value is False the marks mean nothing and the caller counts everything. That is the
    answer to a quote, substitution or heredoc still open at the end, and to every shape the walk does not
    model, because a guess finds its place again by accident and hides a live fork. The answer to a newly
    found shape is another `return marks, False` with its row in `quoting_cases`, never a reading of it: the
    self-test cuts each refusal, condition and pattern alternative of this walk, and reds one no row turns
    on. The README's `--spawn-idioms` section lists the shapes.
    """
    marks, at = bytearray(len(text)), 0

    def build_frame(kind: str, end: int, quoted: bool = False, trap: int | None = None, math: bool = False) -> dict:
        # `depth` counts the open parens, or the brackets of an `index`; `bodies` holds the heredocs the next
        # newline starts; `lead` is where the command line or the quoted text began. `quoted` is a `${…}`
        # inside quotes, or a `"…"` that is a `trap` handler. `trap`, `test` and `group` are the depth at a
        # bare word `trap`, at an open `[[` and at an open pattern group, `@(…)` or a regex's, or None. `cases`
        # counts the open `case`, and `math` is on in a subscript or an offset, which bash expands as
        # arithmetic.
        return {"kind": kind, "end": end, "depth": 1, "quoted": quoted, "cases": 0, "bodies": [],
                "reading": False, "after": 0, "lead": at, "trap": trap, "test": None, "group": None, "math": math}

    stack = [build_frame("code", len(text))]
    while True:
        top = stack[-1]
        kind, end = top["kind"], top["end"]
        if top["reading"]:
            if not top["bodies"]:
                top["reading"], top["lead"] = False, at
                continue
            dash, literal, tag = top["bodies"].pop(0)
            # A line that opens with the tag and later holds a `)` ends the body too, inside a `$(`.
            close = re.compile(("^\t*" if dash else "^") + re.escape(tag) + r"(?:\r?$|.*(\)))", re.M
                               ).search(text, at, end)
            if not close or close.group(1):
                return marks, False
            top["after"] = min(close.end() + 1, end)
            if literal:
                marks[at:close.start()] = b"\1" * (close.start() - at)
                at = top["after"]
            elif text.find("\\\n", at, close.start()) >= 0:
                return marks, False  # a joined line can hide the tag, or make one
            else:
                stack.append(build_frame("heredoc", close.start()))
            continue
        hit = QUOTE_TOKENS[kind].search(text, at, end)
        stop = hit.start() if hit else end
        if kind in ("double", "heredoc", "parameter"):
            marks[at:stop] = b"\2" * (stop - at)
        if not hit:
            if kind != "heredoc":
                return marks, len(stack) == 1
            stack.pop()
            at = stack[-1]["after"]
            continue
        token, at = hit.group(), hit.end()
        runs = kind in ("code", "substitution")
        handler = top["trap"] is not None
        math = top["math"] or (kind == "parameter" and not QUOTED_PARAM.match(text, top["lead"] - 2, stop))
        if top["group"] is not None and token in ("\n", ";", "&", "<<", "<<-"):
            return marks, False  # text in a pattern, and not in a subshell that looks like one
        if kind == "index" and token in "\n;&|()<":
            return marks, False  # text in a subscript, and not in an argument that looks like one
        if kind == "index" and token in "[]":
            top["depth"] += 1 if token == "[" else -1
            if not top["depth"]:
                stack.pop()
        elif token == "\\":
            at = min(at + 1, end)
            if runs or not handler:
                marks[stop:at] = b"\1" * (at - stop)
            before, joins = text[max(stop - 1, 0):stop], text[stop:at] == "\\\n"
            if joins and before.strip() and text[at:at + 1].strip() and (kind != "double" or before == "$"):
                return marks, False  # two halves of one token
            if math and text.startswith("$(", stop + 1):
                return marks, False  # a key of an array expands twice
            # A `#` behind an escape opens a comment only where the escape joins a line to a blank.
            if runs and text.startswith("#", at) and not (joins and not marks[stop - 1]):
                return marks, False
        elif token in ("'", "$'"):
            if kind == "arithmetic":
                return marks, False
            if token == "$'" and (any(frame["group"] is not None for frame in stack) or (
                    kind == "parameter" and not PATTERN_PARAM.match(text, top["lead"] - 2, end))):
                return marks, False  # in a default or a pattern inside a `"$(…)"`, bash runs a `$(` in it
            if top["quoted"]:
                continue
            rest = (ANSI_REST if token == "$'" else SINGLE_REST).match(text, at, end)
            if not rest or (math and "$(" in rest.group()):
                return marks, False  # bash runs a `$(` a single quote holds in arithmetic
            stop, at = at, rest.end()
            if not handler:
                marks[stop:at] = b"\1" * (at - stop)
        elif token == '"' and kind != "double":
            stack.append(build_frame("double", end, quoted=handler, math=math))
        elif token == "`":
            rest = BACKTICK_REST.match(text, at, end)
            if not rest:
                return marks, False
            at = rest.end()
        elif token == "$[" or (token == "$$" and text.startswith(("(", "{"), at)):
            return marks, False  # bash pairs the bracket behind a `$$`, and runs no command in it
        elif token == "${":
            if text[at:at + 1] in " \t\n|":
                return marks, False  # `${ …; }` runs commands
            inside = kind in ("double", "heredoc", "arithmetic") or top["quoted"]
            stack.append(build_frame("parameter", end, quoted=inside and not PATTERN_PARAM.match(text, stop, end),
                                     trap=top["trap"], math=math))
        elif token[-1] == "[" and token != "[[":
            if runs and (len(token) > 1 or top["depth"] > 1):
                stack.append(build_frame("index", end, trap=top["trap"], math=True))
        elif token == "$(":
            stack.append(build_frame("substitution", end, math=math))
        elif token == "$((" or (token == "((" and kind != "arithmetic"):
            stack.append(build_frame("arithmetic", end))
        elif token[-1] == "(":
            if kind == "parameter":
                return marks, False  # bash reads commands in a `<(…)` there
            if runs and top["group"] is None and (len(token) > 1 or (
                    top["test"] is not None and text.find("=~", top["lead"], stop) >= 0)):
                top["group"] = top["depth"]
            top["depth"] += token.count("(")
        elif token == ")" and top["depth"] > 1:
            top["depth"] -= 1
            if top["depth"] == top["group"]:
                top["group"] = None
        elif token == ")" and (kind == "code" or top["cases"]):
            top["lead"] = at  # the `)` that ends a `case` pattern
        elif token in (")", "}", '"'):
            if top["bodies"] or OPEN_PARAM.match(text, top["lead"] - 2, stop):
                return marks, False
            if kind == "arithmetic":
                if not text.startswith(")", at, end):
                    return marks, False  # two subshells, not arithmetic
                at += 1
            elif kind == "double" and top["quoted"]:
                marks[top["lead"]:stop] = bytes(stop - top["lead"])
            stack.pop()
        elif token == "#":
            if kind == "arithmetic" or text[stop - 1:stop] in (")", "|"):
                return marks, False  # a comment in one reading, and a character in another
            at = text.find("\n", at, end)
            at = end if at < 0 else at
            marks[stop:at] = b"\1" * (at - stop)
        elif token in (";", "&", "|", "\n"):
            if token == "\n":
                top["reading"] = bool(top["bodies"])
            if token != "|":  # what follows one may be a `case` pattern
                top["lead"] = at
            if top["trap"] is not None and top["depth"] <= top["trap"]:
                top["trap"] = None
        elif token == "trap":
            if not handler:
                top["trap"] = top["depth"]
        elif token in ("[[", "]]"):
            if (top["test"] is None or top["test"] == top["depth"]) and not marks[stop - 1]:
                top["test"] = top["depth"] if token == "[[" else None
        elif token in ("<<", "<<-") and kind != "arithmetic":
            word = HEREDOC_WORD.match(text, at, end)
            if not word:
                return marks, False
            tag = re.sub(r"\\(.)|['\"]", r"\1", word.group(1))
            top["bodies"].append((token == "<<-", tag != word.group(1), tag))
            at = word.end()
        elif token in ("case", "esac") and (kind == "substitution" or handler):
            if (top["depth"] > 1 or top["test"] is not None or not CASE_LEAD.fullmatch(text, top["lead"], stop)
                    or not (CASE_SUBJECT.match(text, at, end) if token == "case" else top["cases"])):
                return marks, False
            top["cases"] += 1 if token == "case" else -1


def scan_spawn_file(text: str, library: dict[str, str] | None = None,
                    quoting: tuple[bytearray, bool] | None = None) -> dict[str, list[tuple[int, bool, str]]]:
    """Classify every spawn idiom in one shell source: `{class: [(line, is-site, code), ...]}`.

    `library` is the functions of the libraries this file sources; the file's own definitions win.
    `quoting` is `derive_literal_map` of the text, derived here when absent. A spelling in a comment, a
    `$(` in text the shell expands nothing in and a pipe in any quoted text are near misses of their class
    and never sites, but for quoted text after a bare word `trap` in its command, which is code. Where the
    quoting was not read with certainty, every one on a code half counts.
    """
    code_lines = read_code_lines(text)
    marks, closed = quoting or derive_literal_map(text)
    starts = [0]
    for line in text.split("\n"):
        starts.append(starts[-1] + len(line) + 1)
    bodies = dict(library or {})
    bodies.update(read_function_bodies(code_lines))
    pure = {name for name, body in bodies.items() if check_pure_body(body)}
    impure = set(bodies) - pure
    bindings = read_listing_bindings(code_lines)
    found: dict[str, list[tuple[int, bool, str]]] = {key: [] for key, _b, _l in SPAWN_CLASSES}
    for number, code, comment in code_lines:
        at = starts[number - 1]
        for half, live in ((code, True), (comment, False)):
            for verdict in read_awk_values(half, bindings):
                found["awk-listing"].append((number, verdict and live, code.strip()))
            for match in re.finditer(r"\$\((?!\()", half):
                key, site = check_spawn_substitution(read_substitution(half, match.start()), pure, impure)
                if key:
                    expands = live and not (closed and marks[at + match.start()] == 1)
                    found[key].append((number, site and expands, code.strip()))
            for match in VAR_PIPE.finditer(half):
                runs = live and not (closed and marks[at + match.start()])
                found["var-pipe"].append((number, runs, code.strip()))
    return found


def read_shell_sources(root: pathlib.Path, pathspecs: list[str]) -> list[tuple[str, bytes]]:
    """Every tracked shell source under the pathspecs: a `*.sh`, or an extensionless shebang file."""
    listing = subprocess.run(
        ["git", "ls-files", "-z", "--", *(pathspecs or ["."])],
        cwd=str(root), capture_output=True, text=True, encoding="utf-8",
    )
    if listing.returncode != 0:
        raise OSError("git ls-files failed, so the population could not be derived at all: "
                      + (listing.stderr or "").strip())
    sources = []
    for rel in sorted(remove_home_graded(root, [p for p in listing.stdout.split("\0") if p])):
        full = root / rel
        name = rel.rsplit("/", 1)[-1]
        if not full.is_file() or not (name.endswith(".sh") or "." not in name):
            continue
        data = full.read_bytes()
        if not name.endswith(".sh") and not SHELL_SHEBANG.match(data.split(b"\n", 1)[0]):
            continue
        sources.append((rel, data))
    return sources


def scan_spawn_tree(root: pathlib.Path, pathspecs: list[str]
                    ) -> tuple[dict[str, list[tuple[str, int, bool, str]]], int, int, list[str]]:
    """The product population under the pathspecs, plus every tracked `*.test.sh` for the registry
    classes only. Returns (found, product files, suite files, the files whose quoting does not close).
    A BANNED class is graded on product.
    """
    product = read_shell_sources(root, pathspecs)
    names = {rel for rel, _d in product}
    suites = [(rel, data) for rel, data in read_shell_sources(root, ["*.test.sh"]) if rel not in names]
    texts = {rel: data.decode("utf-8", "replace") for rel, data in product + suites}
    by_name: dict[str, list[str]] = {}
    for rel in texts:
        by_name.setdefault(rel.rsplit("/", 1)[-1], []).append(rel)
    found: dict[str, list[tuple[str, int, bool, str]]] = {key: [] for key, _b, _l in SPAWN_CLASSES}
    unclosed: list[str] = []
    for rel, text in sorted(texts.items()):
        library: dict[str, str] = {}
        folder = rel.rsplit("/", 1)[0] + "/" if "/" in rel else ""
        for lib in sorted(set(SOURCED.findall(text))):
            here = folder + lib
            target = here if here in texts else (by_name.get(lib, [""])[0] if len(by_name.get(lib, [])) == 1 else "")
            if target and target != rel:
                library.update(read_function_bodies(read_code_lines(texts[target])))
        suite = rel not in names
        quoting = derive_literal_map(text)
        if not quoting[1]:
            unclosed.append(rel)
        for key, sites in scan_spawn_file(text, library, quoting).items():
            if suite and key in SPAWN_BANNED:
                continue
            found[key].extend((rel, line, site, code) for line, site, code in sites)
    return found, len(product), len(suites), unclosed


def build_spawn_measured(found: dict[str, list[tuple[str, int, bool, str]]]) -> dict[tuple[str, str], int]:
    """The registry classes' sites as `{(path, class): count}` — the registry's own key."""
    measured: dict[tuple[str, str], int] = {}
    for key in SPAWN_REGISTERED:
        for rel, _line, site, _code in found[key]:
            if site:
                measured[(rel, key)] = measured.get((rel, key), 0) + 1
    return measured


def print_spawn_populations(found: dict[str, list[tuple[str, int, bool, str]]], product: int, suites: int) -> None:
    print(f"sh-hygiene: spawn idioms — {product} product shell source(s) and {suites} suite(s) scanned; "
          f"a BANNED class grades the {product} product source(s) only")
    for key, banned, label in SPAWN_CLASSES:
        sites = [s for s in found[key] if s[2]]
        near = len(found[key]) - len(sites)
        files = len({s[0] for s in sites})
        scanned = product if banned else product + suites
        print(f"sh-hygiene:   [{'BANNED' if banned else 'registry'}] {key}: {scanned} scanned · "
              f"{len(sites)} site(s) in {files} file(s) · {near} near miss(es) — {label}")


def run_spawn_scan(args: list[str]) -> int:
    """`--spawn-idioms [registry] [root] [pathspec ...]`: 0 clean, 1 findings, 2 refusal.

    WHAT THIS DOES NOT CHECK, each a MISS and never a false red: how often a site executes; text a command
    evaluates later, which is `eval`, `bash -c`, `PS4`, `${y@P}`, a callback such as `mapfile -C`, and
    arithmetic that a variable or a quoted word hands over, as to `let`, `declare -i`, `[[ … -eq … ]]`,
    `[[ -v … ]]`, or `read` or `printf -v` with a subscript; a `trap` whose name is quoted, escaped or built
    by an expansion, and one behind an alias; a handler that comes from a variable, a function's argument
    or a command's output, or whose `$(` is spelled with an escape, such as `$\\(`, or in two pieces, two
    quotes or a continued line; an array key that opens with a second `[`, such as `a=([[x]=1)`; a fork
    spelled with backticks; a shell that is not bash, an alias that holds a quote, a file that mixes line
    endings and a source bash rejects as a syntax error; the lines `read_code_lines` drops after a
    `<<'TAG'` inside a quoted string, or after one whose own line ends inside a quote or a `$(…)`;
    a substitution split across a line continuation; transitive purity — a
    callee calling another function grades impure; repeated identical `git` queries; cross-process
    probes; and the cost of fork-free work, such as a bash `read` loop over a 13k-line file. Those last
    three are why a fork COUNT per entrypoint exists beside this lint.

    WHAT `awk-listing` DOES NOT CHECK. Three FALSE REDS, each drained by the file operand at no cost:
    the listing's size, so a pathspec-narrowed `git ls-files -- 'p*.txt'` is a site; a scalar
    reduction outside the set, which is `grep -…c`, `wc -l`, `wc -c`, `head` with `-1`, `-n 1` or
    `--lines 1`, and `git log`/`rev-list` with `-1`, `-n 1` or `--max-count=1`, such as `tail -1`,
    `sed -n 1p`, `grep --count` or `awk 'END { print NR }'`, or a scalar flag after a bare `head -n`,
    `-c`, `--lines` or `--bytes` or a bare `git -n` or `--max-count`, which the word walk never steps
    over; and scope, since a name bound to a listing anywhere in the file is a site wherever `-v`
    takes it. Nine MISSES: an operand-taking flag the walk does step over, whose operand then reads as
    the `-1`, such as `git log --author -1`; a binding led by anything but the line
    start, a `; & | ( {` separator or `local`/`declare`/`readonly`/`export`/`typeset`, such as
    `then x=$(…)` or `a=1 x=$(…)`; a second hop, `y=$x`, `mapfile`, `read`, `printf -v` or `+=`;
    a binding in a sourced library or in the caller's environment; a value that is not exactly one
    expansion, such as `"${x:-}"` or `"$x/y"`; a quoted word nesting a substitution two levels deep,
    which `PROBE_WORD` does not read as one word; awk by another name, `gawk` or `"$AWK"`, or `-v` on
    a continuation line after `awk \\`; a listing spelled outside the set, such as `git show`,
    `git for-each-ref` or `ls -R`; and a large value handed to any command other than awk, or through
    `ENVIRON`.
    """
    root = pathlib.Path(args[1] if len(args) > 1 else ".").resolve()
    if not root.is_dir():
        print(f"sh-hygiene: not a directory: {root}", file=sys.stderr)
        return 2
    try:
        declared, malformed = resolve_declaration(
            args[0] if args else derive_default_registry(root, "spawn-idiom-sites.txt"), SPAWN_KEY_SHAPE)
        found, product, suites, unclosed = scan_spawn_tree(root, args[2:])
    except OSError as exc:
        print(f"sh-hygiene: {exc}", file=sys.stderr)
        return 2
    if product == 0:
        print("sh-hygiene: no tracked shell source under the root and pathspecs, so this run graded "
              "NOTHING — that is a refusal and not a pass", file=sys.stderr)
        return 2
    print_registry_posture(args, derive_default_registry(root, "spawn-idiom-sites.txt"))
    print_spawn_populations(found, product, suites)
    for rel in unclosed:
        print(f"sh-hygiene: quoting not read to the end of {rel}: every $( in it is counted")
    for key in [k for k in declared if k[1] in SPAWN_BANNED]:
        malformed.append(f"{key[0]}: the registry declares `{key[1]}`, a BANNED class no row can waive "
                         f"— drain the site: {SPAWN_REMEDY[key[1]]}")
        del declared[key]
    measured = build_spawn_measured(found)
    for key in sorted(set(measured) & set(declared)):
        print(f"sh-hygiene: registered — {key[0]}: `{key[1]}` × {declared[key]}")
    explained = {key: f"{key[0]}: {count} `{key[1]}` site(s) and no registry row declares them — convert "
                      f"each to the no-fork form, or declare the row with its reason"
                 for key, count in measured.items()}
    problems = malformed + check_registry(measured, declared, explained)
    for key in SPAWN_BANNED:
        problems.extend(f"{rel}:{line}: [{key}] {code} — {SPAWN_REMEDY[key]}"
                        for rel, line, site, code in found[key] if site)
    if not problems:
        print(f"sh-hygiene: OK — no BANNED spawn idiom, and {sum(declared.values())} registered site(s) "
              f"in {len(declared)} row(s) match the scan")
        return 0
    print(f"sh-hygiene: {len(problems)} finding(s). Each idiom below forks a process for work bash does "
          f"in-process, at 89 to 315 ms a fork under MSYS.")
    for problem in problems:
        print(f"  {problem}")
    return 1


# ---- the FIXED-TEMP class, `--temp-names` -------------------------------------------------------
# Words that run the word after them as a command. Read before `mv` only: none of them runs a shell
# function, so a binder call after one binds nothing.
TEMP_PREFIXES = ("command", "builtin", "exec")
# `mv` as a command word: at a segment's start, or after `;`, `&`, `|`, `{`, `(` or `!`, once a run of
# lead words is skipped — an opener or `!`, a keyword, a prefix, or an assignment word `NAME=value`.
# Read on the line with its quoted text blanked, so a quoted `mv` is data and a quoted value holds no
# space: `B="x y" mv` is one assignment word and `mv` (TOOL-dRedressedBar-26).
TEMP_MV = re.compile(r"(?:\A|[;&|{(!])(?:[ \t]*(?:[{(!]|(?:" + "|".join(TEMP_KEYWORDS + TEMP_PREFIXES)
                     + r")(?=[ \t])|[A-Za-z_][A-Za-z0-9_]*\+?=[^ \t]*(?=[ \t])))*[ \t]*mv(?=[ \t])")
# One shell word after `mv`: the location-probe mode's word, so `"$(mktemp -u "$f.X")"` is one word.
TEMP_WORD = re.compile(r"[ \t]+(" + PROBE_WORD + r")")
# A source that is exactly one expansion — `"$n"`, `"${n}"`, `$n` or `${n}` — which is followed.
TEMP_FOLLOW = re.compile(r"\A(\"?)\$(?:([A-Za-z_][A-Za-z0-9_]*)|\{([A-Za-z_][A-Za-z0-9_]*)\})\1\Z")
# A source that is exactly one positional parameter — `$1`, `${12}`, `$@` or `$*`, quoted or not. It is
# a temp handed in by a caller this line cannot see, so it is unfollowed and never gated.
TEMP_POSITIONAL = re.compile(r"\A(\"?)\$(?:[0-9@*]|\{(?:[0-9]+|[@*])\})\1\Z")
# What makes a name unknowable before the write creates it on EVERY bash: a `$(mktemp`. A bare
# `SRANDOM` is not one — a bash before 5.1 leaves it unset, and the name it builds is fixed.
TEMP_UNPREDICTABLE = re.compile(r"\$\([ \t]*mktemp(?![\w-])")
# A binder's own write: it sets the variable its first argument names.
TEMP_BINDER = re.compile(r"printf[ \t]+-v[ \t]+\"\$1\"")
# The openers and keywords a segment may lead with before an assignment or a binder call.
TEMP_LEAD = re.compile(r"\A(?:[ \t]*(?:[{(!]|(?:" + "|".join(TEMP_KEYWORDS) + r")(?=[ \t])))*[ \t]*")
# `<binder> <name>`: a call that binds the name it is handed, when the first word is a binder.
TEMP_CALL = re.compile(r"\A([A-Za-z_][A-Za-z0-9_]*)[ \t]+([A-Za-z_][A-Za-z0-9_]*)(?![\w=])")
# A registry key is the one class, so a line number is refused as malformed.
TEMP_KEY = re.compile(r"\Afixed-temp\Z")
TEMP_KEY_SHAPE = (TEMP_KEY, "the class `fixed-temp`", "CLASS")
# The taxonomy, in report order: (key, mark, label).
TEMP_CLASSES = [
    ("fixed", "GATED", "an `mv` whose source names a temp no unpredictable part names"),
    ("admitted", "admitted", "the source, or the one binding it follows, holds `$(mktemp`, or is bound by a "
                             "binder whose body holds `mktemp` and expands `SRANDOM` only beside `${SRANDOM:-`"),
    ("unfollowed", "unfollowed", "a source that is one positional parameter, or one expansion with no binding "
                                 "in its scope or whose binding is itself one expansion or one positional, or "
                                 "no source on the line — counted, never gated"),
]
# What the mode does not check, one row per form: (label, a shell example, the class it lands in), the
# class one of `TEMP_CLASSES`' keys or `unread`, which counts no `mv`. `run_temp_scan`'s docstring and
# the kit README's `--temp-names` section name every label, and the selftest runs every example and
# finds every label in both, so the documented boundary and the scanner are one list.
TEMP_BOUNDARY = [
    ("a positional source", 'f() { mv -f "$1" "$2"; }', "unfollowed"),
    ("a binding that is itself one expansion", 'u=$(mktemp -u "$x.XXXXXXXX")\nt=$u\nmv "$t" "$x"', "unfollowed"),
    ("a temp bound in another scope", 'a() {\n  t="$x.tmp"\n}\nb() {\n  mv "$t" "$x"\n}', "unfollowed"),
    ("a loop variable", 'for f in a.*; do mv -f "$f" "$f.bak"; done', "unfollowed"),
    ("a binder in a sourced library", '. ./lib.sh\nname_temp t "$f"\nmv "$t" "$f"', "unfollowed"),
    ("an mv split across a line continuation", 'mv -f \\\n  "$f.tmp" "$f"', "unfollowed"),
    ("an mv in a case arm", 'case $x in a) mv "$f.tmp" "$f" ;; esac', "unread"),
    ("an mv run through a wrapper command", 'env mv "$f.tmp" "$f"', "unread"),
    ("an mv named by a path or escaped", '\\mv "$f.tmp" "$f"', "unread"),
    ("an mv inside a quoted string or under eval", 'eval "mv $f.tmp $f"', "unread"),
    ("a fixed name written with no mv", 'printf x > "$f.tmp"', "unread"),
    ("a mktemp temp in another directory", 't=$(mktemp)\nmv "$t" "$f"', "admitted"),
    ("a name a function prints", 't=$(name_temp "$f")\nmv "$t" "$f"', "fixed"),
]
# The undeclared-key text; the selftest's registry arm grades check_registry with this same text.
TEMP_UNDECLARED = ("{rel}: {count} `fixed-temp` site(s) and no registry row declares them — give each an "
                   "unpredictable temp, or declare the row with its reason:")
TEMP_REMEDY = ("name the temp so nobody can know it before the write creates it, beside its destination: "
               "`t=$(mktemp -u \"$dest.XXXXXXXX\")`, or a binder, a function whose body sets `printf -v \"$1\"` "
               "from `$SRANDOM` only behind the test `[ -n \"${SRANDOM:-}\" ]` and from "
               "`$(mktemp -u \"$2.XXXXXXXX\")` otherwise, called as `<binder> t \"$dest\"`")


def check_temp_source(text: str) -> bool:
    """True when a source word or a bound value holds a `$(mktemp`."""
    return bool(TEMP_UNPREDICTABLE.search(text))


def read_temp_binders(code_lines: list[tuple[int, str, str]]) -> dict[str, bool]:
    """The binders one source defines, `{name: admits}`: a function whose body sets `printf -v "$1"`.

    It admits when its body holds `mktemp` and, wherever it expands `SRANDOM`, also holds the test
    `${SRANDOM:-`: the shape of a binder that takes `SRANDOM` where the shell has it and falls back to
    `mktemp` where it does not. It is fixed otherwise, since a bare `SRANDOM` is unset on a bash before
    5.1 and the name it builds is one a planter knows. THE TEST IS TEXTUAL: a body holding the guard
    and the `mktemp` fallback in an order that does not protect the write is admitted all the same.
    """
    return {name: bool(re.search(r"(?<![\w-])mktemp(?![\w-])", body))
                  and ("${SRANDOM:-" in body or not re.search(r"\$\{?SRANDOM(?![A-Za-z0-9_])", body))
            for name, body in read_function_bodies(code_lines).items() if TEMP_BINDER.search(body)}


def scan_temp_file(text: str) -> dict[str, list[tuple[int, str]]]:
    """Classify every `mv` in one shell source: `{class: [(line, source), ...]}`, by `TEMP_CLASSES`.

    The source is the first word after `mv` that does not open with `-`. A source that is one
    expansion is followed ONE hop, to the latest binding of its name above it in the same scope: the
    innermost function whose span holds the line — its definition and its closing brace, found as
    `read_function_bodies` finds them — else the top level. A binding is a `;`, `&&` or `||` segment
    that is an assignment, or a call `<binder> <name>`. A source that is one positional parameter, and
    one whose binding's value is itself one expansion or one positional, is unfollowed: the name it
    holds is decided somewhere this one hop does not reach.
    """
    code_lines = read_code_lines(text)
    binders = read_temp_binders(code_lines)
    spans = read_function_spans(code_lines)
    found: dict[str, list[tuple[int, str]]] = {key: [] for key, _m, _l in TEMP_CLASSES}
    tables: dict[int, dict[str, tuple[str, str]]] = {}
    for i, (number, code, _comment) in enumerate(code_lines):
        table = tables.setdefault(max((start for start, end in spans if start <= i <= end), default=-1), {})
        # The line with every quoted character blanked and its length kept, so a `;` or an `mv` inside
        # quotes is data and an offset into it is an offset into the line.
        blank = build_blanked(code)
        cuts = list(re.finditer(r";|&&|\|\|", blank))
        for start, end in zip([0] + [cut.end() for cut in cuts], [cut.start() for cut in cuts] + [len(code)]):
            segment = code[start:end]
            head = FUNCTION_DEF.match(segment)
            lead = head.start(3) if head else 0
            body = segment[lead + TEMP_LEAD.match(segment[lead:]).end():]
            assigned, call = ASSIGNMENT.match(body), TEMP_CALL.match(body)
            if assigned:
                table[assigned.group(1)] = ("value", assigned.group(2))
            elif call and call.group(1) in binders:
                table[call.group(2)] = ("binder", call.group(1))
            for mv in TEMP_MV.finditer(blank[start:end]):
                at, source = mv.end(), ""
                while not source:
                    word = TEMP_WORD.match(segment, at)
                    if not word:
                        break
                    at = word.end()
                    source = "" if word.group(1).startswith("-") else word.group(1)
                follow = TEMP_FOLLOW.match(source)
                bound = table.get(follow.group(2) or follow.group(3)) if follow else None
                value = bound[1].strip() if bound and bound[0] == "value" else ""
                if (not source or TEMP_POSITIONAL.match(source) or (follow and bound is None)
                        or TEMP_FOLLOW.match(value) or TEMP_POSITIONAL.match(value)):
                    kind = "unfollowed"
                elif bound and bound[0] == "binder":
                    kind = "admitted" if binders[bound[1]] else "fixed"
                else:
                    kind = "admitted" if check_temp_source(value or source) else "fixed"
                found[kind].append((number, source or "(no source on this line)"))
    return found


def scan_temp_tree(root: pathlib.Path, pathspecs: list[str]
                   ) -> tuple[dict[str, list[tuple[str, int, str]]], int]:
    """Every tracked shell source under `root` and the pathspecs, classified. Returns (found, files)."""
    total: dict[str, list[tuple[str, int, str]]] = {key: [] for key, _m, _l in TEMP_CLASSES}
    sources = read_shell_sources(root, pathspecs)
    for rel, data in sources:
        for key, sites in scan_temp_file(data.decode("utf-8", "replace")).items():
            total[key].extend((rel, line, source) for line, source in sites)
    return total, len(sources)


def build_temp_measured(found: dict[str, list[tuple[str, int, str]]]) -> dict[tuple[str, str], int]:
    """The fixed-temp sites as `{(path, "fixed-temp"): count}` — the registry's own key."""
    measured: dict[tuple[str, str], int] = {}
    for rel, _line, _source in found["fixed"]:
        measured[(rel, "fixed-temp")] = measured.get((rel, "fixed-temp"), 0) + 1
    return measured


def print_temp_populations(found: dict[str, list[tuple[str, int, str]]], scanned: int) -> None:
    print(f"sh-hygiene: temp names — {scanned} tracked shell source(s) scanned, "
          f"{sum(len(sites) for sites in found.values())} `mv` command(s) read")
    for key, mark, label in TEMP_CLASSES:
        sites = found[key]
        print(f"sh-hygiene:   [{mark}] {len(sites)} site(s) in {len({s[0] for s in sites})} file(s) — {label}")
    for rel, line, source in found["unfollowed"]:
        print(f"sh-hygiene:   unfollowed — {rel}:{line}  {source}")


def run_temp_scan(args: list[str]) -> int:
    """`--temp-names [registry] [root] [pathspec ...]`: 0 clean, 1 findings, 2 refusal.

    WHAT THIS DOES NOT CHECK, by the class each form lands in. `TEMP_BOUNDARY` holds one example of
    each, and the selftest runs every one. Only the `fixed` class is gated.

    UNFOLLOWED, counted and printed, never gated, so each is a MISS: a positional source; a binding
    that is itself one expansion, whichever way its own name was bound; a temp bound in another scope;
    a loop variable; a binder in a sourced library, whose call binds nothing here; and an mv split
    across a line continuation, whose source is on a line this reader does not join.

    UNREAD, no `mv` counted, so each is a MISS: an mv in a case arm; an mv run through a wrapper
    command, `env`, `time`, `nohup`, `xargs` or `command -p`; an mv named by a path or escaped; an mv
    inside a quoted string or under eval; a fixed name written with no mv, the wider class of a direct
    write at a name a planter can know; and Python inside a shell string, which no shell predicate
    reads and which has no shell example.

    ADMITTED, so a MISS: a mktemp temp in another directory, whose `mv` is a copy and not a rename.

    FIXED, the mode's one known false red: a name a function prints, which is not followed into the
    function. Its remedy is a binder, which the scan does follow.
    """
    root = pathlib.Path(args[1] if len(args) > 1 else ".").resolve()
    if not root.is_dir():
        print(f"sh-hygiene: not a directory: {root}", file=sys.stderr)
        return 2
    try:
        declared, malformed = resolve_declaration(
            args[0] if args else derive_default_registry(root, "temp-name-sites.txt"), TEMP_KEY_SHAPE)
        found, scanned = scan_temp_tree(root, args[2:])
    except OSError as exc:
        print(f"sh-hygiene: {exc}", file=sys.stderr)
        return 2
    if scanned == 0:
        print("sh-hygiene: no tracked shell source under the root and pathspecs, so this run graded "
              "NOTHING — that is a refusal and not a pass", file=sys.stderr)
        return 2
    print_registry_posture(args, derive_default_registry(root, "temp-name-sites.txt"))
    print_temp_populations(found, scanned)
    # A REGISTERED SITE IS NAMED ON EVERY RUN, green included; its reason is the record its row cites.
    for key in sorted(declared):
        print(f"sh-hygiene: registered — {key[0]}: `{key[1]}` × {declared[key]}")
    measured = build_temp_measured(found)
    listing: dict[tuple[str, str], str] = {}
    for rel, line, source in found["fixed"]:
        listing[(rel, "fixed-temp")] = listing.get((rel, "fixed-temp"), "") + f"\n    {rel}:{line}  {source}"
    explained = {key: TEMP_UNDECLARED.format(rel=key[0], count=count) + listing[key]
                 for key, count in measured.items()}
    problems = malformed + check_registry(measured, declared, explained, listing)
    if not problems:
        print(f"sh-hygiene: OK — {sum(declared.values())} registered site(s) in {len(declared)} row(s) match "
              f"the scan, and no undeclared fixed-name temp is renamed into place")
        return 0
    print(f"sh-hygiene: {len(problems)} finding(s). A temp written at a name anyone can know before the write "
          f"is a name a process that can write its directory can plant a link at, and the write goes "
          f"through the link.")
    for problem in problems:
        print(f"  {problem}")
    print(f"sh-hygiene: remedy — {TEMP_REMEDY}")
    return 1


# THE PORTABILITY MODES (TOOL-dWitnessedBar-24): `--path-literals`, `--quoting` and `--shell-role`. Each
# reads `read_shell_sources`' population and its ledger through the shapes below, and `--measure` prints
# the rows a ledger seed writes, each key's fields then its count, TAB-separated, grading nothing.
PATH_LITERAL = re.compile(r"(?<![\w\\])[A-Za-z]:\\")
PATH_KEY_SHAPE = (re.compile(r"\Abackslash-path\Z"), "the class `backslash-path`", "CLASS")
QUOTING_CLASSES = ("heredoc-source", "tab-ifs-read")
QUOTING_KEY_SHAPE = (re.compile(r"\A(?:heredoc-source|tab-ifs-read)\Z"),
                     "a quoting class, `heredoc-source` or `tab-ifs-read`", "CLASS")
# A redirection's target: `>` or `>>`, not after a digit, `&`, `<` or `>`, its word unquoted or quoted.
REDIRECT_TARGET = re.compile(r"(?<![<>&\d])>>?[ \t]*([\"']?)([^\s;&|<>\"']+)\1")
SOURCE_SUFFIXES = (".sh", ".py", ".js")
TAB_IFS_READ = re.compile(r"(?<![\w$])IFS=\$'\\t'[ \t]+read(?![\w-])")
SITE_REMEDY = {
    "backslash-path": "spell the path with forward slashes (`/c/Users/x` or `C:/Users/x`): bash reads "
                      "`\\U` as an escape and the backslashed path names nothing",
    "heredoc-source": "write the source file with the edit tools, or keep it a tracked file the script "
                      "copies: a heredoc mangles backslashes and carries the writer's line endings",
    "tab-ifs-read": "split the line with `${line%%$'\\t'*}` and `${line#*$'\\t'}`: a tab is IFS "
                    "whitespace, so `read` collapses an empty field and shifts every field after it",
}


def scan_path_literal_file(text: str) -> dict[str, list[tuple[int, str]]]:
    """`{"backslash-path": [(line, code)]}`: each code line, outside a comment and a quoted heredoc's
    body, holding a drive letter followed by a backslash."""
    found: dict[str, list[tuple[int, str]]] = {"backslash-path": []}
    for number, code, _comment in read_code_lines(text):
        if PATH_LITERAL.search(code):
            found["backslash-path"].append((number, code.strip()))
    return found


def scan_quoting_file(text: str) -> dict[str, list[tuple[int, str]]]:
    """`{class: [(line, code)]}` for the two quoting hazards: a heredoc whose redirection target ends
    `.sh`, `.py` or `.js`, and a `read` under `IFS=$'\\t'`."""
    found: dict[str, list[tuple[int, str]]] = {key: [] for key in QUOTING_CLASSES}
    for number, code, _comment in read_code_lines(text):
        if HERESTRING not in code and HEREDOC.search(code) and any(
                m.group(2).endswith(SOURCE_SUFFIXES) for m in REDIRECT_TARGET.finditer(code)):
            found["heredoc-source"].append((number, code.strip()))
        if TAB_IFS_READ.search(code):
            found["tab-ifs-read"].append((number, code.strip()))
    return found


def measure_code_lines(text: str) -> int:
    """A shell file's code lines: every line neither blank nor opening `#` once its indent is dropped."""
    return sum(1 for line in text.split("\n") if line.strip() and not line.lstrip().startswith("#"))


def run_site_scan(args: list[str], measure: bool, scan_file, shape: tuple, title: str, home: str) -> int:
    """`--path-literals` or `--quoting` `[registry] [root] [pathspec ...]`: 0 clean, 1 findings, 2 refusal.
    Under `measure` the registry positional is absent and each `(path, class)` count prints instead.
    With no registry argument the run reads `derive_default_registry(root, home)`, the ledger's home,
    as an adopter's leg row names none (TOOL-aFlattenedSeed-3)."""
    if measure:
        args = ["", *args]
    root = pathlib.Path(args[1] if len(args) > 1 else ".").resolve()
    if not root.is_dir():
        print(f"sh-hygiene: not a directory: {root}", file=sys.stderr)
        return 2
    try:
        default = None if measure or (args and args[0]) else derive_default_registry(root, home)
        declared, malformed = resolve_declaration(args[0] if args and args[0] else default, shape)
        sources = read_shell_sources(root, args[2:])
    except OSError as exc:
        print(f"sh-hygiene: {exc}", file=sys.stderr)
        return 2
    if not sources:
        print("sh-hygiene: no tracked shell source under the root and pathspecs, so this run graded "
              "NOTHING — that is a refusal and not a pass", file=sys.stderr)
        return 2
    measured: dict[tuple[str, str], int] = {}
    listing: dict[tuple[str, str], str] = {}
    for rel, data in sources:
        for key, sites in scan_file(data.decode("utf-8", "replace")).items():
            for line, code in sites:
                measured[(rel, key)] = measured.get((rel, key), 0) + 1
                listing[(rel, key)] = listing.get((rel, key), "") + f"\n    {rel}:{line}  {code}"
    if measure:
        for (rel, key), count in sorted(measured.items()):
            print(f"{rel}\t{key}\t{count}")
        return 0
    print_registry_posture(args[:1] if args and args[0] else [], default)
    print(f"sh-hygiene: {title} — {len(sources)} tracked shell source(s) scanned, "
          f"{sum(measured.values())} site(s) in {len(measured)} key(s)")
    explained = {key: f"{key[0]}: {count} `{key[1]}` site(s) and no registry row declares them — "
                      f"{SITE_REMEDY[key[1]]}" + listing[key] for key, count in measured.items()}
    problems = malformed + check_registry(measured, declared, explained, listing)
    if not problems:
        print(f"sh-hygiene: OK — {sum(declared.values())} registered site(s) in {len(declared)} row(s) match "
              f"the scan, and no undeclared {title} site")
        return 0
    print(f"sh-hygiene: {len(problems)} {title} finding(s).")
    for problem in problems:
        print(f"  {problem}")
    return 1


def run_shell_role_scan(args: list[str], measure: bool) -> int:
    """`--shell-role [ledger] [root] [pathspec ...]`: each tracked shell file's code lines against its
    row, graded `shrink-only` as the ledger's table declares (TOOL-dWitnessedBar-24 §8 F11). A new file,
    a grown file and a row whose file is gone are findings, and so is a file that shrank, `count fell`,
    until its row is lowered in the same commit: a trim left unrecorded would let the file regrow to its
    old count with no widen row. A file with no code line has no row, since a ledger count is a positive
    integer. 0 clean, 1 findings, 2 a refusal."""
    if measure:
        args = ["", *args]
    root = pathlib.Path(args[1] if len(args) > 1 else ".").resolve()
    if not root.is_dir():
        print(f"sh-hygiene: not a directory: {root}", file=sys.stderr)
        return 2
    declared: dict[tuple[str], int] = {}
    malformed: list[str] = []
    # TOOL-aFlattenedSeed-3: no ledger argument reads the population's home, as an adopter's row names none.
    default = None if measure or (args and args[0]) else derive_default_registry(root, "shell-role.txt")
    try:
        if args and args[0] or default:
            path = pathlib.Path(args[0] if args and args[0] else default)
            if not path.is_file():
                raise OSError(f"no ledger at {path} — the argument was SUPPLIED and does not resolve to a file")
            rows, refused = read_rows(path, 1, verbatim=(0,))
            declared = {key: row[0] for key, row in rows.items()}
            malformed = [render_malformed(entry) for entry in refused]
        sources = read_shell_sources(root, args[2:])
    except OSError as exc:
        print(f"sh-hygiene: {exc}", file=sys.stderr)
        return 2
    if not sources:
        print("sh-hygiene: no tracked shell source under the root and pathspecs, so this run graded "
              "NOTHING — that is a refusal and not a pass", file=sys.stderr)
        return 2
    measured = {(rel,): n for rel, data in sources
                if (n := measure_code_lines(data.decode("utf-8", "replace")))}
    if measure:
        for (rel,), count in sorted(measured.items()):
            print(f"{rel}\t{count}")
        return 0
    print_registry_posture(args[:1] if args and args[0] else [], default)
    print(f"sh-hygiene: shell role — {len(sources)} tracked shell source(s), {sum(measured.values())} code line(s)")
    problems = list(malformed)
    for finding, (rel,), have, want in compare_counts(measured, declared, "shrink-only"):
        if finding == "undeclared site":
            problems.append(f"{rel}: a shell file of {have} code line(s) with no row — logic belongs in "
                            f"Python, and a shim earns its lines through the ledger's widen route")
        elif finding == "unmeasured row":
            problems.append(f"{rel}: the ledger holds {want} line(s) and the file is gone — delete the row")
        elif finding == "count fell":
            problems.append(f"{rel}: count fell, {have} code line(s) under its row's {want} — lower the row "
                            f"to {have} in this commit, so the trimmed lines cannot regrow unrecorded")
        else:
            problems.append(f"{rel}: {have} code line(s), above its row's {want} — shell outside a shim only "
                            f"shrinks; move the logic to Python, or widen the row through the ledger")
    if not problems:
        print(f"sh-hygiene: OK — {len(measured)} shell file(s) at their rows")
        return 0
    print(f"sh-hygiene: {len(problems)} shell-role finding(s).")
    for problem in problems:
        print(f"  {problem}")
    return 1


# ---- the UNCHECKED-STAGE class, `--stage-commits` -----------------------------------------------
# An event: a git word — `git` or `GIT` not after a word character, `$`, `.` or `-`, through any run of
# the literal global options git reads before its verb — `-c <word>`, `-C <word>`, the bare `-p` and
# `-P`, a long option `--<name>` or `--<name>=<word>`, and the four that take a separate argument,
# `--git-dir`, `--work-tree`, `--namespace` and `--config-env`, each then one `<word>` — then a verb
# as a whole word. Group 1 is the verb. Matched on the code half, and kept only where the blanked
# line leaves the git word and the verb as written. An option behind an expansion or in quotes is
# not read, and neither is the event: a `STAGE_BOUNDARY` row.
STAGE_EVENT = re.compile(r"(?<![\w$.-])(?:git|GIT)(?:[ \t]+-[cC][ \t]+" + PROBE_WORD + r"|[ \t]+-[pP]"
                         r"|[ \t]+--(?:git-dir|work-tree|namespace|config-env)[ \t]+" + PROBE_WORD
                         + r"|" + _PROBE_FLAG + r")*[ \t]+(add|commit-tree|commit|diff-index|diff)(?![\w-])")
# A registry key is the one class, so a line number is refused as malformed.
STAGE_KEY = re.compile(r"\Aunchecked-stage\Z")
STAGE_KEY_SHAPE = (STAGE_KEY, "the class `unchecked-stage`", "CLASS")
# The taxonomy, in report order: (key, mark, label). Only `unchecked` is gated.
STAGE_CLASSES = [
    ("unchecked", "GATED", "a commit after a stage in its scope with no staged-diff test between them"),
    ("admitted", "admitted", "a commit after a stage with a `git diff --cached` or `diff-index --cached` test "
                             "between them, or after a call to a same-file stager that tests its own stage"),
    ("unpaired", "unpaired", "a commit with no stage above it in its scope — counted, never gated"),
    ("empty-ok", "empty-ok", "a commit carrying `--allow-empty` — counted, never gated"),
]
# What the mode does not check, one row per form: (label, a shell example, the class it lands in), the
# class one of `STAGE_CLASSES`' keys or `unread`, which counts no commit. `run_stage_scan`'s docstring
# and the kit README's `--stage-commits` section name every label, and the selftest runs every example
# and finds every label in both, as `TEMP_BOUNDARY` does for the temp-name mode.
STAGE_BOUNDARY = [
    ("a stage in another scope", "a() {\n  git add -A\n}\nb() {\n  git commit -q -m x\n}", "unpaired"),
    ("a stager in a sourced library", ". ./lib.sh\nstage_all\ngit commit -q -m x", "unpaired"),
    ("a commit that stages with -a", "git commit -qam x", "unpaired"),
    ("a staged test whose answer does not gate the commit",
     "git add -A\nn=$(git diff --cached --name-only | wc -l)\ngit commit -q -m x", "admitted"),
    ("a stage and a test in two repositories",
     "git -C a add -A\ngit -C b diff --cached --quiet || git -C b commit -q -m x", "admitted"),
    ("a git verb behind a variable", "git add -A\n$GITCMD commit -q -m x", "unread"),
    ("a git global option behind an expansion or in quotes", "git add -A\ngit $GIT_OPTS commit -q -m x",
     "unread"),
    ("a commit inside a quoted string or under eval", 'git add -A\neval "git commit -q -m x"', "unread"),
    ("a git verb split across a line continuation", "git add -A\ngit -c a=b \\\n  commit -q -m x", "unread"),
    ("a merge conclusion", "git merge --no-commit -q side\ngit add -A\ngit commit -q -m m", "unchecked"),
    ("a first commit in a fresh repository", "git init -q .\ngit add -A\ngit commit -q -m first", "unchecked"),
]
# The undeclared-key text; the selftest's registry arm grades check_registry with this same text.
STAGE_UNDECLARED = ("{rel}: {count} `unchecked-stage` site(s) and no registry row declares them — test the "
                    "stage before each commit, or declare the row with its reason:")
STAGE_REMEDY = ("test the stage before committing it, with `git diff --cached --quiet` after the `git add`, "
                "and skip the commit when it exits 0")


def read_stage_events(code: str) -> list[tuple[int, str, str]]:
    """The git events on one code half, `[(column, kind, arguments)]`, in column order.

    The kind is `add`; `commit` for `commit` and `commit-tree`; `test` for a staged test, a `diff` or
    `diff-index` whose arguments carry `--cached` or `--staged`, whatever its output form; and `diff`
    for any other. An event counts only where `build_blanked(code, keep_substitutions=True)` leaves its
    git word and its verb unblanked, so text inside quotes is data and a `"$(git … )"` is code. Its
    arguments are a walk over that blank from the verb's end: a `$(` is stepped over with the
    substitution `read_substitution` reads and its closing `)`, and the first other `;`, `&`, `|` or
    `)` ends them, else the line's end. So the `)` of a quoted `"$(date)"` does not end them, and the
    `)` of a `$( … )` holding the event does.
    """
    blank = build_blanked(code, keep_substitutions=True)
    events = []
    for match in STAGE_EVENT.finditer(code):
        start, verb_at, verb_end, verb = match.start(), match.start(1), match.end(1), match.group(1)
        if blank[start:start + 3] != code[start:start + 3] or blank[verb_at:verb_end] != verb:
            continue
        k = verb_end
        while k < len(blank) and blank[k] not in ";&|)":
            k += 2 + len(read_substitution(blank, k)) + 1 if blank.startswith("$(", k) else 1
        args = code[verb_end:min(k, len(code))]
        if verb.startswith("diff"):
            verb = "test" if re.search(r"(?<![\w-])--(?:cached|staged)(?![\w-])", args) else "diff"
        events.append((verb_at, "commit" if verb.startswith("commit") else verb, args))
    return events


def read_stage_calls(code: str, helpers: dict[str, bool]) -> list[tuple[int, str, str]]:
    """The calls on one code half to a name in `helpers`, `[(column, "call", name)]`, in column order.

    A call is the name as a whole word, unblanked on the `keep_substitutions` blank, not after `$`,
    `.`, `/` or `-`, not before `=`, `+=` or `[`, and not the name on its own `FUNCTION_DEF`
    definition line. An empty `helpers` reads no call.
    """
    if not helpers:
        return []
    calls = re.compile(r"(?<![\w$./-])(" + "|".join(re.escape(name) for name in sorted(helpers))
                       + r")(?![\w./-]|\+?=|\[)")
    blank = build_blanked(code, keep_substitutions=True)
    head = FUNCTION_DEF.match(code)
    found = []
    for call in calls.finditer(code):
        if blank[call.start():call.end()] != call.group(1):
            continue
        if head and head.start(2) == call.start():
            continue
        found.append((call.start(), "call", call.group(1)))
    return found


def read_stage_helpers(code_lines: list[tuple[int, str, str]]) -> dict[str, bool]:
    """The stagers one source defines, `{name: checked}`: a function whose body stages, directly
    through an `add` event or through a call to another stager.

    The set closes transitively. Every body from `read_function_bodies` is re-walked until the mapping
    stops changing, at most one pass more than there are functions, so a call cycle cannot loop it.
    A pass walks each body's events and its calls to the stagers known so far in line and column
    order with `scan_stage_file`'s `[staged, tested]` state: an `add` sets `[True, False]`, a call
    `[True, checked]` for the callee, and a staged test sets tested to staged. A body that ends staged
    is a stager, CHECKED when it ends tested, so a call to it is a stage followed at once by a test.
    A later definition of a name wins, and a cycle with no `add` in it stages nothing.
    """
    bodies = read_function_bodies(code_lines)
    helpers: dict[str, bool] = {}
    for _pass in range(len(bodies) + 1):
        known: dict[str, bool] = {}
        for name, body in bodies.items():
            state = [False, False]
            for line in body.split("\n"):
                for _column, kind, args in sorted(read_stage_events(line) + read_stage_calls(line, helpers),
                                                  key=lambda event: event[0]):
                    if kind == "add":
                        state[:] = [True, False]
                    elif kind == "call":
                        state[:] = [True, helpers[args]]
                    elif kind == "test":
                        state[1] = state[0]
            if state[0]:
                known[name] = state[1]
        if known == helpers:
            break
        helpers = known
    return helpers


def scan_stage_file(text: str) -> dict[str, list[tuple[int, str]]]:
    """Classify every commit in one shell source: `{class: [(line, code), ...]}`, by `STAGE_CLASSES`.

    A commit is a `commit` or `commit-tree` event. A stage is an `add` event, or a call to a stager,
    as `read_stage_calls` reads one. The events of one scope — the innermost function whose
    `read_function_spans` span holds the line, else the top level — are read in line and column order.
    A commit carrying `--allow-empty` is `empty-ok`; one with no stage above it in its scope is
    `unpaired`; one after a stage with a staged test between them is `admitted`; any other is
    `unchecked`. A call to a checked stager is a stage followed at once by a staged test.
    """
    code_lines = read_code_lines(text)
    helpers = read_stage_helpers(code_lines)
    spans = read_function_spans(code_lines)
    found: dict[str, list[tuple[int, str]]] = {key: [] for key, _m, _l in STAGE_CLASSES}
    states: dict[int, list[bool]] = {}
    for i, (number, code, _comment) in enumerate(code_lines):
        # [staged, tested]: a stage seen above in this scope, and a staged test since the last stage.
        state = states.setdefault(max((start for start, end in spans if start <= i <= end), default=-1),
                                  [False, False])
        events = read_stage_events(code) + read_stage_calls(code, helpers)
        for _column, kind, args in sorted(events, key=lambda event: event[0]):
            if kind == "add":
                state[:] = [True, False]
            elif kind == "call":
                state[:] = [True, helpers[args]]
            elif kind == "test":
                state[1] = state[0]
            elif kind != "commit":
                continue
            elif re.search(r"(?<![\w-])--allow-empty(?![\w-])", args):
                found["empty-ok"].append((number, code.strip()))
            elif not state[0]:
                found["unpaired"].append((number, code.strip()))
            else:
                found["admitted" if state[1] else "unchecked"].append((number, code.strip()))
    return found


def scan_stage_tree(root: pathlib.Path, pathspecs: list[str]
                    ) -> tuple[dict[str, list[tuple[str, int, str]]], int]:
    """Every tracked shell source under `root` and the pathspecs, classified. Returns (found, files)."""
    total: dict[str, list[tuple[str, int, str]]] = {key: [] for key, _m, _l in STAGE_CLASSES}
    sources = read_shell_sources(root, pathspecs)
    for rel, data in sources:
        for key, sites in scan_stage_file(data.decode("utf-8", "replace")).items():
            total[key].extend((rel, line, code) for line, code in sites)
    return total, len(sources)


def build_stage_measured(found: dict[str, list[tuple[str, int, str]]]) -> dict[tuple[str, str], int]:
    """The unchecked sites as `{(path, "unchecked-stage"): count}` — the registry's own key."""
    measured: dict[tuple[str, str], int] = {}
    for rel, _line, _code in found["unchecked"]:
        measured[(rel, "unchecked-stage")] = measured.get((rel, "unchecked-stage"), 0) + 1
    return measured


def print_stage_populations(found: dict[str, list[tuple[str, int, str]]], scanned: int) -> None:
    print(f"sh-hygiene: stage commits — {scanned} tracked shell source(s) scanned, "
          f"{sum(len(sites) for sites in found.values())} commit(s) read")
    for key, mark, label in STAGE_CLASSES:
        sites = found[key]
        print(f"sh-hygiene:   [{mark}] {len(sites)} site(s) in {len({s[0] for s in sites})} file(s) — {label}")
    for key in ("unpaired", "empty-ok"):
        for rel, line, code in found[key]:
            print(f"sh-hygiene:   {key} — {rel}:{line}  {code}")


def run_stage_scan(args: list[str]) -> int:
    """`--stage-commits [registry] [root] [pathspec ...]`: 0 clean, 1 findings, 2 refusal.

    WHAT THIS DOES NOT CHECK, by the class each form lands in. `STAGE_BOUNDARY` holds one example of
    each, and the selftest runs every one. Only the `unchecked` class is gated.

    UNPAIRED, counted and printed, never gated, so each is a MISS: a stage in another scope, a function
    the commit's scope does not call; a stager in a sourced library, whose call stages nothing here;
    and a commit that stages with -a, `git commit -a` or `-qam`, whose stage is the commit itself.

    ADMITTED, so a MISS: a staged test whose answer does not gate the commit, such as a count taken
    with `--name-only` and never read; and a stage and a test in two repositories, `-C a` and `-C b`,
    since the event reader does not compare the repositories its git words name.

    UNREAD, no commit counted, so each is a MISS: a git verb behind a variable, `$GITCMD commit`;
    a git global option behind an expansion or in quotes, `git $GIT_OPTS commit` or
    `git "--no-pager" commit`, since the git word reads only the literal options `-c`, `-C`, `-p`, `-P`,
    `--<name>[=<word>]` and `--git-dir`, `--work-tree`, `--namespace` or `--config-env` with a separate
    word; a commit inside a quoted string or under eval; a git verb split across a line continuation,
    whose verb is on a line this reader does not join; and Python inside a shell string, or a commit in
    any other language, which no shell predicate reads and which has no shell example.

    UNCHECKED, the mode's two known false reds, each a registry row: a merge conclusion, which commits
    a merge in progress on an empty stage; and a first commit in a fresh repository, whose stage holds
    the files it just wrote. A stage tested some other way than `git diff --cached` or
    `diff-index --cached`, such as a second `git status`, reads unchecked too.
    """
    root = pathlib.Path(args[1] if len(args) > 1 else ".").resolve()
    if not root.is_dir():
        print(f"sh-hygiene: not a directory: {root}", file=sys.stderr)
        return 2
    try:
        declared, malformed = resolve_declaration(
            args[0] if args else derive_default_registry(root, "stage-commit-sites.txt"),
            STAGE_KEY_SHAPE)
        found, scanned = scan_stage_tree(root, args[2:])
    except OSError as exc:
        print(f"sh-hygiene: {exc}", file=sys.stderr)
        return 2
    if scanned == 0:
        print("sh-hygiene: no tracked shell source under the root and pathspecs, so this run graded "
              "NOTHING — that is a refusal and not a pass", file=sys.stderr)
        return 2
    print_registry_posture(args, derive_default_registry(root, "stage-commit-sites.txt"))
    print_stage_populations(found, scanned)
    # A REGISTERED SITE SAYS WHY ON EVERY RUN, green included: a reason nobody reads is no reason.
    for key in sorted(declared):
        print(f"sh-hygiene: registered — {key[0]}: `{key[1]}` × {declared[key]}")
    measured = build_stage_measured(found)
    listing: dict[tuple[str, str], str] = {}
    for rel, line, code in found["unchecked"]:
        listing[(rel, "unchecked-stage")] = listing.get((rel, "unchecked-stage"), "") + f"\n    {rel}:{line}  {code}"
    explained = {key: STAGE_UNDECLARED.format(rel=key[0], count=count) + listing[key]
                 for key, count in measured.items()}
    problems = malformed + check_registry(measured, declared, explained, listing)
    if not problems:
        print(f"sh-hygiene: OK — {sum(declared.values())} registered site(s) in {len(declared)} row(s) match "
              f"the scan, and no undeclared commit follows a stage nothing tested")
        return 0
    print(f"sh-hygiene: {len(problems)} finding(s). A commit after a `git add` fails when staging left the "
          f"index equal to HEAD — a tree dirty by line endings alone stages nothing — and the caller "
          f"aborts on a commit it never needed.")
    for problem in problems:
        print(f"  {problem}")
    print(f"sh-hygiene: remedy — {STAGE_REMEDY}")
    return 1


def run_selftest() -> int:
    """Stage the break, confirm RED. A gate whose failing case has never been observed is not one."""
    ok = True
    n = 0

    def test(claim: str, got: object, want: object, say: bool = False) -> None:
        nonlocal ok, n
        n += 1
        if got != want:
            print(f"SELFTEST FAIL: {claim} — got {got!r}, wanted {want!r}")
            ok = False
        elif say:
            print(f"sh-hygiene selftest: ok — {claim}")

    # THE FIXTURE IS THE WORK. It carries the failing form and its nearest innocent neighbour in one
    # file, so an arm that passes by grading nothing is not available: the same run must name one
    # and not the other.
    fixture = "\n".join([
        "while IFS= read -r a; do echo $a; done <<HIT",
        "$(git log --format=%H)",
        "HIT",
        "while IFS= read -r b; do echo $b; done <<PLAIN",
        "$PLAIN_VAR is a plain expansion and forks nothing",
        "PLAIN",
        "while IFS= read -r c; do echo $c; done <<'QUOTED'",
        "$(this is literal text because the delimiter is quoted)",
        "QUOTED",
        "cat <<NOTALOOP",
        "$(git rev-parse HEAD)",
        "NOTALOOP",
        "while IFS= read -r d; do echo $d; done < <(git ls-files)",
        "while IFS= read -r e; do echo $e; done <<< \"$(git status)\"",
        "",
    ])
    seen = scan_file(fixture)
    test("the substitution-fed loop heredoc is named",
         [d for _l, d in seen["loop-heredoc-sub"]], ["HIT"])
    test("the substitution-free loop heredoc is NOT named",
         [d for _l, d in seen["loop-heredoc-plain"]], ["PLAIN", "QUOTED"])
    test("a non-loop heredoc holding a substitution is a near miss, not a hit",
         [d for _l, d in seen["heredoc-sub"]], ["NOTALOOP"])
    test("the process-substitution loop is counted, not gated",
         len(seen["procsub"]), 1)
    test("the substitution-fed here-string is named",
         [d for _l, d in seen["loop-herestring-sub"]], ["<<<"])
    test("arithmetic expansion is not a command substitution", check_substitution("$((1 + 2))"), False)
    test("a backtick is a command substitution", check_substitution("`ls`"), True)
    test("a heredoc body is skipped, so a fixture inside one is not graded twice",
         len(scan_file("cat <<OUTER\nwhile read x; do :; done <<INNER\n$(ls)\nINNER\nOUTER\n")
             ["loop-heredoc-sub"]), 0)
    test("an unterminated heredoc still reports rather than swallowing the file",
         len(scan_file("while read x; do :; done <<NEVER\n$(ls)\n")["loop-heredoc-sub"]), 1)

    # ---- the ONE-HOP FOLLOW, with its near misses in the same file ------------------------------
    # The fixture carries the hit and every innocent neighbour that shares its shape, so an arm
    # cannot pass by grading nothing: the same run must name two of these seven and not the others.
    widened = "\n".join([
        "v=$(git log --format=%H)",
        "while IFS= read -r a; do echo $a; done <<VARHIT",
        "$v",
        "VARHIT",
        "p=\"a literal\"",
        "while IFS= read -r b; do echo $b; done <<VARPLAIN",
        "$p",
        "VARPLAIN",
        "w=$(git ls-files)",
        "w=$STATIC",
        "while IFS= read -r c; do echo $c; done <<CLEARED",
        "$w",
        "CLEARED",
        "while IFS= read -r d; do echo $d; done <<'VARQUOTED'",
        "$v",
        "VARQUOTED",
        "cat <<VARNOTALOOP",
        "$v",
        "VARNOTALOOP",
        "while IFS= read -r e; do echo $e; done <<< \"$v\"",
        "two=$v",
        "while IFS= read -r f; do echo $f; done <<TWOHOP",
        "$two",
        "TWOHOP",
        "",
    ])
    widened_seen = scan_file(widened)
    test("a loop fed over a variable assigned from a substitution is named, heredoc and here-string",
         [d for _l, d in widened_seen["loop-var-sub"]], ["VARHIT", HERESTRING])
    # THE CONTROL, and it is four claims in one list: a plain value is not followed, a name
    # re-assigned from a literal is CLEARED, a quoted delimiter expands nothing, and a value two
    # hops from its substitution is a documented MISS rather than a silent one.
    test("the innocent neighbours in that same file stay near misses",
         [d for _l, d in widened_seen["loop-heredoc-plain"]], ["VARPLAIN", "CLEARED", "VARQUOTED", "TWOHOP"])
    test("a NON-loop heredoc over a forked variable is not gated — the loop is still the population",
         widened_seen["heredoc-sub"], [])
    test("an assignment sharing the opener's line still feeds it",
         [d for _l, d in scan_file("x=$(ls); while read y; do :; done <<SAME\n$x\nSAME\n")
          ["loop-var-sub"]], ["SAME"])
    test("an assignment written INSIDE a heredoc body is data and seeds nothing",
         scan_file("cat <<OUTER\nv=$(ls)\nOUTER\nwhile read x; do :; done <<INNER\n$v\nINNER\n")
         ["loop-var-sub"], [])

    # ---- the FALSE-POSITIVE half, which shipped without one --------------------------------------
    # A false-positive arm alone passes when the scanner goes dark, so each of the two below is
    # paired with a control proving the same run still names the real thing. This leg is
    # `subject = repo` with no guard and runs at the push boundary, so a red on an innocent file
    # blocks every push on the repository it is installed in.
    test("a trailing comment mentioning a heredoc is NOT an opener",
         scan_file('while read -r x; do :; done < "$f"   # used to be <<EOF\n$(git log)\n')
         ["loop-heredoc-sub"], [])
    test("the CONTROL — the same line with the comment marker gone is still a hit",
         [d for _l, d in scan_file("while read -r x; do :; done <<EOF\n$(git log)\nEOF\n")
          ["loop-heredoc-sub"]], ["EOF"])
    test("a trailing comment mentioning a here-string is NOT one",
         scan_file('while read -r x; do :; done < "$f"   # see <<<"$(x)"\n')
         ["loop-herestring-sub"], [])
    test("a `#` inside quotes is data, so the opener beside it is still graded",
         [d for _l, d in scan_file('while read -r x; do echo "# $x"; done <<EOF\n$(git log)\nEOF\n')
          ["loop-heredoc-sub"]], ["EOF"])

    # ---- the terminator is EXACT, and the CR tolerance is the only thing the old strip bought ----
    _indented = "while read -r x; do :; done <<EOF\n  EOF\n$(git log)\nEOF\n"
    test("an INDENTED line is body, not a terminator, so the gated class is still named",
         [d for _l, d in scan_file(_indented)["loop-heredoc-sub"]], ["EOF"])
    # The CR tolerance, pinned on a fixture where it CHANGES the verdict. The indented one above
    # cannot do that job: dropping the tolerance makes it unterminated, whose body is the rest of
    # the file, which is a hit either way — an arm that agrees with itself for the wrong reason.
    # Here the body is clean and the substitution sits BELOW the terminator, so a terminator missed
    # over one CR swallows the code under it and turns an innocent site into a GATED hit. That is
    # measured, not hypothetical: three live sites in one tracked script of the kit's home repo
    # flip from a near miss to a GATED hit on a CRLF checkout when the tolerance is dropped. The
    # file is not named here — a kit body naming a path outside itself is banned, and the ban is
    # what the sibling `install-prefix` arm enforces.
    _crlf = "while read -r x; do :; done <<EOF\nplain body, no fork\nEOF\ny=$(git log)\n"
    test("a CRLF terminator still ENDS the body, so the code under it is not swallowed",
         scan_file(_crlf.replace("\n", "\r\n")), scan_file(_crlf))

    # ---- the registry, in both directions and on both malformed shapes -------------------------
    measured = {("a.sh", "HIT"): 1}
    test("an undeclared measured site fails", len(check_registry(measured, {})), 1)
    test("a declared measured site passes",
         check_registry(measured, {("a.sh", "HIT"): 1}), [])
    test("a stale row fails", len(check_registry({}, {("a.sh", "GONE"): 1})), 1)
    test("a count that no longer matches fails",
         len(check_registry(measured, {("a.sh", "HIT"): 2})), 1)
    with tempfile.TemporaryDirectory() as scratch:
        reg = pathlib.Path(scratch) / "reg.txt"
        reg.write_text("# a comment\na.sh\tHIT\t1\tabcdef12\tseeded\n", encoding="utf-8")
        rows, bad = resolve_declaration(str(reg))
        test("a well-formed row parses", rows, {("a.sh", "HIT"): 1})
        test("a well-formed row is not malformed", bad, [])
        reg.write_text("a.sh\t153\t1\tabcdef12\tseeded\n", encoding="utf-8")
        _rows, bad = resolve_declaration(str(reg))
        test("a line-numbered key is refused as malformed", len(bad), 1)
        reg.write_text("a.sh\tHIT\t1\n", encoding="utf-8")
        _rows, bad = resolve_declaration(str(reg))
        test("a row with no sha and disposition is refused as malformed", len(bad), 1)
        reg.write_text("a.sh\tHIT\tzero\tabcdef12\tseeded\n", encoding="utf-8")
        _rows, bad = resolve_declaration(str(reg))
        test("a non-numeric count is refused as malformed", len(bad), 1)

        # ---- the OPTIONAL argument, in all three of its states ---------------------------------
        # Asserted here rather than through a run, because a tree scan cannot tell the absent case
        # from the empty-file case — they produce the same declaration, which is the whole claim.
        test("an absent argument resolves to an empty declaration, not a refusal",
             resolve_declaration(None), ({}, []))
        reg.write_text("a.sh\tHIT\t1\tabcdef12\tseeded\n", encoding="utf-8")
        test("an argument naming a file is read through the same parser",
             resolve_declaration(str(reg)), ({("a.sh", "HIT"): 1}, []))
        try:
            resolve_declaration(str(pathlib.Path(scratch) / "nosuch.txt"))
            refusal = "resolved"
        except OSError as exc:
            refusal = "named" if "nosuch.txt" in str(exc) else f"refused without naming it: {exc}"
        test("an argument that was supplied and does not resolve refuses, naming the path",
             refusal, "named")

    # ---- the LOCATION-PROBE class: every row of the unit's fixture table, each with its verdict ----
    # One line per case, and each case must land in EXACTLY one class, so an arm cannot pass by
    # grading nothing: the gated forms, both scrubs, the three spellings the scrub check refuses on
    # purpose, and one of each near miss share this one run.
    probe_cases = [
        ('x=$(git -C "$d" rev-parse --show-prefix)', "bare"),
        ('x=$(GIT -C "$d" rev-parse --show-toplevel)', "bare"),
        ('x=$(git -C "$(dirname -- "$0")" rev-parse --show-prefix)', "bare"),
        ('x=$(git -c a.b=c -C "$d" rev-parse --path-format=absolute --show-toplevel)', "bare"),
        ('x=$(cd "$d" && git rev-parse --show-prefix)', "bare"),
        ('x=$(unset GIT_DIR GIT_WORK_TREE; git -C "$d" rev-parse --show-toplevel)', "scrubbed"),
        ('x=$(unset GIT_DIR GIT_WORK_TREE; cd "$d" && git rev-parse --show-prefix)', "scrubbed"),
        ('unset GIT_DIR GIT_WORK_TREE; x=$(git -C "$d" rev-parse --show-prefix)', "bare"),
        ('x=$(unset GIT_WORK_TREE GIT_DIR; git -C "$d" rev-parse --show-prefix)', "bare"),
        ('# x=$(git -C "$d" rev-parse --show-prefix)', "comment"),
        ('x=$(git -C "$d" rev-parse --git-common-dir)', "identity"),
        ("top=$(git rev-parse --show-toplevel)", "cwd"),
    ]
    for case, want in probe_cases:
        verdict = [key for key, sites in scan_probe_file(case + "\n").items() if sites]
        test(f"probe [{want}] {case}", verdict, [want], say=True)
    quoted = scan_probe_file(probe_cases[2][0])["bare"]
    test("the quoted-substitution operand is ONE word, so the key is the probe as written",
         [key for _l, key, _r in quoted], ['-C "$(dirname -- "$0")" --show-prefix'], say=True)
    test("the remedy a bare site prints is itself graded scrubbed, top-level unset included",
         [[key for key, sites in scan_probe_file(remedy).items() if sites]
          for case, _w in probe_cases[7:9] for _l, _k, remedy in scan_probe_file(case)["bare"]],
         [["scrubbed"], ["scrubbed"]], say=True)

    # ---- the population, the registry and the refusals, over a real repository ---------------------
    # A git hook exports GIT_DIR, and this block runs git in a scratch repository, so the three
    # variables are held out of the environment for its length and put back after.
    held = {name: os.environ.pop(name) for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")
            if name in os.environ}
    try:
        with tempfile.TemporaryDirectory() as scratch:
            tree = pathlib.Path(scratch)
            probe = probe_cases[0][0] + "\n"
            files = {"a.sh": probe, "hook": "#!/usr/bin/env bash\n" + probe,
                     "tool": "#!/usr/bin/env python3\n" + probe, "b.test.sh": probe,
                     "t.sh": 'mv -f "$f.tmp" "$f"\n'}
            for rel, body in files.items():
                (tree / rel).write_bytes(body.encode("utf-8"))
            for argv in (["git", "init", "-q", "."], ["git", "add", "-A"]):
                subprocess.run(argv, cwd=str(tree), capture_output=True, check=True)
            found, scanned = scan_probe_tree(tree, [":!*.test.sh"])
            test("a bash-shebang extensionless file is scanned, a python one and an excluded suite are not",
                 sorted({site[0] for site in found["bare"]}), ["a.sh", "hook"], say=True)
            found, scanned = scan_probe_tree(tree, [])
            test("the CONTROL — without the exclusion the suite is scanned too",
                 sorted({site[0] for site in found["bare"]}), ["a.sh", "b.test.sh", "hook"], say=True)
            reg = tree / "reg.txt"
            key = '-C "$d" --show-prefix'
            outcomes = []
            for rows in (f"a.sh\t{key}\t1\tabcdef12\tseeded\nhook\t{key}\t1\tabcdef12\tseeded\n",
                         f"a.sh\t{key}\t1\tabcdef12\tseeded\nhook\t{key}\t1\tabcdef12\tseeded\n"
                         f"gone.sh\t{key}\t1\tabcdef12\tseeded\n",
                         f"a.sh\t{key}\t2\tabcdef12\tseeded\nhook\t{key}\t1\tabcdef12\tseeded\n",
                         f"a.sh\t153\t1\tabcdef12\tseeded\nhook\t{key}\t1\tabcdef12\tseeded\n"):
                reg.write_text(rows, encoding="utf-8")
                said = io.StringIO()
                with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
                    code = run_probe_scan([str(reg), str(tree), ":!*.test.sh"])
                outcomes.append((code, said.getvalue()))
            test("a registry row for each bare site is green", outcomes[0][0], 0, say=True)
            test("and a waived site is named on that green run",
                 f"waived — a.sh: `{key}` × 1" in outcomes[0][1], True, say=True)
            test("a row whose site is gone is a finding", (outcomes[1][0], "no longer finds" in outcomes[1][1]),
                 (1, True), say=True)
            test("a count that disagrees is a finding", (outcomes[2][0], "the scan measures" in outcomes[2][1]),
                 (1, True), say=True)
            test("a line-number key is a finding", (outcomes[3][0], "never a line number" in outcomes[3][1]),
                 (1, True), say=True)
            refusals = []
            for argv in ([str(reg), str(tree), "nosuch/"], [str(tree / "nosuch.txt"), str(tree)]):
                with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                    refusals.append(run_probe_scan(argv))
            test("an empty population and an unresolvable registry each refuse with 2", refusals, [2, 2],
                 say=True)
            # ONE FINDING PER DRIFTED KEY: the temp mode's count-mismatch line carries the key's site
            # lines, so a key declared 2 and measured 1 is one finding, never two (TOOL-dRedressedBar-26).
            temp_reg = tree / "temp-reg.txt"
            temp_reg.write_text("t.sh\tfixed-temp\t2\tabcdef12\tseeded\n", encoding="utf-8")
            said = io.StringIO()
            with contextlib.redirect_stdout(said), contextlib.redirect_stderr(io.StringIO()):
                code = run_temp_scan([str(temp_reg), str(tree), ":!*.test.sh"])
            test("temp [registry] a drifted key over a repository prints one finding, carrying its site",
                 (code, "sh-hygiene: 1 finding(s)." in said.getvalue(),
                  "and the scan measures 1 — the count may fall with the sites and may not rise\n    t.sh:1  "
                  in said.getvalue()), (1, True, True), say=True)
            (tree / ".git").rename(tree / "not-git")
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                refusals = [run_probe_scan([str(reg), str(tree)])]
            test("a root that is no repository refuses with 2 rather than grading nothing", refusals, [2],
                 say=True)
    finally:
        os.environ.update(held)

    # ---- the SPAWN-IDIOM classes: each fires on its specimen and stays silent on its near miss ----
    # One file holds every specimen and every near miss, so an arm cannot pass by grading nothing:
    # the same run must name each class's site and refuse each class's neighbour.
    spawn_cases = [
        ("x=$(date +%s)", "epoch-date", True),
        ("x=$(date -u +%s%N)", "epoch-date", True),
        ("x=$(date -d @5 +%s)", "date-fmt", False),
        ('x="$(cat <<\'EOF\'', "cat-heredoc", True),
        ("x=$(<f 2>/dev/null)", "redirected-read", True),
        ("x=$(<f)", "redirected-read", False),
        ('x=$(pure "$a")', "pure-fn-subst", True),
        ('x=$(forks "$a")', "pure-fn-subst", False),
        ("x=$(printf '%s-%s' \"$a\" \"$b\")", "printf-subst", True),
        ("x=$(printf '%s\\n' \"$a\")", "printf-subst", False),
        ('x=$(cat "$f" 2>/dev/null)', "cat-file", True),
        ('x=$(cat "$f" | wc -l)', "cat-file", False),
        ('x=$(basename -- "$f")', "path-subst", True),
        ("x=$(date -u +%Y-%m-%dT%H:%M:%SZ)", "date-fmt", True),
        ("x=$(date +%s.%N)", "date-fmt", False),
        ("printf '%s' \"$x\" | grep -q y", "var-pipe", True),
        ('x=$(git ls-files); awk -v t="$x" 1', "awk-listing", True),
        ('x=$(git ls-files | grep -c .); awk -v t="$x" 1', "awk-listing", False),
        ('x=$(git ls-files)  # awk -v t="$x" 1', "awk-listing", False),
        ('awk -v t="$(find . -type f)" 1', "awk-listing", True),
        ('x=$(git log -1 --format=%H); awk -v t="${x}" 1', "awk-listing", False),
        ('x=$(find . -mtime -1); awk -v t="$x" 1', "awk-listing", True),
        ('x=$(git rev-list --max-count=5000 HEAD); awk -v t="$x" 1', "awk-listing", True),
        ('x=$(git ls-files | wc -l); echo x=$(git ls-files); awk -v t="$x" 1', "awk-listing", False),
        ('x=$(git ls-files | head -n -1); awk -v t="$x" 1', "awk-listing", True),
        ('x=$(git ls-files | head -c -1); awk -v t="$x" 1', "awk-listing", True),
        ('x=$(git ls-files | head --lines -1); awk -v t="$x" 1', "awk-listing", True),
        ('x=$(git ls-files | head --bytes -1); awk -v t="$x" 1', "awk-listing", True),
        ('x=$(git ls-files | head --lines 1); awk -v t="$x" 1', "awk-listing", False),
        ('x=$(git rev-list --max-count -1 HEAD); awk -v t="$x" 1', "awk-listing", True),
        ('x=$(git log -n -1); awk -v t="$x" 1', "awk-listing", True),
        ('x=$(git log -c -1); awk -v t="$x" 1', "awk-listing", False),
        ("x=$(git ls-files); awk -F ' ' -v t=\"$x\" 1", "awk-listing", True),
        ('x=$(git ls-files); awk -vt="$x" 1', "awk-listing", True),
    ]
    head = "pure() { local v=$1; printf '%s' \"${v#x}\"; }\nforks() { git rev-parse \"$1\"; }\n"
    for case, key, site in spawn_cases:
        seen_spawn = scan_spawn_file(head + case + "\nEOF\n")
        test(f"spawn [{key} {'site' if site else 'near miss'}] {case}",
             [s[1] for s in seen_spawn[key] if s[0] == 3], [site], say=True)
    # QUOTING, read across the whole source. Where a rule is what keeps a site, the text closes again
    # under the reading without that rule, so the fallback for an unclosed source cannot hide the break.
    quoting_cases = [
        ("in single quotes", "x='$(pure a)'", "pure-fn-subst", False),
        ("escaped in double quotes", 'x="\\$(pure a)"', "pure-fn-subst", False),
        ("in the middle of a many-line single-quoted text", "x='one\n$(pure a)\ntwo'", "pure-fn-subst", False),
        ("after an escaped quote in $'…'", "x=$'it\\'s $(pure a)'", "pure-fn-subst", False),
        ("a BANNED class in single quotes", "echo '$(date +%s)'", "epoch-date", False),
        ("a pipe in single quotes", "x='printf \"%s\" \"$v\" | grep -q y'", "var-pipe", False),
        ("after an apostrophe in double quotes", "x=\"it's $(pure a)\"\ny=\"it's\"", "pure-fn-subst", True),
        ("in a quoted default, single quotes around it", "x=\"${y:-'$(pure a)'}\"", "pure-fn-subst", True),
        ("after a many-line program closes", "awk 'BEGIN {\n  print 1 }' \"$(pure a)\"", "pure-fn-subst", True),
        ("in an unquoted heredoc, between apostrophes", "cat <<EOF\nit's $(pure a), isn't it\nEOF",
         "pure-fn-subst", True),
        ("after a quote that never closes", "x='$(pure a)", "pure-fn-subst", True),
        # the report's sources
        ("after a comment glued to a subshell", "(true)# it's\nx=$(pure a) # isn't", "pure-fn-subst", True),
        ("between comments in `((a) …)` subshells", "((echo a) # it's\n)\nx=$(pure a)\n((echo a) # it's\n)",
         "pure-fn-subst", True),
        ("between comments in `$((a) …)` subshells", "y=$((echo a) # it's\n)\nx=$(pure a)\ny=$((echo a) # it's\n)",
         "pure-fn-subst", True),
        ("between comments in backticks", "y=`echo a # it's\n`\nx=$(pure a)\ny=`echo a # it's\n`",
         "pure-fn-subst", True),
        ("between comments that open a backtick text", "y=`# it's\necho a`\nx=$(pure a)\ny=`# it's\necho a`",
         "pure-fn-subst", True),
        ("between escaped quotes in backticks", "y=\"`echo \\\"it's\\\"`\"\nx=$(pure a)\ny=\"`echo \\\"it's\\\"`\"",
         "pure-fn-subst", True),
        ("between escaped quotes in a `$(…)` in backticks",
         "y=\"`echo $(echo \\\"it's\\\")`\"\nx=$(pure a)\ny=\"`echo $(echo \\\"it's\\\")`\"",
         "pure-fn-subst", True),
        # rules kept
        ("after a `#` glued to a `$(…)`", "x=$(true)#$(pure a)", "pure-fn-subst", True),
        ("after a `#` glued to a `$((…))`", "x=$((1))#$(pure a)", "pure-fn-subst", True),
        ("after a comment under a continued line", "echo a \\\n# it's\nx='$(pure a)'", "pure-fn-subst", False),
        ("after a subshell that opens a `$(` in double quotes", "x=\"$((echo a); echo \"it's $(pure a), isn't it\")\"",
         "pure-fn-subst", True),
        ("in a quoted pattern operand", "x=\"${y#'$(pure a)'}\"", "pure-fn-subst", False),
        ("after a shift in `((…))`", "((x=1<<y))\nz='$(pure a)'", "pure-fn-subst", False),
        ("after a shift in `((…))` whose operand is a later line", "((1<<2))\ny='a\n2\n'; x=$(pure a); z='q' # it's",
         "pure-fn-subst", True),
        # found while specifying
        ("after a quote in backticks in double quotes", "x=\"`echo '\"'`\"\nz='$(pure a)'", "pure-fn-subst", True),
        ("after a `#` behind an escaped blank", "echo a\\ #'\n'; x=$(pure a); y='q' # it's", "pure-fn-subst", True),
        ("in single quotes in arithmetic", "x=$(( '$(pure a)' ))", "pure-fn-subst", True),
        ("in a quoted default in arithmetic", "(( ${y:-'$(pure a)'} ))", "pure-fn-subst", True),
        ("between comments in `${ …; }`", "y=${ echo a; # it's\n}\nx=$(pure a)\ny=${ echo a; # it's\n}",
         "pure-fn-subst", True),
        ("in single quotes in `$[…]`", "x=$[ 1 + '$(pure a)' ]", "pure-fn-subst", True),
        ("after a continued heredoc line that reads as the tag", "cat <<EOT\na \\\nEOT\nit's $(pure a), isn't it\nEOT",
         "pure-fn-subst", True),
        ("a pipe after a heredoc a `)` ends", "x=$(cat <<EOT\na\nEOT)\nprintf '%s' \"$v\" | grep -q y\n(\nEOT\n)",
         "var-pipe", True),
        ("in a heredoc whose tag is on the next line", "cat << \\\nEOT\nit's $(pure a), isn't it\nEOT",
         "pure-fn-subst", True),
        ("after a `case` behind `time -p`",
         "x=\"$(time -p case a in a) echo \"it's\";; esac)\"\ny=$(pure a)\nx=\"$(time -p case a in a) echo \"it's\";; esac)\"",
         "pure-fn-subst", True),
        ("after `case` as an argument on a continued line", "x=\"$(echo \\\ncase) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        # trap handlers
        ("in a trap handler", "trap 't=$(date +%s)' EXIT", "epoch-date", True),
        ("a pipe in a trap handler", "trap 'printf \"%s\" \"$v\" | grep -q y' EXIT", "var-pipe", True),
        ("escaped in a double-quoted trap handler", 'trap "t=\\$(date +%s)" EXIT', "epoch-date", True),
        ("in a trap handler whose quoting goes on", "trap 'echo \"it'\\''s\"; x=$(pure a)' EXIT",
         "pure-fn-subst", True),
        ("in the second piece of a trap handler", "trap \"echo a;\"'x=$(pure a)' EXIT", "pure-fn-subst", True),
        ("in quotes behind the word trap", "echo trap '$(pure a)'", "pure-fn-subst", True),
        # a word, a tag or a token that only looks whole
        ("after `case` in a `for` list", "x=\"$(for i in case b; do :; done) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` behind a keyword that is an argument", "x=\"$(echo then case b) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` behind a `$(…)`", "x=\"$(echo $(true) case b) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` behind an escaped `;`", "x=\"$(echo \\; case b) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` in an array", "x=\"$(a=(case b); echo c) it's $(pure a) isn't; esac)) \"",
         "pure-fn-subst", True),
        ("after `case` as a pattern", "x=\"$(case z in\ncase) :;; esac) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after a heredoc whose tag is in `$'…'`", "cat <<$'EOT'\na\nEOT\nx=$(pure a)\n$EOT", "pure-fn-subst", True),
        ("after a heredoc whose quoted tag holds a backslash", "cat <<'a\\b'\nq\na\\b\nx=$(pure a)\nab",
         "pure-fn-subst", True),
        ("after a `$(` a line continuation splits", "x=\"$\\\n(echo \"it's $(pure a), isn't it\")\"",
         "pure-fn-subst", True),
        ("after a `$$` glued to a bracket", "x=\"$$(echo \"it's $(pure a), isn't it\")\"", "pure-fn-subst", True),
        ("in `$'…'` in a default in a `\"$(…)\"`", "x=\"$(echo ${y:-$'$(pure a)'})\"", "pure-fn-subst", True),
        ("in a trap handler on a continued line", "trap \\\n  'x=$(pure a)' EXIT", "pure-fn-subst", True),
        ("in a trap handler that opens unquoted", "trap echo' $(pure a)' EXIT", "pure-fn-subst", True),
        # a `case` that is no keyword
        ("after `case` on its own line of an array", "x=\"$(a=(\ncase b\n); echo c) it's $(pure a) isn't; esac)) \"",
         "pure-fn-subst", True),
        ("after `case b in c` on its own line of an array", "x=\"$(a=(\ncase b in c\n); echo c) it's $(pure a) isn't; esac)) \"",
         "pure-fn-subst", True),
        ("after `case` as a spaced pattern", "x=\"$(case z in\ncase ) :;; esac) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` as a pattern behind `;&`", "x=\"$(case z in z) :;&\ncase ) :;; esac) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` in a `[[ … ]]`", "x=\"$([[ a && case = b ]]; echo c) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` on a later line of a `[[ … ]]`", "x=\"$([[ a &&\ncase = b ]]; echo c) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case = in` in a `[[ … ]]`", "x=\"$([[ a &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` behind a `]]` in a group", "x=\"$([[ a =~ ( ]] ) &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` behind an escaped blank and `]]`", "x=\"$([[ a != \\ ]] &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `esac` as a later pattern", "x=\"$(case z in a|esac) echo \"it's\";; esac) $(pure a) isn't\"",
         "pure-fn-subst", True),
        ("after a stray `esac`", "x=$(esac); y='$(pure a)'", "pure-fn-subst", True),
        ("after `case` on its own line of a subscript", "x=\"$(a[\ncase b in c\n]=1; echo c) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after a `)` in a key of an array", "x=\"$(declare -A a; a=([)]=1); echo \"it's\") $(pure a) isn't\" # \"",
         "pure-fn-subst", True),
        ("after a `<<` in a word that looks like a subscript", "echo a[<<EOT ]\nit's $(pure a), isn't it\nEOT",
         "pure-fn-subst", True),
        ("in a quoted subscript", "a['$(pure a)']=5", "pure-fn-subst", True),
        ("in a quoted subscript in a `${…}`", "x=${a['$(pure a)']}", "pure-fn-subst", True),
        ("in a quoted offset", "y=1; x=${y:'$(pure a)'}", "pure-fn-subst", True),
        # a trap handler, whatever stands before it
        *[(f"in a handler behind {w}", c, "pure-fn-subst", True) for w, c in [
         ("`trap 2>f`", "trap 2>/dev/null 'x=$(pure a)' EXIT"),
         ("`trap>f`", "trap>/dev/null 'x=$(pure a)' EXIT"),
         ("`trap -- 2>f`", "trap -- 2>/dev/null 'x=$(pure a)' EXIT"),
         ("`trap &>f`", "trap &>/dev/null 'x=$(pure a)' EXIT"),
         ("`trap >|f`", "trap >|/dev/null 'x=$(pure a)' EXIT"),
         ("`trap 2>&1`", "trap 2>&1 'x=$(pure a)' EXIT"),
         ("`trap 2> >(case …)`", "trap 2> >(case a in a) echo;; esac) 'x=$(pure a)' EXIT"),
         ("`trap 2> >(trap a; b)`", "trap 2> >(trap a; cat) 'x=$(pure a)' EXIT"),
         ("`trap 2> >(a; b)`", "trap 2> >(cat; cat) 'x=$(pure a)' EXIT"),
         ("`trap` and an escaped blank", "trap \\ 'x=$(pure a)' EXIT"),
         ("`>f trap`", ">/dev/null trap 'x=$(pure a)' EXIT"),
         ("`{fd}>f trap`", "{fd}>/dev/null trap 'x=$(pure a)' EXIT"),
         ("`time -p trap`", "time -p trap 'x=$(pure a)' EXIT"),
         ("`coproc trap`", "coproc trap 'x=$(pure a)' EXIT; wait"),
         ("`builtin trap`", "builtin trap 'x=$(pure a)' EXIT"),
         ("`x=1 trap`", "x=1 trap 'x=$(pure a)' EXIT"),
         ("`&& trap`", "cd . && trap 'x=$(pure a)' EXIT"),
         ("`trap --`", "trap -- 'x=$(pure a)' EXIT"),
         ("`{ trap`", "f() { trap 'x=$(pure a)' EXIT; }; f"),
         ("`then trap`", "if :; then trap 'x=$(pure a)' EXIT; fi"),
         ("a `case` pattern", "case a in a) trap 'x=$(pure a)' EXIT;; esac"),
         ("a heredoc", "cat <<EOT\na\nEOT\ntrap 'x=$(pure a)' EXIT"),
         ("a quoted default", "trap ${z:-\"\"}'$(pure a)' EXIT")]],
        ("in a handler in `$'…'`", "trap $'x=$(pure a)' EXIT", "pure-fn-subst", True),
        ("in a handler in a `$(…)`", "x=$(trap 'y=$(pure a)' EXIT; echo b)", "pure-fn-subst", True),
        ("in a quoted default of a handler", "trap ${z:-${y:-'$(pure a)'}} EXIT", "pure-fn-subst", True),
        ("in a quoted subscript of a handler", "trap a[\"\\$(pure a)\"]=1 EXIT", "pure-fn-subst", True),
        ("after a trap and a `&`", "trap 'a' EXIT & x='$(pure a)'", "pure-fn-subst", False),
        ("after a trap and a `|`", "trap 'a' EXIT | echo '$(pure a)'", "pure-fn-subst", False),
        # a `case` that is the keyword
        ("after a `case` behind `foo () {`", "foo () { case a in b) ;; esac; }; x='$(pure a)'",
         "pure-fn-subst", False),
        ("after a `case` behind `function f {`", "function f { case a in b) ;; esac; }; x='$(pure a)'",
         "pure-fn-subst", False),
        ("after a `case` behind a `|`", "echo a | case b in c) ;; esac; x='$(pure a)'", "pure-fn-subst", False),
        ("after `case` as an argument", "echo case; x='$(pure a)'", "pure-fn-subst", False),
        ("after a `case` in a `$(…)`", "y=\"$(case a in b) echo \"it's\";; esac)\"; x='$(pure a)'",
         "pure-fn-subst", False),
        ("after a `case` in a `case` in a `$(…)`", "y=$(case a in b) case a in b) ;; esac;; esac); x='$(pure a)'",
         "pure-fn-subst", False),
        ("after a `case` and a `[[ … ]]` in a `$(…)`", "y=$([[ a ]]; case a in b) ;; esac); x='$(pure a)'",
         "pure-fn-subst", False),
        ("after a `case` behind `foo () {` in a `$(…)`", "y=$(foo () { case a in b) ;; esac; }); x='$(pure a)'",
         "pure-fn-subst", True),
        ("after a `case` behind a `|` in a `$(…)`", "y=$(echo a | case b in c) ;; esac); x='$(pure a)'",
         "pure-fn-subst", True),
        ("after a `case` in a subshell in a `$(…)`", "y=$( (case b in c) ;; esac)); x='$(pure a)'",
         "pure-fn-subst", True),
        ("after a `case` in a `$(…)` whose `in` is on the next line", "y=$(case b\nin c) ;; esac); x='$(pure a)'",
         "pure-fn-subst", True),
        *[(f"after a `case` behind `{w}` in a `$(…)`", f"y=$({w} case a in b) ;; esac); x='$(pure a)'", "pure-fn-subst", False)
          for w in ("if", "then", "else", "elif", "do", "while", "until")],
        # rules that had no row
        ("between comments in a `$(…)`", "y=$(echo a # it's\n)\nx=$(pure a)\ny=$(echo a # it's\n)",
         "pure-fn-subst", True),
        ("after a `#` behind an escaped blank in a `$(…)`", "y=$(echo a\\ #'\n'; x=$(pure a); y='q' # it's\n)",
         "pure-fn-subst", True),
        ("after a `#` on a line continued behind an escaped blank", "echo a\\ \\\n#'\n'; x=$(pure a); y='q' # it's",
         "pure-fn-subst", True),
        ("between comments in `${` before a tab", "y=${\techo a; # it's\n}; z='}'; x=$(pure a); w='q' # it's",
         "pure-fn-subst", True),
        ("between comments in `${` before a newline", "y=${\necho a; # it's\n}; z='}'; x=$(pure a); w='q' # it's",
         "pure-fn-subst", True),
        ("between comments in `${` before a `|`", "y=${| echo a; # it's\n}; z='}'; x=$(pure a); w='q' # it's",
         "pure-fn-subst", True),
        ("after a `$$` glued to a brace", "x=$${y}; z='$(pure a)'", "pure-fn-subst", True),
        ("between comments in `${` before a blank", "y=${ echo a; # it's\n}; z='}'; x=$(pure a); w='q' # it's",
         "pure-fn-subst", True),
        # what the cuts of the walk asked for
        ("in a heredoc that never ends", "cat <<EOT\nit's $(pure a)", "pure-fn-subst", True),
        ("after a heredoc a `)` ends in double quotes", "x=\"$(cat <<EOT\na\nEOT) it's\n$(pure a) isn't\"; z=\")\"",
         "pure-fn-subst", True),
        ("in a heredoc whose `$(…)` ends before it", "x=$(cat <<EOT)\nit's $(pure a), isn't it\nEOT",
         "pure-fn-subst", True),
        ("after a heredoc operator a line continuation splits", "cat <\\\n<EOT\nit's $(pure a), isn't it\nEOT",
         "pure-fn-subst", True),
        ("in quotes in a `\"$[…]\"`", "x=\"$[ 1 + \"' $(pure a) '\" ]\"", "pure-fn-subst", True),
        ("in a default in a quoted default", "x=\"${y:-${z:-'$(pure a)'}}\"", "pure-fn-subst", True),
        ("escaped in a default of a handler", "trap ${z:-\\$(pure a)} EXIT", "pure-fn-subst", True),
        ("in a default", "x=${y:-'$(pure a)'}", "pure-fn-subst", False),
        ("escaped in a quoted default", "x=\"${y:-\\$(pure a)}\"", "pure-fn-subst", False),
        ("in `$'…'` in a pattern operand", "x=${y#$'$(pure a)'}", "pure-fn-subst", False),
        ("after an escape in a word", "echo a\\bc; x='$(pure a)'", "pure-fn-subst", False),
        ("after an escape and a `#` in double quotes", "echo \"a\\b#\"; x='$(pure a)'", "pure-fn-subst", False),
        ("after a continued line whose next opens blank", "echo a\\\n b; x='$(pure a)'", "pure-fn-subst", False),
        ("after a continued line in double quotes", "echo \"a\\\nb\"; x='$(pure a)'", "pure-fn-subst", False),
        ("after a `$$`", "echo $$; x='$(pure a)'", "pure-fn-subst", False),
        ("after an array with a key in a `$(…)`", "y=$(a=([b]=1)); x='$(pure a)'", "pure-fn-subst", False),
        ("after a group in a subscript in `((…))`", "((a[(1)]++)); x='$(pure a)'", "pure-fn-subst", False),
        ("after a lone `[`", "echo [ ; x='$(pure a)'", "pure-fn-subst", False),
        ("after a group in a group in `$((…))`", "y=$(( ((1)+2) )); x='$(pure a)'", "pure-fn-subst", False),
        ("after a `#` in `$((…))`", "y=$((1 #2))\nx='$(pure a)'", "pure-fn-subst", True),
        ("after a subshell in a `case` in a `$(…)`", "y=$(case a in b) (echo) ;; esac); x='$(pure a)'",
         "pure-fn-subst", False),
        ("after a here-string in a `$(…)`", "y=$(cat <<<a); x='$(pure a)'", "pure-fn-subst", False),
        ("after a `#` behind a trap and an escaped blank", "trap 'a' EXIT\\ \\\n#'\n'; x=$(pure a); y='q' # it's",
         "pure-fn-subst", True),
        ("a pipe in a heredoc", "cat <<EOT\nprintf '%s' \"$v\" | grep -q y\nEOT", "var-pipe", False),
        ("after a `$(` in a quoted heredoc", "cat <<'EOT'\n$(\nEOT\nx='$(pure a)'", "pure-fn-subst", False),
        ("in a quoted piece glued to a `#`", "echo a#'\n$(pure a)'", "pure-fn-subst", False),
        ("after a word that ends in `case` in a `$(…)`", "y=$(echo lower-case); x='$(pure a)'",
         "pure-fn-subst", False),
        ("after a word that opens with `case` in a `$(…)`", "y=$(echo case-x); x='$(pure a)'",
         "pure-fn-subst", False),
        ("after `case` behind a word that ends in `]]`", "x=\"$([[ a != b]] &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("after `case` behind a word that opens with `]]`", "x=\"$([[ a != ]]b &&\ncase = in ]]; echo c) it's $(pure a) isn't; esac) \"",
         "pure-fn-subst", True),
        ("in double quotes in a default", "x=${y:-\"it's $(pure a) isn't\"}", "pure-fn-subst", True),
        ("after a quote in backticks in a default", "x=${y:-`echo \"'\"`}; z='$(pure a)'", "pure-fn-subst", True),
        ("after a comment in a `$(…)` in a default", "x=${y:-$(echo a # it's }\n)}\nz='$(pure a)'",
         "pure-fn-subst", False),
        *[(f"after a `;` {w} in a subscript", f"declare -A a; a[{c}]=1; x='$(pure a)'", "pure-fn-subst", False) for w, c in
          (("behind an escape", "b\\;c"), ("in single quotes", "'b;c'"), ("in double quotes", '"b;c"'),
           ("in backticks", "`echo b;`"), ("in a `$(…)`", "$(echo b;)"))],
        ("after a comment in a word that looks like a subscript", "echo a[ #]'\nx=$(pure a) # '",
         "pure-fn-subst", True),
        ("after a base in a subscript", "a[10#5]=1; x='$(pure a)'", "pure-fn-subst", False),
        ("after a heredoc whose tag is read in part", "cat <<a'b\\c'\na\nit's\nab\\c\nx=$(pure a) # isn't",
         "pure-fn-subst", True),
        ("a pipe in double quotes", "x=\"printf '%s' $v | grep -q y\"", "var-pipe", False),
        ("a pipe in a default", "x=${y:- printf '%s' \"$v\" | grep -q y}", "var-pipe", False),
        *[(f"in a handler behind {w} in a word that looks like a subscript", f"echo a[{c}trap ]{e}'$(pure a)' EXIT{')' * len(e)}", "pure-fn-subst", True)
          for w, c, e in (("a newline", "\n", ""), ("a `&`", "&", ""), ("a `|`", "|", ""), ("a `>(`", " >(", "]"))],
        ("behind a `;` after a subscript in a subscript", "a[b[1];c]='$(pure a)'", "pure-fn-subst", True),
        ("in a pattern that looks like a subscript", "case a in a[) x='$(pure a)';; esac", "pure-fn-subst", True),
        ("in a quoted default in a heredoc", "cat <<EOT\n${y:-'$(pure a)'}\nEOT", "pure-fn-subst", True),
        ("in a `<<-` heredoc, between apostrophes", "cat <<-EOT\n\tit's $(pure a), isn't it\n\tEOT",
         "pure-fn-subst", True),
        # what the comparison with bash asked for
        ("between a `#` in `$((…))` and the comment it opens", "y=$((echo a # ))'\n)); x=$(pure a) # '",
         "pure-fn-subst", True),
        ("after a `#` in `((…))` and what it hides", "((1 # )); echo \"\n)); x='\" $(pure a) '\"' # \"",
         "pure-fn-subst", True),
        ("after a `#` in an extended glob", "shopt -s extglob\necho @(#'\n'); x=$(pure a) # '",
         "pure-fn-subst", True),
        ("after a `#` in a group of a regex", "[[ a =~ (#'\n') ]]; x=$(pure a) # '", "pure-fn-subst", True),
        ("after a `#` in a group of a regex in a subshell", "([[ a =~ (#'\n') ]]); x=$(pure a) # '", "pure-fn-subst", True),
        *[(f"after a `#` behind a group with a `{c}` in a regex", f"[[ a =~ (b{c}c)(#'\n') ]]; x=$(pure a) # '", "pure-fn-subst", True) for c in ";&"],
        ("after a `#` behind a group in an extended glob", "shopt -s extglob\necho @(a@(b)|c #'\n'); x=$(pure a) # '",
         "pure-fn-subst", True),
        ("after a `#` behind a `|` in a regex", "[[ a =~ b|#'\n' ]]; x=$(pure a) # '", "pure-fn-subst", True),
        ("in a newline's group that a heredoc's body seems to open", "shopt -s extglob\ncat <<E'O'T @(a\n$(pure a)\nEOT\n)\nb\nEOT",
         "pure-fn-subst", True),
        *[(f"after a `{c}` in an extended glob", f"shopt -s extglob\necho @(a{c}E'O'T )\nx=$(pure a)\nEOT", "pure-fn-subst", True) for c in ("<<", "<<-")],
        ("in `$'…'` in an extended glob in a `\"$(…)\"`", "shopt -s extglob\nx=\"$(echo @(a|$'$(pure a)'))\"",
         "pure-fn-subst", True),
        ("after two commands in a subshell", "(echo a; echo b); x='$(pure a)'", "pure-fn-subst", False),
        ("after an extended glob", "shopt -s extglob\necho @(a|b); x='$(pure a)'", "pure-fn-subst", False),
        ("after a quote in a group of a regex", "[[ a =~ ('b') ]]; x='$(pure a)'", "pure-fn-subst", False),
        ("after a group in a `[[ … ]]`", "[[ ( a && b ) ]]; x='$(pure a)'", "pure-fn-subst", False),
        ("after an array behind a regex", "[[ a =~ b ]] || a=(\nb\n); x='$(pure a)'", "pure-fn-subst", False),
        ("after a shift in a product in `((…))`", "((a=2*(1<<2))); x='$(pure a)'", "pure-fn-subst", False),
        ("after a comment in a `<(…)` in a default", "x=${y:-<(echo a # '\n)}; x=$(pure a) # '}",
         "pure-fn-subst", True),
        ("in a quoted key of an array in a `case`", "case a in a) a=(['$(pure a)']=1);; esac", "pure-fn-subst", True),
        ("in a quoted default in a subscript", "a[${y:-'$(pure a)'}]=1", "pure-fn-subst", True),
        ("in a quoted default in an offset", "y=1; x=${y:${z:-'$(pure a)'}}", "pure-fn-subst", True),
        ("escaped in a quoted key of an array", "a=([\"\\$(pure a)\"]=1)", "pure-fn-subst", True),
        ("in quotes in a `$(…)` in a key of an array", "a=([$(echo '$(pure a)')]=1)", "pure-fn-subst", True),
        ("behind a `}` in a subscript in a `${…}`", "a=(1 2); x=${a[}'$(pure a)'}]}", "pure-fn-subst", True),
    ]

    def read_silent_cuts(cases: list[tuple[str, str, str, bool]]) -> list[str]:
        """The label of each cut of `derive_literal_map` under which every case keeps its value.

        The cuts are derived from the walk's syntax tree and its patterns, one at a time over a copy in
        memory: a refusal that does nothing, an `if` never taken, an operand of an `and` or an `or`
        dropped, a member behind an `in` dropped, and a pattern's alternative, look-around or keyword dropped.
        It does not see a shape the walk never refuses, a character inside a `[…]` of a pattern, the two
        patterns spelled inside the walk, an assignment, or whether a case's value is what bash does.
        """
        tree = ast.parse(inspect.getsource(derive_literal_map))
        space, nodes, spots = derive_literal_map.__globals__, list(ast.walk(tree)), []
        for node in nodes:
            if isinstance(node, ast.While):  # a cut can loop for ever, so the copy's loop burns a fuel
                node.test = ast.copy_location(ast.parse("next(fuel)", mode="eval").body, node.test)
            elif isinstance(node, ast.If):
                spots.append((node, "test", [ast.Constant(False)]))
                spots += [(node.body, i, [ast.Pass()]) for i, step in enumerate(node.body)
                          if isinstance(step, ast.Return)]
            elif isinstance(node, ast.BoolOp):
                spots += [(node.values, i, [ast.Constant(isinstance(node.op, ast.And))])
                          for i in range(len(node.values))]
            elif isinstance(node, ast.Compare) and isinstance(node.ops[0], ast.In):
                among = node.comparators[0]
                if isinstance(among, ast.Tuple):
                    spots += [(among.elts, i, [ast.Constant(None)]) for i in range(len(among.elts))]
                elif isinstance(among, ast.Constant):
                    spots.append((node.comparators, 0, [ast.Constant(among.value[:i] + among.value[i + 1:])
                                                        for i in range(len(among.value))]))

        def build_names() -> dict:
            """The module's names with the walk replaced by the tree's present state."""
            names = dict(space)
            exec(compile(tree, "a cut walk", "exec"), names)
            return names

        def check_silent(names: dict) -> bool:
            """Does every case keep its value under the walk these names hold?"""
            for _where, case, key, site in cases:
                names["fuel"] = iter([True] * 999)
                source = head + case + "\n"
                try:
                    quoting = names["derive_literal_map"](source)
                except Exception:  # a cut walk that raises has turned the case
                    return False
                if [s[1] for s in scan_spawn_file(source, None, quoting)[key]] != [site]:
                    return False
            return True

        silent = []
        for holder, key, cuts in spots:
            held = holder[key] if isinstance(holder, list) else getattr(holder, key)
            for cut in cuts:
                ast.copy_location(cut, held)
                if isinstance(holder, list):
                    holder[key] = cut
                else:
                    setattr(holder, key, cut)
                if check_silent(build_names()):
                    silent.append(f"line {held.lineno} of the walk: {ast.unparse(held)} -> {ast.unparse(cut)}")
            if isinstance(holder, list):
                holder[key] = held
            else:
                setattr(holder, key, held)
        read = {node.id for node in nodes if isinstance(node, ast.Name)} - {"CASE_SUBJECT"}
        whole_walk = build_names()
        for name, whole in list(space.items()):
            if not isinstance(whole, re.Pattern) or not (name in read or whole in QUOTE_TOKENS.values()):
                continue
            pieces, piece = [], ""
            for part in whole.pattern.split("|"):
                piece += part
                try:
                    re.compile(piece)
                except re.error:
                    piece += "|"
                else:
                    pieces.append(piece)
                    piece = ""
            drops = [(gone, "|".join(pieces[:i] + pieces[i + 1:])) for i, gone in enumerate(pieces) if pieces[1:]]
            drops += [(look.group(), whole.pattern[:look.start()] + whole.pattern[look.end():]) for look in
                      re.finditer(r"\(\?<?[=!](?:\[\^?(?:\\.|[^\]\\])*\]|\\.|[^()\[\]\\])*\)", whole.pattern)]
            if whole is CASE_LEAD:
                drops += [(word, re.sub(rf"\b{word}\b", "-", whole.pattern)) for word in TEMP_KEYWORDS]
            for gone, pattern in drops:
                cut = re.compile(pattern, whole.flags)
                tokens = {kind: cut if found is whole else found for kind, found in QUOTE_TOKENS.items()}
                whole_walk.update({name: cut, "QUOTE_TOKENS": tokens})
                if check_silent(whole_walk):
                    silent.append(f"{name}: {gone}")
            whole_walk.update({name: whole, "QUOTE_TOKENS": QUOTE_TOKENS})
        return silent

    for where, case, key, site in quoting_cases:
        test(f"spawn [{key} {'site' if site else 'near miss'}] {where}",
             [s[1] for s in scan_spawn_file(head + case + "\n")[key]], [site], say=True)
    test("every cut of the quote walk turns a row", read_silent_cuts(quoting_cases), [], say=True)
    test("over one row alone, cuts of the quote walk are named as silent",
         bool(read_silent_cuts(quoting_cases[:1])), True, say=True)
    test("a specimen inside a QUOTED heredoc is data, so no class fires on it",
         sum(len(v) for v in scan_spawn_file("cat <<'DATA'\nx=$(date +%s)\ny=$(cat <<EOF\nDATA\n").values()), 0,
         say=True)
    test("a specimen in a comment is a near miss of its class, never a site",
         [s[1] for s in scan_spawn_file("# x=$(date +%s)\n")["epoch-date"]], [False], say=True)
    test("a callee that calls another function grades impure — a miss, never a false red",
         [s[1] for s in scan_spawn_file(head + "two() { pure \"$1\"; }\nx=$(two a)\n")["pure-fn-subst"]],
         [False], say=True)
    test("a function a library defines grades through the library the file sources",
         [s[1] for s in scan_spawn_file("x=$(pure a)\n", {"pure": "printf '%s' \"$1\""})["pure-fn-subst"]],
         [True], say=True)
    held = {name: os.environ.pop(name) for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")
            if name in os.environ}
    try:
        with tempfile.TemporaryDirectory() as scratch:
            tree = pathlib.Path(scratch)
            (tree / "lib.sh").write_bytes(b"pure() { printf '%s' \"$1\"; }\n")
            (tree / "a.sh").write_bytes(b". \"$HERE/lib.sh\"\nx=$(pure a); y=$(basename \"$x\")\n")
            (tree / "b.test.sh").write_bytes(b"x=$(basename \"$0\")\nt=$(date +%s)\n")
            for argv in (["git", "init", "-q", "."], ["git", "add", "-A"]):
                subprocess.run(argv, cwd=str(tree), capture_output=True, check=True)
            reg = tree / "reg.txt"
            outcomes = []
            for rows in ("a.sh\tpure-fn-subst\t1\tabcdef12\tseeded\na.sh\tpath-subst\t1\tabcdef12\tseeded\n"
                         "b.test.sh\tpath-subst\t1\tabcdef12\tseeded\n",
                         "a.sh\tpure-fn-subst\t1\tabcdef12\tseeded\na.sh\tpath-subst\t1\tabcdef12\tseeded\n",
                         "a.sh\tpure-fn-subst\t2\tabcdef12\tseeded\na.sh\tpath-subst\t1\tabcdef12\tseeded\n"
                         "b.test.sh\tpath-subst\t1\tabcdef12\tseeded\n",
                         "a.sh\tpure-fn-subst\t1\tabcdef12\tseeded\na.sh\tpath-subst\t1\tabcdef12\tseeded\n"
                         "b.test.sh\tpath-subst\t1\tabcdef12\tseeded\na.sh\tepoch-date\t1\tabcdef12\tseeded\n"):
                reg.write_text(rows, encoding="utf-8")
                said = io.StringIO()
                with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
                    code = run_spawn_scan([str(reg), str(tree), ":!*.test.sh"])
                outcomes.append((code, said.getvalue()))
            test("a registry row per (path, class) is green, and a suite's epoch-date is not BANNED",
                 outcomes[0][0], 0, say=True)
            test("a suite's registry-class site is counted, so a row missing for it is a finding",
                 (outcomes[1][0], "b.test.sh: 1 `path-subst` site(s) and no registry row" in outcomes[1][1]),
                 (1, True), say=True)
            test("a count that disagrees is a finding", (outcomes[2][0], "the scan measures" in outcomes[2][1]),
                 (1, True), say=True)
            test("a row naming a BANNED class is refused rather than honoured",
                 (outcomes[3][0], "a BANNED class no row can waive" in outcomes[3][1]), (1, True), say=True)
            (tree / "c.sh").write_bytes(b"t=$(date +%s)\n")
            (tree / "d.sh").write_bytes(b"x='open\n")
            subprocess.run(["git", "add", "-A"], cwd=str(tree), capture_output=True, check=True)
            said = io.StringIO()
            reg.write_text("a.sh\tpure-fn-subst\t1\tabcdef12\tseeded\na.sh\tpath-subst\t1\tabcdef12\tseeded\n"
                           "b.test.sh\tpath-subst\t1\tabcdef12\tseeded\n", encoding="utf-8")
            with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
                code = run_spawn_scan([str(reg), str(tree), ":!*.test.sh"])
            test("a product epoch-date site reds naming the file, line, class and the remedy",
                 (code, "c.sh:1: [epoch-date] t=$(date +%s) — use $EPOCHSECONDS" in said.getvalue()),
                 (1, True), say=True)
            test("the run names each source whose quoting does not close, and no other",
                 [line for line in said.getvalue().splitlines() if "quoting not read" in line],
                 ["sh-hygiene: quoting not read to the end of d.sh: every $( in it is counted"], say=True)
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                code = run_spawn_scan([str(reg), str(tree), "nosuch/"])
            test("an empty product population refuses with 2", code, 2, say=True)
    finally:
        os.environ.update(held)

    # ---- the FIXED-TEMP class: every row of the unit's fixture table, each with its verdict ----------
    # Each case is graded on all three counts and on the fixed sites' lines, so an arm cannot pass by
    # grading nothing: the comment-and-data case carries a live site below its two dead spellings.
    binder = ("derive_temp_path() { if [ -n \"${SRANDOM:-}\" ]; then printf -v \"$1\" '%s.%s%s.tmp' \"$2\" "
              "\"$SRANDOM\" \"$SRANDOM\"; else printf -v \"$1\" '%s' \"$(mktemp -u \"$2.XXXXXXXX\" 2>/dev/null)\"; "
              "[ -n \"${!1}\" ]; fi; }\n")
    temp_cases = [
        ("literal tail", 'mv -f "$f.tmp" "$f"\nmv -f -- "$a.new" "$a"\n', ([1, 2], 0, 0)),
        ("pid suffix", 'mv "$x.tmp.$$" "$x"\n', ([1], 0, 0)),
        ("one hop", 't="$WORK/owner.tmp"\nmv -f "$t" "$WORK/owner"\n', ([2], 0, 0)),
        ("mktemp -u", 't=$(mktemp -u "$f.XXXXXXXX")\nmv -f "$t" "$f"\n', ([], 1, 0)),
        # A bare SRANDOM is unset on a bash before 5.1, so the name is `<f>..tmp`: fixed, not admitted.
        ("SRANDOM", 't="$f.$SRANDOM$SRANDOM.tmp"\nmv -f "$t" "$f"\n', ([2], 0, 0)),
        ("binder", binder + 'derive_temp_path t "$f" && mv -f "$t" "$f"\n', ([], 1, 0)),
        ("fixed binder", "fake() { printf -v \"$1\" '%s.tmp' \"$2\"; }\nfake t \"$f\"; mv \"$t\" \"$f\"\n", ([2], 0, 0)),
        ("scope", 'a() {\n  t="$x.tmp"\n}\nb() {\n  mv "$t" "$x"\n}\n', ([], 0, 1)),
        ("loop rename", 'g() {\n  for f in a.*; do mv -f "$f" "$f.bak"; done\n}\n', ([], 0, 1)),
        ("comment and data", "# mv x.tmp x\ncat <<'EOF'\nmv x.tmp x\nEOF\nmv y.tmp y\n", ([5], 0, 0)),
        # TOOL-dRedressedBar-26: an `mv` after a keyword, a prefix assignment or `command` is read; a
        # positional source, and a binding that is itself one expansion, is unfollowed; a binder that
        # expands SRANDOM with no `${SRANDOM:-` guard and no mktemp fallback is fixed.
        ("if mv", 'if mv "$f.tmp" "$f"; then :; fi\n', ([1], 0, 0)),
        ("prefix assignment", 'LC_ALL=C mv "$f.tmp" "$f"\n', ([1], 0, 0)),
        ("two prefix assignments", 'A=1 B="x y" mv -f "$f.tmp" "$f"\n', ([1], 0, 0)),
        ("command mv", 'command mv "$x.tmp" x\n', ([1], 0, 0)),
        ("positional", 'rename_into() { mv -f "$1" "$2"; }\n', ([], 0, 1)),
        ("positional one hop", 'g() {\n  local src=$1\n  mv -f "$src" "$2"\n}\n', ([], 0, 1)),
        ("two hops", 'u=$(mktemp -u "$x.XXXX")\nt=$u\nmv "$t" x\n', ([], 0, 1)),
        ("unguarded binder", "dt() { printf -v \"$1\" '%s.%s.tmp' \"$2\" \"$SRANDOM\"; }\n"
                             "dt t \"$f\" && mv \"$t\" \"$f\"\n", ([2], 0, 0)),
    ]
    for label, text, want in temp_cases:
        seen_temp = scan_temp_file(text)
        test(f"temp [{label}] fixed lines, admitted, unfollowed",
             ([line for line, _s in seen_temp["fixed"]], len(seen_temp["admitted"]), len(seen_temp["unfollowed"])),
             want, say=True)
    # THE LEAD WORDS, one row per word of both lists: each reads the `mv` after it as a site, and
    # TEMP_LEAD skips a keyword and never a prefix, so the two predicates read one keyword list.
    for word in TEMP_KEYWORDS + TEMP_PREFIXES:
        lead_seen = scan_temp_file(f'{word} mv "$f.tmp" "$f"\n')
        test(f"temp [lead {word}] the mv is one site on line 1, and TEMP_LEAD skips the word only as a keyword",
             ([line for line, _s in lead_seen["fixed"]], TEMP_LEAD.match(f"{word} t=x").end()),
             ([1], len(word) + 1 if word in TEMP_KEYWORDS else 0), say=True)
    # THE BOUNDARY: every documented form lands in its class alone, `unread` when no list holds it, and
    # its label sits in run_temp_scan's docstring and in the README's `--temp-names` section, each
    # read with its whitespace squeezed. The arm grades that each label is NAMED and that its example
    # lands in its class; it does not grade that the prose around a label states that class.
    try:
        readme = pathlib.Path(__file__).with_name("README.md").read_text(encoding="utf-8").splitlines()
    except OSError:
        readme = []
    opens = next((i for i, line in enumerate(readme) if line.startswith("### `--temp-names` ")), len(readme))
    closes = next((i for i in range(opens + 1, len(readme)) if readme[i].startswith("## ")), len(readme))
    section = " ".join(" ".join(readme[opens:closes]).split())
    docstring = " ".join((run_temp_scan.__doc__ or "").split())
    for label, example, want in TEMP_BOUNDARY:
        kinds = [key for key, sites in scan_temp_file(example + "\n").items() if sites]
        test(f"temp [boundary] {label}: its class, named in the docstring, named in the README",
             (kinds[0] if len(kinds) == 1 else "+".join(kinds) or "unread", label in docstring, label in section),
             (want, True, True), say=True)
    temp_problems = check_registry({("a.sh", "fixed-temp"): 1}, {("gone.sh", "fixed-temp"): 1},
                                   {("a.sh", "fixed-temp"): TEMP_UNDECLARED.format(rel="a.sh", count=1)})
    test("temp [registry] an undeclared key and a stale row are two findings, the first in the mode's words",
         (len(temp_problems), temp_problems[0] == TEMP_UNDECLARED.format(rel="a.sh", count=1),
          "no longer finds" in temp_problems[1]), (2, True, True), say=True)
    drift_sites = '\n    a.sh:1  "$f.tmp"\n    a.sh:4  "$g.tmp"'
    drift = check_registry({("a.sh", "fixed-temp"): 2}, {("a.sh", "fixed-temp"): 1}, None,
                           {("a.sh", "fixed-temp"): drift_sites})
    test("temp [registry] a drifted key is one finding, and it ends with the key's site lines",
         (len(drift), drift[0].endswith(drift_sites) if drift else False), (1, True), say=True)

    # THE PORTABILITY MODES (TOOL-dWitnessedBar-24): each planted site, and its nearest innocent twin.
    def read_finding_lines(found: dict[str, list[tuple[int, str]]]) -> dict[str, list[int]]:
        return {key: [line for line, _c in sites] for key, sites in found.items() if sites}

    test("path [planted] a backslashed drive path handed to cd is one site",
         read_finding_lines(scan_path_literal_file("cd C:\\Users\\x\n")), {"backslash-path": [1]}, say=True)
    test("path [twin] the forward-slashed path, and the backslashed one in a comment, are none",
         read_finding_lines(scan_path_literal_file("cd /c/Users/x\n# cd C:\\Users\\x\ncd /tmp  # C:\\x\n")), {}, say=True)
    test("path [heredoc] a quoted heredoc's body is data and never a site",
         read_finding_lines(scan_path_literal_file("cat <<'EOF'\nC:\\Users\\x\nEOF\n")), {}, say=True)
    test("quoting [planted] a heredoc writing gen.sh and a tab-IFS read are one site each",
         read_finding_lines(scan_quoting_file("cat > gen.sh <<EOF\nx\nEOF\nwhile IFS=$'\\t' read -r a b; do :; done\n")),
         {"heredoc-source": [1], "tab-ifs-read": [4]}, say=True)
    test("quoting [planted] the target after the heredoc and a quoted .py target are sites too",
         read_finding_lines(scan_quoting_file("cat <<'EOF' >> \"$d/x.py\"\nx\nEOF\n")), {"heredoc-source": [1]}, say=True)
    test("quoting [twin] a quoted heredoc writing notes.txt, a stderr redirect and a here-string are none",
         read_finding_lines(scan_quoting_file("cat > notes.txt <<'EOF'\nx\nEOF\ncat <<EOF 2>x.sh\nEOF\n"
                                    "read -r a <<< \"$x\" > y.sh\nIFS=, read -r a b\n")), {}, say=True)
    test("role [count] a blank line, a comment and the shebang are no code line",
         measure_code_lines("#!/bin/bash\n\n  # note\necho a  # tail\n  b\n"), 2, say=True)
    with tempfile.TemporaryDirectory() as role_dir:
        role_root = pathlib.Path(role_dir)
        subprocess.run(["git", "init", "-q"], cwd=role_dir, capture_output=True)
        ledger = role_root / "role.txt"
        ledger.write_text("a.sh\t2\tabcdef12\tseeded\n", encoding="utf-8")
        (role_root / "a.sh").write_text("echo 1\necho 2\n", encoding="utf-8", newline="\n")
        subprocess.run(["git", "add", "a.sh"], cwd=role_dir, capture_output=True)
        quiet = io.StringIO()

        def run_role() -> int:
            with contextlib.redirect_stdout(quiet), contextlib.redirect_stderr(quiet):
                return run_shell_role_scan([str(ledger), role_dir], False)

        test("role [ledger] a file at its row is green", run_role(), 0, say=True)
        (role_root / "a.sh").write_text("echo 1\necho 2\necho 3\n", encoding="utf-8", newline="\n")
        test("role [ledger] a file grown past its row is red", run_role(), 1, say=True)
        (role_root / "a.sh").write_text("echo 1\n", encoding="utf-8", newline="\n")
        test("role [ledger] a file that shrank under its row is red, count fell", run_role(), 1, say=True)
        ledger.write_text("a.sh\t1\tabcdef12\tseeded\n", encoding="utf-8")
        test("role [ledger] a shrunk file whose row was lowered with it is green", run_role(), 0, say=True)
        (role_root / "b.sh").write_text("# only a comment\necho b\n", encoding="utf-8", newline="\n")
        subprocess.run(["git", "add", "b.sh"], cwd=role_dir, capture_output=True)
        test("role [ledger] a new shell file with no row is red", run_role(), 1, say=True)


    # ---- the UNCHECKED-STAGE class: every row of the unit's fixture table, each with its verdict -----
    # Each case is graded on all four class counts, so an arm cannot pass by grading nothing: the
    # dead spellings must count no commit while the live rows beside them count exactly one.
    stage_cases = [
        ("regen shape", 'if [ -n "$(git status --porcelain)" ]; then\n  git add -A\n  git commit -q -m x\nfi\n',
         (1, 0, 0, 0)),
        ("staged test", "git add -A\nif ! git diff --cached --quiet; then git commit -q -m x; fi\n", (0, 1, 0, 0)),
        ("test above the stage", "git diff --cached --quiet\ngit add -A\ngit commit -m x\n", (1, 0, 0, 0)),
        ("checked stager", "stage_tree() {\n  git add -A\n  ! git diff --cached --quiet\n}\n"
                           "if stage_tree; then git commit -q -m x; fi\n", (0, 1, 0, 0)),
        ("unchecked stager", "stage_tree() {\n  git add -A\n}\nstage_tree\ngit commit -q -m x\n", (1, 0, 0, 0)),
        ("commit-tree", 'fold() {\n  git add -A\n  t=$(git commit-tree "$(git write-tree)" -p "$1" -m m)\n}\n',
         (1, 0, 0, 0)),
        ("commit-tree tested", 'fold() {\n  git add -A\n  git diff --cached --quiet && return 0\n'
                               '  t=$(git commit-tree "$(git write-tree)" -p "$1" -m m)\n}\n', (0, 1, 0, 0)),
        ("allow-empty", "git add -A\ngit commit --allow-empty -m x\n", (0, 0, 0, 1)),
        ("echo", 'echo "run git add -A && git commit"\n', (0, 0, 0, 0)),
        ("comment", "# git add -A; git commit -m x\n", (0, 0, 0, 0)),
        ("quoted heredoc", "cat <<'EOF'\ngit add -A\ngit commit -m x\nEOF\n", (0, 0, 0, 0)),
        ("GIT and -c", 'GIT add -A -- "$p"\nrun_bounded git -c "$K" commit -q -m x\n', (1, 0, 0, 0)),
        ("name-only test", 'git add -A\n[ -n "$(git diff --cached --name-only)" ] && git commit -m x\n', (0, 1, 0, 0)),
        ("diff-index", "git add -A\ngit diff-index --quiet --cached HEAD || git commit -m x\n", (0, 1, 0, 0)),
        ("a variable named as a stager", "stage() {\n  git add -A\n}\nstage=1\ngit commit -q -m x\n", (0, 0, 1, 0)),
        # TOOL-dSettledStage-4: a quoted substitution's `)` ends no argument list, every literal global
        # option before the verb is read, and the stager set closes over calls.
        ("a quoted substitution before --allow-empty", 'git add -A\ngit commit -q -m "$(date)" --allow-empty\n',
         (0, 0, 0, 1)),
        ("a quoted substitution before --cached",
         'git add -A\ngit diff "$(echo x)" --cached --quiet || git commit -m x\n', (0, 1, 0, 0)),
        ("-p", "git add -A\ngit -p commit -q -m x\n", (1, 0, 0, 0)),
        ("-P", "git add -A\ngit -P commit -q -m x\n", (1, 0, 0, 0)),
        ("--no-pager", "git add -A\ngit --no-pager commit -q -m x\n", (1, 0, 0, 0)),
        ("--git-dir=", "git --git-dir=.git add -A\ngit --git-dir=.git commit -q -m x\n", (1, 0, 0, 0)),
        ("--git-dir apart", "git add -A\ngit --git-dir .git commit -q -m x\n", (1, 0, 0, 0)),
        ("--work-tree apart", "git add -A\ngit --work-tree . commit -q -m x\n", (1, 0, 0, 0)),
        ("--namespace apart", "git add -A\ngit --namespace n commit -q -m x\n", (1, 0, 0, 0)),
        ("--config-env apart", "git add -A\ngit --config-env core.pager=HOME commit -q -m x\n", (1, 0, 0, 0)),
        ("a two-hop unchecked stager", "s1() { git add -A; }\ns2() { s1; }\ns2\ngit commit -q -m x\n", (1, 0, 0, 0)),
        ("a two-hop checked stager", "s1() {\n  git add -A\n  ! git diff --cached --quiet\n}\ns2() {\n  s1\n}\n"
                                     "if s2; then git commit -q -m x; fi\n", (0, 1, 0, 0)),
        ("a call cycle with no stage", "a() { b; }\nb() { a; }\na\ngit commit -q -m x\n", (0, 0, 1, 0)),
    ]
    for label, text, want in stage_cases:
        seen_stage = scan_stage_file(text)
        test(f"stage [{label}] unchecked, admitted, unpaired, empty-ok",
             tuple(len(seen_stage[key]) for key, _m, _l in STAGE_CLASSES), want, say=True)
    # THE BOUNDARY: every documented form lands in its class alone, `unread` when no commit is counted,
    # and its label sits in run_stage_scan's docstring and in the README's `--stage-commits` section,
    # each read with its whitespace squeezed. It grades that each label is NAMED and that its example
    # lands in its class; it does not grade that the prose around a label states that class.
    opens = next((i for i, line in enumerate(readme) if line.startswith("### `--stage-commits` ")), len(readme))
    closes = next((i for i in range(opens + 1, len(readme)) if readme[i].startswith("## ")), len(readme))
    section = " ".join(" ".join(readme[opens:closes]).split())
    docstring = " ".join((run_stage_scan.__doc__ or "").split())
    for label, example, want in STAGE_BOUNDARY:
        kinds = [key for key, sites in scan_stage_file(example + "\n").items() if sites]
        test(f"stage [boundary] {label}: its class, named in the docstring, named in the README",
             (kinds[0] if len(kinds) == 1 else "+".join(kinds) or "unread", label in docstring, label in section),
             (want, True, True), say=True)
    stage_problems = check_registry({("a.sh", "unchecked-stage"): 1}, {("gone.sh", "unchecked-stage"): 1},
                                    {("a.sh", "unchecked-stage"): STAGE_UNDECLARED.format(rel="a.sh", count=1)})
    test("stage [registry] an undeclared key and a stale row are two findings, the first in the mode's words",
         (len(stage_problems), stage_problems[0] == STAGE_UNDECLARED.format(rel="a.sh", count=1),
          "no longer finds" in stage_problems[1]), (2, True, True), say=True)

    # HOME-GRADED (TOOL-dHomeGraded-1 S2). Two files carrying the same fixed-name temp, one claimed by a
    # receipt `engine` row at gov's bytes: only the other is named. Then the claimed one is edited, and
    # both are: a receipt row excuses gov's bytes, never a file this tree changed.
    held = {name: os.environ.pop(name) for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE")
            if name in os.environ}
    try:
        with tempfile.TemporaryDirectory() as scratch:
            tree = pathlib.Path(scratch)
            site = b'printf x >"$dst.tmp"\nmv "$dst.tmp" "$dst"\n'
            (tree / "kit.sh").write_bytes(site)
            (tree / "own.sh").write_bytes(site)
            (tree / "reg.txt").write_text("", encoding="utf-8")
            for argv in (["git", "init", "-q", "."], ["git", "add", "-A"]):
                subprocess.run(argv, cwd=str(tree), capture_output=True, check=True)
            oid = subprocess.run(["git", "hash-object", "kit.sh"], cwd=str(tree), capture_output=True,
                                 text=True, encoding="utf-8", check=True).stdout.strip()
            (tree / ".governance").mkdir()
            (tree / ".governance" / "install.json").write_text(json.dumps({"files": [
                {"path": "kit.sh", "role": "engine", "oid": oid, "gov_oid": oid}]}), encoding="utf-8")
            homed = []
            for body in (site, site + b"# edited here\n"):
                (tree / "kit.sh").write_bytes(body)
                _HOME_TOLD.clear()
                said = io.StringIO()
                with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
                    code = run_temp_scan([str(tree / "reg.txt"), str(tree)])
                homed.append((code, "kit.sh:" in said.getvalue(), "own.sh:" in said.getvalue(),
                              "gov's own bytes" in said.getvalue()))
            test("home-graded: a receipt engine row at gov's bytes leaves its file out, the other named",
                 homed[0], (1, False, True, True), say=True)
            test("home-graded: the same file edited here is graded again",
                 homed[1], (1, True, True, False), say=True)
            # TOOL-aFlattenedSeed-2: under `--measure`, stdout is a seed's rows, so the note rides stderr.
            (tree / "kit.sh").write_bytes(site)
            _HOME_TOLD.clear()
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                run_shell_role_scan([str(tree)], True)
            test("home-graded: a --measure run's stdout holds rows only, the note on stderr",
                 (out.getvalue().splitlines(), "gov's own bytes" in err.getvalue()), (["own.sh\t2"], True), say=True)
            # DEFAULT REGISTRY (TOOL-dHomeGraded-1 S7): with no argument, a run from the root reads
            # `<MEMORY_ROOT>/project/temp-name-sites.txt` when it exists, and its row declares the site.
            (tree / ".governance" / "install.json").unlink()
            (tree / "kit.sh").unlink()
            (tree / ".memory-tree.conf").write_text("MEMORY_ROOT=records\n", encoding="utf-8")
            (tree / "records" / "project").mkdir(parents=True)
            (tree / "records" / "project" / "temp-name-sites.txt").write_text(
                "own.sh\tfixed-temp\t1\tabcdef12\tseeded\n", encoding="utf-8")
            subprocess.run(["git", "add", "-A"], cwd=str(tree), capture_output=True, check=True)
            here = os.getcwd()
            os.chdir(tree)
            try:
                said = io.StringIO()
                with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
                    code = run_temp_scan([])
            finally:
                os.chdir(here)
            test("default registry: no argument reads <MEMORY_ROOT>/project/temp-name-sites.txt and is green",
                 (code, "reads the default registry" in said.getvalue()), (0, True), say=True)
            # TOOL-aFlattenedSeed-3: `--shell-role` with an empty registry argument, an adopter's row, reads
            # its home under <MEMORY_ROOT>/project/ too, so a seeded ledger is graded rather than ignored.
            (tree / "records" / "project" / "shell-role.txt").write_text("own.sh\t2\tabcdef12\tseeded\n",
                                                                       encoding="utf-8")
            os.chdir(tree)
            try:
                said = io.StringIO()
                with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
                    code = run_shell_role_scan(["", "."], False)
            finally:
                os.chdir(here)
            test("default registry: --shell-role with no ledger reads <MEMORY_ROOT>/project/shell-role.txt",
                 (code, "reads the default registry" in said.getvalue()), (0, True), say=True)
    finally:
        os.environ.update(held)


    if n < FLOOR_ASSERTIONS:
        print(f"SELFTEST FAIL: {n} assertion(s) executed, under the floor of {FLOOR_ASSERTIONS} — an arm is stranded past an early exit, which is the one defect a printed count can see and a per-arm check cannot")
        ok = False
    print(f"PASS ({n} assertions)" if ok else f"sh-hygiene selftest: RED ({n} assertions)")
    return 0 if ok else 1


def main(argv: list[str]) -> int:
    if "--selftest" in argv:
        return run_selftest()
    if "--location-probes" in argv:
        return run_probe_scan([arg for arg in argv[1:] if arg != "--location-probes"])
    if "--spawn-idioms" in argv:
        return run_spawn_scan([arg for arg in argv[1:] if arg != "--spawn-idioms"])
    if "--temp-names" in argv:
        return run_temp_scan([arg for arg in argv[1:] if arg != "--temp-names"])
    measure = "--measure" in argv
    for flag, title, scan_file, shape, home in (
            ("--path-literals", "path literal", scan_path_literal_file, PATH_KEY_SHAPE, "path-literal-sites.txt"),
            ("--quoting", "quoting", scan_quoting_file, QUOTING_KEY_SHAPE, "quoting-sites.txt")):
        if flag in argv:
            return run_site_scan([a for a in argv[1:] if a not in (flag, "--measure")], measure, scan_file,
                                 shape, title, home)
    if "--shell-role" in argv:
        return run_shell_role_scan([a for a in argv[1:] if a not in ("--shell-role", "--measure")], measure)
    if "--stage-commits" in argv:
        return run_stage_scan([arg for arg in argv[1:] if arg != "--stage-commits"])
    args = argv[1:]
    root = pathlib.Path(args[1] if len(args) > 1 else ".").resolve()
    if not root.is_dir():
        print(f"sh-hygiene: not a directory: {root}", file=sys.stderr)
        return 2
    try:
        declared, malformed = resolve_declaration(args[0] if args else derive_default_registry(
            root, "substitution-fed-loops.txt"))
    except OSError as exc:
        print(f"sh-hygiene: {exc}", file=sys.stderr)
        return 2
    try:
        findings, scanned = scan_tree(root)
    except OSError as exc:
        print(f"sh-hygiene: {exc}", file=sys.stderr)
        return 2
    # AN EMPTY POPULATION IS A REFUSAL. A scan that graded nothing reports the same zero a clean
    # tree does, and the two are indistinguishable from outside.
    if scanned == 0:
        print("sh-hygiene: no tracked *.sh under the root, so this run graded NOTHING — that is a "
              "refusal and not a pass", file=sys.stderr)
        return 2
    print_populations(findings, scanned)
    problems = malformed + check_registry(build_measured(findings), declared)
    if not problems:
        # SITES, not ROWS, and the two are different numbers: a row keys on (file, delimiter)
        # and carries a COUNT, so one row can cover several sites. Printing the row count
        # beside a hit line that counts sites made one run report one population two ways.
        print(f"sh-hygiene: OK — {sum(declared.values())} declared site(s) in "
              f"{len(declared)} row(s), no undeclared loop fed by a command substitution")
        return 0
    print(f"sh-hygiene: {len(problems)} finding(s). A `while … done` fed by a heredoc or here-string "
          f"whose body holds a command substitution reads until EOF, and EOF can never arrive.")
    for problem in problems:
        print(f"  {problem}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
