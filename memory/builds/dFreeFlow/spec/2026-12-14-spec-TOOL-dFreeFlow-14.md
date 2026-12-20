# TOOL-dFreeFlow-14 — the closing review's eight mediums and one low, batched: the handed-above skip, the last unit's fold, the spec-writer budget, the missing arms and the build-folder rule

**Status:** CLOSED · rev-3 · 2026-12-14 · node d · Tier-2 · base 71ac11eeb · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md) | log | TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 TOOL-dFreeFlow-13 TOOL-dFreeFlow-15 |
| [2026-12-14-build-TOOL-dFreeFlow-14-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dFreeFlow-14-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dFreeFlow-14-deviation-10.md](../build/2026-12-14-build-TOOL-dFreeFlow-14-deviation-10.md) | deviation | — |
| [2026-12-14-build-TOOL-dFreeFlow-14-deviation-11.md](../build/2026-12-14-build-TOOL-dFreeFlow-14-deviation-11.md) | deviation | — |
| [2026-12-14-build-TOOL-dFreeFlow-14-deviation-12.md](../build/2026-12-14-build-TOOL-dFreeFlow-14-deviation-12.md) | deviation | — |
| [2026-12-14-build-TOOL-dFreeFlow-14-deviation-8.md](../build/2026-12-14-build-TOOL-dFreeFlow-14-deviation-8.md) | deviation | — |
| [2026-12-14-build-TOOL-dFreeFlow-14-deviation-9.md](../build/2026-12-14-build-TOOL-dFreeFlow-14-deviation-9.md) | deviation | — |
| [2026-12-14-build-TOOL-dFreeFlow-14-widen-8.md](../build/2026-12-14-build-TOOL-dFreeFlow-14-widen-8.md) | widen | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-3-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-4-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-4-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-5-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-5-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-6-builder.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-6-builder.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-7-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-7-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-8-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-8-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-brief.md) | research | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-fold.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-fold.md) | research | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-14-pins.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-pins.md) | research | — |
| [2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md](../reviews/2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md) | diff-review | TOOL-dFreeFlow-13 TOOL-dFreeFlow-15 |
| [2026-12-20-build-TOOL-dGradedGrowth-4-widen-reason-correction.md](../../dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-4-widen-reason-correction.md) | log | TOOL-dGradedGrowth-4 |
| [2026-12-20-build-TOOL-dGradedGrowth-5-seen-red.md](../../dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-5-seen-red.md) | log | TOOL-dGradedGrowth-5 TOOL-dFreeFlow-13 TOOL-dFreeFlow-15 |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review of dFreeFlow, round 1, confirmed eight medium findings and one low one,
`2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1`. This unit closes all nine, each as
its finding's Fix states, or as the skeptic's corrected fix states for M4. Each item gets the
left-shift gate its finding names where one fits. Where none fits, §4 gives the reason.

## 2. Scope (IN)

- **S1** — M1. `render_handoff` in `tools/roles/handoff.py` collects, in a set named `handed_reads`,
  every `reads` key whose block it appended, in the pointer branch and in the fact branch. The item
  loop's skip tests that set rather than the declared `reads` keys. An unresolved optional reads key
  then falls through to the item loop's existing branches: refused where the item requires it, and
  named on the `Not supplied, optional:` line otherwise. Arm 51 of the roles suite gains the two rows
  the finding names, which are its left-shift gate. Observed by AC1 and AC2.
- **S2** — M2, the route. The unit harness's `fold` text, and the two main-loop carriers that state
  it, give the last unit of a build a route: the fold runs beside the next dispatch, or before the
  build's close where no dispatch follows. Both renders are re-rendered. Observed by AC3 and AC4.
- **S3** — M2, the left-shift gate. The deviation join reds a builder's deviation record of a
  cutoff build whose unit's spec has not moved past the revision the record departs from. The host
  of the `routed commits name a specced unit` leg folds the count into its exit, so the close's bar
  reds an unfolded record. A plant shows it red and its existing twin shows it green. Observed by
  AC5 and AC6.
- **S4** — M3, the fix. The `budget` of `tools/roles/agents/gov-spec-writer.agent.md` becomes the
  measured bytes of its static block, as unit 2 did for gov-builder. Observed by AC7.
- **S5** — M3, the left-shift gate. Under `budgets.enforce = "warn"`, R5 of
  `tools/roles/check_roles.py` makes a defect of a role whose static block is over its budget and
  whose source grew since the compare base. The `roles catalogue` leg declares that it reads the base.
  Observed by AC8 and AC9.
- **S6** — M4. The driver suite's FF3 filer block gains a record that the `GIT grep` selector picks
  and the record reader declines, and asserts its decline line and that no ask names it. The block's
  comment states the mutation that reds it. Observed by AC10.
- **S7** — M5. The same block gains a loosening record that is staged and never committed, and
  asserts its `in no commit` decline line and that no ask names it. Observed by AC11.
- **S8** — M6. The check suite gains an in-process arm over `pass_commit`: a commit that touches only
  the unit's own deviation record is passed over, and the code commit after it is the one printed.
  A control with another unit's record prints the first commit. Observed by AC12.
- **S9** — M7. The deviation join's fixture gains two plants: a cutoff build whose README opens a
  header that does not parse, and a build whose README has no front matter. Observed by AC13 and
  AC14.
- **S10** — M8. The build suite gains a row running the `proceed-recorded` builder with `passBase`,
  asserting the sentence that admits its own deviation records. Observed by AC15.
- **S11** — L1. The unit harness derives the build folder once, as `BUILD_FOLDER`, which replaces
  `RECORD_FOLDER` and `buildAt`. The record prefix and the fold's folder read that one value. A build
  suite row with a root-level spec path, the finding's left-shift gate, expects a `fold`. Observed by
  AC16.
  **Readers:**
  by name: `tools/workflows/unattended-unit.js`, the only file that spells either name.
  by value: the FF2 and FF3 rows of `tools/workflows/unattended-build.test.sh`, which read the folder
  through the prompt's record path and the `fold` string.
