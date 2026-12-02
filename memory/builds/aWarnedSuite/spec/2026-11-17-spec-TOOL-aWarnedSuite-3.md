# TOOL-aWarnedSuite-3 — every instruction carrier says to warn that a slow suite is owed, and to run it only on the owner's typed opt-in

**Status:** CLOSED · rev-2 · 2026-11-17 · node a · Tier-2 · base 8eda4a5a · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-11-17-build-TOOL-aWarnedSuite-3-1-acceptance-ledger.md](../build/2026-11-17-build-TOOL-aWarnedSuite-3-1-acceptance-ledger.md) | journal | — |
| [2026-11-17-build-TOOL-aWarnedSuite-3-red-fix-8.md](../build/2026-11-17-build-TOOL-aWarnedSuite-3-red-fix-8.md) | red-fix | — |
| [2026-11-17-prompt-TOOL-aWarnedSuite-1-brief.md](../prompts/2026-11-17-prompt-TOOL-aWarnedSuite-1-brief.md) | research | TOOL-aWarnedSuite-1 TOOL-aWarnedSuite-2 |
| [2026-11-17-prompt-TOOL-aWarnedSuite-3-1-spec-writer.md](../prompts/2026-11-17-prompt-TOOL-aWarnedSuite-3-1-spec-writer.md) | journal | — |
| [2026-11-17-prompt-TOOL-aWarnedSuite-3-forks-brief.md](../prompts/2026-11-17-prompt-TOOL-aWarnedSuite-3-forks-brief.md) | research | — |
| [2026-11-17-review-TOOL-aWarnedSuite-1-3-closing-diff-round1.md](../reviews/2026-11-17-review-TOOL-aWarnedSuite-1-3-closing-diff-round1.md) | diff-review | TOOL-aWarnedSuite-1 TOOL-aWarnedSuite-2 |

<!-- /gen:spec-records -->

## 1. Goal

The build method, the spec format, the workflow grounds, the role agents, the unattended kit's
guides, conf and driver notice, the kickoff manifest, the merge-bar guide and the kit READMEs all
send slow-suite runs and RED-first verdicts to the main loop at the close. This unit rewords each of
those carriers at its source so that it says: warn that the run is owed and what it covers, and start
it only on the owner's typed opt-in, the `slow suites:` phrase that TOOL-aWarnedSuite-1 mints and
`help/slow-suites.md` documents. A decision row records the new owner ruling against
TOOL-dDerivedDocket-70.

## 2. Scope (IN)

- **S1** — The build method's M8 paragraph "Observe the owed arms before the bar" gains one sentence:
  a slow suite's arm is observed RED by a direct check, and any slow suite's run is warned owed and
  started only by the owner's typed opt-in. The text is fixed in §4. It is edited in
  `tools/memory-tree/BUILD-METHOD.template.md` and rendered to `memory/guides/BUILD-METHOD.md`.
  Observed by AC1, AC2, AC4 and AC5.
- **S2** — The spec format's §7 sentence at `SPEC-TEMPLATE.template.md@5ed682b7:532` and the
  spec-token checker's printed reason at `check-spec-tokens.py@7ecdf1aa:690` say the bar runs once
  after the build is complete and a slow suite runs only on the owner's typed opt-in. Observed by AC1,
  AC2 and AC4.
- **S3** — The three workflow-ground sentences, at `unattended-build.template.js@9a8b5803:981`,
  `unattended-build.template.js@9a8b5803:1092` and `unattended-unit.js@3aa27411:394`, say the main
  loop observes a new arm RED by a direct check and that a slow suite runs only on the owner's typed
  opt-in. The rendered `tools/workflows/unattended-build.js` carries the same bytes on those lines.
  Observed by AC1, AC2 and AC4.
- **S4** — The two role-agent sources, `gov-builder.agent.md@e0798b06:39` and
  `gov-spec-writer.agent.md@dcf596fb:33`, say the same, and their renders under `.claude/agents/`
  follow. Observed by AC1, AC2 and AC4.
- **S5** — The unattended kit's carriers say the flagged bar is warned owed and paid only on the
  owner's typed opt-in: the `SELFTESTS_OWED_PATHS` row of `PROTOCOL.template.md@7d3aae0d:478`, Close
  step 3 of `VERBS.template.md@02f52d43:996`, the comment above `SELFTESTS_OWED_PATHS` in
  `.unattended.conf.example@19d83849:44` and `.unattended.conf@dca9e08e:25`, the Definition-of-Done
  comment of `kit.toml@3a368239:237` and its kit-gate comment at `kit.toml@3a368239:270`, the two
  passages of `tools/unattended/README.md` at `README.md@eb3a3b05:450` to 452 and
  `README.md@eb3a3b05:461` to 464, and the refusal text of `gate-guard.js@b5010178:845`. Observed by
  AC1, AC2 and AC4.
