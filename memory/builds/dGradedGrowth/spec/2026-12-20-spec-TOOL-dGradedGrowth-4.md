# TOOL-dGradedGrowth-4 — the fork scanner reads quoting across the whole source, so text bash never runs is no site, and the spawn-idiom registry shrinks to what it then counts

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 4ee3c011 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dGradedGrowth-17-seen-red.md](../build/2026-12-20-build-TOOL-dGradedGrowth-17-seen-red.md) | log | TOOL-dGradedGrowth-17 TOOL-dGradedGrowth-10 |
| [2026-12-20-build-TOOL-dGradedGrowth-4-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dGradedGrowth-4-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dGradedGrowth-4-deviation-1.md](../build/2026-12-20-build-TOOL-dGradedGrowth-4-deviation-1.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-4-deviation-2.md](../build/2026-12-20-build-TOOL-dGradedGrowth-4-deviation-2.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-4-widen-reason-correction.md](../build/2026-12-20-build-TOOL-dGradedGrowth-4-widen-reason-correction.md) | log | TOOL-dFreeFlow-14 |
| [2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md](../build/2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-5 TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-17 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-brief.md) | research | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-prompt-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-prompt-writer.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-spec-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-spec-writer.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-fold.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-fold.md) | research | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-spec-brief.md) | research | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-5 |
| [2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1.md](../reviews/2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1.md) | diff-review | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-5 |

<!-- /gen:spec-records -->

## 1. Goal

`scan_spawn_file` in `tools/gate-lint/sh_hygiene.py` counts every `$(` on a line's code half and never
asks whether the shell would expand it. A `$(name …)` inside a single-quoted sed pattern became a site
in each of eighteen places once a suite sourced the library that defines `name`, and dFreeFlow's widen
record 8 gave a false reason for the growth. This unit makes the scanner read quoting, lowers every
registry row to what it then counts, and puts the true reason on record. It closes L3 of the review
record `2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2`.

## 2. Scope (IN)

L3 holds at BASE; §4 "What holds at BASE" gives the evidence.

- **S1** — `derive_literal_map(text)` in `tools/gate-lint/sh_hygiene.py` reads one shell source from its
  first character to its last and says which offsets are text the shell expands nothing in. Observed by
  AC1, AC2 and AC3.
- **S2** — `scan_spawn_file` grades a `$(` at a literal offset as a near miss of its class and never as
  a site, for the BANNED classes and the registry classes alike. A `$(` inside double quotes stays a
  site, an apostrophe before it or not. Observed by AC1 and AC2.
- **S3** — The same function reads `var-pipe` through the same map, where a pipe inside quoted text or a
  heredoc's body is a near miss. Observed by AC1 and AC5.
- **S4** — A source whose quoting does not close at its end is graded as today, every `$(` counted, and
  the run names the file. So a reading that loses its place can never hide a fork. Observed by AC3.
- **S5** — Every row of `memory/project/spawn-idiom-sites.txt` whose count falls is lowered to the new
  count, keeping its SHA and its disposition, and a row whose count reaches zero leaves the list. No row
  rises. Observed by AC4 and AC5.
- **S6** — A new record under this build's `build/` states the true reason for the
  `tools/unattended/check-unattended.test.sh` row of dFreeFlow's widen record 8, naming that record and
  serving both units. The old record is not edited. Observed by AC6.
- **S7** — The selftest gains twelve cases, and `FLOOR_ASSERTIONS` rises by twelve with a comment line
  naming this unit. NOT OBSERVED by a criterion as a suite: the main loop observes the cases red and
  then green at the close. AC1 to AC3 call the same function on the same texts.
- **S8** — The docs: the `--spawn-idioms` section of `tools/gate-lint/README.md` and the boundary text
  in the docstring of `run_spawn_scan`. No page under `help/` describes this scan: `git grep -ln
  'spawn-idioms' -- help` prints nothing, and `help/pass-legs.md` names the leg only. Observed by AC7.

## 3. Non-goals (OUT)