- **S12** — The docs: the fold route and the unfolded-record finding in `help/deviation-close.md`,
  the growth rule in `help/size-caps.md`, and the kit READMEs of the roles, workflows and memory-tree
  kits. Observed by AC17.

## 3. Non-goals (OUT)

- H1 of the same review, the render route's `build.divergence`, which is `TOOL-dFreeFlow-13`'s.
- The left-shift gates of M4 to M8 that the table in §4 marks as not built. Each has its reason
  there, and the main loop files one ask for each.
- A new population for `tools/memory-tree/check-arms.py`, whether Python `except` handlers or
  non-refusal print lines.
- Trimming the spec-writer role's text. §8 F1 holds that choice.
- Pinning the `role-body` cap in `budgets.pinned`. §4 rejects it.
- Any change to `write_deviation_asks`, `pass_commit`, `read_cutoff_builds` or the passBase
  paragraph itself. M4 to M8 add coverage of code that is correct today.
- The deviation record's grammar, fields and closed sets, which dTrueNorth owns.
- `deviation.approval`, `deviation.gate`, dDeclaredLoop and every other deferred chain build.
- Removing the hand-back route, which stays reachable under `build.divergence: hand-back`.
- Gate ceilings, the held self-tests, Claude Code itself and other repositories.

### Edges

- **consumes-from** external — the main loop folds `2026-12-14-build-TOOL-dFreeFlow-4-deviation-2`
  to `-5` into spec 4 through the fold route, before this unit is dispatched. Without that fold, S3's
  check names those four records over the tree, and AC6 reads four lines where it expects none.
- **hands-off** external — after this unit's pass, the main loop mints one deviation record against
  `TOOL-dFreeFlow-3@rev-3` [§5] and folds it into spec 3 in the same records commit, as §4 states
  under M3. Until that commit lands, nothing departs from spec 3, so S3's check has nothing to name.
- **hands-off** external — the main loop files one ask for each left-shift gate the table in §4
  marks as not built, naming its finding and its reason.

## 4. Design

### Where the code was read

The code was read at HEAD `a16aceacb`. The cited blobs are those at HEAD.

| Fact | Where |
|---|---|
| The reads loop names an unresolved optional key in `absent` | `tools/roles/handoff.py@1de36e6d:1403` |
| The item loop's skip tests the declared `reads` keys, `read_keys` | `tools/roles/handoff.py@1de36e6d:1410`, `tools/roles/handoff.py@1de36e6d:1414` |
| The item loop's refusal for a required key, and its `absent` branch | `tools/roles/handoff.py@1de36e6d:1427`, `tools/roles/handoff.py@1de36e6d:1430` |
| A role item with no `inputs` takes its role's `reads` | `tools/loop/loop_lib.py#resolve_item_declaration` |
| Arm 51 and the roles suite's floor | `tools/roles/adopt-roles.test.sh@b7e296e5:3230`, `tools/roles/adopt-roles.test.sh@b7e296e5:170` |
| The fold text, its owing test and its log | `tools/workflows/unattended-unit.js@3abb6488:642`, `tools/workflows/unattended-unit.js@3abb6488:640`, `tools/workflows/unattended-unit.js@3abb6488:656` |
| The record folder pattern, its refusal and the record prefix | `tools/workflows/unattended-unit.js@3abb6488:330`, `tools/workflows/unattended-unit.js@3abb6488:334`, `tools/workflows/unattended-unit.js@3abb6488:341` |
| The second derivation, `buildAt` and `buildDir` | `tools/workflows/unattended-unit.js@3abb6488:634`, `tools/workflows/unattended-unit.js@3abb6488:635` |
| The passBase paragraph's divergence ternary | `tools/workflows/unattended-unit.js@3abb6488:435` |
| The stage-5 fold step and the dispatch bullet's fold sentence | `tools/roles/SKILL.template.md@53d46811:96`, `tools/unattended/VERBS.template.md@46cbdc1b:1389` |
| FF2's proceed-recorded call, and its hand-back passBase row | `tools/workflows/unattended-build.test.sh@aee0b222:3550`, `tools/workflows/unattended-build.test.sh@aee0b222:3570` |
| FF3's fold rows, the merge-back row, and the suite's floor | `tools/workflows/unattended-build.test.sh@aee0b222:1507`, `tools/workflows/unattended-build.test.sh@aee0b222:1529`, `tools/workflows/unattended-build.test.sh@aee0b222:4539` |
| The filer's selector, its reader's `case`, and its `in no commit` branch | `tools/unattended/unattended.sh@426ecf51:14402`, `tools/unattended/unattended.sh@426ecf51:14426`, `tools/unattended/unattended.sh@426ecf51:14431` |
| The FF3 block, its false stated red, and its fixture | `tools/unattended/unattended.test.sh@59287d66:17247`, `tools/unattended/unattended.test.sh@59287d66:17249` |
| The record reader's field pattern | `tools/memory-tree/build_records.py@588abac6:190` |
| The selector's forgiveness of the pass's own records | `tools/unattended/lib-unattended.sh@6e34fa2e:1234`, `tools/unattended/lib-unattended.sh#check_deviation_path` |
| FF2 AC8, the graders' arm, and the in-process call of `pass_commit` | `tools/unattended/check-unattended.test.sh@8fba6a2d:4862`, `tools/unattended/pass-tree.test.sh@fb7f8de7:226` |
| The two handlers of `read_cutoff_builds` | `tools/memory-tree/deviation_join.py@a24b32d2:654`, `tools/memory-tree/deviation_join.py@a24b32d2:657` |
| The parser's two failures: no header, and a header that does not parse | `tools/memory-tree/gen_build_index.py@a5a8adc4:617`, `tools/memory-tree/gen_build_index.py@a5a8adc4:634` |
| The plant tables, the cutoff plants' writer and the stand-alone skip | `tools/memory-tree/deviation_join.py@a24b32d2:1058`, `tools/memory-tree/deviation_join.py@a24b32d2:1076`, `tools/memory-tree/deviation_join.py@a24b32d2:1483`, `tools/memory-tree/deviation_join.py@a24b32d2:1524` |
| The plant exits, the needle arm and the cutoff host arm | `tools/memory-tree/deviation_join.py@a24b32d2:1611`, `tools/memory-tree/deviation_join.py@a24b32d2:1880`, `tools/memory-tree/deviation_join.py@a24b32d2:2030` |
| The host's lines, and the cutoff builds' spec scan | `tools/memory-tree/deviation_join.py#read_host_lines`, `tools/memory-tree/deviation_join.py@a24b32d2:721` |
| A record's join fields, `address`, `hand` and `build` | `tools/memory-tree/deviation_join.py#read_record` |
| R5's budget arm, its warn branch and its defect | `tools/roles/check_roles.py@9559d38b:935`, `tools/roles/check_roles.py@9559d38b:969`, `tools/roles/check_roles.py@9559d38b:978` |
| The roles kit's reach into the policy kit's caps module | `tools/roles/roles_lib.py#read_cap_answer` |
| The compare base, inlined in the policy kit | `tools/policy/policy.py#resolve_compare_base` |
| The spec writer's budget | `tools/roles/agents/gov-spec-writer.agent.md@de295813:19` |
| The `roles catalogue` leg's declaration | `tools/roles/kit.toml@10f7a109:114` |
| The record door a builder mints records through | `tools/workflows/unattended-unit.js@3abb6488:488` |

