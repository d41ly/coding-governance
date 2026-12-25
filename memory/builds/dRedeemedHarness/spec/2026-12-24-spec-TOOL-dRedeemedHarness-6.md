# TOOL-dRedeemedHarness-6 — the build-harness suite reads the harness as it is, and the unit harness's failed return leads with its identity

**Status:** CLOSED · rev-3 · 2026-12-25 · node d · Tier-2 · base ecaffd7a · streams tooling · order 6 · closes TOOL-aLevelledCopy-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-agent-ledger.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-reuse-scout.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-1-runlog-b6580b5c.md) | log | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-build-TOOL-dRedeemedHarness-6-acceptance-ledger.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-6-acceptance-ledger.md) | journal | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-6-deviation-18.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-6-deviation-18.md) | deviation | — |
| [2026-12-25-build-TOOL-dRedeemedHarness-6-widen-4.md](../build/2026-12-25-build-TOOL-dRedeemedHarness-6-widen-4.md) | widen | — |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-1-spec-brief.md) | research | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-24-prompt-TOOL-dRedeemedHarness-2-leg-line-revision.md](../prompts/2026-12-24-prompt-TOOL-dRedeemedHarness-2-leg-line-revision.md) | research | TOOL-dRedeemedHarness-2 |
| [2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md](../prompts/2026-12-25-prompt-TOOL-dRedeemedHarness-7-fold.md) | research | TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |
| [2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md](../reviews/2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1.md) | diff-review | TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11 |

<!-- /gen:spec-records -->

## 1. Goal

The `unattended-build self-test` suite prints 62 `FAIL` lines on the daily held run 51577803004, a count
PINNED from that log. Two of them are a defect of `unattended-unit.js`. The other 60 are the suite
reading labels, prompts, fixtures and citations that moved. This unit fixes each at its cause and drops
no arm.

## 2. Scope (IN)

- **S1** — The runner `run_wf` in `tools/workflows/unattended-build.test.sh` strips the input print where
  the harness writes it: a ` · #<8 hex>` segment directly before the label's last segment. The `label:`
  trace line and the whole-label lookup of the returns map then read as they did. Observed by AC1.
- **S2** — `tools/workflows/unattended-unit.js` returns `identity` as its first key on every return, the
  one for a builder that returned nothing included. Observed by AC2.
- **S3** — Three prompt expectations follow the rendered prompts: `C two blockers`, `DL32 AC8` and
  `MT the synthesis prompt`. Each keeps the property it graded. Observed by AC3.
- **S4** — The `DGR10` fixture whose policy reader answers a non-integer stubs that answer for
  `runtime.agents-in-flight` alone and leaves every other question to the real reader. Observed by AC4.
- **S5** — `RA6-2` and the adopter half of `RA7-3` grade citations the unattended Skill still makes: the
  runtime kit's `run.py` and `next.py`. `seed_unattended_kit` stops copying hook fragments and scripts
  that kit no longer ships. Observed by AC5.
- **S6** — The `DBR90` static check reads one call at a time, names the stage of a call whose label is a
  constant, and grades the prompt units the call renders. Its staged break wraps the record call alone.
  Observed by AC6 and AC7.

## 3. Non-goals (OUT)

- No change to where a label carries its print. `TOOL-dWellOiledMachine-90` S17 put it before the stage
  on purpose, so the stage stays the last segment.
- No change to `unattended-build.template.js`, its render, or any prompt text.
- No change to the two adopters or to `check-protocol-parity.test.sh`.
- No removed arm and no lowered floor.
- No edit to `tools/workflows/tier2-review.test.sh`. Its runner holds the same stale pattern, but its
  suite's asks belong to other builds and are outside this mandate.
- No kit version move, which the landing's mint makes.

### Edges

- **consumes-from** external — `TOOL-dWellOiledMachine-90` S17, landed: the print's place in the label.
- **hands-off** external — the ask closes when `unattended-build self-test` is green on the daily held
  job at the default branch's tip. That run comes after the landing.