- No edit of any suite the scan reads, `tools/unattended/check-unattended.test.sh` above all.
  Re-spelling its source line would hide one library from the scanner and leave the flaw.
- No conversion of a test suite's real fork sites.
- No change to `build_blanked`, which its per-line callers keep, or to the loop, probe, path and quoting
  scans. §4 says what each of them does with quoted text.
- `tools/gate-lint/kit.toml` belongs to another build, and nothing here needs it.

### Edges

none

## 4. Design

### What holds at BASE

`check-unattended.test.sh` holds one `pure-fn-subst` site and the registry pins nineteen. The other
eighteen are `$(declared_list …)`, `$(declared_scalar …)` and `$(fact …)` inside single-quoted sed
patterns. Arm code added by dFreeFlow sources `unattended.sh`, which is what taught the scanner those
names. The review's re-run says the same.

### Why the one-line blanker does not serve

The brief names `build_blanked(code, keep_substitutions=True)` as the seam. It reads one line and starts
each line unquoted. Run over the tree as `scan_spawn_file`'s filter, it was wrong both ways:

- It hid seven real forks and pipes (PINNED, 2026-12-20) on lines that begin by closing a quote an
  earlier line opened, such as the argument after a many-line awk program. Five of the seven are in
  product scripts: `adopt-memory-tree.sh`, `run-gates.sh` and `check-unattended.sh`.
- It kept five texts that never run (PINNED, 2026-12-20), in the middle of many-line single-quoted
  programs.

Hiding a real fork is the wrong direction for this gate, so quoting is carried across lines.

### The map