### M1 — the handed-above skip (S1)

`render_handoff` sets `handed_reads = set()` beside `handed_keys`. The reads loop adds `key` to it
in the pointer branch and in the fact branch, each where it appends the block. The item loop's
`read_keys` and its skip become `if key in handed_reads: above.append(key); continue`. Nothing else
in the item loop moves.

The two consequences the finding names then go away. An optional reads key that does not resolve
reaches the item loop's `elif key not in absent` branch, finds itself already named there, and
stays off the `Handed above:` line. A key that the item requires and the role reads as optional
reaches the `elif not k.endswith("?")` branch and is refused, naming its field tag, as the base
refused it.

**Arm 51's rows.** The finding places them in the `roles render selftest` leg. Arm 51 lives in
`tools/roles/adopt-roles.test.sh`, the `roles adopter self-test` leg, and the rows go there.

- An unresolved-optional row. The arm's fixture is rendered over a brief record with no
  `### Non-goals` sub-head. The `### inputs` body opens ``Handed above: `input:spec`, `card:route`.``,
  and the task's opening names `brief:non-goals` on its `Not supplied, optional:` line.
- An item-stricter-than-role row. After the first row, it appends `item.build.tstrict` for
  gov-builder, whose `inputs` declare `field.input.spec` and `field.brief.non-goals` with no `?`, and
  renders it with the fixture's `layers.toml` moved aside, since `loop_lib` refuses a `field.` input
  where it resolves. Over the same brief, `render` exits 1 naming `field.brief.non-goals`.

Both rows are red at `71634bc75`. The first reads `brief:non-goals` on the `Handed above:` line, and
the second exits 0.

### M2 — the last unit's fold, and the check that catches a missed one (S2, S3)

**The route (S2).** The fold text's first clause becomes:

> Fold this pass's deviation records into its spec beside the next dispatch, never before it, or
> before the build's close where no dispatch follows

The merge-back clause still follows it where `passBase` was given, and the rest of the text is
unchanged. The carriers say the same:

- `tools/roles/SKILL.template.md`, stage 5, step 5 reads "on a return carrying `fold`, act on it as
  it says, beside the next dispatch and never before it, or before the build's close where no
  dispatch follows;". The render is `.claude/skills/build/SKILL.md`.
- `tools/unattended/VERBS.template.md`, the dispatch bullet reads "A child return carrying `fold` is
  acted on as it says, beside the next dispatch, or before `--close` where no dispatch follows:
  launching the spec writer is the act, and waiting on it is not, except before `--close`, where
  the fold commit lands first." The render is `memory/guides/UNATTENDED-VERBS.md`.

The FF3 rows that assert the old wording move with it, the merge-back row at
`tools/workflows/unattended-build.test.sh@aee0b222:1529` among them.

**The check (S3).** A new function in `tools/memory-tree/deviation_join.py`:

```python
def read_unfolded_records(root, records, cutoff_specs):
    """[(record, departed rev, spec path, spec rev)] for each builder's record of a cutoff build whose
    unit's spec has not moved past the revision it departs from (TOOL-dFreeFlow-14 S3).
    WHAT IT DOES NOT CHECK: that a fold rewrote the sections a record names; a spec moved past the
    revision by anything else satisfies it."""
```

Its rule, per record:

1. The record's `hand` is `spec-to-code` and its `address` reads `<unit>@rev-<N>`. Any other record
   is not read, because chain builds and other hand-offs are outside the cutoff population.
2. The unit is a key of `cutoff_specs`, the `{unit: spec path}` of the cutoff builds. A unit with no
   spec there is not read.
3. The spec's header rev is read with `read_header_rev` and the status-header grammar the join
   already reads. Where that rev is `N` or lower, the record is unfolded.

`read_population` puts the cutoff builds' `{unit: spec path}` in its facts as `cutoff_specs`, beside
the `cutoff` count it already returns, from the `cut_specs` it already scans. `read_host_lines`
calls the function on the WHOLE half and prints one line per unfolded record:

```text
deviation:   FAILED — a cutoff build's deviation record is not folded into its spec, <stem> departs from <unit>@rev-<N> and <spec path> reads rev-<M>: fold it, as the unit harness's fold order says
```

It adds their count to the findings it returns, so the leg reds. Under `--fixture`, the plant
`cutoff-unfolded` is a cutoff build `dFixE` whose unit `FIX-dFixE-1` is specced at rev-1, passed,
and then gains a `spec-to-code` record that departs from `FIX-dFixE-1@rev-1`, with no revision. Its
host exits 1 naming the record. The existing plant `cutoff-recorded` is its twin: its record departs
from rev-1 and its spec reads rev-2, so its host stays at exit 0. The plant joins `PLANTS` and
`CUTOFF_PLANTS`, with exit 0 in `PLANT_EXITS` and no `derive_plant_needle` entry, since
`PLANT_EXITS` grades the join's own render and only `read_host_lines` calls `read_unfolded_records`.
The cutoff host arm asserts that exit and its `UNFOLDED_NEEDLE` line.