- **S6** — The driver's VERIFYING notice, `print_selftests_owed` in `tools/unattended/unattended.sh`,
  keeps its current sentence up to "whose bar inherits both" byte for byte and appends the opt-in
  condition and the warning. The comment block above the function says the same. Observed by AC1, AC2
  and AC3.
- **S7** — The kickoff manifest `memory/guides/SESSION-KICKOFF.md` rewords its gate-fence lines 98,
  102 and 103 and its dated posture entry at line 145, and re-stamps its `last-audit` and
  `last-body-change` lines in the unit's commit. Observed by AC1, AC2 and AC6.
- **S8** — The merge-bar guide `MERGE-BAR.md@acc95fb7:44`, the run-gates README's held-leg passage at
  `README.md@a2116110:94`, the gate-env comment at `gate-env.sh@d40acfe9:15` and its
  Definition-of-Done comment at `gate-env.sh@d40acfe9:23`, and the bug-class check of
  `two-answers-to-one-question.md@dea6996e:210` say the same. Observed by AC1 and AC2.
- **S9** — One row appended to the TOOL section of `memory/DECISIONS.md` under this unit's id records
  the owner ruling of 2026-11-17 and carries `supersedes TOOL-dDerivedDocket-70`. The row at
  `DECISIONS.md@3baaaccd:129` stays byte-identical. Observed by AC7.
- **S10** — Under F1's pick (c), the `kit:unattended` block of the "Tools to rely on" one-line region
  of `coding-governance-agents.template.md` gains one line, fixed in §4 "The charter line", inside the
  block's markers. `AGENTS.md` is re-rendered from the template, and the render rewrites its row of
  `.governance/instructions.lock`. `.governance/instructions.toml` and its rule
  `repo.rule-09-gate-selftests-1-runs-the-held-kit-self` stay byte-identical, and no owner commit is
  owed. Observed by AC8 and AC9.

## 3. Non-goals (OUT)

- The refusal block, the grant hook, the grant file and `help/slow-suites.md` itself. Those are
  TOOL-aWarnedSuite-1's.
- The slow-set gate, the runners' `skipped` reading and the inline copies of the block. Those are
  TOOL-aWarnedSuite-2's.
- The runner's own printed hints, at `run-gates.sh@55bfad7a:4204` and in the summary at
  `run-gates.sh@55bfad7a:5455`. They say how to run a held leg, not when, they sit in
  TOOL-aWarnedSuite-2's write set, and the block refuses an agent who follows them without a grant.
- `skills/session-kickoff/card-compaction.fixture.sh`, whose header says the main loop runs it. It is
  no leg and no runner launches it, so it is outside the slow set the build derives, and a carrier
  wording with no enforcement behind it would disagree with the gate.
- The driver suite's own arms. The design keeps the notice substring they pin, so no arm of
  `unattended.test.sh@b17667af:13770` or `unattended.test.sh@b17667af:13881` is edited and no slow
  suite is run to verify this unit.
- A new close Definition-of-Done item that holds a landing until the owner opts in. That is F3's
  second option and a new mechanism.
- Any change to what the plain bar runs, and the kit-version mint, which the landing does once.

### Edges

- **consumes-from** `TOOL-aWarnedSuite-1` — the phrase `slow suites:` and the page
  `help/slow-suites.md` that every reworded carrier names; without them a carrier points at a phrase
  nothing mints and a page that does not exist.
- **consumes-from** `TOOL-aWarnedSuite-2` — the derived slow set and the runners' `skipped` line, which
  the words "slow suite" in every carrier refer to; without it a carrier's scope is undefined.
- **hands-off** external — the owner's opted-in run of every arm a build lists as owed, and the
  landing's kit-version mint over the kits this unit edits.

## 4. Design

One wording, written at each carrier's source and re-rendered: a slow suite, the flagged bar
included, runs only on the owner's typed opt-in; without it, an agent warns that the run is owed and
what it covers, and moves on. Every edited site carries the literal marker `owner's typed opt-in`, so
AC1 can grep for it. A carrier whose readers are adopters names gov's page as
"gov's help page `help/slow-suites.md`", the form `tools/hooks/README.md` already uses for
`help/upgrade-steps.md`. A rendered template shipped to adopters, the build method above all, names no
`help/` path, because an adopter tree has none.

M6 is not edited. Its sentence "a new arm's RED-first observation is the main loop's, at the close
(M8)" at `BUILD-METHOD.template.md@e0b5c8d0:201` stays true: the observation is still the main
loop's, at the close, and M8 now says how.

The owner's kickoff answer reads "how should a unit observe a new arm RED-first when it cannot run the
suite? — Direct check + owed". So the direct-check rule binds an arm in a slow suite. An arm in a suite
outside the slow set is still observed by running that suite at the close, as today.

### Exact text of the byte-bound sites

M8, `BUILD-METHOD.template.md@e0b5c8d0:287`. The line ending "acceptance ledger under a `Pass: none`
commit." gains this sentence, wrapped as shown:

```
acceptance ledger under a `Pass: none` commit. A slow suite's arm is observed RED by a direct check
instead, and any slow suite's run is warned owed: only the owner's typed opt-in starts it.
```