- **hands-off** external — the same stale label pattern in the runner of
  `tools/workflows/tier2-review.test.sh`, for the build that answers that suite's held red.

## 4. Design

### Verdict per group

The counts are PINNED from the log of run 51577803004.

| Group | `FAIL` lines | Wrong side | Cause |
|---|---|---|---|
| `scratch:`, `fan:`, `closes:`, `one dead writer`, `R2-E`, `GH33`, and `OC27` AC6 and AC7 | 50 | the arms' runner | S1 |
| `OC27 AC14`, two modes | 2 | the harness | S2 |
| `C two blockers`, `DL32 AC8`, `MT the synthesis prompt` | 3 | the arms' text | S3 |
| `DGR10 ...naming the answer` | 1 | the arm's fixture | S4 |
| `RA6-2`, `RA7-3` | 5 | the arms' subject | S5 |
| `DBR90 AC4 a record wrapped again` | 1 | the suite's checker | S6 |

No refusal was lost. The unplaceable-path throw, the dead-writer report and the scratch clauses are all
in the harness today. The suite missed them because a returns key spelling a whole label no longer
matched, so the double answered for the wrong writer, and a prompt read by its label found nothing.

A probe on 2026-12-24 ran 79 of the arms from the S1 and S2 groups in scratch. With the shipped runner
they printed the log's own failures. With S1's pattern alone, only the two `OC27 AC14` lines stayed red.

### S1 — the label

`renderKeptLabel` in the `gov_returns_js` block writes `<slug> · <scope> · #<print> · <stage>`
(`tools/workflows/unattended-unit.js@fcd0edc8e075:147`). The runner still strips a print at the label's
end (`tools/workflows/unattended-build.test.sh@027f69316fb9:399`). The replacement is:

```js
const full = ((opts && opts.label) || "(unlabelled)").replace(/ · #[0-9a-f]{8}(?= · [^·]*$)/, "")
```

The comment above it states the new place. The old alternative is not kept, because no spawn writes it.

### S2 — the unit harness's return

The return spreads `renderDeferral(...)` before `identity`, so a dead builder's return opens with
`exit`. `identity: identity,` moves above that spread. No other key moves. The build harness already
leads its deferred return with its identity, which the passing `OC27 AC15` arm reads.

### S3 — the three texts

| Arm | New needle | Property kept |
|---|---|---|
| `C two blockers` | `` --blockers 2  `Return` `` | the command ends at the blocker count, with no counts after it |
| `DL32 AC8` | the same command, then `` --blockers 0  `Return` `` | the zero-blocker round is recorded bare |
| `MT the synthesis prompt` | ``Return JSON {path, items, summary, `twinFlags`}`` | the prompt asks for the item list |

The third `Return` arm, `C zero blockers, nothing standing`, reads a unit that opens with a bare `Return`
and stays as it is.

### S4 — the policy stub

The stub answers `abc` to every question. The renderer now asks the memory-tree kit for the slug class
first, that kit reads the policy too, and the render refuses there. The stub becomes the real
`policy.py` with a guard written above its first line: when the arguments are `get` and
`runtime.agents-in-flight`, it prints `abc` and exits 0. The probe then printed the refusal the arm
names, at exit 2, and wrote no harness.

### S5 — the Skill's citations

Since `TOOL-dWellOiledMachine-28` the Skill's template cites no file of the workflows kit. It cites
`{{TOOL_ROOT}}runtime/run.py` and `{{TOOL_ROOT}}runtime/next.py`. The property under test still holds for
those: a citation follows the install receipt, and an unsafe receipt path is refused by name.

- A `RT_DIR` resolved by `resolve_kit_dir "$_rkd_py" runtime run.py "$HERE"` joins the suite's other
  sibling kits, with its last segment as `RTK`. No kit name is typed in a layout.
- `build_renamed` copies `run.py` and `next.py` to `scripts/rt/` and writes one receipt row for each.
- `RA6-2` counts `scripts/rt/run.py` once, `scripts/rt/next.py` once and `scripts/$RTK/` never.
- `RA7-3` places `run.py` at `q r/run.py` in its second receipt row, and expects the adopter's refusal to
  name `{{TOOL_ROOT}}$RTK/run.py`. Its first row, for the protocol, is unchanged.