The predicate was run over the real tree first. At HEAD, 242 deviation records across every build
read a spec at or below the revision they depart from (DERIVED, a scratch probe over `git ls-files`).
That is why the check reads the cutoff builds alone. The only cutoff build at HEAD is dFreeFlow
(`DEVIATION_BUILDS_CUTOFF` is 2026-12-14), and the check names exactly
`2026-12-14-build-TOOL-dFreeFlow-4-deviation-2` to `-5` there, the instance M2 describes.

The leg is no pass leg, so the check grades at the close's bar and the push, never between a pass
and its fold. A fold beside the next dispatch therefore never waits on it.

### M3 — the spec writer's budget, and the growth rule (S4, S5)

**The budget (S4).** The static block measures 9306 bytes at `71634bc75` (PINNED, 2026-12-14),
front matter and carriage returns removed; the review measured the same.
Of that, 4419 bytes are the charter excerpt and 3222 the role's body (PINNED, 2026-12-14). The
`budget` line becomes the measured bytes at the pass, read off R5's own measure. No other byte of the role moves, and its render does
not change, since `budget` does not render.

**The growth rule (S5).** In R5's warn branch, a role over its budget is graded once more:

1. At the first such role, the compare base is read once, through
   `tools/policy/policy.py#resolve_compare_base`. The roles kit reaches that module through the
   `budgets` module `read_cap_answer` already loaded to answer the mode, so no second copy is made.
2. The role source's bytes are compared at the base and in the tree. The `budget:` line is dropped
   and carriage returns are removed on both sides, so raising a budget is never read as growth. A
   source absent at the base reads zero bytes there.
3. Where the source grew, R5 adds the defect `static block is <bytes> bytes, over its <budget>-byte
   ceiling, and its source grew from <base bytes> to <bytes> bytes since <base8> (<why>): trim it or
   raise its budget`. Otherwise the `BUDGET WARN` line prints as it does today.
4. Where the base does not resolve, the `BUDGET WARN` line gains `; growth not graded: <why>`.

Under `refuse` a breach is already a defect, and this rule adds nothing there. A repository row
renders no block and is not graded. The role source must sit inside the repository for `git show`
to read it at the base; otherwise the warn line says growth was not graded.

What it does not check: growth through the charter excerpt or a rules line, which no role diff makes;
a diff that raises a budget beside the growth it covers, which is the explicit act this rule asks
for.

**The leg's declaration.** `tools/roles/kit.toml`'s `roles catalogue` gate leg gains `reads = { base
= "R5 reads the role sources at the compare base to grade an over-budget role's growth under warn
(TOOL-dFreeFlow-14 S5)." }`, and `python tools/run-gates/leg_factory.py --write` re-renders
`tools/gate-legs.json`. That file is on the kickoff manifest's `watch:` line, so the same commit
re-stamps `last-audit` in `memory/guides/SESSION-KICKOFF.md`.

**The record and the fold, handed off (§3 Edges).** After this unit's pass, the main loop mints one
record through `gov_record.py new deviation --build dFreeFlow --unit TOOL-dFreeFlow-3 --caused-by
TOOL-dFreeFlow-14`, with these fields:

| Field | Value |
|---|---|
| Departs from | `TOOL-dFreeFlow-3@rev-3` [§5] |
| Hand-off | `spec-to-code` |
| Before | §5 risks says the role grows by about 300 bytes against its budget of 8660 (PINNED: memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md@c76758a0:344), and that a breach is trimmed at the close bar |
| After | the static block was 8965 bytes at `71ac11eeb` and 9306 after unit 3 (PINNED: memory/builds/dFreeFlow/reviews/2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1.md@286be885:89); nothing was trimmed, and TOOL-dFreeFlow-14 raised the budget to the measured bytes |
| Cause | `review finding` |
| Risk | `loosening` |
| Follow-through | `usage spec-revised` |

The main loop folds the record into spec 3 through a `FOLD:` record, which corrects §5's risk line,
and commits the record and the fold together. The record is loosening, so the close files its ask
for the owner.

### M4 and M5 — the filer's two declines (S6, S7)

The skeptic's corrected fix proposes a record with a duplicated field. Measured at HEAD, that is not
enough: `build_records.py read` prints each field line it finds, refusals included, and the filer
takes the first `Risk:` line. A record with a duplicated `Cause` and one `- **Risk:** loosening`
line reads `Risk: loosening`, so it is filed. The record that the selector picks and the reader
declines duplicates `Risk` itself: `- **Risk:** editorial` first, then `- **Risk:** loosening`. The
selector matches the second line, and the reader's first `Risk:` line is `editorial`.

A new block follows the FF3 block, over the same sliced filer and the same fixture tree at its three
committed records, with `resolve_kit_dir` restored:

- deviation-4 of `TOOL-tFix-1`, whose `Risk` lines read `editorial` then `loosening`, committed;
- deviation-5 of `TOOL-tFix-1`, `Risk` `loosening`, added with `git add` and never committed.

The block asserts these lines and counts:

| Assertion | Text |
|---|---|
| M4's decline | `deviations: 2026-12-14-build-TOOL-tFix-1-deviation-4 · Risk reads 'editorial', not filed` |
| M5's decline | `deviations: 2026-12-14-build-TOOL-tFix-1-deviation-5 · in no commit, so no revert names its pass; not filed` |
| The count | `deviations: 5 record(s) of tFix, 2 loosening or breaking, 2 filed or reused` |
| No ask names either | the backlog file carries neither `deviation-4 of unit` nor `deviation-5 of unit` |

Its stated red is the reader's `case` removed, which files deviation-4 as a third ask. M5's stated
red is the `[ -z "$sha" ]` branch removed, which files deviation-5 with an empty revert sha. The FF3
block's comment at `tools/unattended/unattended.test.sh@59287d66:17247` stops claiming a red under
a widened selector. It states that AC1's arms red with the call removed or the revert sha wrong, and
that the new block reds with the reader's `case` removed.