That adds 144 bytes and one line. The render measures 30709 bytes at BASE, PINNED on 2026-11-17 by
`wc -c`, against the 30720 row `memory/guides/BUILD-METHOD.md` holds in `tools/template-size-limits.txt`.
So the sentence needs F2.

The protocol row, `PROTOCOL.template.md@7d3aae0d:478`. The words "which the main loop pays by
exporting `GATE_FULL=1 GATE_SELFTESTS=1` into its one `--close`" become "paid only on the owner's
typed opt-in, by `GATE_FULL=1 GATE_SELFTESTS=1` into its `--close`". Measured on 2026-11-17, the two
strings have equal byte length, so the render stays at the no-headroom row of 68130.

The driver notice, `print_selftests_owed` in `tools/unattended/unattended.sh`. The echo keeps every
byte up to "whose bar inherits both" and continues:

```
..., whose bar inherits both, only on the owner's typed opt-in (slow suites: all); without it, warn the owner it is owed and close with the plain bar; this driver never sets GATE_SELFTESTS
```

The driver suite reads this line twice. `unattended.test.sh@b17667af:13770` matches the prefix through
"into this run's one --close", which stays a substring. `unattended.test.sh@b17667af:13881` extracts
the export with a greedy `sed` capture ending at "into this run.s one --close". The appended text
never repeats that phrase, so the capture still ends at the first and only occurrence. AC3 runs that
extraction on the new line without running the suite.

### The charter line

`coding-governance-agents.template.md@c5657e8b:109`, the `/unattended` line, is followed inside the
same `<!-- kit:unattended -->` block, before its close marker at line 110, by:

```
- A slow self-test suite starts under an agent only on the owner's typed `slow suites:` opt-in; without it the agent warns that the run is owed.
```

The guarded rule at `AGENTS.md@85e99b61:235`, "`GATE_SELFTESTS=1` runs the held kit self-tests on
demand only, and no boundary sets it", stays as written. The new line says whose demand counts.

Why the `unattended` block and not a `run-gates` one. The template carries no `kit:run-gates` fence
in the region, which runs from `coding-governance-agents.template.md@c5657e8b:82` to `:126`. This
repository's `kits` array, at `.governance/deploy.toml@61fb268b:18` to `:26`, omits `run-gates`, though
`run-gates` is a registry entry at `tools/govkit/registry.toml@2794a713:87`. So a new `kit:run-gates`
fence would drop the line out of gov's own `AGENTS.md`, and the renderer would not refuse it, because
a `kit:` fence naming an entry is legal (`render_playbook.py@dd05ed6a:25` and `:39`). `unattended` is
in the array, and its block renders at `AGENTS.md@85e99b61:171`. The unattended kit also owns the
flagged bar an opt-in pays for: `SELFTESTS_OWED_PATHS`, the VERIFYING notice and `gate-guard.js`. A
target without the unattended kit drops the line with its block.

Size, measured CR-stripped with `wc -c` on 2026-11-17. `bash tools/check-template-size.sh` was refused
to this spec's writer by `scratch-guard.js` row G1, so these are the figures the two size legs read,
not a run of either. The line is 144 characters, under the one-line region's 200
(`render_playbook.py@dd05ed6a:270`). With its newline it adds 145 bytes <!-- PINNED --> to each file, because the
fences already exist and the render strips them.

| file | BASE | after | row | high-water |
|---|---|---|---|---|
| `coding-governance-agents.template.md` | 8970 | 9115 | 49152 | 13695 |
| `AGENTS.md` | 23230 | 23375 | 23161 | 16732 |

The template's row and high-water do not move. `AGENTS.md` goes from 69 bytes over its row <!-- PINNED -->
(`tools/template-size-limits.txt@c03396f8:95`) to 214 over. `budgets.enforce` is `warn` at
`.governance/policy.toml@43fa1bb1:5`, so the `charter size` leg prints a warning, not a red
(`check-template-size.sh@f6bcefb0:417`). A run may raise a measured-file row only when "that unit's
own change takes the row's subject past the row" (`tools/template-size-limits.txt@c03396f8:18`).
`AGENTS.md` is past its row at BASE, so this unit's 145 bytes do not take it past, and the 69 bytes <!-- PINNED -->
already over are not this unit's. That makes the raise the owner's call: F4.

Instruction units and tags. The line is template prose inside a kit fence, not a unit row. No row is
added to any `instructions.toml`, so no tag is minted and `instructions_edit.py`'s write path is not
used. The legs that read the edit:

- `instruction render (one renderer of record)` reds a stale render, so `AGENTS.md` is re-rendered
  in the unit commit.
- `instruction grammar (statement types, provenance lock)` reds a lock blob the working tree no
  longer matches (`instruction_units.py@a9460d97:56` to `:59`), so the render's rewrite of
  `.governance/instructions.lock` rides the same commit. That lock's `AGENTS.md` row carries
  `units = []` (`.governance/instructions.lock@e3891149:7`), so the grammar's document check does not
  grade the line.
