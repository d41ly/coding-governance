# TOOL-dIndexedDesign-52 — the standalone `--design-exit` opt-in reader refuses a present undated value and a conf it cannot evaluate, as the driver does

**Status:** CLOSED · rev-5 · 2026-12-27 · node d · Tier-2 · base 04fefcde · streams tooling · order 20 · advances TOOL-dIndexedDesign-17

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dIndexedDesign-1-agent-ledger.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-47-promoted-fix-return.md](../build/2026-10-28-build-TOOL-dIndexedDesign-47-promoted-fix-return.md) | research | TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-53 |
| [2026-10-28-build-TOOL-dIndexedDesign-52-deviation-521.md](../build/2026-10-28-build-TOOL-dIndexedDesign-52-deviation-521.md) | deviation | — |
| [2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-parents-crosscheck.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md](../build/2026-11-05-build-TOOL-dIndexedDesign-1-reground-returns.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-11-05-build-TOOL-dIndexedDesign-52-deviation-522.md](../build/2026-11-05-build-TOOL-dIndexedDesign-52-deviation-522.md) | deviation | — |
| [2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv](../build/2026-12-26-build-TOOL-dIndexedDesign-1-role-metrics.tsv) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-53 |
| [2026-12-27-build-TOOL-dIndexedDesign-52-1-acceptance-ledger.md](../build/2026-12-27-build-TOOL-dIndexedDesign-52-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-TOOL-dIndexedDesign-52-deviation-642.md](../build/2026-12-27-build-TOOL-dIndexedDesign-52-deviation-642.md) | deviation | — |
| [2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md](../build/2026-12-28-build-TOOL-dIndexedDesign-1-runlog-5d8f444b.md) | log | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-47-promoted-fix-brief.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-47-promoted-fix-brief.md) | research | TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-53 |
| [2026-10-28-prompt-TOOL-dIndexedDesign-52-1-spec-writer.md](../prompts/2026-10-28-prompt-TOOL-dIndexedDesign-52-1-spec-writer.md) | journal | — |
| [2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md](../prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md) | research | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-46 |
| [2026-12-26-prompt-TOOL-dIndexedDesign-52-build-brief.md](../prompts/2026-12-26-prompt-TOOL-dIndexedDesign-52-build-brief.md) | research | — |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round1.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-53 |
| [2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-dIndexedDesign-1-diff-review-round2.md) | diff-review | TOOL-dIndexedDesign-1 TOOL-dIndexedDesign-2 TOOL-dIndexedDesign-3 TOOL-dIndexedDesign-4 TOOL-dIndexedDesign-5 TOOL-dIndexedDesign-6 TOOL-dIndexedDesign-7 TOOL-dIndexedDesign-8 TOOL-dIndexedDesign-9 TOOL-dIndexedDesign-10 TOOL-dIndexedDesign-11 TOOL-dIndexedDesign-12 TOOL-dIndexedDesign-13 TOOL-dIndexedDesign-14 TOOL-dIndexedDesign-15 TOOL-dIndexedDesign-16 TOOL-dIndexedDesign-20 TOOL-dIndexedDesign-31 TOOL-dIndexedDesign-32 TOOL-dIndexedDesign-33 TOOL-dIndexedDesign-34 TOOL-dIndexedDesign-35 TOOL-dIndexedDesign-36 TOOL-dIndexedDesign-37 TOOL-dIndexedDesign-38 TOOL-dIndexedDesign-39 TOOL-dIndexedDesign-40 TOOL-dIndexedDesign-41 TOOL-dIndexedDesign-42 TOOL-dIndexedDesign-43 TOOL-dIndexedDesign-44 TOOL-dIndexedDesign-45 TOOL-dIndexedDesign-46 TOOL-dIndexedDesign-47 TOOL-dIndexedDesign-48 TOOL-dIndexedDesign-49 TOOL-dIndexedDesign-50 TOOL-dIndexedDesign-51 TOOL-dIndexedDesign-53 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of units 39 to 46
(`memory/builds/dIndexedDesign/reviews/2026-10-28-review-TOOL-dIndexedDesign-39-spec-audit-round1.md`)
confirmed finding **id 26 at HIGH**, report item **H4**, the item's only id. Report item M4, ids 6 and 11,
is the same reading at MEDIUM and is batched into `TOOL-dIndexedDesign-53`. `TOOL-dIndexedDesign-46` S11
says `check_spec_audit_declared` applies the driver's dated rule, then says "An undated value reads
absent", and says nothing of a conf it cannot evaluate. The driver does the opposite, in
`tools/unattended/unattended.sh#check_authorization`. It refuses a present README `spec-audit:` value that is
not a date of four, two and two digits, such as `2026-10-01`, a bare one shown as `(empty)`, with `fail 52`.
It refuses a conf blob not evaluated to its end with `fail 55`, and a non-date `SPEC_AUDIT_DEFAULT` with
`fail 54`. Unit 46 AC9 makes `spec-audit: yes` printing no lens line the green result, so a standalone
`--design-exit` certifies "no audit owed" for a build whose owner tried to opt in.