### M6 — the selector's forgiveness (S8)

An arm beside FF2 AC8 in `tools/unattended/check-unattended.test.sh`, over that fixture's run with
the run-state file under its build tRun and a dispatch row for `ARCH-tRun-1` naming its one work
file. After the anchor it commits (a), touching only that unit's own deviation record, the path
FF2 AC8 names `FF2_REC`. It then commits (b), touching that work file. Each commit's subject names
the unit. It calls `pass_commit` with the anchor, `ARCH-tRun-1` and that run-state path, in a
subshell that sources the kit's driver `unattended.sh`, which sources `lib-unattended.sh`, as
`tools/unattended/pass-tree.test.sh@fb7f8de7:226` does under its suite's driver, and asserts (b)'s
sha. Its control gives (a) the record of `ARCH-tRun-2` instead and asserts (a)'s sha. It is red with `check_deviation_path` cut
from the selector, under which (a) is printed.

### M7 — the two README plants (S9)

| Plant | Build and unit | README | Exit | Assertion |
|---|---|---|---|---|
| `cutoff-stale` | `dFixS`, `FIX-dFixS-1` | opens `---`, then `  slug: dFixS` indented | 2 | needle "memory/builds/dFixS/README.md opens a front-matter header that does not parse" |
| `cutoff-nofm` | `dFixN`, `FIX-dFixN-1` | `# dFixN` with no front matter | 0 | no member names `FIX-dFixN-1`, and the host exits 0 |

`cutoff-stale` joins `CUTOFF_PLANTS`, whose branch of `add_plant` writes its README, and
`UNMEASURED_PLANTS`, so it is left out of the composed run and expects exit 2. `build_fixture` still
writes its plant over the base: it skips `add_plant` only for the two design-key plants.
`cutoff-nofm` joins `PLANTS` and `CUTOFF_PLANTS` with exit 0, and the cutoff host arm reads it as
it reads `cutoff-before`. Each plant specs its unit at rev-1, passes it and revises it to rev-2
with no record, so a README read as a member would red. The first is red with the StaleHeader
handler changed to `continue`. The second is red with the `Problem` handler raising.

### M8 — the passBase sentence (S10)

A row after FF2 AC3 in `tools/workflows/unattended-build.test.sh` runs `FF2_PR` with
`"passBase":"abc1234","writes":"P1"`. It asserts that the prompt carries ``Write no path outside it
but this unit's own deviation records,`` followed by the record path under the fixture build's
`build/` folder, ending `-build-A-tBFix-1-deviation-<n>.md`. It also asserts that the prompt does
not carry `Write no path outside it. Where`. With FF2 AC3's hand-back passBase row, which is
byte-identical to the base harness, both values of the paragraph now have a row. It is red with the
ternary collapsed to the hand-back text.

### L1 — one build folder (S11)

```js
// TOOL-dFreeFlow-14 S11 - THE BUILD FOLDER, derived once from `specPath`: `<prefix>builds/<slug>/`, the
// prefix empty where the spec path opens at `builds/`. Group 2 is the `spec/` the record refusal needs.
const BUILD_FOLDER = new RegExp('^(.*?(?:^|/)builds/' + String(cfg.slug).replace(/[.*+?^${}()|[\]\\]/g, '\\$&') +
  '/)(spec/)?').exec(String(cfg.specPath))
```

The proceed-recorded refusal tests `!(BUILD_FOLDER && BUILD_FOLDER[2])`, so its words and its cases
are unchanged. `recordPrefix` is `BUILD_FOLDER[1]` under proceed-recorded and `''` otherwise, as
today. `buildDir` is `BUILD_FOLDER ? BUILD_FOLDER[1] : ''`, and `buildAt` goes. A spec path that
holds the folder twice is read at its first, where `buildAt` read it at its first too.

The new row in `tools/workflows/unattended-build.test.sh` runs the proceed-recorded child with
`specPath` "builds/tBFix/spec/s1.md" and a committed return. It expects `fold` naming
`:(glob)builds/tBFix/build/*-build-A-tBFix-1-deviation-*.md` and the log `fold: ordered`. At
`71634bc75` the return carries no `fold`, and the log says the path lies under no `builds/tBFix/`
folder.

### The left-shift gates

| Item | The gate the finding names | Here |
|---|---|---|
| M1 | arm 51 gains the unresolved-optional row and the item-stricter row | built, S1 |
| M2 | a close-time check beside the join reds a record newer than its spec's last revision | built, S3 |
| M3 | the `roles catalogue` leg reds a diff growing an over-budget role, under warn too | built, S5 |
| M4 | the `harness arms` leg lists each decline string of the filer and requires an assertion | not built |
| M5 | the same as M4 | not built |
| M6 | one arm per site where a spec names one forgiven set shared by several sites | not built |
| M7 | the `harness arms` leg covers each `except` handler of the deviation join | not built |
| M8 | the build self-test requires a row per divergence value wherever a prompt branches on it | not built |
| L1 | a build self-test row with an empty memory-root prefix | built, S11 |

The reasons for each gate not built:

- **M4 and M5.** `tools/memory-tree/check-arms.py` grades `fail` branches and `exit 1` or
  `status=1` sites, and the filer returns 0 on every path by its spec. Its declines are print lines,
  not refusals. A population of print lines has no discriminating predicate: the driver alone holds
  1291 `printf` or `echo` lines (DERIVED, `grep -c` at HEAD).
- **M6.** "A spec names one forgiven set" is prose in a spec. No machine reader joins a spec's claim
  to the code sites it names.
- **M7.** The arms gate states that Python refusals are outside its population, by its docstring.
  Admitting `except` handlers is a new signature, with its own pins, floors and selftest, and the
  deviation join alone holds 36 `except` lines (DERIVED, `grep -c` at HEAD).
- **M8.** The harness branches on the divergence value at nine sites (DERIVED, `grep -n
  "divergence ==="` at HEAD), each a bare condition or ternary. A gate that pairs rows with sites
  needs the sites declared beside the code, which is the typed inventory the derive rule forbids. S10
  closes the one paragraph whose second value had no row.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `handed_reads` | Python local | none |
