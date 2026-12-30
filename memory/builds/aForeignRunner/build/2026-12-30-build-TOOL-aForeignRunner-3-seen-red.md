# TOOL-aForeignRunner-3 — the arms of the three suites seen red, then green

**Serves:** journal TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-3

The main loop took these readings on node `a` over a scratch copy of the kit at the pass commit. Each suite's new block ran directly, with that suite's
helpers and no suite around it. Each break was one edit, read, and taken back; the three blocks then read green again, 4, 6 and 23 assertions.

- The visits taken in the map's order: the two cached walks fail.
- The cap read against the count of candidates: the same two.
- The mark for a range outside HEAD's history dropped: the same two.
- What a failed batch printed kept: the failed-batch walk fails alone.
- The call of `read_commit_paths` taken out of `check-pass-order.sh`: both sizes fail.
- One `git show` put back into the grading loop: the count of `git` calls fails.
- `BINMODE` dropped: the same count fails, and the three cases of the paths batch, which is then asked for fewer paths.
- A missing answer read as an empty record: the three cases of the records batch fail.

**Evidences:** TOOL-aForeignRunner-3

- seen-red — `brief-recorded` — red `c5a99c19` — green `c5a99c19` — by the suite's block, one at a time: a read put back into the loop, `BINMODE` dropped, a missing answer read as empty
- seen-red — `pass-order history` — red `c5a99c19` — green `c5a99c19` — by the suite's block: the call of `read_commit_paths` taken out
- seen-red — `unattended kit gate` — red `c5a99c19` — green `c5a99c19` — by the suite's block, one at a time: the map's order, the cap on the count, the not-covered mark, a failed batch kept