This unit takes the report's sound fix. The reader answers each input class as the driver does, and only
a missing key reads absent. It repairs `TOOL-dIndexedDesign-46` and takes order 20, one above unit 46's 19.

## 2. Scope (IN)

- **S1** — An act ahead of this unit's order, in unit 46's pass commit. `check_spec_audit_declared` in
  `tools/memory-tree/gen_build_index.py` answers, under `review.design` `opt-in`, by the table in §4
  Data model, which supersedes unit 46 S11's "An undated value reads absent". That table is the
  `opt-in` branch of TOOL-dDeclaredLoop-19 S8's table, the one branch that reads the README and the
  default; under `owed`, `owed-above-tier` or `off`, unit 46 S11 decides from `review.design` before
  either is read, so no value of theirs refuses (§8 F1). A refusal makes `--design-exit` exit 2 and print the key, its
  source, `readme` or `project`, and the value. Unit 38 S22 already treats an exit other than 0 or 1 as a
  refusal. Unit 46's Edges block names this, and its builder reads it there. Observed by AC1 and AC2.
- **S2** — The conf read the driver's way. The `.unattended.conf` blob unit 46 S11 reads is evaluated by
  `bash` with the driver's sentinel: the key blanked first, the blob `eval`ed, two newlines, then a
  `printf "OK %s"` of the key on a descriptor the blob does not redirect. No sentinel means the read was
  cut short, which is a refusal and never absent. Observed by AC2.
- **S3** — Unit 46 AC9's second case reads "over a README carrying `spec-audit: yes`, `--design-exit`
  exits 2 naming `spec-audit`". Unit 46's acceptance ledger carries the note `TOOL-dIndexedDesign-52 S3`
  under AC9's answer. Observed by AC3.

## 3. Non-goals (OUT)

- The `review.design` source, which unit 3 reads and unit 46 S11 reads first, as TOOL-dDeclaredLoop-19
  S8 orders it: unchanged; §4's table is its `opt-in` branch.
- Unit 46 §8 F1's claim about AC9, the bare-line case's own record and a parity arm against the driver:
  report ids 6 and 11, MEDIUM, in `TOOL-dIndexedDesign-53`.
- The driver's `check_authorization`: unchanged; it is the reference this reader matches under `opt-in`.

### Edges

- **consumes-from** `TOOL-dIndexedDesign-46` — S11's `check_spec_audit_declared` and AC9, which S1 restates in that unit's pass commit and S3 supersedes (id 26)
- **consumes-from** `TOOL-dIndexedDesign-38` — S3's `check_spec_audit_declared` and S22's reading of a `--design-exit` exit 2 as a refusal, on which S1's exit rests (id 26)
- **consumes-from** external — the opt-in table, whose `opt-in` branch §4's table answers, landed as `tools/loop/breakpoints.py#read_stage_review`
- **hands-off** `TOOL-dIndexedDesign-53` — the restated reader, which that unit's parity arm runs beside the driver over one fixture set, and AC9's claim in unit 46 §8 F1 (ids 6 and 11)

## 4. Design

### Evidence

All of it is in `tools/unattended/unattended.sh#check_authorization`, read at `04fefcde5c`.

- A present non-date README value is `fail 52`, because read as absent it "would silently opt a build out",
  and a bare `spec-audit:` is shown as `(empty)` so it refuses too.
- `SPEC_AUDIT_DEFAULT` is consulted only when the README has no `spec-audit:` line at all, at the
  default-branch side of BASE. The blob is evaluated with the sentinel, `fail 55` where it is absent, and a
  non-date value is `fail 54`.
- Those refusals run before `review.design` is read, so the driver refuses a malformed key under every value
  of it. `read_design_review` then lets `owed` or `not-owed` decide over the date read.