| `read_unfolded_records` | Python function | the lexicon's `py.function` cell, `read` verb (checked with `--suggest`, OK) |
| `cutoff_specs` | key of the join's facts | none |
| `cutoff-unfolded`, `cutoff-stale`, `cutoff-nofm` | fixture plants | `PLANT_EXITS` |
| `BUILD_FOLDER` | JS constant | none: the lexicon grades definitions |
| `item.build.tstrict` | fixture loop item | the fixture's loop definition |

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/check_roles.py`
- `tools/roles/kit.toml`
- `tools/gate-legs.json`, re-rendered by `python tools/run-gates/leg_factory.py --write`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp alone
- `tools/roles/agents/gov-spec-writer.agent.md`
- `tools/roles/README.md`
- `tools/roles/SKILL.template.md`
- `.claude/skills/build/SKILL.md`
- `tools/workflows/unattended-unit.js`
- `tools/workflows/unattended-build.test.sh`
- `tools/workflows/README.md`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/check-unattended.test.sh`
- `tools/memory-tree/deviation_join.py`
- `tools/memory-tree/README.md`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator with `--write`
  for the new function
- `help/deviation-close.md`
- `help/size-caps.md`

### Alternatives rejected

- **Pin `role-body` in `budgets.pinned` as M3's gate.** It needs no code, but it reds any role over
  its budget, and the budget prices the charter excerpt too. At HEAD, the rendered blocks against
  each `budget` put gov-builder at 0 bytes of headroom and gov-orienter at 1 (DERIVED). An `AGENTS.md`
  facts edit would then red the bar for a role nobody touched. It would also change the owner's
  policy file for one cap.
- **Carry the compare-base block inline in the roles kit.** The policy kit already carries it, and
  R5 already loads that kit's `budgets` module to read the mode. A third inline copy would add a
  parity row for nothing.
- **Have `--close` refuse an unfolded record.** The routed-commits leg already hosts the join at the
  close and the push, and a second reader in the driver would be two answers to one question.
- **Let this unit's builder write the unit-3 record.** The record's `<n>` is minted at write time, so
  the dispatch could not name its path. A builder records its own spec's mismatches, and this record
  is about spec 3. The main loop already writes fold records, so the record rides that commit.
- **A duplicated non-`Risk` field for M4's fixture.** Measured above: it is filed.
- **Grade every build's records with S3's check.** 242 records (DERIVED, the probe under M2) outside
  the cutoff population would red, from builds that never had a fold route.

## 5. Production-readiness checklist

- **security** — No new write path. The join, the roles checker and the harness each read more and
  write nothing new. R5's `git show` takes a base sha and a tracked path that git resolves.
- **perf / scale** — S3 reads one spec text per cutoff unit holding a builder's record, two units
  at HEAD (DERIVED). S5 spawns one `git show` per over-budget role under warn, none at HEAD once S4
  lands (DERIVED). The harness change is string work.
- **error / empty / loading states** — An unresolved compare base prints its reason on the warn line.
  A record whose unit has no spec in the cutoff map is not read. A role source outside the repository
  is not graded and says so.
- **observability** — One `FAILED` line per unfolded record under the host's `deviation:` lines. R5's
  growth defect names both byte counts and the base. The harness logs `fold: ordered` for a
  root-level spec path.
- **risks** — The write sets of this unit and `TOOL-dFreeFlow-13` meet at `tools/roles/handoff.py`,
  `tools/roles/check_roles.py`, `tools/roles/adopt-roles.test.sh` and `tools/roles/README.md`, as
  13's spec lists them. Order 6 after 13's order 5 sequences them, so this pass reads 13's landed
  edits and its citations above are re-read there. Unit 13 may also move
  gov-builder's block, which sits at its budget. S5 only reds growth under warn, so a block that 13
  left over budget with its source unchanged since the base stays a warning here. S3 reds the bar
  until the folds §3 names land.
- **testing** — The New arms in §7, each seen red by the main loop at the close before it is seen
  green.
- **migration** — None. S3 reads the cutoff builds alone, and S5 grades growth from the base on, so
  no landed role or record is retroactively red.
- **user docs** — `help/deviation-close.md` and `help/size-caps.md`, and the three kit READMEs (S12).

## 6. Acceptance criteria

- **AC1** — When arm 51's fixture is rendered with `handoff.py render --role gov-builder --item
  item.build.tpass` over a brief record holding no `### Non-goals`, it exits 0. Its `### inputs` body
  opens ``Handed above: `input:spec`, `card:route`.``, and its opening's `Not supplied, optional:`
  line names `brief:non-goals`.
  Red when: the skip tests the declared `reads` keys, as at `71634bc75`, and the line names
  `brief:non-goals`.
- **AC2** — When the same fixture renders `--item item.build.tstrict`, whose `inputs` declare
  `field.brief.non-goals` with no `?`, over the same brief, `render` exits 1 and its stderr names
  `field.brief.non-goals`.
  Red when: the key is skipped as handed above, so the render exits 0, as at `71634bc75`.
- **AC3** — When a scratch `node -e` probe evaluates `tools/workflows/unattended-unit.js` under stub
  hooks, as the build suite's `run_wf` does, with a committed return, `fold` carries `or before the
  build's close where no dispatch follows`. With `passBase` given, it carries `where no dispatch
  follows, once the pass's worktree is merged back.`
  Red when: the fold text names no route for the last unit.
- **AC4** — When `grep -c` counts `where no dispatch follows` in `tools/roles/SKILL.template.md`,
  `.claude/skills/build/SKILL.md`, `tools/unattended/VERBS.template.md` and
  `memory/guides/UNATTENDED-VERBS.md`, each prints 1 or more. `bash tools/roles/adopt-roles.sh
  --check` and `bash tools/unattended/adopt-unattended.sh --check` each exit 0.
  Red when: a template moved and its render did not.
- **AC5** — When `python tools/memory-tree/deviation_join.py --fixture --plant cutoff-unfolded --host
  routed-commits` runs, it exits 1 and prints `is not folded into its spec`, naming the plant's record
  and `FIX-dFixE-1@rev-1`. The same command with `--plant cutoff-recorded` exits 0 and prints no such
  line.
  Red when: `read_host_lines` does not call `read_unfolded_records`, and the unfolded plant exits 0.
  fixture: built by the join in a scratch repository; the unattended kit resolves beside it.