- `seed_unattended_kit` loses the copies of `*.fragment.json` and `*.js` and the settings file built from
  them. The unattended kit ships neither, and the adopter's `--check` exits 0 without that file.

The probe ran the `RA6` block and `RA7-1` to `RA7-3` with these edits, and every arm passed.

### S6 — the re-run check

The check asks which stages the harness re-runs and whether a re-run stage orders a write. It splits the
source at each `await runWithRetries(` and reads up to the next `renderAgentLabel(`. Two moves broke it.

- Three calls now have the shape its staged `sed` rewrites, so the break wraps the commit and the
  disposal too.
- A prompt is now a rendered unit, so the words it looks for are no longer in the call. In the probe, a
  `git commit` order planted in the `subjects-rest` unit passed it in silence.

The check is rewritten in place, still inside `DBR90_JS`:

1. It takes the text of one call, from its opening parenthesis to the one that closes it.
2. It names the stage from the call's `renderAgentLabel(...)`. Where the call passes
   `renderKeptLabel(<name>...)`, it reads that constant's own declaration.
3. It grades the call's text. Where the first argument is a constant, it adds that declaration and the
   constants its slots name, `GROUND` excepted.
4. It adds the text of every `harness.` prompt unit those lines name, read from the `PROMPTS` region of
   the same source.
5. The write words stay as they are, and `DRIVER` also matches its slot spelling `{driver}`.

The staged break becomes a `sed` addressed to the line holding `keptRecord !== undefined`. The expected
two lines do not change. One arm is added: a source with `git commit` planted in the `subjects-rest`
unit is named `subjects is re-run and names git write`. The probe read both shipped templates clean and
named the record, the commit and the disposal when each was wrapped.

What the check still does not see: a write ordered in other words, and a value more than one constant
away from the prompt.

### Inventory

All of it is suite-local, in `tools/workflows/unattended-build.test.sh`.

| Minted | Kind |
|---|---|
| `RT_DIR`, `RTK` | shell variables |
| `readCall`, `readConst`, `readUnit` | functions inside `DBR90_JS` |

### Files touched (estimate)

`tools/workflows/unattended-build.test.sh` · `tools/workflows/unattended-unit.js` ·
`memory/project/shell-role.txt` ·
`memory/builds/dRedeemedHarness/build/2026-12-25-build-TOOL-dRedeemedHarness-6-widen-4.md`

Each shell file is held at its recorded count of code lines, and the S6 checker, quoted inside the suite, adds
more lines than the settings loop S5 removes. So the widen record raises the suite's row from 3153 to 3183
(PINNED 2026-12-25). The comments that named the fragments, the nine receipt rows and the cited line numbers
are rewritten with the arms they describe.

### Alternatives rejected

| Alternative | Why not |
|---|---|
| Move the print back to the label's end | Undoes a landed decision, and re-keys every kept return |
| Spell the print in each arm | The print changes with every prompt edit |
| Drop `RA6-2` and `RA7-3`'s adopter half | The adopter still resolves citations through the receipt, and nothing else grades it |
| Expect three wrapped stages from `DBR90 AC4` | It would bless a check that names the wrong stage and reads no prompt |

## 5. Production-readiness checklist

- security — no new write path or surface; the refusals the arms grade are unchanged.
- perf / scale — the suite gains one short `node` run.
- error / empty / loading states — a dead builder's return keeps every key and changes only their order.
- observability — the first key of every unit return names the run again.
- risks — a reader that takes the unit return's first key as `exit` would break; the readers go by key name.
- testing — direct probes at the pass, and the suite on the daily held job.
- migration — N/A — no stored state changes.
- user docs — N/A — no page under `help/` states the return's key order or the suite's internals.

## 6. Acceptance criteria

