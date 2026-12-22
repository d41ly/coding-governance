# TOOL-dSummedRow-1 — acceptance ledger

**Serves:** journal TOOL-dSummedRow-1
**Caused-by:** TOOL-dSummedRow-1

No merge bar, no self-test suite and no gate leg ran in this pass; the one gate it ran is the naming
lexicon (`lexicon.py --suggest`, OK for `resolve_ledger_row` and `read_row_count` as `py.function` and
`read_ledger_audit` as `sh.function`). The pass started from base `847971ea97`. Every probe ran on
2026-12-22 from the repository root in Git Bash, each fixture written under the session scratchpad,
the driver called directly as `python tools/memory-tree/merge-rows.py o a b memory/project/shell-role.txt`
with the spec's `H` and `R` builders, and again through `bash tools/memory-tree/merge-rows.sh` on the
fixture shapes of arms 1l, 1m and 1n. Two deviation records join this pass: `-deviation-1` (the summed
drain needed `reconcile`'s `take` to settle a key both sides carry) and `-deviation-2` (the suite's
`read_ledger_audit` helper). OWED at the close, the main loop's: each `New arm:` of §7 seen red on its
staged break and green restored by a direct driver call, and the `merge-rows.test.sh` suite's run at
the bar, which waits on the owner's typed opt-in.

**Evidences:** TOOL-dSummedRow-1
- AC1 — `merge-rows.py` — exit 0, the `x.sh` row read `18447 bbbbbbbb widened:w-1`, and the audit line held `1 reconciled by sum` and ended `census ledger-keyed, clean` (PINNED 2026-12-22).
- AC2 — `0 deletes honoured` — 5 to 2 and to 3 exited 0 with no `x.sh` row in `a`, the line holding `0 deletes honoured` and `1 reconciled by sum`; 5 to 4 and to 3 exited 0 with the row at `2 cccccccc`, `%B`'s sha (PINNED 2026-12-22). Before the `reconcile` arm of deviation 1 the first fixture exited 1 with a moved-against-deleted conflict.
- AC3 — `1 row conflicts` — 5 to 6 and to 4, 5 to 1 on both sides, and a key absent from `%O` added at 4 and at 2 each exited 1 with markers in `a` and `1 row conflicts` on the audit line (PINNED 2026-12-22).
- AC4 — `1 reconciled by lower` — `H ceiling` at 10 to 8 and to 9 exited 0 with the row at `8 bbbbbbbb` and the line holding `1 reconciled by lower`; 10 to 12 and to 9 exited 1 with markers; a key absent from `%O` added at 7 and 5 merged to `5` (PINNED 2026-12-22).
- AC5 — `0 reconciled by conflict` — `H append-only` at 5 to 6 and to 7 exited 1 with markers and the line holding `0 reconciled by conflict`; under `H declared-set` the same counts exited 0 with the row at `8 cccccccc` and `1 reconciled by sum` (PINNED 2026-12-22).
- AC6 — `widening` — a header reading `direction widening` exited 1, `a` held the whole-file conflict with both sides, and stderr read `merge-rows: FAILED (StructureDrift: memory/project/shell-role.txt: the ledger header names direction widening, which RECONCILE_RULES holds no rule for)` (PINNED 2026-12-22).
- AC7 — `0 reconciled by none` — `%A` draining the row with `%B` as at `%O` exited 0 with no `x.sh` row, `1 deletes honoured` and `0 reconciled by sum`; a change on `%B` alone and one made identically on both sides each wrote `x.sh 4 cccccccc`; a bullet-plane merge of two disjoint appends printed `0 reconciled by none` (PINNED 2026-12-22).
- AC8 — `grep -c RECONCILE_RULES tools/memory-tree/README.md` — printed `1`, and `grep -n "lower count wins"` over `tools/memory-tree/merge-rows.py` and `tools/memory-tree/README.md` printed nothing (PINNED 2026-12-22).
- AC9 — `importlib` — a probe loading `tools/memory-tree/merge-rows.py` printed `True ['sum', 'sum', 'lower', 'conflict']`: the key sets of `RECONCILE_RULES` and `resolve_ledger_factory().DIRECTIONS` equal, and the values in the order `shrink-only`, `declared-set`, `ceiling`, `append-only` (PINNED 2026-12-22).
- AC10 — `python tools/playbook/code_enrich.py --measure` — 34 lines naming a merge-rows file before the edit and 34 after, and `diff` of the two sets printed nothing (PINNED 2026-12-22).
- seen-red — `row-keyed merge driver replay` — red `83efb38c74` — green `80ec2c1565` — arm 1n AC1: the driver at BASE, called directly on 17889 to 18422 and 17914 in a `%TEMP%/dsr` kit, kept 17914 with `%B`'s sha at exit 0; HEAD's driver wrote 18447 and `1 reconciled by sum` (PINNED 2026-12-22).
- seen-red — `row-keyed merge driver replay` — red `83efb38c74` — green `80ec2c1565` — arm 1l AC2: the driver at BASE kept a row at 2 on 5 to 2 and 3, and at 3 on 5 to 4 and 3; HEAD's wrote no row, then the row at 2 with `%B`'s sha (PINNED 2026-12-22).
- seen-red — `row-keyed merge driver replay` — red `80ec2c1565` — green `80ec2c1565` — arms 1m and 1n AC3: `resolve_ledger_row` staged to sum a key absent from `%O` merged add/add 3 and 4 to a row at 7, exit 0; the net-zero and negative-sum cases, untouched by that break, read red under their own staged breaks (`s == co` and `s < 0` dropped from the conflict test), writing 17889 and a negative count at exit 0; each conflicted at exit 1 once restored (PINNED 2026-12-22).
- seen-red — `row-keyed merge driver replay` — red `80ec2c1565` — green `80ec2c1565` — arm 1n AC4 AC5: `RECONCILE_RULES` staged with `ceiling` mapped to `sum` merged ceiling 10 to 8 and 9 to 7, and 10 to 12 and 9 to 11 at exit 0; restored, the lower kept 8 and the raise conflicted; append-only conflicted and declared-set summed to 8 under both (PINNED 2026-12-22).
- seen-red — `row-keyed merge driver replay` — red `80ec2c1565` — green `80ec2c1565` — arm 1n AC6: `merge` staged with a `sum` default for a direction the table lacks merged a `widening` header at exit 0 to 8; restored, it failed closed with `StructureDrift` and the whole-file conflict (PINNED 2026-12-22).