```python
def derive_literal_map(text: str) -> tuple[bytearray, bool]:
    """One mark per character: 0 code the shell runs, 1 text it expands nothing in, 2 text it expands a `$(` in
    but reads no command from; and whether every quote, substitution and heredoc closed by the end."""
```

A stack holds the open contexts: code, double quotes, `${…}`, `$(…)`, `$((…))`, a backtick substitution
and a `((…))` command. Its rules are bash's:

- Single quotes and `$'…'` are literal to their close, the second honouring a backslash. Inside a `${…}`
  that is itself in double quotes, the operator decides what a single quote is. After a default operator
  such as `:-` it is an ordinary character, so `"${x:-'$(f)'}"` runs `f`. After a pattern operator, which
  is `#`, `%`, `/`, `^` or `,`, it quotes, so `"${y#'$(f)'}"` never runs `f`.
- A `$(…)` inside double quotes opens code with its own quoting, and so does a backtick substitution.
- A `((…))` command opens no heredoc at `<<`, which is a shift there.
- A backslash makes the next character literal outside single quotes.
- A comment opens as `extract_code` already decides. The `)` that ends a `case` pattern closes no
  substitution.
- A heredoc's body is literal where its delimiter is quoted. Where it is not, the body is mark 2,
  apostrophes mean nothing in it, and a `$(…)` in it is code.

`scan_spawn_file` adds the line's start to a match's offset and reads the map. A `$(` counts unless its
mark is 1. A `var-pipe` counts only at mark 0, since a pipe in quoted text or a heredoc is no pipe. A
filtered site is still appended, with its flag false, so each class's near-miss count in the run's
output shows it.

Offsets hold because `read_code_lines` splits on newline alone and returns each code half as a prefix of
its line.

Where the second value is false, the source is graded as today, and the run prints one line,
`sh-hygiene: quoting not read to the end of <path>: every $( in it is counted`. That line is no finding.
Over this tree a prototype closed all 200 shell sources (PINNED, 2026-12-20). The selftest's one-line
cases that open a heredoc inside quotes end open and keep today's answer through this rule: all
34 rows of `spawn_cases` held on the prototype (PINNED, 2026-12-20).

The walk must not visit every character in Python. A prototype that did added
19.3 s over the tree (PINNED, 2026-12-20). One `re` over the characters that can change the context, which are the quotes,
the backslash, `$`, `#`, `<`, the brackets and newline, finds them all in 0.2 s (PINNED, 2026-12-20),
and a literal run is skipped with one search for its close.

### What moves in the registry

Measured with the prototype over the tree at BASE. Every other row is unchanged and none rises.

| Row | Class | Count now | After |
|---|---|---|---|
| `.githooks/straggler-guard.test.sh` | `cat-file` | 3 | leaves the list |
| `tools/check-agent-cap-restatement.test.sh` | `var-pipe` | 11 | leaves the list |
| `tools/lib/lib-selftest.test.sh` | `cat-file` | 36 | 33 |
| `tools/lib/resolve-python.test.sh` | `path-subst` | 5 | 4 |
| `tools/run-gates/run-gates.evidence.test.sh` | `cat-file` | 15 | 13 |
| `tools/run-gates/run-gates.test.sh` | `cat-file` | 27 | 18 |
| `tools/run-gates/run-gates.test.sh` | `path-subst` | 12 | 8 |
| `tools/run-gates/run-selftests.test.sh` | `cat-file` | 1 | leaves the list |
| `tools/run-gates/run-selftests.test.sh` | `printf-subst` | 3 | 2 |
| `tools/unattended/check-unattended.test.sh` | `pure-fn-subst` | 19 | 1 |

The counts are PINNED, 2026-12-20. The builder takes the new ones from its own scan, since another
landing may move a suite first. The four BANNED classes count no site before or after. A lowered row
keeps its SHA and its disposition, because `ratchet (seed laundering)` reds a row whose disposition is
rewritten.

The eleven pipes of `check-agent-cap-restatement.test.sh` sit in strings its `ck` helper hands to
`eval`, so they do run. The scan already lists `eval` among what it never sees, and a literal `$(` under
`eval` was counted only by accident. The docstring says so in one sentence.

### The other scans in the file

| Scan | Reads quoted text as | Changed |
|---|---|---|
| the loop feeds, the default mode | code; blanking literal text moved no finding of a gated class over this tree, and six of an ungated count (PINNED, 2026-12-20) | no |
| `check_pure_body` | code, so a quoted `$(` makes a function impure: a miss, never a false red | no |
| `awk-listing`, `--temp-names`, `--stage-commits` | blanked, through `build_blanked`, one line at a time | no |
| `--path-literals`, the probe scan | code; eighteen quoted path literals are fixture data (PINNED, 2026-12-20), and that scan grades the spelling itself | no |

### The widen record

`memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-14-widen-8.md` says the new arms "fork
per their existing helpers' idiom" at all three of its keys. That is false for the second. dFreeFlow is
landed and its records are frozen. The tree's in-place edits of a widen record's reason were all made
inside a build that had not landed yet, so they are no precedent here (F1).

The new record is `2026-12-20-build-TOOL-dGradedGrowth-4-widen-reason-correction.md`, with `**Serves:**
log TOOL-dGradedGrowth-4 TOOL-dFreeFlow-14`. It names the old record by its file stem and the key, and
states that the sites added there, nineteen when it was written and eighteen at BASE, were quoted text
the scanner misread once the suite sourced `unattended.sh`, that none of them forks, and that the
follow-up the old reason hands them to has nothing to convert there. It says the other two keys' reason
stands. Because it serves TOOL-dFreeFlow-14, the generated records table of that spec lists it, so a
reader of the old record's unit finds it.

### What this does not check

- Code built as text and run by `eval` or `bash -c`.
- A fork spelled with backticks. The map reads a backtick substitution for its quoting alone, and no spawn
  class counts one as a site.
- How a quoted text closes when the file is not valid shell. S4 covers it by counting.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `derive_literal_map` | Python function | `lexicon naming predicates` |

`python tools/lexicon/lexicon.py --suggest derive_literal_map --as py.function` printed `OK`.

### Migration

The scan holds the registry to equality, so an adopter that keeps its own spawn-idiom registry reds once
at its next update for each row the map lowers. Each line names the adopter's own row and the count the
scan measures, and never a vendored file. The adopter lowers the count, which is the registry's normal
edit. No undeclared site can appear, because the map only takes sites away. The README's
`--spawn-idioms` section says so.

### Files touched (estimate)

- `tools/gate-lint/sh_hygiene.py`
- `tools/gate-lint/README.md`
- `memory/project/spawn-idiom-sites.txt`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-4-widen-reason-correction.md`

### Alternatives rejected

- `build_blanked` per line, measured above.
- Carrying `build_blanked`'s quote from line to line. It knows no heredoc and no nested quoting, and one
  apostrophe in a heredoc's body would invert every line below it.
- A shell parser from outside. The kit installs with bash and Python alone.
- A red for a source that does not close. The file is bash's to judge, and the count is still complete.

## 5. Production-readiness checklist

- **security** — No new write path. The scan reads tracked shell sources as data and runs none.
- **perf / scale** — One pass over each source, by jumps. The leg's ceiling is 300 seconds (PINNED, read
  from `tools/gate-legs.json` 2026-12-20).
- **error / empty / loading states** — A source that does not close is graded as today and named. An
  empty source maps to nothing.
- **observability** — The near-miss count of each class rises by what the map took away. One line names
  each source not read to the end.
- **risks** — A wrong reading would hide a fork. Three things bound it: the fallback of S4, the twelve
  cases, and AC5's comparison of every site the map removes against its line.
- **testing** — Twelve selftest cases, seven red on main's code as it stands.
- **migration** — Registry rows fall; none rises. An adopter's own registry owes the same edit at its
  update.
- **user docs** — `tools/gate-lint/README.md`; no `help/` page covers the scan (S8).

## 6. Acceptance criteria

`Q` is a `python -B -c` that puts `tools/gate-lint` on `sys.path`, imports `sh_hygiene`, and prints the
site flags `scan_spawn_file` returns for a text. Each text defines `pure`, a function of builtins alone,
before the line it probes.

- **AC1** — When `python -B -c` prints the flags for `x='$(pure a)'`, for `x="\$(pure a)"`, for a
  `$(pure a)` on the second line of a single-quoted text, for `x=$'it\'s $(pure a)'`, for `echo '$(date
  +%s)'` and for a single-quoted text holding a pipe from a variable, each prints one `False`.
  Red when: quoting is unread, as on main's code, which prints `True` for all six.