- Last, where nothing above owes the audit, the owner's placed `spec audit`, a disposition record in the
  build's `build/` folder at the same revision, declares it with the source `placement`.
- The driver's comment names the bug class a sed-style reader hits: two readers of one config, one
  re-derived, which read `KEY='v'`, a trailing comment and a last-wins pair differently.

### Data model

The table is the `opt-in` row of TOOL-dDeclaredLoop-19 S8's table (its §4 "The opt-in"):
`review.design` is read first, and under any other value no README or conf value is read, so none
refuses here. A row reading absent then takes the placed `spec audit` record unit 46 S11 reads last.

| Input | Driver | This reader |
|---|---|---|
| README `spec-audit:` a date shaped like `2026-10-01` | declared, readme | declared, readme |
| README `spec-audit:` any other value, empty included | `fail 52` | exit 2, `readme` |
| no README line; conf key a date | declared, project | declared, project |
| no README line; conf key any other non-empty value | `fail 54` | exit 2, `project` |
| no README line; conf blob not evaluated to its end | `fail 55` | exit 2, `project` |
| no README line; no conf, or the key blank | absent | absent |

### Inventory

Minted: no identifier. The refusal text names the existing keys `spec-audit` and `SPEC_AUDIT_DEFAULT`.

### Migration

None: no build has run the standalone reader.

### Rollout

S1 and S2 land in unit 46's pass, order 19. Unit 46's Edges block names them. S3 and AC1 to AC3 are this
unit's own pass at order 20, alone at that order.

### Files touched (estimate)

- `tools/memory-tree/gen_build_index.py`: S1 and S2, in unit 46's pass, and its selftest arm
- `memory/builds/dIndexedDesign/build/`: S3's ledger note

### Alternatives rejected

- **Parse the conf with a line regex.** Lost to the driver's own comment: such a reader reads quoting,
  trailing comments and a last-wins pair differently from the shell, the two-readers class.
- **Call the driver for its derived value.** `--authorization` needs a run-state file, and the
  standalone `--design-exit` runs outside a run, which is why unit 46 §8 F1 chose the reader.
- **Refuse a malformed key under every `review.design` value, as the driver does.** Lost to AC1's `off` case
  (§8 F1).
- **Drop the claim that S11 matches the driver.** Admitted by id 6's skeptic, but it leaves this finding
  open.

## 5. Production-readiness checklist

- security — closes a fail-open: an owner's malformed opt-in now refuses instead of reading absent.
- perf / scale — one `bash` evaluation of one small blob per run.
- error / empty / loading states — every non-date value and a cut-short read refuse, naming the source.
- observability — the refusal prints the key, its source and the value.
- risks — the sentinel idiom has two copies, the driver's and this reader's. The parity arm in
  `TOOL-dIndexedDesign-53` runs both over one fixture set, so they cannot drift silently.
