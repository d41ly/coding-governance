# DEPL-dShippedRelease-78 — the closing review's round 1, the deployer's findings repaired

**Serves:** log DEPL-dShippedRelease-78
**Caused-by:** DEPL-dShippedRelease-78

The fix pass of 2026-12-30, node d, over `memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md`.
It ran no merge bar, no whole suite and no gate leg but the naming lexicon. Each arm below was run alone: a case by its program's
`--fixture`, a function of `tools/govkit/selftest.py` by a call of it in a process of its own. Each was seen RED with its repair taken
out of the file and GREEN with the file's bytes put back. Each is in a leg that a bar runs, which is owed at the close.

| Finding | Arm | The break it was seen RED on | Again |
|---|---|---|---|
| H2 | `receipt_schema_5.py --fixture --case down-order` | the place of this step's own row in `steps` decides, as before | GREEN |
| H2 | the same case | the registry's retired ids are not read | GREEN |
| H3 | `tools/govkit/selftest.py#check_intake_answers` | a key nobody reads returns in place of the refusal | GREEN |
| H3 | the same function | `intake` writes the needed answers alone | GREEN |
| H3 | the same function | the conf that the adopter seeded keeps its default | GREEN |
| H4 | `offer.py --fixture --plant unattributed` | the disposition does not compare the receipt's commit with the release's | GREEN |
| H4 | the same case | the count does not reach the offer's report | GREEN |
| H5 | `kit_walk.py --fixture --plant unstamped` | `run` holds no count | GREEN |
| H5 | the same case, and `WalkWorld.run_update` for the class | the closing word does not read the count | GREEN |
| H6 | `codex_targets.py --fixture --case unwired` | the refusal for the first harness adds no row | GREEN |
| H6 | the same case | the refusal for a later harness adds none | GREEN |
| H6 | the same case | neither does a run with no settings file or no merger | GREEN |
| H6 | the same case | `apply` drops the list | GREEN |
| H6 | the same case | `update` drops it | GREEN |
| H6 | the same case | `install` hands none to its order | GREEN |
| M2 | `kit_walk.py --fixture --plant apply-keeps`, over the one tuple | the predicate names two kinds of its own | GREEN |
| M3 | `codex_targets.py --fixture --case trust-died` | no order is written before the save | GREEN |
| M3 | `--case trust-rolled-back` | the early order is not taken back | GREEN |
| M3 | the same case | the older row it replaced is not put back | GREEN |
| M3 | `--case trust-wired-late` | the early order goes only where no hook moved | GREEN |
| M4 | `tools/govkit/matrix.py#check_mint_descriptors` | one kit's home is cut from the guard in `tools/govkit/registry.toml` | GREEN |
| M4 | the same function | the memory-tree kit's accepted stop gains `applies` | GREEN |
| M6 | `tools/govkit/selftest.py#check_guard_state_read` | exit 1 counts as graded with no `UNWIRED` line | GREEN |
| L1 | `tools/govkit/selftest.py#check_version_line_refusals` | each refusal in turn returns nothing, one break a message | GREEN |
| L1 | the same function | the early return of an entry that is not installable is taken out | GREEN |
| L3 | `tools/govkit/selftest.py#check_update_safety`, its `rb` fixture | the clause is taken out of the tally | GREEN |

## Where a repair is not the review's own text

- **H3.** An answer that a kit outside the selection reads is recorded and not refused: deviation 1386. The review's arm, files under the
  answered directory, asked one thing more, since the memory-tree kit's adopter reads its own conf: the one pass writes the answer there.
  The fixture constant `DEPLOY_FULL` lost its two answers that no kit has read since the seeded charter copy was retired, because the
  leg `policy fixtures` hands each of its answers to `intake`.
- **H6.** A target that took no settings-merge kit keeps its exit under `apply` and `update`, and the line that says it: deviation 1387.
  `install` puts it on the order, so `install --kits check-wiring` now ends on `attended`, where it ended on `applied`.
- **H2, H4, M3.** Deviations 1384, 1385 and 1388 name the clause of the unit's spec that each repair leaves.

## What this pass did not write

- **The two classes the review asks for**, an input that is dropped without a word and a second step guarded by what the first one
  changed: `memory/gotchas/` is outside the declared paths.
- **A hook that was refused is not tried again by the next `update`.** That run wires the fragments whose bytes it moved, so an adopter's
  own unwire stays. The finding says to run `apply`, which wires each fragment the install holds.
- **Two arms were RED before this pass**, at `3b68c1862b`, and read the same after it: `check_answers_parity` and the last arm of
  `check_playbook_hole_modes`, both in `tools/govkit/selftest.py`. No finding of this round names either.
