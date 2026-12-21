# TOOL-dLeanLanding-1 — the close looks every held-suite ask up in one read of the backlog listing

**Status:** CLOSED · rev-2 · 2026-12-21 · node d · Tier-2 · base 8350e9ec · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLeanLanding-1-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLeanLanding-1-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dLeanLanding-1-deviation-1.md](../build/2026-12-20-build-TOOL-dLeanLanding-1-deviation-1.md) | deviation | — |
| [2026-12-20-build-TOOL-dLeanLanding-1-widen-1.md](../build/2026-12-20-build-TOOL-dLeanLanding-1-widen-1.md) | widen | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-flake-1.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-flake-1.md) | flake | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-flake-2.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-flake-2.md) | flake | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-1.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-2.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-3.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-3.md) | leg-tail | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-4.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-4.md) | leg-tail | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-5.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-leg-tail-5.md) | leg-tail | — |
| [2026-12-21-build-TOOL-dLeanLanding-1-runlog-68acad84.md](../build/2026-12-21-build-TOOL-dLeanLanding-1-runlog-68acad84.md) | log | TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 TOOL-dLeanLanding-5 |
| [2026-12-20-prompt-TOOL-dLeanLanding-1-request.md](../prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-request.md) | research | TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 |
| [2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md) | research | TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 |
| [2026-12-21-prompt-TOOL-dLeanLanding-1-fold-spec-writer.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-1-fold-spec-writer.md) | log | — |
| [2026-12-21-prompt-TOOL-dLeanLanding-1-fold.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-1-fold.md) | research | — |
| [2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md](../reviews/2026-12-21-review-TOOL-dLeanLanding-1-diff-review-round1.md) | diff-review | TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 TOOL-dLeanLanding-4 |

<!-- /gen:spec-records -->

## 1. Goal

The close reads the ask generator's live listing once, and scans the tracked backlogs once, and
looks every candidate ask up in those two reads before it files or reuses one. Today it starts the
generator once per candidate and runs one `awk` per backlog per suite, which costs about 13 minutes
a close to learn that 65 red held suites are already filed (DERIVED, the design record
`2026-12-20-build-TOOL-aDietedBar-2-landing-cost-design`, section 5 U1).

## 2. Scope (IN)

- **S1** — A lazy read of the live listing, `$ASKS_CMD --tsv` with no other argument, held in the
  driver's shell and emptied by every write to a backlog file. Observed by AC1, AC2 and AC3.
- **S2** — One candidate scan over every tracked backlog file, one `awk` process, held and emptied
  with the listing. The `<form> <leg> <first word of the text> ` prefix match is unchanged.
  Observed by AC1 and AC2.
- **S3** — One reader for every reuse loop: `write_leg_ask`, which serves the held-suite, flaky-leg,
  contended-red, pin and deviation asks, and `write_inherited_asks`. Neither calls `read_ask_back`
  for a candidate any more. Observed by AC5 and AC6.
- **S4** — A listing that does not read is one named line, and each candidate is then read back alone
  exactly as today, so an unreadable listing never files a duplicate. Observed by AC4.
- **S5** — The 4-field projection that `read_ask_back` parses is one function both readers call.
  Observed by AC7.
- **S6** — `ASKS_CMD` blank keeps today's dark path: no listing read, the same printed rows. Observed
  by AC8.
- **S7** — The kit README, `tools/unattended/STOPS.template.md` with its render, and
  `help/deviation-close.md` say the close reads the listing once and name the failure line. Observed
  by AC9.

## 3. Non-goals (OUT)

- No change to the ask generator. Another session is making its render incremental; this unit reads
  its existing `--tsv` projection only.
- No change to a write's own read-back: `write_ask_rows` still calls `read_ask_back` with `--ready`
  for the id it wrote, and rolls back as today.
- No change to `write_inherited_asks`'s candidate `grep` over its own build's backlog. Only the
  read-back of each candidate moves to the listing.
- No read kept across two closes, and no file written to hold the listing.
- No edit under `tools/roles/`, `tools/playbook/` or `tools/gate-lint/`. This unit needs none.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

