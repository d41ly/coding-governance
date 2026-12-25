# Fix pass 2: the four findings of the closing review's second round

**Serves:** research TOOL-aLapsedWaiver-1 TOOL-aLapsedWaiver-2 TOOL-aLapsedWaiver-3
**Caused-by:** TOOL-aLapsedWaiver-2

## The brief

### Goal

M1 to M4 of `memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-diff-review-round2.md` are repaired, by
the fix that the review keeps.

### Items

1. **M1.** Where what has landed ends at several merge bases, `--debt-check` names a step that ends its refusal, and not
   `--debt-write`, which writes nothing there. The help page says the same.
2. **M2.** The log reader asks git for no signature text itself, in its four copies, so a caller's own runner and a machine's
   `log.showSignature` change nothing.
3. **M3.** An arm hands the push hook the exit 3 and sees the refusal and its text.
4. **M4.** Arms commit a debt file at the merge bases, so each reader of the landed points fails when it reads one alone.

### Acceptance

- Each new arm is seen red under the break that the review names, and green after.
- The step that M1 prints is followed in the fixture and ends the refusal.
- The records read by the old and the new reader over the whole history are equal.

### Gates

The quick checks, `tools/run-gates/pass-legs.sh`. Single arms and blocks alone: no self-test suite runs whole.

### Non-goals

- Any other change of behaviour, and the folds of the deviation records, which the spec writer does next.

### Limitations

- `run-gates.sh --regen` is refused to the builder. It runs the writers that its files move, and the main loop runs the rest.

### Reuse

The `cross` fixture of `tools/memory-tree/routed_commits.py`, and the `rl` block of `.githooks/pre-push.test.sh`.