- `instruction ladder (level is the one term)` reads the template as a ladder source; the line holds
  no `priority` or `rank` term.
- `instruction edits (manifest checks)` and `tags (the resolver's checks)` grade manifest rows and
  tag citations. The line adds neither a row nor a `[tag]` citation, so they have nothing new to grade.
- `playbook render selftest` guards `coding-governance-agents.template.md`, and `policy fixtures`
  guards `AGENTS.md`. Both are on §7's leg line.

### The carriers

Derived by `git grep` over the tracked tree at BASE, outside `memory/builds/`, `memory/archive/` and
`memory/ledger/`, for the deferral wording, `GATE_SELFTESTS=1`, the self-test runners and the
Definition-of-Done lines, then read one by one. The brief's list is the seed.

| # | source | site | render | what the site says after |
|---|---|---|---|---|
| 1 | `tools/memory-tree/BUILD-METHOD.template.md` | M8, line 287 | `memory/guides/BUILD-METHOD.md` | the §4 sentence |
| 2 | `tools/memory-tree/SPEC-TEMPLATE.template.md` | §7, line 532 | `memory/TEMPLATE-SPEC.md` | the bar runs once after the build is complete, and a slow suite only on the owner's typed opt-in, its new arm observed RED by a direct check |
| 3 | `tools/check-spec-tokens.py` | the reason string at line 690 | none | the same clause as row 2 |
| 4 | `tools/workflows/unattended-build.template.js` | lines 981 and 1092 | `tools/workflows/unattended-build.js` | the bar runs once at the main loop; a new arm is observed RED by a direct check; a slow suite runs only on the owner's typed opt-in |
| 5 | `tools/workflows/unattended-unit.js` | line 394 | none | the main loop observes each arm by a direct check at the close and warns a slow suite's run owed |
| 6 | `tools/roles/agents/gov-builder.agent.md` | lines 39 to 41 | `.claude/agents/gov-builder.md` | as row 5, pointing at M8 |
| 7 | `tools/roles/agents/gov-spec-writer.agent.md` | lines 33 to 35 | `.claude/agents/gov-spec-writer.md` | RED by a direct check and GREEN at the close, a slow suite's run only on the owner's typed opt-in |
| 8 | `tools/unattended/PROTOCOL.template.md` | the `SELFTESTS_OWED_PATHS` row, line 478 | `memory/guides/UNATTENDED-PROTOCOL.md` | the §4 text |
| 9 | `tools/unattended/VERBS.template.md` | Close step 3, line 996 | `memory/guides/UNATTENDED-VERBS.md` | warn the owner the flagged bar is owed; only on the owner's typed opt-in export the pair into that one `--close`; without it close with the plain bar and name the bar owed in the wrap-up |
| 10 | `tools/unattended/.unattended.conf.example` | comment at line 44 | none | warned owed, paid only on the owner's typed opt-in |
| 11 | `.unattended.conf` | comment at line 25 | none | as row 10, and an unattended main loop is not on-demand use, citing this unit |
| 12 | `tools/unattended/kit.toml` | comments at lines 237 and 270 | none | the verdict is obtained on the owner's typed opt-in; without it the landing report names it owed, per F3 |
| 13 | `tools/unattended/README.md` | lines 450 to 452 and 461 to 464 | none | as row 12, with gov's help page |
| 14 | `tools/unattended/gate-guard.js` | the refusal text at line 845 | none | the flagged bar and the self-test suites run once, at VERIFYING, by the main loop, and only on the owner's typed opt-in |
| 15 | `tools/unattended/unattended.sh` | the comment above `print_selftests_owed` and its last echo | none | the §4 text |
| 16 | `memory/guides/SESSION-KICKOFF.md` | lines 98, 102, 103 and 145 | none | on the owner's typed opt-in only; the 2026-08-23 posture entry gives way to a 2026-11-17 entry naming the phrase and the page |
| 17 | `memory/guides/MERGE-BAR.md` | line 44 | none | on the owner's typed opt-in only |
| 18 | `tools/run-gates/README.md` | lines 94 and 95 | none | an agent never starts one; under Claude Code a slow suite refuses without the owner's typed opt-in, gov's help page |
| 19 | `.githooks/gate-env.sh` | comments at lines 15 and 23 | none | as row 12 |
| 20 | `memory/gotchas/two-answers-to-one-question.md` | the check at line 210 | none | the unit warns that the flagged bar over the feeding kits is owed; it runs on the owner's typed opt-in |
| 21 | `memory/DECISIONS.md` | appended row | none | §4 Inventory |
| 22 | `coding-governance-agents.template.md` | the `kit:unattended` block of "Tools to rely on", after line 109 | `AGENTS.md`, with its row of `.governance/instructions.lock` | §4 "The charter line"; the guarded rule beside it stays |

Examined and left as they are, with the reason:

- `tools/roles/SKILL.template.md@8f1ff5bc:107` names the plain merge bar, which runs no held leg.
- `tools/unattended/SKILL.template.md@ddc9f978:108` already forbids a suite in a pass.
- `memory/guides/UNATTENDED-VERBS.md` lines 766 to 774 point at the Close steps, which row 9 changes.
- `tools/hooks/scratch-guard.js@7c31933f:1636` names gates in general, and the file is
  TOOL-aWarnedSuite-1's.
- `memory/DECISIONS.md` row `TOOL-dUnstuckLanding-24` at line 138 binds one closed build's close.
- `.githooks/gate-env.sh` line 54 is the owner's commented-out switch; the block still refuses an
  agent push under it without a grant.

### The render commands

| sources | command |
|---|---|
| rows 1 and 2 | `bash tools/memory-tree/adopt-memory-tree.sh --render` |
| rows 8 and 9 | `bash tools/unattended/adopt-unattended.sh` |
| rows 6 and 7 | `python tools/roles/render_agents.py --write` |
| row 4 | the kit's renderer is a `.test.sh` script a role hook refuses, so the builder makes the identical edit to `tools/workflows/unattended-build.js`; lines 981 and 1092 carry no placeholder |
| row 22 | `python tools/playbook/render_playbook.py --render-scope charter`, in the unit commit |

### Inventory

This unit mints no function, flag, variable or file, so the naming lexicon has nothing to grade.
It writes one decision row under its own id:

```
- **TOOL-aWarnedSuite-3** — **a slow self-test suite, the flagged bar included, runs only on the owner's typed opt-in (`slow suites:` in chat); an agent, an unattended main loop included, warns that the run is owed and what it covers, and never starts it**: owner, 2026-11-17; supersedes TOOL-dDerivedDocket-70, whose main-loop export into `--close` now waits for that opt-in. Detail `builds/aWarnedSuite/`.
```

### Rollout

Unit 3 builds after TOOL-aWarnedSuite-1 and TOOL-aWarnedSuite-2. It names their phrase and page, and
it shares `tools/unattended/gate-guard.js` with unit 1, whose header comment unit 1 edits. One commit
holds every carrier edit, its renders, the decision row and the kickoff manifest's re-stamp, because
the manifest's staged leg refuses a commit that stages a watched path without moving the stamp.
`memory/guides/BUILD-METHOD.md`, `.unattended.conf` and `coding-governance-agents.template.md` are on
its `watch:` line. Under F1's pick (c) no commit is the owner's: the charter line, the `AGENTS.md`
render and its lock row ride the one unit commit.

Local main has moved 86 commits past BASE. Those commits touch `gov-spec-writer.agent.md`, <!-- PINNED -->
`unattended-build.template.js`, `VERBS.template.md`, `SESSION-KICKOFF.md` and `unattended.sh` beside,
and never on, the sentences this unit rewords. The landing's reconcile owns that merge.

### Files touched (estimate)

- `tools/memory-tree/BUILD-METHOD.template.md`, `memory/guides/BUILD-METHOD.md`
- `tools/memory-tree/SPEC-TEMPLATE.template.md`, `memory/TEMPLATE-SPEC.md`
- `tools/check-spec-tokens.py`
- `tools/workflows/unattended-build.template.js`, `tools/workflows/unattended-build.js`
- `tools/workflows/unattended-unit.js`
- `tools/roles/agents/gov-builder.agent.md`, `.claude/agents/gov-builder.md`
- `tools/roles/agents/gov-spec-writer.agent.md`, `.claude/agents/gov-spec-writer.md`
- `tools/unattended/PROTOCOL.template.md`, `memory/guides/UNATTENDED-PROTOCOL.md`
- `tools/unattended/VERBS.template.md`, `memory/guides/UNATTENDED-VERBS.md`
- `tools/unattended/.unattended.conf.example`, `.unattended.conf`
- `tools/unattended/kit.toml`, `tools/unattended/README.md`
- `tools/unattended/gate-guard.js`, `tools/unattended/unattended.sh`
- `memory/guides/SESSION-KICKOFF.md`, with its `last-audit` re-stamp
- `memory/guides/MERGE-BAR.md`, `tools/run-gates/README.md`, `.githooks/gate-env.sh`
- `memory/gotchas/two-answers-to-one-question.md`
- `memory/DECISIONS.md`
- under F2's pick, and under F4's (b), `tools/template-size-limits.txt`
- `coding-governance-agents.template.md`, `AGENTS.md`, `.governance/instructions.lock`; no other
  `.governance/` path, and no guarded path

### Alternatives rejected

- **Rewording the driver notice from its first word.** It would break the two driver-suite arms that
  pin its prefix, and their repair would be an owed edit to a slow suite. Appending keeps both arms
  green without running or editing them.
- **Pointing every carrier at one sentence instead of rewording it.** Each carrier is read alone, by a
  different reader: a role agent never opens the method, and an adopter never opens gov's charter. A
  pointer alone would leave "the main loop observes it at the close" standing in each.