- **hands-off** external — U5 to U7 of the design record, which the owner has not ruled on.
- **consumes-from** external — the generator's eleven-field `--tsv` projection, which
  `tools/memory-tree/gen_build_index.py#render_grade_tsv` prints and this unit does not change.

## 4. Design

### Where the code was read

Every citation was read at BASE `8350e9ec`.

| Fact | Where |
|---|---|
| One `write_leg_ask` call per red held suite, after the reader's rows are checked | `tools/unattended/unattended.sh#write_held_asks` |
| The reuse scan: one `awk` per tracked `BACKLOG.md`, then `read_ask_back` per candidate, first success wins | `tools/unattended/unattended.sh#write_leg_ask` |
| The read-back: `$ASKS_CMD --tsv --ready <id> --target <slug>`, fields 2, 3, 5 and 6 compared | `tools/unattended/unattended.sh#read_ask_back` |
| A write is read back and rolled back when it does not read | `tools/unattended/unattended.sh#write_ask_rows` |
| The inherited reuse loop calls `read_ask_back` per candidate of its own `grep` | `tools/unattended/unattended.sh#write_inherited_asks` |
| Every BACKLOG.md row this driver writes goes through one writer | `tools/unattended/unattended.sh#write_backlog_rows` |
| A closing row is written through that writer | `tools/unattended/unattended.sh#write_ask_closing` |
| The other callers of the leg-ask factory | `tools/unattended/unattended.sh#run_verdict_route`, `#write_deviation_asks`, `#write_pin_ask`, and the flaky-leg site in `#dod_met` |
| The order at the close: held asks, releases, pin, then on a red bar the route, the flakes and the inherited asks | `tools/unattended/unattended.sh#dod_met` |
| The projection's head, width and examined line | `tools/unattended/unattended.sh#ASK_TSV_FIELDS`, `tools/memory-tree/gen_build_index.py#ASK_TSV_COUNT` |
| `--tsv` with no `--ready` lists every non-terminal ask and grades each alone | `tools/memory-tree/gen_build_index.py#cmd_ready` |
| A row's status, home and severity depend on the id alone, never on `--target` or the mandate | `tools/memory-tree/gen_build_index.py#build_grade_row` |
| The empty-stream verdict a caller quotes | `tools/unattended/unattended.sh#derive_stream_verdict` |

### The two reads (S1, S2)

Four globals, initialised empty at file scope beside `ASK_TSV_EXAMINED`:

| Name | Holds |
|---|---|
| `AL_STATE` | `unread`, `read` or `failed` |
| `AL_ROWS` | the listing, one `id<TAB>status<TAB>home<TAB>sev` row per line, newline-framed |
| `AL_WHY` | why the last load failed |
| `AF_ROWS` | an indexed array, one `file<TAB>id<TAB>summary` entry per filed row, in scan order |

`load_ask_listing` runs `run_bounded $ASKS_CMD --tsv`, passes its stdout to `parse_ask_rows`, and sets
`AL_STATE=read` only when four things hold. The stream is not empty. The exit is 0. No line is `BAD`.
Exactly one `examined` line is present and its count equals the number of rows. Otherwise it sets
`AL_STATE=failed` and `AL_WHY` to one of four texts:

| Case | `AL_WHY` |
|---|---|
| empty stdout | `derive_stream_verdict`'s sentence, as `read_ask_back` quotes it today |
| non-zero exit | `the declared ask generator exited <rc> after <t>s` |
| a `BAD` line | `the listing holds a line that is not the <n>-field ask projection: <line>` |
| no examined line, or a count that differs | `the listing's examined line does not count its <n> row(s)` |

`scan_filed_asks` lists `GIT ls-files -- ":(glob)$M/builds/*/BACKLOG.md"` and passes the list on
stdin to ONE `awk`, which opens each file in turn with `getline` and closes it. For each line matching
today's `idre`, `^- $UNIT_ID_ERE · filed [^ ]+ · `, it prints the file, `$2` and the line with that
prefix cut, as `write_leg_ask`'s `awk` cuts it. A listed file that does not open is skipped, as the
`[ -f "$f" ] || continue` test skips it today. The file list travels on stdin, so no argument list
grows with the tree.