- **AC6** — When `python tools/memory-tree/deviation_join.py --host routed-commits` runs over the
  tree at the pass before its commit, it prints no `is not folded into its spec` line, and its summary
  counts `cutoff builds 1`; from that commit to this spec's fold, it names only the pass's
  records against `TOOL-dFreeFlow-14@rev-2`.
  Red when: spec 4 is still at rev-2, and the check names four records of `TOOL-dFreeFlow-4`.
  fixture: the real tree, after the main loop's fold of spec 4 (§3 Edges).
- **AC7** — When the rendered `.claude/agents/gov-spec-writer.md` is measured with its front matter
  and carriage returns removed (`awk` then `tr -d '\r'` then `wc -c`), the bytes equal the `budget:`
  value in `tools/roles/agents/gov-spec-writer.agent.md`.
  Red when: the budget stays 8660 under a 9306-byte block.
  figure: the bytes are DERIVED at observation.
- **AC8** — When `tools/roles/check_roles.py` runs in a scratch repository holding the roles and
  policy kits, `budgets.enforce = "warn"` committed, and a fetched `origin/main`, it grades a role
  whose source grew past its budget since that base with exit 1 and one R5 line naming the role,
  `grew from` and the base. With only that role's `budget:` lowered below its block, the source
  otherwise unchanged, it exits 0 and prints `BUDGET WARN` for it.
  Red when: the growth rule is cut from R5's warn branch, and the grown role exits 0.
  fixture: built by the probe; no such repository is in the tree.
