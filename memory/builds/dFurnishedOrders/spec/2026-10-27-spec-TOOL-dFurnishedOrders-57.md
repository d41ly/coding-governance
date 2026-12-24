# TOOL-dFurnishedOrders-57 — unit 50's reach read from the spec-token checker itself: the `govkit selftest <- ` tokens its `[guards]` rows print over the whole resolved guard, and every waiver row keyed to one of them

**Status:** CLOSED · rev-6 · 2026-12-24 · node d · Tier-2 · base 5647189e · streams tooling · order 29 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-57-deviation-571.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-57-deviation-571.md) | deviation | — |
| [2026-10-27-build-TOOL-dFurnishedOrders-57-deviation-572.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-57-deviation-572.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-23-build-TOOL-dFurnishedOrders-57-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-57-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-57-deviation-863.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-57-deviation-863.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-57-deviation-864.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-57-deviation-864.md) | deviation | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-52-landed-minors.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-52-landed-minors.md) | research | TOOL-dFurnishedOrders-52 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-57-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-57-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-57-closing-folds.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-57-closing-folds.md) | research | — |
| [2026-12-24-prompt-TOOL-dFurnishedOrders-57-1-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dFurnishedOrders-57-1-spec-writer.md) | log | — |
| [2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-6 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-50-spec-audit-round1.md`)
confirmed finding **id 23 at HIGH**, report item **H2**. No other id shares that item.

As audited, `TOOL-dFurnishedOrders-50` S3 limited its reach to paths that trip "a `govkit selftest` home
row", while the checker names a spec's first declared path that trips ANY joined guard of the leg
(`tools/check-spec-tokens.py#derive_guarded_legs`). The guard also holds rows for the sources of the flat
`kickoff-manifest` entry (`tools/govkit/entries/kickoff-manifest.kit.toml`). So the checker printed tokens on
`skills/session-kickoff/` paths where unit 50's table keyed others. Rows keyed that way waive nothing and go
stale, which reds, while the real hits stay unwaived.

Unit 50 was restated before it was built, and its pass read the reach from the checker's own rows. So the
finding is closed in the tree at `ec8714d53a`. This unit, one step after it (order 29), observes that the rows,
the asks and the record agree with what the checker prints.

## 2. Scope (IN)

Each item is read against `ec8714d53a`, where `TOOL-dFurnishedOrders-50` is landed. "Held" means the item stands
there, so the pass owes its observation alone. All five are held, and nothing is left to build.

The whole-tree run of the checker is the argv of the `spec tokens (a spec's own names resolve)` leg, which a
builder role does not run. So the main loop takes each such run over the pass's commit and hands its lines over,
as it did for unit 50 AC3. The pass writes them into its ledger beside its own reads.

- **S1** — The reach is what the checker prints. Held; the pass owes its observation alone. The population is
  every `[guards]` row that `python tools/check-spec-tokens.py --list` prints, as `HIT` or `WAIVED`, whose token
  starts `govkit selftest <- `. The checker reads the leg's whole guard but the rows broad enough for its
  `BROAD_LEG_FLOOR`. The token is taken as printed, never re-derived by a probe. Observed by AC1.
- **S2** — Every waiver row keyed to a printed token. Held; the pass owes its observation alone. Unit 50's pass
  wrote its rows of `memory/project/spec-token-waivers.txt` from the checker's hits, and the main loop's run over
  that tree printed no unwaived `[guards]` hit and no stale row. Each row whose token starts
  `govkit selftest <- ` carries a token S1 prints for another build's spec, and each such token has one row.
  Observed by AC1 and AC2.
- **S3** — The keys the finding named are gone. Held; the pass owes its observation alone. No row is keyed to
  `tools/unattended/.unattended.conf.example` or to `tools/unattended/VERBS.template.md`, and the two
  `skills/session-kickoff/` tokens the finding printed each have a row. Observed by AC1.
- **S4** — The asks and the record follow the reach. Held; the pass owes its observation alone. Unit 50's pass
  filed `TOOL-dFurnishedOrders-68` for build aOrientedCast and `TOOL-dFurnishedOrders-69` for aScoutedSeam, each
  with its `SEV` and `KEEP` rows. Its deviation record of the widening names the rows it added. Every reached spec
  outside this build whose token that widening added sits in one of the two builds. The older row for
  `tools/memory-tree/.memory-tree.conf.example` is DEPL-dBlankedReceipt-4's, and no ask of this build names it. No
  count rose past the record, so no second one is owed. Observed by AC3.
- **S5** — Keyed at unit 50's own pass. Held; the pass owes its observation alone. That branch is the one that
  ran: the rows of S2 stand in unit 50's commit, and this pass re-keys nothing. Observed by AC1.

## 3. Non-goals (OUT)

- Revising another build's spec. The README refuses that write.
- Which homes the guard holds, and whether the broad set moves: unit 50 S1 and S2.
- A waiver row or an ask for a spec authored after unit 50's commit. The close's `spec tokens` leg names it, and
  the main loop disposes of it by unit 50's rule.
- AC2's and S3's other re-typings (the broad-set count and the join's reader): the minors batch
  `TOOL-dFurnishedOrders-58` (id 19), which reads S1's population.
- The report's left-shift gate (a spec-lint on waiver rows proposed without a `--list` run): no
  clause of this build names it.
- An answer in unit 50's ledger. Its AC3 was written on S1's reach and answered as written.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-50` — S3's reach, S5's waiver rows and asks and AC3, whose population S1 reads from the checker and whose keys S2 holds to its tokens (id 23)
- **hands-off** `TOOL-dFurnishedOrders-58` — S1's population, the checker's printed `govkit selftest <- ` tokens, which unit 58 reads for unit 50 AC3 and for the reach of the `govkit selftest` row it adds (ids 23, 19 and 24)
- **hands-off** `TOOL-dFurnishedOrders-60` — S1, S4, AC1, §4 and §5, the reach, its record and its risk line, which unit 60 S4 to S9 settle (ids 8, 11, 17, 12, 13 and 23 of the eighth audit)
- **hands-off** `TOOL-dFurnishedOrders-61` — S1's reader and §5's empty-reach rule, which unit 61 S14 runs at each gaining commit and its parent (id 28 of the ninth audit)

## 4. Design

### The reach, as the pass reads it

```
reach   := [(spec, token) for each `HIT` or `WAIVED` `[guards]` row of
            `check-spec-tokens.py --list`, token starting "govkit selftest <- "]   S1, by the main loop
waivers := rows of spec-token-waivers.txt whose token starts "govkit selftest <- "
require   {token of reach on another build's spec} == {token of waivers}           S2
require   each reached spec whose row unit 50 wrote sits in a build asks 68 and 69 name   S4
```

The reach is read at the pass and typed nowhere: the checker prints it, the ledger holds the rows, and the pass's
own ledger quotes the lines it was handed.

### What it does not check

- A spec that writes under a guarded path and never declares it. The join reads Files touched as
  written, and so does S1.
- This build's own specs. Unit 50 S4 gives them the leg rather than a waiver row.
- Whether the older `.memory-tree.conf.example` row still owes an ask. It is another build's disposal.

### Inventory

None: no name, id, row or record is minted.

### Migration

None: no row moves.

### Rollout

Live at landing, at order 29, beside `TOOL-dFurnishedOrders-52`, with which it shares no written path. `--dispatch`
runs the spec-token checker over the live tree and refuses on a red. So a unit 50 pass that had keyed its rows
wrong would have refused every unit at order 29, this one included, and the keying had to land with unit 50.

### Files touched (estimate)

- `memory/builds/dFurnishedOrders/build/2026-12-23-build-TOOL-dFurnishedOrders-57-1-acceptance-ledger.md`

### Alternatives rejected

- **Widen unit 50 S3's own rule to every row of the guard.** It is still a second copy of the join,
  which can drift from the leg it certifies, as the report's id 19 measured.
- **Key the rows by every tripping path of each spec.** The join names one path per missing leg, so
  every other row goes stale and reds.

## 5. Production-readiness checklist

- security — no surface moves, and no waiver row is added.
- perf / scale — three checker runs by the main loop, none in a gate.
- error / empty / loading states — an empty reach leaves no `govkit selftest <- ` row, and S2 then
  requires none.
- observability — no row moves. The reason column of each row unit 50 wrote names its widen record, which
  carries the unit id and cites asks `TOOL-dFurnishedOrders-68` and `TOOL-dFurnishedOrders-69`, and those
  name the specs.
- risks — a spec authored elsewhere after unit 50's commit enters the reach. The close's `spec tokens` leg
  names it, and the main loop disposes of it the same way.
- testing — AC1 to AC3 by checker runs and greps; no new suite arm.
- migration — none.
- user docs — none: no user-facing step changes.

## 6. Acceptance criteria

- **AC1** — When `python tools/check-spec-tokens.py` runs on the pass tip, it prints no line naming a
  `[guards]` token that starts `govkit selftest <- ` and no `STALE` line naming one. Under `--list`, the set of
  tokens starting `govkit selftest <- ` on `WAIVED` `[guards]` rows equals the set of rows of
  `memory/project/spec-token-waivers.txt` that start so. Two of those rows end in
  `skills/session-kickoff/manifest-check.sh` and `skills/session-kickoff/SKILL.md`, and none ends in
  `.unattended.conf.example` or `VERBS.template.md`. `git log -S` over the ledger names unit 50's commit for the
  first two.
  Red when: a waiver row is keyed to a token the checker never prints, or a printed token has no row. It observes
  S1, S2, S3 and S5, held at `ec8714d53a`.
  permission: the two checker runs are observed by the main loop, since the command is a leg's argv.
  figure: the reach is DERIVED from the checker's output; none is PINNED.
- **AC2** — When the same checker runs in a scratch clone of the tip with one `govkit selftest <- `
  row removed from `memory/project/spec-token-waivers.txt` and committed, it prints that token as an
  unwaived `[guards]` hit and exits 1. With one such row's path replaced by
  `tools/unattended/VERBS.template.md`, it prints that row as `STALE`.
  Red when: the criterion reads green while the checker reds. It observes S2, held at `ec8714d53a`.
  permission: observed by the main loop, as AC1's runs are.
  fixture: a scratch clone under `%TEMP%`.
- **AC3** — When `grep -n "govkit selftest" memory/builds/dFurnishedOrders/BACKLOG.md` runs, each build AC1's reach
  names through a row unit 50's commit wrote has an ask row naming every such spec of that build. The one
  `govkit selftest <- ` row that commit did not write is the `.memory-tree.conf.example` row, and AC1's lines name
  no spec of the two asked builds under it.
  Red when: a reached spec carries a row unit 50 wrote that no ask will cure. It observes S4, held at
  `ec8714d53a`.

## 7. Gates

`spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms` · `memory hygiene`

The close's `spec tokens` leg is the whole-tree reading of AC1.

## 8. Open questions

- **F1 — Where does unit 50's reach come from?** Options: (a) the checker's own `--list` rows; (b)
  unit 50 S3's probe, widened to every guard row; (c) unit 50 S3 as audited. (c) keys tokens the
  checker never prints (the finding). (b) is a second copy of the join that can drift. (a) is the
  leg's own reading, and unit 50 S3 reads it since its restatement. RESOLVED (agent, 2026-10-27, delegated): (a),
  rung 3, the skeptic-judged fix of id 23 ("have AC3 run `check-spec-tokens.py` ... and grade its printed
  `[guards]` tokens"). widens: none · relaxes: none
- **F2 — When are the rows keyed?** Options: (a) at unit 50's pass; (b) only at this pass. (b) leaves
  `--dispatch` red over order 29, this unit included (§4 "Rollout"). RESOLVED (agent, 2026-10-27, delegated): (a),
  rung 3, M2's sub-spec agreement rule. Unit 50's pass keyed them, so nothing is left to re-key. widens: none ·
  relaxes: none
- **F3 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-6 promotions, id 23
  (HIGH, item H2).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-60, promoted from the spec audit of the round-7 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-53-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-61, promoted from the spec audit of the round-8 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-59-spec-audit-round1.md`); nothing else moved.
- rev-4 · 2026-12-03 · §4 Migration · the line citation of the waiver ledger, past the file's end at 7c685cecc, reworded to name the precedent row by its key; nothing else moved, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-15-reground-brief, no row of the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck naming this spec.
- rev-5 · 2026-12-23 · §1 to §8, §10 · re-grounded on unit 50 at `ec8714d53a`: its pass keyed the rows by the checker's own tokens and filed the two asks, so all five items read held and the pass writes its ledger alone; the dated table of the reach goes, since the checker prints it and one of its rows was wrong; no second record is owed, so no record number is typed; the main loop takes the whole-tree checker runs; AC3 reads the rows unit 50 wrote; the lexicon leg leaves the leg line, since no code is written; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-52-landed-minors.
- rev-6 · 2026-12-24 · §5 observability, §10 · folds the deviation records of the built unit `2026-12-23-build-TOOL-dFurnishedOrders-57-deviation-863` (a waiver's reason column names its widen record) and `2026-12-23-build-TOOL-dFurnishedOrders-57-deviation-864` (the `[guards]` token is read from the checker), by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-57-closing-folds.

## 10. Reuse audit

The seams read, at `ec8714d53a`; the unit extends none:

- The guards join, `tools/check-spec-tokens.py#derive_guarded_legs`, and its `--list` rows, the leg's own
  reading, for S1.
- The `[guards]` waiver token, a leg and a path, as `tools/check-spec-tokens.py#scan_live_spec` composes it,
  for S2. The header of `memory/project/spec-token-waivers.txt` states no token grammar.
- Unit 50 S5's ask, `SEV` and `KEEP` rows, for S4.

No existing seam fits a reader of the checker's tokens, and none is built. The recall probe returned
TOOL-dGroundRules-109 to -111, the deviation records of TOOL-dGroundRules-18, -25 and -67 and TOOL-dTrueNorth-12,
and TOOL-dGroundRules-67 §4, whose re-key states the one-path-per-missing-leg rule S2 keys by. None disagrees with
source.

Recall terms used: `python tools/memory-recall/query.py "how is a guard widening's reach keyed to
the spec-token checker's own printed tokens" --terms "guards join waiver row composite token first
tripping path list HIT WAIVED stale re-key spec-token-waivers"`