- **AC2** — When `python -B -c` prints the flags for `x="it's $(pure a)"`, for `x="${y:-'$(pure a)'}"`,
  for a `$(pure a)` after a many-line single-quoted program closes on the same line, and for one in an
  unquoted heredoc's body after an apostrophe, each prints one `True`.
  Red when: the one-line blanker is the filter, which prints `False` for the third.
- **AC3** — When `python -B -c` prints the flags for `x='$(pure a)`, whose quote never closes, it prints
  `True`, and `sh_hygiene.derive_literal_map` of that text returns `False` as its second value.
  Red when: an unclosed quote hides every `$(` below it.
- **AC4** — When `python -B -c` runs `scan_spawn_tree` over this tree with the leg's pathspecs and
  compares `build_spawn_measured` with the rows of `memory/project/spawn-idiom-sites.txt`, the two are
  equal key by key, and the `pure-fn-subst` row of the unattended kit's check suite reads 1.
  Red when: a row is left above its measure, or the map is not applied.
  figure: each count is DERIVED by the scan at observation.
- **AC5** — When `python -B -c` prints every site of BASE's scan that the new scan no longer counts,
  with its line, each line read shows the `$(` or the pipe inside single quotes, after a backslash, or
  in quoted text; and `git diff` of the registry shows no count above the one it replaces.
  Red when: the map removes a site whose `$(` the shell expands, such as one after a closing quote.
- **AC6** — When `git diff --stat 4ee3c011 --
  memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-14-widen-8.md` runs, it prints nothing;
  and `git grep -ln 'TOOL-dFreeFlow-14-widen-8' -- memory/builds/dGradedGrowth/build` prints the
  correction record.
  Red when: the landed record is edited, or no record names it.