Both reads are LAZY. Neither runs until a lookup has a candidate to look up, so a close whose suites
have no filed candidate starts the generator no more often than today.

### When the reads are dropped, and why no later lookup reads a stale answer

`remove_ask_listing` sets `AL_STATE=unread` and empties `AL_ROWS`, `AL_WHY` and `AF_ROWS`.
`write_backlog_rows` calls it FIRST, before it writes. That writer is the only path by which this
driver changes a `BACKLOG.md`: `write_ask_rows` and `write_ask_closing` both call it, and a
rollback in `write_ask_rows` only puts back bytes that a call to it changed. So from the first byte
any filing, closing or rollback writes, no read is held, and the next lookup loads both reads again
from the tree as it then stands.

The proof is AC2 and AC3. In AC2 one suite is red on two rows: the first files a new ask, and the
second must reuse it, which needs the new row in the scan and the new id OPEN in the listing. In AC3
an ask that a lookup has read OPEN is then closed, and a later lookup must not reuse it. A read kept
past either write answers both wrongly.

The reads live in the driver's shell. Every caller at BASE calls a filer as a bare statement, a
`while` over a redirect, or a here-string loop, never in `$(...)` or a pipeline. A filer run in a
subshell would drop only its own copy, so that shape is named as a limit below.

### The one reader (S3)

`check_ask_listed <id> <home> <SEV>` returns 0 when the listing holds the row
`<id><TAB>OPEN<TAB><home><TAB><SEV>`, and 1 otherwise. It loads the listing when `AL_STATE` is
`unread`. When the state is `failed` it calls `read_ask_back "$id" "$home" "$SEV"`, today's call. The
match is a bash `case` over the newline-framed `AL_ROWS`, so no process starts per lookup.

Every row the listing holds for one id carries the same bytes, because `build_grade_row` derives them
from the id alone. An id filed twice is therefore listed twice, identically, and the one match is
today's one-row answer.

`write_leg_ask` keeps its shape. Its per-file loop becomes one loop over `AF_ROWS`, loaded by
`scan_filed_asks` when empty, keeping the entries whose summary opens with today's key
`"$form $leg ${text%% *} "`. The test is `[[ $summary == "$key"* ]]`, the same prefix the `substr`
compare reads. For each kept entry, in order, `check_ask_listed "$id" "$home" "$sev"` decides, `home`
taken from the entry's file as today. The first success prints today's line unchanged:
`<prefix>: ask <id> already OPEN <SEV> for <form tail> <leg> in <file> · reused`.

`write_inherited_asks` calls `check_ask_listed "$cand" "$slug" "$sev"` where it calls `read_ask_back`
today. Its `grep` and its reused line are unchanged.

### The failure line (S4)

On the lookup that sets `AL_STATE=failed`, the driver prints one line:

```text
<prefix>: the declared ask generator's listing did not read, so each candidate is read back alone, as before: <AL_WHY>
```

`<prefix>` is `${ASK_SAY:-gates-green}`, as every other line of these filers. The state stays
`failed` until a write drops it, so a close prints the line at most once more than it files asks.
This is the one line any caller prints that it did not print at BASE. Every filed, reused, refused
and dark line keeps its bytes and its place.