- **Editing M6 as well as M8.** M6's sentence still holds, and the method has 11 bytes of headroom. <!-- PINNED -->
- **A `kit:run-gates` fence for the charter line.** It would render nothing into gov's own
  `AGENTS.md`, as §4 "The charter line" shows.

### What this design does not check

AC1 proves each listed site carries the marker, and AC2 proves the listed old sentences are gone. Neither
proves the sentence around the marker is coherent, and neither finds a carrier that the grep in
"The carriers" missed: a new wording of the same order, written after BASE, passes both.

The charter line spells "owner's typed `slow suites:` opt-in", so AC1's marker does not match it, and
AC8 greps for its own wording instead. Its `kit:unattended` fence follows the flagged bar's kit, not
the grant hook's: `scratch-guard.js` ships in the `agent-cap` entry (`tools/hooks/kit.toml@c71e9e28:3`
and `:63`). An adopter with `agent-cap` and without `unattended` meets the refusal with no charter line
beside it.

## 5. Production-readiness checklist

- security — N/A — no write path, input or credential moves, and no path
  `tools/policy/guarded-paths.txt` lists is edited; the guarded charter rule stays as written.
- perf / scale — the driver notice gains one clause of text; no process or read is added.
- error / empty / loading states — N/A — wording only; the notice's blank, unreadable and undiffable
  branches are untouched.
- observability — the VERIFYING notice now names the opt-in and the warning, so an unattended run's
  log shows why the flagged bar did not run.
- risks — kit work can land with its suite verdicts owed (F3). `memory/guides/BUILD-METHOD.md` passes
  its byte row only under F2. `AGENTS.md` measures 23230 bytes at BASE against its 23161 row, PINNED on
  2026-11-17, and 23375 after the charter line; `budgets.enforce` resolves `warn` in
  `.governance/policy.json`, so the line adds to a warning, not a refusal, and F4 decides the row.
- testing — AC1 to AC9 are greps, byte counts and one extraction probe; no suite runs.
- migration — N/A — no data or record shape changes.
- user docs — the page is TOOL-aWarnedSuite-1's `help/slow-suites.md`; this unit points the adopter-facing
  READMEs at it.

## 6. Acceptance criteria

- **AC1** — When `git grep -c "owner's typed opt-in"` runs over each source and render in the §4
  carrier table, rows 1 to 20, every path prints a count of at least 1.
  Red when: a carrier is left unedited, or a source is edited and its render is not.
  figure: DERIVED, the path list is the §4 table.
- **AC2** — When `git grep -n -F` runs at HEAD over the tracked tree, less `memory/builds/`,
  `memory/archive/`, `memory/ledger/`, `memory/map/` and `memory/DECISIONS.md`, for each line of the
  block below, it prints nothing. At BASE every line has at least one hit, observed on 2026-11-17, so
  the check can fail.
  Red when: any one string survives in any carrier.

  ```
  observes them at the close
  and the main loop observes it at the close
  RED-first observation run once at the main loop
  main loop runs them at the close
  then GREEN at the close
  The bar and the suites run once
  the bar and the suites
  which the main loop pays by exporting
  pays it by exporting GATE_FULL=1
  `--checks` yes
  ON DEMAND ONLY
  self-test suites run once, at
  rows in `tools/gate-legs.json`. On demand:
  a unit that changes a contract another suite's fixture copies runs
  export `GATE_FULL=1 GATE_SELFTESTS=1` into that one
  counts as the ON DEMAND use
  is not done until ONE of two verdicts
  the DoD for work touching this kit
  DoD for tools/unattended/ work
  the HELD population on demand
  On demand only; the
  DoD for work touching a kit is
  an unattended main loop is the on-demand use
  leaves it held: run it with the
  and after that only when you edit one
  ```
- **AC3** — When the probe below evaluates the notice line of `tools/unattended/unattended.sh` with a
  stand-in base and surface, the `sed` capture copied from the driver suite prints the export pair
  alone, and the probe prints `prefix-kept` and `warned`.
  Red when: the appended text repeats "into this run's one --close", or the prefix the suite pins changes.

  ```bash
  line=$(grep -F 'owes the flagged bar: export' tools/unattended/unattended.sh | grep -F 'echo "')
  _b=0123456789abcdef; _hit=' kitsurface/'; out=$(eval "$line")
  printf '%s\n' "$out" | sed -n 's/.*owes the flagged bar: export \(.*\) into this run.s one --close.*/\1/p'
  case "$out" in *"owes the flagged bar: export GATE_FULL=1 GATE_SELFTESTS=1 into this run's one --close"*) echo prefix-kept ;; esac
  case "$out" in *"owner's typed opt-in"*) echo warned ;; esac
  ```

- **AC4** — When `grep -c "owner's typed opt-in"` runs on each source and its render in the pairs of
  §4's render table, the two counts are equal, and `diff` of
  `tools/workflows/unattended-build.template.js` against `tools/workflows/unattended-build.js` shows no
  line 981 or 1092.
  Red when: a template is edited and its render is left stale, or the two build-harness files differ on
  an edited line.
