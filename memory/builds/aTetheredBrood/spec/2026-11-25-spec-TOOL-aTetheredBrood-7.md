# TOOL-aTetheredBrood-7 — adoption, docs, the measurements and the re-judged rows of the process-cleanup work

**Status:** CLOSED · rev-2 · 2026-11-26 · node a · Tier-2 · base 3d6c1702 · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md](../build/2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 |
| [2026-11-25-build-TOOL-aTetheredBrood-7-1-acceptance-ledger.md](../build/2026-11-25-build-TOOL-aTetheredBrood-7-1-acceptance-ledger.md) | journal | — |
| [2026-11-25-build-TOOL-aTetheredBrood-7-1-measurements.md](../build/2026-11-25-build-TOOL-aTetheredBrood-7-1-measurements.md) | journal | — |
| [2026-11-25-build-TOOL-aTetheredBrood-7-2-rejudged-rows.md](../build/2026-11-25-build-TOOL-aTetheredBrood-7-2-rejudged-rows.md) | journal | — |
| [2026-11-25-build-TOOL-aTetheredBrood-7-adoption.py](../build/2026-11-25-build-TOOL-aTetheredBrood-7-adoption.py) | journal | — |
| [2026-11-25-build-TOOL-aTetheredBrood-7-cost.py](../build/2026-11-25-build-TOOL-aTetheredBrood-7-cost.py) | journal | — |
| [2026-11-25-build-TOOL-aTetheredBrood-7-refusals.py](../build/2026-11-25-build-TOOL-aTetheredBrood-7-refusals.py) | journal | — |
| [2026-11-25-build-TOOL-aTetheredBrood-7-soak.py](../build/2026-11-25-build-TOOL-aTetheredBrood-7-soak.py) | journal | — |
| [2026-11-26-build-TOOL-aTetheredBrood-7-red-fix-2.md](../build/2026-11-26-build-TOOL-aTetheredBrood-7-red-fix-2.md) | red-fix | — |
| [2026-11-26-build-TOOL-aTetheredBrood-7-red-fix-3.md](../build/2026-11-26-build-TOOL-aTetheredBrood-7-red-fix-3.md) | red-fix | — |
| [2026-11-26-build-TOOL-aTetheredBrood-7-red-fix-4.md](../build/2026-11-26-build-TOOL-aTetheredBrood-7-red-fix-4.md) | red-fix | — |
| [2026-11-26-build-TOOL-aTetheredBrood-7-red-fix-7.md](../build/2026-11-26-build-TOOL-aTetheredBrood-7-red-fix-7.md) | red-fix | — |
| [2026-11-26-build-TOOL-aTetheredBrood-7-widen-5.md](../build/2026-11-26-build-TOOL-aTetheredBrood-7-widen-5.md) | widen | — |
| [2026-11-26-build-TOOL-aTetheredBrood-7-widen-6.md](../build/2026-11-26-build-TOOL-aTetheredBrood-7-widen-6.md) | widen | — |
| [2026-12-01-build-TOOL-aTetheredBrood-7-widen-20.md](../build/2026-12-01-build-TOOL-aTetheredBrood-7-widen-20.md) | widen | — |
| [2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-1-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 |
| [2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md](../prompts/2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md) | research | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 |
| [2026-11-26-prompt-TOOL-aTetheredBrood-7-1-builder.md](../prompts/2026-11-26-prompt-TOOL-aTetheredBrood-7-1-builder.md) | journal | — |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round1.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-8 |
| [2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md](../reviews/2026-11-26-review-TOOL-aTetheredBrood-1-closing-diff-round2.md) | diff-review | TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10 |

<!-- /gen:spec-records -->

## 1. Goal

Make what units 1 to 6 built adoptable, documented, measured and recorded: one help page, true kit
READMEs and runbook steps, an adopter check that grades the new keys, this repository's own conf set
to `reap`, the soak (T6), cost (T5), false-refusal (T7) and adoption (T8) measurements with their
instruments, and a verdict on each open process-cleanup row of `aReapedSpinner` and `aReapedTicket`.

## 2. Scope (IN)

- **S1** — `process-cleanup.md`, new under `help/`, one page for a person at a session. It says what a leftover is,
  what is refused and what to write instead, what is ended and when, what is only reported, what a
  session line means, how to switch the cleanup off, and what it cannot do. It carries the anchors of
  the three members it documents: `entry:process-monitor`, `hook:procmon-report` and
  `hook:procmon-session`. Their three rows leave `memory/project/docs-undocumented.txt` in the same
  commit. Each command the page shows has its `[[usage]]` row in `tools/govkit/usage.toml` and its
  anchor on this page. `help/README.md` gains the page's line. Observed by AC1 and AC2.
- **S2** — The documents that state the old limit state the new one: `tools/process-monitor/README.md`,
  step 3e of `WIRE-INTO-PROJECT.md`, and the Gaps of `memory/map/features/process-monitor.md`. The
  limit they name today, that a process with no declared root and a dead ancestry is out of reach,
  holds only for a process carrying no owner evidence. `tools/hooks/README.md` says the P1 row binds a
  role agent and names the rows that bind every caller. `tools/run-gates/README.md` says which
  launchers declare themselves owners and that the post-merge bar declares itself detached. Observed
  by AC3.
- **S3** — One source per fact. The help page, the READMEs and the runbook name a conf key and point at
  the template conf for its value. The help page names `leak_shapes.py --list` for the shape list; the
  kit README and the runbook, which adopters receive while the catalogue is withheld from them, say that
  the list is gov's own gate and name no path. None of them states a key's default or repeats the list. Observed by AC2 and AC3.
- **S4** — `adopt-process-monitor.sh --check` grades the cleanup's keys. A conf declaring none of them
  is an install older than this build: one named line says the cleanup is undeclared and where the
  lines to add are, and the exit code does not move. A conf declaring any of them is handed to the
  reader unit 3 ships, the one reader of these keys, and that reader's refusal is the adopter's
  refusal, its first line printed. The script states no bound and no value set of its own. Observed by
  AC4.
- **S5** — The README gains "Taking it out": switch the mode to `off`, let each watcher exit at its
  next tick, unwire each fragment through the settings merger, then clear the kit's directory, the conf,
  the throttle stamp and the registry directory under the git common dir. Observed by AC5.
- **S6** — This repository's own `.process-monitor.conf` declares the owner keys, the mode `reap`. Each
  key added there is a row the `legacy-homes` ledger does not hold, so each gets its row through the
  ledger's widen door and its record. Observed by AC6.
- **S7** — The adoption instrument, `adoption.py`. In a fixture repository it copies the kit, writes the
  conf from the template, wires both fragments through the merger, runs the adopter's check, and then
  performs S5's steps and asserts nothing of the kit is left. It also asserts, over this repository,
  that each fragment under `tools/process-monitor/` and `tools/hooks/` matches `.claude/settings.json`.
  Observed by AC5 and AC7.
- **S8** — The soak instrument, `soak.py`: T6, as section 4 states it. Observed by AC8 and AC9.
- **S9** — The cost instrument, `cost.py`: T5, as section 4 states it. Observed by AC10.
- **S10** — The refusal instrument, `refusals.py`: T7, as section 4 states it. Observed by AC11.
- **S11** — The measurements record: per test the command, the machine, the base and head shas, the
  result with its figures, and what was not exercised on POSIX. Each instrument prints its own figures
  and the record copies them. Observed by AC12.
- **S12** — The re-judged rows. `memory/builds/aTetheredBrood/BACKLOG.md` carries one disposition row
  per open process-cleanup ask of the two builds, by the table in section 4, and a rejudged-rows record
  carries the evidence behind each. Observed by AC13.

## 3. Non-goals (OUT)

- No change to what is attributed, ended, refused or reported. A defect found here is returned to the
  unit that owns it.
- No edit to `tools/run-gates/run-gates.sh`, `tools/unattended/unattended.sh`,
  `tools/loop/position.py`, `tools/memory-tree/routed_commits.py` or `tools/hooks/scratch-guard.js`.
- No edit to the charter template or `AGENTS.md`: the process-monitor line there stays true, and the
  template is a governance carrier.
- No edit to the files of `aReapedSpinner` and `aReapedTicket`. A disposition row may sit in any
  build's backlog file, so this build's own file holds them.
- No upgrade step that edits an adopter's conf. S4's named line is the adopter's migration notice, and
  the cleanup stays undeclared until they add the keys.
- No new policy key. The kit has no policy reader, and an install of it needs no policy kit.
- No new gate leg. The catalogue leg is unit 1's. The instruments are run by hand and kept as evidence.
- No kit version bump by hand. `govkit.py mint` writes every owed bump at the lander.
- No transcript text in any file, output or record: counts only.
- Nothing is ended that an instrument did not start.

### Edges

- **consumes-from** `TOOL-aTetheredBrood-1` — the catalogue's printed list, which the documents name, and the runner, whose oracle and fake owner the soak imports; without it the soak would carry a second list
- **consumes-from** `TOOL-aTetheredBrood-2` — the verdicts and reasons the page and the README name
- **consumes-from** `TOOL-aTetheredBrood-3` — the conf keys with their one reader, the verbs the page shows and the soak drives, and a watcher that exits at its next tick under the mode `off`
- **consumes-from** `TOOL-aTetheredBrood-4` — the refusal predicate and its file scan, which the refusal instrument runs, and the wait helper the page names
- **consumes-from** `TOOL-aTetheredBrood-5` — the launchers the run-gates README describes, and the stopped bar whose cleanup closes `TOOL-aReapedSpinner-14`
- **consumes-from** `TOOL-aTetheredBrood-6` — the session lines the page explains, and the hook whose cost the cost instrument measures
- **hands-off** external — the owner's asks and the final report, which the main loop files at the close

## 4. Design

### Where the code was read

At the base `3d6c1702`. The measured figures are the research record's,
`memory/builds/aTetheredBrood/build/2026-11-25-build-TOOL-aTetheredBrood-1-1-research.md`, PINNED to
node a on 2026-11-25. The shared interfaces I1 to I6 are the spec brief's,
`memory/builds/aTetheredBrood/prompts/2026-11-25-prompt-TOOL-aTetheredBrood-2-spec-brief.md`.

### The help page and the docs leg

`entry:process-monitor`, `hook:procmon-report` and `hook:procmon-session` are rows of
`memory/project/docs-undocumented.txt` today. The list only shrinks, and a row whose member a page
anchors is a finding, so anchor and row move together. The two hook anchors carry the fingerprint
`tools/govkit/docs_leg.py#derive_usage_fingerprint` gives the row
`tools/govkit/docs_leg.py#read_hook_usage` reads from the fragment. The entry anchor carries none. A
role agent may not run the leg, so the builder computes the two values by importing those functions
in a probe. A page command whose script has no row is an `UNROWED` finding, so the page shows only
the commands a person needs: the sweep's dry run, the status verb and the wait helper, each with a
`[[usage]]` row. A fenced command block that cannot run in a scratch repository carries the page
format's `run: no` line with its reason (`help/docs-leg.md`).

### The adopter's arm

`tools/process-monitor/adopt-process-monitor.sh` sources the conf for its own checks and delegates the
roots question to the engine's reader, reading its exit status, in its closing `--check` block. S4
adds one delegation beside that one, in `--check` alone:

| The conf | Printed | Exit |
|---|---|---|
| no line assigning a `PROCMON_OWNER_` key | one line: undeclared, and the template block to copy | unchanged |
| any such line, the reader accepts | the mode, as the reader prints it | unchanged |
| any such line, the reader refuses | the reader's first line | 1 |
| any such line, no engine or no Python | the existing `NOT CHECKED` form, naming these keys | unchanged |

An install that updates and has not yet added the keys must not go red, and a typed value that cannot
be read must. The absent case is decided here and not in the reader, so the reader keeps I3's rule
that a value is never defaulted.

### This repository's conf and the ledger

`tools/policy/policy.py#derive_legacy_homes` lists every key a tracked root `.*.conf` assigns, and
`tools/policy/policy.py#check_legacy_homes` refuses a key the ledger at the default branch lacks, in
the words "a new legacy home and the list is shrink-only". The sanctioned route for a key that belongs
in the conf is the ledger's widen door, which `retrofit.widen` at `record-reason` admits
(`tools/memory-tree/ratchet.py#read_widen_policy`). The reason the record states: the kit's whole
configuration is this conf, an adopter may install the kit with no policy kit, and I3 fixes the home.
`PROCMON_KEEP` is declared only when it holds a value, so a blank key buys no row. The two shell files
grow, so their `shell-role` rows are widened the same way. The main loop runs the door after the pass,
and nobody types a row.

### The soak (T6)

`soak.py [--minutes 30] [--launches 200] [--mode reap] [--seed <n>]`.

1. A fixture repository under `%TEMP%/<short name>` holds a copy of the kit and a conf from the
   template with the mode given. Its registry is therefore its own, and the live repository's is never
   read or written.
2. Three owners, each under the catalogue runner's own oracle, imported from `leak_shapes.py` and not
   copied. The oracle shares nothing with `owner.py` and ends nothing before its worker's own end, so a
   soak that is itself killed leaves nothing either. Owner 1 is a
   session, ended by a kill at a third of the run. Owner 2 is a declared launcher, ended by a kill at
   two thirds. Owner 3 is a session that lives to the end and exits. No owner's environment carries the
   running session's own identity.
3. Launches are drawn round-robin from the catalogue's shapes, spread over the live owners and evenly
   over the run, with the seed printed. After an owner's end its share goes to the owners left, so the
   total is the total asked for.
4. Each owner's watcher is the kit's own, started through the kit's verbs, outside every owner's oracle.
5. Every 15 s the instrument samples each oracle: the members that are neither the owner nor inside the (PINNED)
   life the catalogue gives them. A declared-detached launch is inside its life until its owner ends.
6. PASS is three facts. No sample holds a member whose end, its call's or its owner's, is older than
   the bound the conf declares. The last sample of every oracle is empty. The count of the fixture's own
   processes, watchers included, is the same after the last owner's end plus the bound as it was before
   the first launch.
7. Exit 0 is a pass and 1 is a leftover, named by shape, owner and age. Exit 2 is a run that could not
   measure: an oracle that cannot be read, fewer launches than asked, or an owner that ended early. The
   oracles are closed in a `finally`, and that ends only what the instrument started.

A run under `--mode report` is the staged break: the same mix must exit 1. A short form,
`--minutes 4 --launches 24`, is what a pass runs. On Linux it runs over the catalogue's own Linux
oracle. Node a cannot run that, so the record says T6 was not exercised on POSIX.

### The cost (T5)

`cost.py --base <sha> [--rounds 60]`. It extracts `tools/` and the conf of the base and of the head by
`git archive` into two fixture repositories. It runs the two hooks a shell call fires,
`scratch-guard.js` then `procmon-hook.js` with a fresh stamp, on one fixed harmless payload,
interleaved and alternating which tree goes first. It prints per tree the median and the minimum, the
median difference, and the same for the first-call path, off the throttle, as information.

The process half is counted and not timed. Each hook runs in its own job object, built by
`tools/run-gates/measure_legs.py#build_job`, and the instrument reads the job's total process count
from the kernel's accounting, a Windows measure: elsewhere that half exits 2. The throttled run's count at head
must equal the count at base. The instrument also runs the un-throttled path and requires a higher
count there, which proves the counter can move. If it does not move, the instrument exits 2.

### The false refusals (T7)

`refusals.py` reads the populations `counts.py` of the research record reads. It hands every Bash and
Monitor command of every local transcript, and every tracked script, to unit 4's predicate in one
`node` process over stdin, and prints totals per row and per closed sub-shape: a following `tail`, a
`sleep`, a `yes` or an endless loop inside a process substitution, and a following `tail` with neither
bound. The answers are joined in memory and no command is written anywhere.

The textual counts of the research record are upper bounds, since they count mentions: 22 process
substitutions and 36 following `tail` commands in 25947 transcript commands, and 3 script lines,
PINNED to that record. A transcript total of zero is a dead probe and exits 2. Over the scripts zero
is the expected answer, and its liveness is a planted file the run also scans. The session judges each
refused command leaking or ordinary, and the record holds the two counts per sub-shape. An ordinary
one is returned to unit 4 as a defect, or recorded with the reason it stays refused. The transcripts
grow between the research and this run, so the instrument also prints the textual counts of `counts.py`
over the same files, and the bound is read against those.

### The re-judged rows

Each row reads the ask, today's code, and the rule that decides the verb. A verb other than the first
is written only on the observation the last column names.

| Ask | What today's code says | Row to write |
|---|---|---|
| `TOOL-aReapedSpinner-12` | `tools/run-gates/run-gates.sh#run_leg_reap` still calls `--kill-msys`, and its suite's two arms set `PROCMON_OK=0` | KEEP: this build does not edit the runner, and its cleanup ends through `tether.py`. CLOSED only if a `tree-killed` health line from a fixture bar's own delegated kill is in this build's records |
| `TOOL-aReapedSpinner-13` | `tools/run-gates/run-gates.sh#ts_try_reap` judges each slot's pid on every tick, and arm 3 of `tools/run-gates/run-gates.turnstile.test.sh` observes the reap. That check is older than the row, so the 23 minutes it saw has no proven cause | the main loop's probe decides: a fixture bar ended by signal 9 while a second waits. CLOSED by `TOOL-aTetheredBrood-7`, whose probe is the proof, when the waiter prints the dead-holder line within two ticks; else KEEP with the measured wait |
| `TOOL-aReapedSpinner-14` | the runner re-executes itself by absolute path (`TOOL-dDerivedDocket-25`), which covers the fence. Nothing covered a harness-stopped bar whose parent died, until units 2, 3 and 5 | CLOSED by `TOOL-aTetheredBrood-3` when the catalogue's `bar-stopped` row leaves 0 members within the bound; else KEEP with what was left |
| `TOOL-aReapedTicket-4` | `tools/run-gates/run-gates.sh#ts_try_reap` reads the nonce first and again before its `rm -rf`, and its comment says the race is narrowed and not closed | KEEP: the fix is in the runner, which this build may not edit, and no process is lost by it |
| the ask `TOOL-aReapedTicket-5`, outside this build's population | the ask is a staleness bound for a run record, which is not a process; `TOOL-aGraftedHelix-1` advances it | KEEP: outside this build's goal, the driver is not edited, and the bound is an owner's choice |

`TOOL-aReapedSpinner-11`, `TOOL-aReapedSpinner-18` and `TOOL-aReapedSpinner-19` are open and are not
about process cleanup: an interpreter spelling, and two about stale test expectations. They are named
in the record as not judged and get no row. The two `aReapedTicket` asks are DEFERRED by another
build's rows, and KEEP beside such a row moves no status. The grammar is
`tools/memory-tree/backlog.py`'s own: `- CLOSED · <id> · by <id> · <why>` and `- KEEP · <id> · <why>`,
in a file opening with a heading and holding one `## Dispositions` section.

### Inventory

| Identifier | Kind | Cell that grades it |
|---|---|---|
| `check_owner_conf` | function in `adopt-process-monitor.sh` | `lexicon naming predicates`, shell functions |
| `process-cleanup.md` | help page | `docs` |
| `soak.py`, `cost.py`, `refusals.py`, `adoption.py` | instruments, each named `2026-11-25-build-TOOL-aTetheredBrood-7-<name>` in the build's `build/` folder and spelled here by its tail | none: a record folder is outside the lexicon's layers |

### Files touched (estimate)

`process-cleanup.md` (new, under the help folder) · `help/README.md` · `tools/govkit/usage.toml` ·
`memory/project/docs-undocumented.txt` · `tools/process-monitor/README.md` ·
`tools/process-monitor/adopt-process-monitor.sh` ·
`tools/process-monitor/adopt-process-monitor.test.sh` · `tools/hooks/README.md` ·
`tools/run-gates/README.md` · `WIRE-INTO-PROJECT.md` · `memory/map/features/process-monitor.md` ·
`.process-monitor.conf` · `memory/project/legacy-homes.txt` · `memory/project/shell-role.txt` ·
`memory/builds/aTetheredBrood/BACKLOG.md`, and the instruments, the widen records and the two records
in this build's `build/` folder. The generated family view and the build index move with the backlog
file and are rendered at the commit.

### Alternatives rejected

- **Policy-catalogue keys for the cleanup's settings**: needs a policy reader in the kit and a policy
  kit in every install of it, and moves the home I3 fixed. The ledger's door exists for this case.
- **An upgrade step that writes the keys into an adopter's conf**: the conf is the adopter's to write,
  and the kit's descriptor says it may not create one (`tools/process-monitor/kit.toml`, the seed
  rule's comment). A named line costs nothing and turns nothing on.
- **A take-out verb in the adopter**: the steps are five commands and nothing in the tree needs a script
  for them. The instrument runs them, which keeps the README's text true.
- **A soak as a gate leg**: thirty minutes on every bar, for a fact unit 1's leg observes per shape.

## 5. Production-readiness checklist

- security — no environment value but the named owner keys is read or printed by any instrument; transcripts are read locally and leave as counts; every process an instrument ends is a member of its own job
- perf / scale — no runtime path is added; the adopter's `--check` gains one Python start
- error / empty / loading states — each instrument has an exit 2 for "could not measure", separate from a failing result; an undeclared conf prints a named line
- observability — the page names each session line and what to do about it; the record carries commands, shas and figures
- risks — a `reap` mode live in this repository's conf: one line reverses it, and unit 1's T3 fixtures guard what it ends. The `legacy-homes` widening is a record a reviewer reads
- testing — the adopter arms in the kit's suite, and the four instruments' own staged breaks
- migration — an adopter's older conf stays green and the cleanup stays undeclared until its lines are added
- user docs — the help page of S1, and the READMEs and runbook step in S2

## 6. Acceptance criteria

- **AC1** — When a probe imports `tools/govkit/docs_leg.py` and calls `read_page_anchors` on
  the new `process-cleanup.md`, it lists `entry:process-monitor`, `hook:procmon-report` and
  `hook:procmon-session` once each, the two hook values equal `derive_usage_fingerprint` of their rows,
  and `grep -cE "procmon|entry:process-monitor" memory/project/docs-undocumented.txt` prints 0.
  Red when: an anchor is missing or stale, or a drained member's row is still listed.
- **AC2** — When the page's commands are read by `read_page_commands` and each is handed to
  `check_page_command` over the declared rows, every command resolves. A
  `grep -nE "PROCMON_OWNER_[A-Z_]+[^A-Za-z]{1,4}[0-9]"` over the page prints nothing, and a grep for
  `process-monitor.template.conf` prints at least one line.
  Red when: a command's script or flag has no row, or the page types a key's value.
- **AC3** — When `grep -n "owner"` runs over the limits section of `tools/process-monitor/README.md`,
  over step 3e of `WIRE-INTO-PROJECT.md` and over the Gaps of `memory/map/features/process-monitor.md`,
  each names owner evidence as the condition of the limit; `grep -n "P1 tail follow"` over
  `tools/hooks/README.md` shows the role-agent scope beside it; and `grep -n "GOV_OWNERS"` over
  `tools/run-gates/README.md` prints a line.
  Red when: one of the three still says a process with a dead ancestry is out of reach without the
  condition, or a README repeats the shape list or a default.
- **AC4** — When `adopt-process-monitor.sh --check` runs in a fixture repository with a conf carrying no
  owner key, it exits 0 and prints the undeclared line; with the template's block it exits 0 and prints
  the mode; with `PROCMON_OWNER_MODE="destroy"` it exits 1 and prints the reader's line; and with the
  engine absent it prints `NOT CHECKED` naming the keys.
  Red when: an older conf is refused, or a value outside the set passes.
- **AC5** — When `adoption.py` runs, the clean install's check exits 0, and after the README's take-out
  steps `settings-merge.py --check --fragment` exits 1 for both fragments, no settings command names
  `procmon-hook.js`, no registry directory is left under the fixture's common dir, and no process of the
  fixture's job is alive.
  Red when: a step is missing from the list, which the instrument's `--skip-step <n>` stages for each.
- **AC6** — When a probe reads `.process-monitor.conf` with the reader unit 3 ships, the mode is `reap`,
  and a probe calling `check_legacy_homes` reports no key of that conf once the widen record is written.
  Red when: the conf declares a key the ledger lacks, or the mode is another value.
  permission: the widen door is run by the main loop.
- **AC7** — When `adoption.py --fragments` runs over this repository, `settings-merge.py --check` exits
  0 for every `*.fragment.json` under `tools/process-monitor/` and `tools/hooks/`, and the count of
  fragments it graded is not zero.
  Red when: a fragment and `.claude/settings.json` disagree, or the instrument found no fragment.
- **AC8** — When `soak.py --minutes 4 --launches 24` runs, it exits 0 and prints 24 launches over three
  owners with two ended by a kill, and the same command with `--mode report` exits 1 naming each
  leftover's shape.
  Red when: a leftover outlives the bound, or the `report` run also passes.
  cost: about twelve minutes for the two runs, each with one bound after its last owner.
- **AC9** — When `soak.py` runs with its defaults on node a, at the sha the build lands, it exits 0 with
  at least 200 launches, 0 leftovers, and equal process counts at its ends.
  Red when: any sample holds a member past the bound, or the end count is above the start count.
  cost: 30 minutes plus one bound.
  permission: the main loop runs it, at the close.
- **AC10** — When `cost.py --base 3d6c1702` runs, the throttled process count at head equals the count
  at base, the un-throttled count is higher, and the median added time of the two hooks is at most 50 ms.
  Red when: the head hook starts a process on the throttled path, staged by a fixture hook that does, or
  the median difference is over the bound.
  figure: the 50 ms is the prompt's, PINNED; the rest is DERIVED at observation time.
- **AC11** — When `refusals.py` runs, it prints the totals per row and sub-shape over the transcripts and
  the scripts, the transcript total is above zero, no row's total exceeds the textual count printed over
  the same files, and the script total is 0 apart from the planted file it scans.
  Red when: the predicate refuses a command no sub-shape names, or the planted file is not refused.
  fixture: the local transcripts, present on node a only.
- **AC12** — When `2026-11-25-build-TOOL-aTetheredBrood-7-1-measurements.md` is read, it holds a section
  for each of T5 to T8 with its command, shas and figures, and a list of what POSIX did not exercise.
  Red when: a section has no command or no figure.
- **AC13** — When `python tools/memory-tree/gen_build_index.py --asks --build aReapedSpinner --all` and
  the same for `aReapedTicket` run, each of the five asks of section 4's table has the status its row
  states, and `2026-11-25-build-TOOL-aTetheredBrood-7-2-rejudged-rows.md` names each with the evidence
  read.
  Red when: an ask has no row, or a CLOSED row names an observation no record holds.
  permission: the fixture bar of the `TOOL-aReapedSpinner-13` probe runs in the main loop only.

## 7. Gates

The close runs these over the landed tree:

`docs` · `policy check` · `process-monitor wiring` · `process-monitor adopter selftest` · `memory hygiene` ·
`hook destinations self-test` · `scratch-guard self-test` · `agent-cap self-test` ·
`verifier fan-out self-test` · `review-join self-test` · `recall floor` · `recall floor arms` ·
`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures`

New arm: tools/process-monitor/adopt-process-monitor.test.sh · covers AC4 · a conf declaring an owner mode outside the set, accepted when the delegation is taken out · FLOOR_ASSERTIONS, 34 at the base, rises by the arms added
New arm: tools/process-monitor/adopt-process-monitor.test.sh · covers AC4 · a conf with no owner key, refused when the absent case is handed to the reader · the same floor

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-11-25 · initial draft.
- rev-2 · 2026-11-26 · §4 · the re-judged rows' `TOOL-aReapedTicket-5` row names the ask in prose
  rather than as a bare first cell, so it no longer anchors an id another build claims (check 13).

## 10. Reuse audit

The seams extended: `adopt-process-monitor.sh`'s delegation to the engine's own reader; the docs leg's
readers in `tools/govkit/docs_leg.py`; the `--check` and `--unwire` verbs of
`tools/settings-merge.py`; the ledger's widen door, `tools/memory-tree/ratchet.py`; the backlog
grammar in `tools/memory-tree/backlog.py`; unit 1's runner, whose oracle and fake owner the soak imports;
`tools/run-gates/measure_legs.py#build_job` for the cost instrument; and `counts.py` of the research
record, whose populations the refusal instrument reads.
`python tools/codebase-map/reuse_lookup.py "measure how long hooks take and soak a process cleanup over several owners"`
returned no soak and no hook-cost instrument: its measuring seams read corpora and context, not
processes. The phrase "wire an adopter's conf keys and hook fragments and check the install" returned
`tools/process-monitor/scope.py#load_conf`, the reader the delegation already uses. Recall answered the
open rows of section 4's table, and two records the design follows: `TOOL-aReplayedCard-16`, that an arm
over the live process table is host-state dependent, so every instrument here builds its own
population; and `TOOL-dDerivedDocket-25`, which made the runner's argv absolute.

Recall terms used: `--terms "orphan reap process-monitor census fence unattributable ancestry ledger tail sleep beacon killpg job-object taskkill soak"`