- **AC7** — When `git grep -n 'single quotes' -- tools/gate-lint/README.md` runs, the `--spawn-idioms`
  section says a `$(` in single quotes is a near miss, that one in double quotes is a site, what happens
  to a source whose quoting does not close, and that an update may ask for lower counts; and the
  docstring of `run_spawn_scan` lists code under `eval` as unseen.
  Red when: the page leaves a reader to think every `$(` counts.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `shell hygiene (a fork spent on builtin work)` · `shell-hygiene selftest` · `ratchet (never gains)` · `ratchet (both ways)` · `ratchet (seed laundering)` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

The self-test legs run outside any pass. Every case goes through `scan_spawn_file` except the last,
which reads what the run prints.

New arm: tools/gate-lint/sh_hygiene.py · covers AC1 · six near-miss cases: single quotes, an escaped `$(`, the middle of a many-line text, `$'…'` with an escaped quote, a BANNED `date`, a piped variable; each red on main's code as it stands · FLOOR_ASSERTIONS +6
New arm: tools/gate-lint/sh_hygiene.py · covers AC2 · four site cases: after an apostrophe in double quotes, in a quoted `${…}` default, after a many-line program closes, in an unquoted heredoc; green on main, each red with its own rule taken out of the map: the quote state inside double quotes, the `${…}` rule, the carry across lines, the heredoc's body · FLOOR_ASSERTIONS +4
New arm: tools/gate-lint/sh_hygiene.py · covers AC3 · an unclosed quote still counts; green on main, red with the fallback removed · FLOOR_ASSERTIONS +1
New arm: tools/gate-lint/sh_hygiene.py · covers none · the run names a source whose quoting does not close; red on main's code as it stands · FLOOR_ASSERTIONS +1

## 8. Open questions

- **F1 — Is dFreeFlow's widen record 8 corrected in place, or by a new record that names it?**
  - (a) A new record serving both units. The landed text stays what was landed, and the old unit's
    generated table points at the correction.
  - (b) An edit of the old record's reason. A reader of that file alone sees the truth, and a landed
    build's record changes after its review, which the tree allows nowhere.

  Recommendation: (a).
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

- **F2 — Does `var-pipe` read the map too, or only the `$(` classes the review names?**
  - (a) Both. They are two lines of one function with one flaw, and the registry then counts one kind of
    thing.
  - (b) Only `$(`. Fewer rows move, and a pipe in a quoted string stays pinned as a fork.

  Recommendation: (a).
  RESOLVED (agent, 2026-12-20, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft from `2026-12-20-prompt-TOOL-dGradedGrowth-1-spec-brief`, unit 4.
- rev-2 · 2026-12-20 · §4 The map, What this does not check · folds
  `2026-12-20-build-TOOL-dGradedGrowth-4-deviation-1` (additive): a single quote inside a double-quoted
  `${…}` quotes after a pattern operator and is ordinary after a default one. Folds
  `2026-12-20-build-TOOL-dGradedGrowth-4-deviation-2` (additive): the stack also holds a backtick
  substitution and a `((…))` command. No criterion's observation moves.

## 10. Reuse audit

This unit extends `tools/gate-lint/sh_hygiene.py#scan_spawn_file`, its near-miss flag, and the registry
compare of `tools/gate-lint/sh_hygiene.py#check_registry`, which already names a row above its measure.
For quoting carried across lines no existing seam fits: `tools/gate-lint/sh_hygiene.py#build_blanked`,
the candidate the brief names, reads one line and says so in its docstring, and the measurement in §4
shows what that costs. `extract_code` and `read_substitution` read one line too. No reuse scout has run
for this unit; the build's brief places that record at the close.

Recall terms used: `growth rule role-body budgets.enforce compare base install receipt adopter kit-owned
positional handed spawn idiom`. The query returned TOOL-aSparedSpawn-8, which built the scan,
TOOL-dEarlyRed-1, which put it among the pass legs, and TOOL-aNamedWedge-1, which added the awk class.
The open ask TOOL-aSmoothedDispatch-19, over another scan of the same file, is left open.