- **AC9** — When `grep` reads the `roles catalogue` row of `tools/gate-legs.json`, it carries a
  `reads` object with a `base` member. The commit that changed it re-stamps
  `memory/guides/SESSION-KICKOFF.md`'s `last-audit` at its parent, by the stamp rule `sha = HEAD on
  any branch`.
  Red when: `tools/roles/kit.toml` moved and `tools/gate-legs.json` was not re-rendered.
- **AC10** — When the sliced `write_deviation_asks tFix` runs, as spec 3's AC1 runs it, over the FF3
  fixture plus a committed deviation-4 whose `Risk` lines read `editorial` then `loosening`, it
  prints `deviations: 2026-12-14-build-TOOL-tFix-1-deviation-4 · Risk reads 'editorial', not filed`,
  and no ask names deviation-4.
  Red when: the reader's `case "$risk" in loosening | breaking` is removed, and deviation-4 is filed.
- **AC11** — When the same call runs with deviation-5, `Risk` `loosening`, staged with `git add` and
  never committed, it prints `deviations: 2026-12-14-build-TOOL-tFix-1-deviation-5 · in no commit, so
  no revert names its pass; not filed`, no ask names deviation-5, and the count line reads
  `deviations: 5 record(s) of tFix, 2 loosening or breaking, 2 filed or reused`.
  Red when: the `[ -z "$sha" ]` branch is removed, and an ask carries `git revert --no-edit` with an
  empty sha.
- **AC12** — When `pass_commit` runs with an anchor, `ARCH-tRun-1` and the run-state path in a subshell
  sourcing `tools/unattended/unattended.sh`, which sources its library, over a scratch run whose
  commit (a) touches only `ARCH-tRun-1`'s own deviation record and whose commit (b) touches its work
  file, it prints (b)'s sha. When (a) carries `ARCH-tRun-2`'s record instead, it prints (a)'s sha.
  Red when: the selector's call to `check_deviation_path` is cut back to `*) _pleft=1; break ;;`, and
  (a) is printed.
- **AC13** — When `python tools/memory-tree/deviation_join.py --fixture --plant cutoff-stale` runs, it
  exits 2 and names "memory/builds/dFixS/README.md opens a front-matter header that does not parse".
  Red when: the StaleHeader handler of `read_cutoff_builds` is changed to `continue`.
- **AC14** — When the same command runs with `--plant cutoff-nofm`, it exits 0, no member's address
  names `FIX-dFixN-1`, and the plant's host exits 0.
  Red when: the `gen_build_index.Problem` handler raises, and the plant exits 2.
- **AC15** — When the AC3 probe runs `FF2_PR`'s arguments with `"passBase":"abc1234","writes":"P1"`,
  the prompt carries ``Write no path outside it but this unit's own deviation records,`` followed by
  a record path under the fixture build's `build/` folder ending `-build-A-tBFix-1-deviation-<n>.md`.
  It does not carry `Write no path outside it. Where`.
  Red when: the passBase paragraph's ternary is collapsed to the hand-back text.
- **AC16** — When the AC3 probe runs the proceed-recorded child with `specPath`
  "builds/tBFix/spec/s1.md" and a committed return, the result carries `fold` naming
  `:(glob)builds/tBFix/build/*-build-A-tBFix-1-deviation-*.md`, and the log carries `fold: ordered`.
  Red when: `buildDir` is derived from `indexOf('/builds/')`, as at `71634bc75`, and no `fold` is
  returned.
- **AC17** — When `grep` reads the docs, `help/deviation-close.md` names the route `before the
  build's close` and the `is not folded into its spec` finding. `help/size-caps.md` and
  `tools/roles/README.md` name R5's growth rule under warn. `tools/workflows/README.md` names the
  fold's last-unit route. `tools/memory-tree/README.md`'s `deviation_join.py` row names
  `read_unfolded_records` and the three new plants.
  Red when: a page still says a fold runs only beside the next dispatch.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `roles catalogue` · `roles render wiring` · `roles adopter self-test` · `unattended kit gate` · `unattended skill wiring` · `workflow script syntax` · `unattended-build self-test` · `routed commits name a specced unit` · `routed-commits selftest` · `spawn-guard self-test` · `policy fixtures` · `kickoff-manifest ratchet` · `docs` · `check-wiring self-test` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test`

New arm: `tools/roles/adopt-roles.test.sh` · covers AC1 AC2 · arm 51's fixture over a brief with no Non-goals, and an item stricter than its role; red with the skip testing the declared `reads` keys · `FLOOR_ASSERTIONS`, by the rows added
New arm: `tools/roles/adopt-roles.test.sh` · covers AC8 · a fixture with a fetched `origin/main`, a grown over-budget role and a role over budget by its lowered `budget:` alone; red with the growth rule cut · `FLOOR_ASSERTIONS`, by the rows added
New arm: `tools/workflows/unattended-build.test.sh` · covers AC3 AC15 AC16 · the child under `run_wf` with the last-unit clause, the proceed-recorded passBase row and the root-level spec path; red with each change reverted · `FLOOR_ASSERTIONS`, by the rows added
New arm: `tools/unattended/unattended.test.sh` · covers AC10 AC11 · the sliced filer over deviation-4 and the staged deviation-5; red with the reader's `case` removed, then with the `in no commit` branch removed · `FLOOR_ASSERTIONS` and the floor of the shard holding the block
New arm: `tools/unattended/check-unattended.test.sh` · covers AC12 · `pass_commit` over an own-record commit and its control; red with the selector's forgiveness cut · `FLOOR_ASSERTIONS` and the floor of the shard holding the arm
New arm: `tools/memory-tree/deviation_join.py` · covers AC5 AC13 AC14 · the plants `cutoff-unfolded`, `cutoff-stale` and `cutoff-nofm` under `run_plant_arms`; red with the host's call removed, then each handler swapped · none

The three slow suites, `tools/unattended/unattended.test.sh`, `tools/unattended/check-unattended.test.sh`
and `tools/workflows/unattended-build.test.sh`, run only on the owner's typed opt-in. The roles suite
and the plants run directly, outside any pass, by the main loop at the close, which runs the merge
bar once after every unit is terminal.

## 8. Open questions

- **F1** — Does M3 trim the spec-writer role back under 8660 bytes (PINNED: tools/roles/agents/gov-spec-writer.agent.md@de295813:19),
  or raise its budget to the measured block?
  (a) Raise the budget to the measured bytes, as unit 2 raised gov-builder's. Every line of the role
  stays, the ceiling becomes explicit, and S5 then reds any further growth under warn. The record
  handed off in §3 is `loosening`, so the close files its ask for the owner.
  (b) Trim the role's own body by at least 646 bytes, about a fifth of its 3222 bytes (PINNED,
  2026-12-14). The 8660 ceiling stays, but the cut is a redesign of a role's instructions that the
  review did not ask for, and its record would still be needed.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-14, delegated): (a), the budget is raised to the measured block.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the promotion brief `2026-12-14-prompt-TOOL-dFreeFlow-14-brief`
  and the review record `2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1`, grounded at
  `a16aceacb`.
- rev-2 · 2026-12-14 · §4 §8 §10 · pins the seven facts the pinned-facts arm found unpinned, each on
  its own line with its source: `9306 bytes`, `300 bytes`, `8965 bytes`, `0 bytes`, `242 records`,
  `8660 bytes` and `8892 bytes`; M3's absent-source value is spelled `zero bytes`, a design value and
  no measure, per 2026-12-14-prompt-TOOL-dFreeFlow-14-pins; no design change.
- rev-3 · 2026-12-14 · §4 · fold: the cutoff host arm asserts `cutoff-unfolded`, per
  2026-12-14-build-TOOL-dFreeFlow-14-deviation-8; no design change.
- rev-3 · 2026-12-14 · §4 · fold: the tstrict row moves `layers.toml` aside, per
  2026-12-14-build-TOOL-dFreeFlow-14-deviation-9; no design change.
- rev-3 · 2026-12-14 · §6 · AC9 · fold: `last-audit` stamps the commit's parent, per
  2026-12-14-build-TOOL-dFreeFlow-14-deviation-10; no design change.
- rev-3 · 2026-12-14 · §4 · §6 · AC12 · fold: the subshell sources the driver, per
  2026-12-14-build-TOOL-dFreeFlow-14-deviation-11; no design change.
- rev-3 · 2026-12-14 · §6 · AC6 · fold: the zero is read before the commit, per
  2026-12-14-build-TOOL-dFreeFlow-14-deviation-12; no design change.

## 10. Reuse audit

The seams extended: `tools/roles/handoff.py#render_handoff`'s reads loop and item loop, by one set;
`tools/memory-tree/deviation_join.py#read_host_lines`, the host's finding count, and its cutoff
population's `cut_specs`; R5's warn branch in `tools/roles/check_roles.py`, through the `budgets`
module `tools/roles/roles_lib.py#read_cap_answer` already loads, and
`tools/policy/policy.py#resolve_compare_base`; and the harness's existing folder pattern, made the
one derivation. `python tools/codebase-map/reuse_lookup.py "compare a file against the merge base to
tell whether a diff grew it"` ranked `resolve_compare_base` among its first three seams, with copies
in the policy, memory-tree and gate-lint kits, which is how the policy kit's copy was chosen.
`python tools/codebase-map/reuse_lookup.py "a deviation record whose spec has no later revision, the
fold owed"` ranked the record readers, `read_records` and `read_record` in
`tools/memory-tree/deviation_join.py` among them, and no join of a record to a later revision, so the
check is a new function over the records the join already reads. Every arm reuses its suite's
existing fixture: arm 51's, FF3's sliced filer, FF2 AC8's run, the cutoff plants' writer and
`run_wf`. The recall query below found `TOOL-aSparedSpawn-14`'s growth budget beside the arms
floors, a ratchet over refusal counts rather than role bytes, and the deviation record
`2026-11-23-build-TOOL-dBoundRoles-26-deviation-262`'s measure of the spec writer at 8892 bytes (PINNED: memory/builds/dBoundRoles/build/2026-11-23-build-TOOL-dBoundRoles-26-deviation-262.md@b98e1ff8:8)
over its 8660 budget, so the breach S4 closes predates unit 3, and gov-builder's and gov-orienter's
budgets were raised to their measures after it.

Recall terms used: deviation fold spec revision rev budget role-body BUDGET WARN compare base cutoff build arm plant