- **AC5** — When `wc -c` measures `memory/guides/UNATTENDED-PROTOCOL.md` and `memory/guides/BUILD-METHOD.md`
  with carriage returns stripped, the first equals its `tools/template-size-limits.txt` row and the
  second is at most its row, and M1's "**Budget:" figure equals that row.
  Red when: the protocol row's wording grows the render, or the method passes its row.
  figure: DERIVED, both rows are read from `tools/template-size-limits.txt` at HEAD.
- **AC6** — When `git diff 8eda4a5a -- memory/guides/SESSION-KICKOFF.md` runs after the unit commit, it
  shows a `+last-audit:` line and a `+last-body-change:` line naming that commit's parent or later.
  Red when: the manifest body or a watched path moves and the stamp does not.
- **AC7** — When `git diff 8eda4a5a -- memory/DECISIONS.md` runs, it shows added lines only, one of them
  opening `- **TOOL-aWarnedSuite-3**` and naming `TOOL-dDerivedDocket-70` with the word `supersedes`.
  Red when: the row at line 129 is edited in place, or the new row omits the relation.
- **AC8** — When the probe below runs at the unit commit, `grep` prints a count of 1 for each of
  `coding-governance-agents.template.md` and `AGENTS.md`, `awk` prints `fenced` once, the guarded rule's
  count in `AGENTS.md` is 1, and the `git diff` prints `.governance/instructions.lock` alone. Re-running
  `python tools/playbook/render_playbook.py --render-scope charter` then leaves
  `git status --porcelain AGENTS.md .governance/instructions.lock` empty.
  Red when: the line sits outside the `kit:unattended` fence, the render or its lock row is stale, the
  guarded rule is edited, or the commit stages any other `.governance/` path.

  ```bash
  f=coding-governance-agents.template.md; s="only on the owner's typed \`slow suites:\` opt-in"
  grep -c -F "$s" "$f" AGENTS.md
  awk -v s="$s" '/<!-- kit:unattended -->/{k=1} /<!-- \/kit:unattended -->/{k=0} index($0,s){print (k?"fenced":"unfenced")}' "$f"
  grep -c -F 'runs the held kit self-tests on demand only, and no boundary sets it' AGENTS.md
  git diff --name-only HEAD^ HEAD -- .governance/
  ```

- **AC9** — When the CR-stripped byte counts of `coding-governance-agents.template.md` and `AGENTS.md`
  at the unit commit are compared with its parent's, as below, each prints 145. Under F4's (b), the
  `AGENTS.md` row of `tools/template-size-limits.txt` equals that commit's `AGENTS.md` count, under a
  `RAISED 23161 -> <count>` comment.
  Red when: the template edit carries more than the one line, or a raised row departs from the
  measurement.
  figure: PINNED, 145 by `wc -c` on 2026-11-17 over a fixture copy of the template with the line
  inserted.

  ```bash
  for f in coding-governance-agents.template.md AGENTS.md; do
    echo $(( $(git show HEAD:$f | tr -d '\r' | wc -c) - $(git show HEAD^:$f | tr -d '\r' | wc -c) ))
  done
  ```

## 7. Gates

`kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `check-wiring self-test` · `lexicon naming predicates` · `build-method size` · `policy fixtures` · `scratch-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `playbook render selftest`

The leg line names every leg whose guard a §4 path trips, held self-test legs included. Those held legs
run only on the owner's typed opt-in, so the close does not run them.

No new arm: this unit adds and moves no gate arm. The close runs the plain bar, with no
`GATE_SELFTESTS`, and runs no slow suite.

## 8. Open questions

- **F1 — Does the charter rule change, given that only the owner can commit it?** Today
  `AGENTS.md` says "`GATE_SELFTESTS=1` runs the held kit self-tests on demand only, and no boundary sets
  it", rendered from `.governance/instructions.toml`, a path `tools/policy/guard.py` refuses to an
  agent. TOOL-dDerivedDocket-70 read "on demand" to include an unattended main loop.
  - (a) The owner commits, at a terminal, the rule text "`GATE_SELFTESTS=1` and every slow self-test
    suite run only on the owner's typed opt-in, `slow suites:` in chat; an agent warns that the run is
    owed and never starts it.", and the unit commit carries the `AGENTS.md` render. It is the one
    carrier every session reads, and it is the line the old ruling interpreted.
  - (b) The rule stays. The decision row of S9 and `help/slow-suites.md` define the opt-in, and an
    agent reading only the charter still sees "on demand".
  - (c) Kit line in charter. No owner commit and no edit to `.governance/instructions.toml`. Unit 3
    adds one line inside a `<!-- kit:… -->` block of the one-line "Tools to rely on" region of
    `coding-governance-agents.template.md`, which agents may edit and `tools/policy/guarded-paths.txt`
    does not list, and re-renders `AGENTS.md`. The line reads "A slow self-test suite starts under an
    agent only on the owner's typed `slow suites:` opt-in; without it the agent warns that the run is
    owed." The guarded "on demand only" rule stays, and the new line says whose demand counts.
  - Recommendation: (a).
  RESOLVED (owner, 2026-11-17): (c) Kit line in charter