- **AC1** — When a scratch copy of the suite's `run_wf` and its fixtures drives
  `tools/workflows/unattended-build.js`, no `label:` trace line holds ` #`, and the `scratch:`, `fan:`,
  `closes:`, `one dead writer`, `GH33` and `OC27 AC6` assertions all print `ok`.
  Red when: the pattern strips a print at the label's end only, which reds every arm of
  section 4's first group.
- **AC2** — When the same runner drives `tools/workflows/unattended-unit.js` with a builder that returns
  nothing, in each mode, the `RESULT` line opens with `{"identity":"tBFix · A-tBFix-1 · build",`.
  Red when: the deferral's keys are spread before `identity`.
- **AC3** — When the runner prints the record prompt at two blockers, the record prompt at zero blockers
  under `specTarget` `highs`, and the synthesis prompt of `tools/workflows/tier2-review.js`, each holds
  its new needle from section 4.
  Red when: a prompt puts exit counts after a bare blocker count, or stops asking for `items`.
- **AC4** — When `--render` runs in a scratch layout whose policy reader answers `abc` for
  `runtime.agents-in-flight` alone, it exits 2, prints `answered 'abc' for runtime.agents-in-flight` and
  writes no `unattended-build.js`.
  Red when: the stub answers `abc` to every question, where the slug-class refusal comes first.
- **AC5** — When `tools/unattended/adopt-unattended.sh` runs in a scratch layout whose receipt places the
  runtime kit at `scripts/rt/`, the rendered Skill names `run.py` and `next.py` under that folder
  once each, and `--check` exits 0. With `run.py` placed in a folder named `q r` it exits 2, names that
  citation and writes no Skill.
  Red when: the adopter's `render_kit_cites` or `check_kit_cites` call is taken out.
- **AC6** — When the rewritten `DBR90_JS` reads `tools/workflows/unattended-build.template.js` with stage
  `subjects`, and `tools/workflows/tier2-review.template.js` with its three stages, it prints nothing.
  With the record call wrapped, it prints `record is re-run and names DRIVER` and
  `record is re-run and not declared`, and nothing else.
  Red when: the check reads past the call it grades and names another stage.
- **AC7** — When `DBR90_JS` reads a copy of the build template with `git commit` planted in the
  `subjects-rest` prompt unit, it prints `subjects is re-run and names git write`.
  Red when: the check reads the call's text alone, as the shipped one does.

## 7. Gates

The suite `unattended-build self-test` is owed. It runs on the daily held job, or at the close where the
owner's typed opt-in covers it. No pass runs it. The other legs are named because a path of section 4
trips their guards. `tier2-review self-test` is red on the daily held job today, and this unit does not
turn it green.

`unattended-build self-test` · `workflow script syntax` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test` · `policy fixtures` · `govkit selftest`

New arm: tools/workflows/unattended-build.test.sh · covers AC7 · the shipped `DBR90_JS`, which prints nothing over the planted order · FLOOR_ASSERTIONS up by 1

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · §7 names the leg `govkit selftest`, whose guard covers
  `tools/workflows/unattended-build.test.sh`, per
  `2026-12-24-prompt-TOOL-dRedeemedHarness-2-leg-line-revision`.
- rev-3 · 2026-12-25 · §4 Files touched (estimate) · folds
  `2026-12-25-build-TOOL-dRedeemedHarness-6-deviation-18`: the suite's shell-role row is widened, and the
  comments beside the moved arms are rewritten with them. No status, criterion label or criterion number
  moves.

## 10. Reuse audit

Probe result: no existing seam fits beyond the ones extended here, and no new helper file is needed. The
seams are the suite's own `run_wf`, `build_layout`, `build_renamed` and `DBR90_JS`, and the inlined
`resolve_kit_dir`, which already finds every other sibling kit the suite reads. Unit
`TOOL-dWellOiledMachine-976` patched the same runner line when the print first joined the label, and S1
moves that patch to the print's present place.

Recall terms used: pass-tree regen __pycache__ clean-tree bytecode input-print kept-return label run_wf
rendered-prompts slug-class policy-reader