- testing — AC1 and AC2 over scratch fixture repositories, AC3 by a ledger grep.
- migration — none.
- user docs — none under `help/`: the standalone reader has no page of its own.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/gen_build_index.py --design-exit dFix` runs under
  `with-spec-audit` over a fixture README carrying `spec-audit: yes`, and again over one carrying a bare
  `spec-audit:`, it exits 2 each time, printing `spec-audit`, `readme` and the value, `(empty)` for the
  bare line. Over a README carrying `spec-audit: 2026-10-01` it prints a lens line. Over the
  `spec-audit: yes` README with a `.governance/policy.toml` setting `review.design = "off"`, it neither
  exits 2 nor prints a lens line.
  Red when: an undated value reads absent or declared, a dated one refuses, or a README value refuses
  under `off`.
  fixture: scratch repositories under `%TEMP%/tfix-52`, which the tree does not hold today, their build `dFix`,
  since the design view admits a build whose slug opens with `d` alone and the opt-in of any other is never read.
- **AC2** — When the fixture README carries no `spec-audit:` line and its `.unattended.conf` declares
  `SPEC_AUDIT_DEFAULT="soon"`, `--design-exit` exits 2 naming `SPEC_AUDIT_DEFAULT` and `project`. When the
  conf holds `return 0` before the key, it exits 2 naming the read as cut short. When the conf declares
  `SPEC_AUDIT_DEFAULT="2026-10-01"` followed by a last line `false`, it prints a lens line.
  Red when: a cut-short read reads absent, or a conf ending in `false` refuses.
- **AC3** — When `grep -n "TOOL-dIndexedDesign-52 S3"` runs over unit 46's acceptance ledger, it prints
  the note under AC9's answer, naming `spec-audit: yes`.
  Red when: the note is missing or stands as its own `- AC` line.

## 7. Gates

`build-index selftest` · `tier2-review self-test` · `policy fixtures` · `memory hygiene` · `recall floor` · `recall floor arms` · `branch-guard self-test` · `govkit selftest`

New arm: tools/memory-tree/gen_build_index.py · covers AC1 AC2 · the undated README values, the undated default and the cut-short conf, staged by reading an undated value as absent · none

## 8. Open questions

- **F1 — The driver refuses a malformed README value or default before it reads `review.design`: does this
  reader too?** Options: (a) §4's table as it stands, `review.design` read first and a README or conf value read
  only under `opt-in`; (b) refuse a malformed value under every `review.design` value. (b) fails AC1's `off`
  case as written, so veto 1 discards it. What (a) leaves is a standalone `--design-exit` that answers over a
  build whose malformed key the driver's preflight refuses, so no unattended run of that build reads it.
  RESOLVED (agent, 2026-12-26, delegated): (a). options: (a) > (b) · pick: (a) · admitted-by: principle.p18 ·
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-28 · initial draft, promoted from the round-1 spec audit of units 39 to 46, id 26
  (HIGH, item H4), on its sound fix, repairing TOOL-dIndexedDesign-46 S11 and AC9.
- rev-2 · 2026-11-05 · §2 S1 · §3 non-goals, Edges · §4 Data model · §6 AC1 · the restatement of
  TOOL-dIndexedDesign-46 S11's reader follows its rev-3: §4's table is the `opt-in` branch of
  TOOL-dDeclaredLoop-19 S8's table, `review.design` read first, and AC1 plants `off` with a present
  README key, by the brief prompts/2026-11-05-prompt-TOOL-dIndexedDesign-1-parents-reground.md
- rev-3 · 2026-12-04 · §3 Edges · the opt-in edge re-cites `tools/loop/breakpoints.py#read_stage_review`, landed, and drops the wait, by the brief 2026-12-04-prompt-TOOL-dIndexedDesign-1-askfold-brief and the record 2026-12-04-build-TOOL-dIndexedDesign-1-askfold, rows 39.
- rev-4 · 2026-12-26 · §1 · §2 S1 · §3 Non-goals · §4 Evidence, Data model, Alternatives rejected · §7 · §8 F1 · §10 · the driver's reads re-cited by symbol; it refuses a malformed key before `review.design` is read, which F1 states and leaves, and it reads a fourth source, the owner's placed `spec audit`; the third conf reader is `tools/hooks/scratch-guard.js#readConfKey`; the leg line gains `branch-guard self-test` and `govkit selftest`, by the brief 2026-12-26-prompt-TOOL-dIndexedDesign-1-reground-brief.
- rev-5 · 2026-12-27 · §6 AC1 · folds `2026-12-27-build-TOOL-dIndexedDesign-52-deviation-642` against the pass commit f8d6de0bd5: the probe reads the chain build `dFix`, whose slug the design view's row grammar admits, in place of one it refuses, and the code is unchanged, by `2026-12-26-prompt-TOOL-dIndexedDesign-53-fold`.

## 10. Reuse audit

The seam is the driver's own read in `tools/unattended/unattended.sh#check_authorization`:
S1's table is its verdicts and S2 is its sentinel idiom. The probe
`python tools/codebase-map/reuse_lookup.py "evaluate a shell conf blob to its end and refuse when the read is cut short"`
(retired since by TOOL-dLinkedLibrary-3) ranked `read`, `read_text`, `load_conf` and `parse_conf`. Each parses a conf as text, the reading the
driver's comment rejects, so no existing python seam fits. `tools/hooks/scratch-guard.js#readConfKey`,
which `tools/workflows/spec-audit-optin.js` calls for this key, is a third reader, in JavaScript, and cannot
be called from the generator.

Recall terms used: `python tools/memory-recall/query.py "how does the driver read SPEC_AUDIT_DEFAULT and refuse an undated opt-in" --terms "SPEC_AUDIT_DEFAULT spec-audit dated opt-in fail 52 fail 54 fail 55 sentinel evaluated to the end check_authorization"`
