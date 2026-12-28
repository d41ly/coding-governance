# Fix — aSparedStart: the breaker's fixture tests the pack row that ships

**Serves:** research TOOL-aSparedStart-1
**Caused-by:** TOOL-aSparedStart-1

## The brief

### Goal

FIX: finding H1 of `memory/builds/aSparedStart/reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md`. A wrong
variable name in the breaker's `needs-env` turns the breaker red in its own fixture.

### Items

1. **The row.** In `tools/runtime/breaker.py#build_world` the breaker's row carries the fragment's `needs-env` where the
   fragment holds one. The other row, `fx-guard`, has none and stays.
2. **The source.** The fragment is read from the scratch copy of the kit, after the plant is written, so a plant in that
   copy takes effect.
3. **The plant.** `PLANTS` gains one that rewrites the scratch fragment's `GOV_ACT` to `GOV_ATC`. Under it the `trip` case's
   AC4 check goes red.
4. **The loop.** The plant's pair joins the plant loop of `test_breaker` in `tools/runtime/selftest.py`, and the docstring
   there and the comment over `PLANTS` name it.

### Acceptance

- `python -B tools/runtime/breaker.py fixture --case trip` exits 0, and with the new plant it exits 1 with a
  `breaker: FAIL · trip` line that names AC4.
- With items 1 and 2 taken out, the new plant leaves `trip` green: that is the hole the finding names.

### Gates

`runtime selftest`, a held suite, warned as owed. The pass legs run after the commit, by the main loop.

### Non-goals

- No change to `dispatch.js`, to `breaker-gate.js` or to the fragment.
- No second fixture built with the renderer: the row's one new field is copied.