The fallback is the safe answer because today's per-candidate read is exactly what runs. Filing
without a lookup would file up to 65 duplicates, and refusing to file would drop asks a working
`--ready` read would have filed (DERIVED, the design record's count of red held suites).

### The shared projection (S5)

`parse_ask_rows` reads a stream on stdin and prints `id<TAB>status<TAB>home<TAB>sev` for each line
whose first field is `ASK_TSV_HEAD` and which has `ASK_TSV_FIELDS` fields, `EX<TAB><n>` for an
`examined` line, and `BAD<TAB><line>` for any other non-empty line. It is today's `read_ask_back`
`awk` with the `examined` line carried out as `run_ask_witness` carries it. `read_ask_back` calls it
and drops the `EX` line, so its answers do not change. `run_ask_witness` keeps its own
eight-field projection, which reads other columns and stops at the first bad line.

### What changes for an id `--ready` refuses

`--ready` refuses an id whose family `.memory-tree.conf` does not declare, so today such a candidate
is never reused. The listing lists it, so it would be reused. No tracked backlog files such an id at
BASE (PINNED, a grep of every `- <id> · filed` row of the tracked backlogs at 8350e9ec).

### What it does not check

- A backlog another process edits during the close. Today's per-call reads narrow that window; the
  held reads widen it to the time between two writes of this driver.
- A filer called in a subshell. Its write would leave the parent's reads standing. No caller does
  this at BASE, and AC5's grep finds every caller.
- Whether the listing is complete beyond its own `examined` count.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `load_ask_listing` | shell function | the lexicon's `sh.function` cell, verb `load` |
| `scan_filed_asks` | shell function | the lexicon's `sh.function` cell, verb `scan` |
| `check_ask_listed` | shell function | the lexicon's `sh.function` cell, verb `check` |
| `remove_ask_listing` | shell function | the lexicon's `sh.function` cell, verb `remove` |
| `parse_ask_rows` | shell function | the lexicon's `sh.function` cell, verb `parse` |
| `AL_STATE`, `AL_ROWS`, `AL_WHY`, `AF_ROWS` | driver globals | none |

### Shared files with the other unit of order 1

`TOOL-dLeanLanding-2` regenerates `memory/map/generated/symbols.json` too, for its new Python
function. Both units write that one generated file, so the main loop sequences the two renders.

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/README.md`
- `tools/unattended/STOPS.template.md`
- `memory/guides/UNATTENDED-STOPS.md`
- `help/deviation-close.md`
- `memory/map/generated/symbols.json`, rendered by the codebase-map kit's generator with `--write`
- `memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-1-1-acceptance-ledger.md`

### Alternatives rejected

- **Keep the reads and add each filed row to them in memory.** The read-back already proves the row
  OPEN, so this saves one generator start per filing. It misses a closing, which `write_ask_closing`
  writes, and any change the render of the views makes. Dropping on every write is one call in one
  writer and needs no second model of the backlog.
- **One read per caller call, not per close.** `write_held_asks` would read once, but the flaky-leg,
  contended, pin and deviation asks would each pay a start of their own. It saves less and keeps two
  lifetimes to reason about.
- **Refuse to file when the listing does not read.** A broken listing beside a working `--ready` read
  would drop asks today's close files.
- **Extend `run_ask_witness`.** It always passes `--ready` and `--target`, drops the home column,
  and refuses on its first bad line for a mandate. Its contract is the mandate's, not the close's.

## 5. Production-readiness checklist

- **security** — No new input reaches a tracked file. The listing's fields are compared, never
  written. The candidate scan reads the same files with the same pattern as today.
- **perf / scale** — One generator start per close where no ask is filed, about 10 s (DERIVED,
  the brief's timing at BASE), and one more start per filed ask. One `git ls-files` and one `awk`
  per load, against one `awk` per backlog per suite today.
- **error / empty / loading states** — An empty, refused, malformed or miscounted listing is the
  failure line and today's per-candidate reads. An empty listing with `examined 0` is a read with no
  rows.
- **observability** — The failure line names why. No new line prints on the healthy path.
- **risks** — A read kept past a write would reuse a closed ask or file a duplicate. The drop sits in
  the one writer, and AC2 and AC3 red on its removal.
- **testing** — The new arm in section 7, and the probe in section 6, which runs the BASE driver and
  this one over one fixture.
- **migration** — None. No conf key, no record shape and no output line changes on the healthy path.
- **user docs** — The kit README, the stops guide and `help/deviation-close.md` (S7).

## 6. Acceptance criteria

The commands run from the worktree root, with these names set:

```bash
W=$(pwd)
SCRATCH=<the run's scratch directory, outside the repository>
F=<a short path under %TEMP%, such as %TEMP%/ll1>
git show 8350e9ec:tools/unattended/unattended.sh > "$SCRATCH/base-driver.sh"
```

**The fake generator** `$SCRATCH/fake-asks.sh` appends one line to `$SCRATCH/starts` on every start.
It reads every `memory/builds/*/BACKLOG.md` under its working directory. A `- <id> · filed` row
makes `<id>` known, homed at its folder. Its severity is the third field of its `- SEV · <id> ·` row,
and its status is CLOSED where a `- CLOSED · <id> ·` row exists and OPEN otherwise. With
`--ready <id>` it prints that id's row; with no `--ready` it prints every row that is not CLOSED.
Then it prints `examined<TAB><n>`. A row is `ask`, id, status, `-`, home, severity, `no`, and four
`-`, TAB-joined. `FAKE_LISTING=fail` makes the no-`--ready` form exit 3 having printed nothing,
`FAKE_LISTING=bad` makes it print one ten-field row, and the `--ready` form is unchanged by either.

**The probe** `$SCRATCH/u1-probe.sh <driver file> <filer call>` sources
`tools/unattended/lib-unattended.sh`, slices every function the filer reaches out of the driver file
as `tools/unattended/unattended.test.sh#slice_fn` does, including the five new ones where the file
defines them, and doubles the neighbours the h9 arm doubles: `resolve_kit_dir`, `read_roster_family`
reading `ARCH`, `read_leg_argv`, and `write_ask_views` printing one line. Its `derive_ask_seq` is
FF3's, one past the count of the build's filed rows. It sets `M=memory`,
`ASKS_CMD="bash $SCRATCH/fake-asks.sh"` and `CONF=.unattended.conf`, runs the call in `$F`, and
prints its output.

**Fixture F** is a repository at `$F`: `memory/builds/tRun/README.md` as the h9 arm writes it,
`.unattended.conf` holding `HELD_CI_WORKFLOW="remote-ci.yml"`, and the build tOld's backlog, a
`BACKLOG.md` under `$F/memory/builds/tOld`, filing five asks, each with a SEV row. Each summary
reads `held red: suite <name> red at <R8> on the daily held job, run 1`, so its key is today's.
`ARCH-tOld-1` for `held red: suite alpha`, HIGH;
`ARCH-tOld-2` for `held red: suite beta`, HIGH, with a `- CLOSED · ARCH-tOld-2 ·` row;
`ARCH-tOld-3` for `held red: suite alpha two`, HIGH; `ARCH-tOld-4` for `held red: suite gamma`, MED;
and `ARCH-tOld-5` for `held red: suite delta`, HIGH. All committed; R is HEAD. The stub reader's
rows name R. Before each run, `git -C "$F" reset -q --hard` and `git -C "$F" clean -qfd` restore it
and `$SCRATCH/starts` is removed.

- **AC1** — When the probe runs the worktree driver's `write_held_asks tRun <R> ""` over F with red
  rows for `alpha`, `alpha two` and `delta`, it prints
  `gates-green: ask ARCH-tOld-1 already OPEN HIGH for suite alpha in` followed by the path of the
  build tOld's backlog and ` · reused`, and the same line for `ARCH-tOld-3` and `ARCH-tOld-5`. It
  writes nothing, and `wc -l < "$SCRATCH/starts"`
  reads 1. The same run of `$SCRATCH/base-driver.sh` prints the same three lines and reads 3.
  Red when: the lookup reads each candidate back alone, so the count is 3, or the listing is loaded
  per suite.
  figure: the counts are DERIVED from the fixture, one start per candidate at BASE.
- **AC2** — When the probe runs `write_held_asks` with red rows for `alpha`, `alpha two`, `beta`,
  `gamma` and `beta` again, once with each driver, `diff` of the two outputs is empty,
  `cmp` of the two runs' backlogs of the build tRun finds them equal, and `git diff --cached` in
  `$F` is the same after each. The second `beta` row prints the reused line for the ask the first
  filed. The worktree's count reads 5 and the BASE count reads 8.
  Red when: the `remove_ask_listing` call is taken out of `write_backlog_rows`, and the second `beta`
  row files a second ask.
  figure: 5 is one load, one read-back, a reload, a read-back and a reload; 8 is one start per
  candidate plus one per read-back (DERIVED).
- **AC3** — When the probe runs, in one shell, `write_leg_ask` for `alpha`, then
  `write_ask_closing ARCH-tOld-1 tOld abc12345 'fixture'`, then `write_leg_ask` for `alpha` again,
  the first call prints the reused line and the third files a new ask, as the BASE driver does.
  Red when: the read loaded by the first call answers the third, which reuses a closed ask.
- **AC4** — When AC2's run is repeated with `FAKE_LISTING=fail` and with `FAKE_LISTING=bad`, each
  output holds three lines opening
  `gates-green: the declared ask generator's listing did not read, so each candidate is read back alone, as before: `,
  one per load: at `alpha`, after the `beta` filing and after the `gamma` filing. With those lines
  removed it equals the BASE driver's output, and
  `grep -c '^- SEV · ARCH-tRun-' "$F/memory/builds/tRun/BACKLOG.md"` reads 2, the asks for `beta`
  and `gamma`.
  Red when: a listing that does not read is taken for an empty one, and `alpha`, `alpha two` and the
  second `beta` are filed again.
- **AC5** — When `grep -n 'read_ask_back "' tools/unattended/unattended.sh` runs, it finds exactly two
  calls: one in `write_ask_rows` and one in `check_ask_listed`. `grep -n 'check_ask_listed "'`
  finds the calls in `write_leg_ask` and `write_inherited_asks`, and
  `grep -nE '\$\((write_leg_ask|write_held_asks|write_inherited_asks|write_ask_closing)'` finds none.
  Red when: a reuse loop still reads each candidate back alone, or a filer runs in a substitution.
- **AC6** — When the probe runs `write_inherited_asks tRun <R> <dir>` over F, with an `attribution`
  row in `<dir>` reading `x leg`, INHERITED, owner `0badc0de`, blocks `pass`, and the build tRun's
  backlog filing `ARCH-tRun-1` as `inherited red: leg x leg red at <R8>,
  introduced by 0badc0de`, HIGH, it prints
  `gates-green: ask ARCH-tRun-1 already OPEN for leg x leg at <R8> · reused`
  and the count reads 1, as at BASE.
  Red when: the inherited loop's lookup differs from the leg ask's and files a second ask.
- **AC7** — When `grep -c 'print \$2 "\\t" \$3 "\\t" \$5 "\\t" \$6' tools/unattended/unattended.sh` runs,
  it reads 1, inside `parse_ask_rows`, and `read_ask_back` and `load_ask_listing` each call
  `parse_ask_rows`.
  Red when: the listing parses the stream with a copy of the projection.
- **AC8** — When the probe runs AC2's call with `ASKS_CMD=""`, its output equals the BASE driver's,
  every ask is printed under `ASKS_CMD is blank, so the held auto-file is DARK and writes nothing`,
  and `$SCRATCH/starts` does not exist.
  Red when: the blank command reads a listing or prints a line BASE does not.
- **AC9** — When
  `grep -n "listing" tools/unattended/README.md tools/unattended/STOPS.template.md help/deviation-close.md`
  runs, each file names the one read of the listing and the failure line, and
  `cmp tools/unattended/STOPS.template.md memory/guides/UNATTENDED-STOPS.md` finds them equal.
  Red when: a page still says nothing of the one read, or the render differs from its template.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `adopt program selftest` · `adopt instructions selftest` · `scratch-guard self-test` · `tier2-review self-test` · `recall floor` · `recall floor arms` · `codebase-map coverage + freshness` · `docs`

New arm: `tools/unattended/unattended.test.sh` · covers AC1 AC2 AC3 AC4 · an h9b block after the h9 arm, with the fake generator and fixture F, asserting AC1's count of 1, AC2's reused second `beta` row and its count of 5, AC3's new ask after the closing, and AC4's failure line with no third ask; its failing case is the `remove_ask_listing` call taken out of `write_backlog_rows`, which files a second `beta` ask; at BASE the count and failure-line assertions are red, since every candidate starts the generator and no such line exists · none

The suite is slow, so the main loop observes this arm RED and GREEN at the close by the probe in
section 6 over the staged break, and runs the suite itself only on the owner's typed opt-in.

The suite changes one existing block besides, and adds no arm for it. In the inherited-red block of
`TOOL-dDerivedDocket-24`, the stub generator `bin/asks.sh` that
`tools/unattended/unattended.test.sh#write_ih_asks` declares as `ASKS_CMD` also lists every filed id
of the fixture's backlogs when no `--ready` is passed, then an `examined` line counting them, so the
block's reuse arms read the listing the close now reads once. Those arms, `TOOL-dUnstuckLanding-16`'s
AC6 and AC23, reach `write_inherited_asks`, whose lookup now reads `$ASKS_CMD --tsv`; a stub that
answered that form with no rows would file a second ask where each arm asserts a reuse. Their own
assertions are the check of this change.

## 8. Open questions

- **F1** — Where does the one read live, and when is it dropped?
  Options. (a) In the driver's shell for the close, loaded lazily and dropped by every
  `BACKLOG.md` write in `write_backlog_rows`. (b) Loaded once and patched in memory with each filed
  row. (c) Loaded once per caller call. Veto 1 discards none, but (b) answers AC3 wrongly unless it
  also models a closing, and (c) pays a start per caller. (a) satisfies every criterion with one
  call in one writer.
  RESOLVED (agent, 2026-12-20, delegated): (a), the AC2 and AC3 cases deciding it.
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F2** — What does the close do when the listing does not read?
  Options. (a) Print one line and read each candidate back alone, as today. (b) Refuse to file any
  ask until it reads. (c) Treat it as empty and file. Veto 1 discards (c): AC4 reds on the
  duplicates it files. (b) drops asks a working `--ready` read files today.
  RESOLVED (agent, 2026-12-20, delegated): (a), today's behaviour kept as the fallback.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F3** — Does the per-lookup filter over the scan start a process?
  Options. (a) A bash loop over the held array, no process per lookup. (b) One `awk` per lookup over
  the held text. The brief bars a new fork idiom inside a loop, and `write_leg_ask` runs inside its
  callers' loops.
  RESOLVED (agent, 2026-12-20, delegated): (a), the brief's shell rule deciding it.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, from `2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief`'s
  unit 1 and the design record's U1, grounded at `8350e9ec`.
- rev-2 · 2026-12-21 · folds `2026-12-20-build-TOOL-dLeanLanding-1-deviation-1`: section 7 says
  the inherited-red block's stub generator lists every filed id when no `--ready` is passed.

## 10. Reuse audit

No reuse scout record names this unit, so the probes ran here. The seams extended are
`tools/unattended/unattended.sh#write_leg_ask`, the leg-ask factory `TOOL-dWitnessedBar-8` extracted
from `write_held_asks`, whose scan and lookup this unit replaces in place;
`tools/unattended/unattended.sh#read_ask_back`, whose projection becomes `parse_ask_rows`; and
`tools/unattended/unattended.sh#write_backlog_rows`, the one row writer, which takes the drop.
`run_ask_witness` was read and not extended, for the reason in section 4. For the held read itself
no existing seam fits: a grep of the driver for a global holding the generator's output across calls
finds only `AW_ROWS`, which one mandate's `--ready` read fills and every call replaces. The recall
query below returned `TOOL-dWitnessedBar-8`, the factory's extraction, and `TOOL-dDerivedDocket-24`,
the auto-file's first arming, both read; and the design record this unit builds.

Recall terms used: `leak shapes GATE_JOBS contention serial retry pool width turnstile exclusive gates-green definition of done held ask auto-file newest unit warn attribution`.
