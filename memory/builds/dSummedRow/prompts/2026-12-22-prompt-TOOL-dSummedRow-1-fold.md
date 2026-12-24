# Fold — dSummedRow: TOOL-dSummedRow-1's two deviation records folded into its spec

**Serves:** research TOOL-dSummedRow-1
**Caused-by:** TOOL-dSummedRow-1

## The prompt

> Build TOOL-dSummedRow-1 from its spec, `memory/builds/dSummedRow/spec/2026-12-22-spec-TOOL-dSummedRow-1.md`, as one pass of the unattended run dSummedRow.

— the main loop's dispatch of the pass whose two deviation records this folds; the owner's prompt is `2026-12-22-prompt-TOOL-dSummedRow-1-brief.md`.

## The brief

### Goal
FOLD: fold `memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-1-deviation-1.md` (reconcile's take settles a key both sides carry that a reconcile rule resolved to none) and `memory/builds/dSummedRow/build/2026-12-22-build-TOOL-dSummedRow-1-deviation-2.md` (the suite's `read_ledger_audit` helper) into `memory/builds/dSummedRow/spec/2026-12-22-spec-TOOL-dSummedRow-1.md`, each at the section its **Departs from** names, so the spec states what commit e424d79c08 built.

### Items
1. Fold each listed record at the section its **Departs from** line names, and nothing else in the spec.

### Acceptance
The spec's section 4 names the reconcile take branch and the `read_ledger_audit` helper, and `build_records.py fold` over each record then exits 3, already folded.

### Gates
None in this pass: the main loop runs the pass legs after the commit, and the bar runs once at the close.

### Non-goals
- Write only the spec; the main loop commits it.
- Change no product code and no other spec.

### Limitations
- The spec is CLOSED at rev-1; the fold is a revision of what the pass already built, not a new design.

### Reuse
- The seams the spec's section 10 names.
- Recall terms used: `merge-rows ledger lower count wins drained beats carried widen shell-role row conflict`.