- **F2 — How is M8's sentence funded, when it takes the method 133 bytes past its 30720 row?** M1 <!-- PINNED -->
  makes every budget move an owner call.
  - (a) The owner raises the byte half to 31744, which is 31 KiB, the KiB-round convention of the rows <!-- PINNED -->
    beside it. The unit edits M1's budget line and its history sentence, and the row in
    `tools/template-size-limits.txt` with a `RAISED 30720 -> 31744` comment above it. That leaves about
    840 bytes after this unit. <!-- PINNED -->
  - (b) No raise. The builder shortens M8 to fit 11 bytes. The shortest wording measured on 2026-11-17 <!-- PINNED -->
    that keeps the rule still adds 30 bytes, so (b) also deletes words another build wrote elsewhere in <!-- PINNED -->
    the method.
  - Recommendation: (a).
  RESOLVED (owner, 2026-11-17): (a) Raise the byte half to 31744
- **F3 — When the flagged bar or a kit's suite verdict is owed and nobody opted in, is the kit work
  done?** The kit Definition-of-Done comments say the work "is not done until" a verdict is in the
  landing report. Under the owner's ruling an agent may only warn.
  - (a) The landing report or wrap-up names the verdict OWED, with the suites it would cover and the
    phrase to type. That warning is the agent's whole duty, and an owed verdict is never read as
    coverage. The carriers of rows 9, 12, 13 and 19 say so.
  - (b) The close holds until the owner opts in. That needs a new close Definition-of-Done item in the
    driver, a new mechanism this unit does not build, and an unattended run touching a kit would never
    land.
  - Recommendation: (a), which is what the owner's words "only to warn" describe.
  RESOLVED (owner, 2026-11-17): (a) Done, the verdict named OWED
- **F4 — Does `AGENTS.md`'s byte row move, when the charter line takes the file to 23375 against its
  23161 row?** The file is 69 bytes over at BASE, so the four raise terms of <!-- PINNED -->
  `tools/template-size-limits.txt` do not let a run raise it: this unit's 145 bytes do not take it <!-- PINNED -->
  past the row. `budgets.enforce` is `warn`, so neither option reds the bar.
  - (a) No raise. The `charter size` leg goes on printing a warning, 214 bytes over instead of 69. <!-- PINNED -->
  - (b) The owner rules the raise, and the unit sets the row to the commit's measured `AGENTS.md`
    count, 23375 if nothing else moves the file first, with no headroom, as the 23161 raise did. The
    unit argues it in place above the row as `RAISED 23161 -> <count>` and records it in
    `memory/DECISIONS.md`. The file stays at 71% of the 32768 bytes a Codex agent reads. <!-- PINNED -->
  - (c) The unit trims 214 bytes elsewhere in the charter. That rewrites rules no unit of this build <!-- PINNED -->
    owns.
  - Recommendation: (b). A standing over-row warning on every bar is read past, and the last
    raise of this row set it at the measured figure. Picking (b) in chat is enough, because the row's
    file is not on `tools/policy/guarded-paths.txt`.
  RESOLVED (owner, 2026-11-17): (b) Raise to measured

## 9. Revision log

- rev-1 · 2026-11-17 · initial draft.
- rev-2 · 2026-11-17 · §2 S10 · §4 "The charter line" · carrier row 22 · render row 22 · Rollout ·
  files touched · §5 · AC8 · AC9 · §7 · F1 (c) · F4 · the owner's F1 pick (c), from
  2026-11-17-prompt-TOOL-aWarnedSuite-3-1-spec-writer.

## 10. Reuse audit

No new mechanism is built, so no seam is extended in code. The seams reused are the carriers
themselves and their existing renderers: `tools/memory-tree/adopt-memory-tree.sh --render`,
`tools/unattended/adopt-unattended.sh`, `tools/roles/render_agents.py --write` and
`tools/playbook/render_playbook.py --render-scope charter`. The carrier population is not typed from
memory: `memory/project/method-carriers.txt` lists the files pointing at the method, and the §4 grep
widened it. `python tools/codebase-map/reuse_lookup.py "instruction carriers that tell an agent to run a slow self-test suite at the close"`
returned only name-stem neighbours (`run`, `run_git`, `derive_self_rel`), none a wording seam, so
no existing seam fits beyond the renderers. The recall query's top hit,
`TOOL-dAlignedCarrier-6`, is the unit that moved the owed notice to VERIFYING, and its §10 terms named
the same carriers this unit rewords.

Recall terms used: `python tools/memory-recall/query.py "where do the method, the spec format and the workflow grounds order the main loop to run suites and RED-first arms at the close" --terms "RED-first owed arm close main loop GATE_SELFTESTS flagged bar on demand carrier"`
