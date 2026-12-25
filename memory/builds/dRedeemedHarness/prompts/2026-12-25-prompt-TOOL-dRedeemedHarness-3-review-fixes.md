# Fix pass — dRedeemedHarness: the closing review's findings in the kit gate, and their missing arms

**Serves:** research TOOL-dRedeemedHarness-3
**Caused-by:** TOOL-dRedeemedHarness-3

## The prompt

Condensed from the prompt the reviewing session relayed, which the first brief,
`2026-12-23-prompt-TOOL-dRedeemedHarness-1-brief.md`, holds: carry one build for the HIGH held-red asks
on `tools/unattended/`, each red fixed at its cause.

## The brief

### Goal

Fix items M1, M3, M4, M5 and L1 of the review record `2026-12-25-review-TOOL-dRedeemedHarness-1-diff-review-round1`, in `memory/builds/dRedeemedHarness/reviews/`, in one pass. The unit was
built and closed; it is open again for this pass alone, and its spec stands as written.

### Items

Each item's Where, Fix and Left-shift text in the review record is the criterion. Where the record says
the finder's fix was rejected, the skeptic's corrected fix is the one to build.

1. M1: check 2 honours an owner's stop only where the chain verdict would. Where one shared reader in
   `tools/unattended/lib-unattended.sh` can answer both the check and `derive_chain_verdict` without
   changing the verdict's behaviour, build that; otherwise match its two rules in the check.
2. M3: the arm for a stop row that cites a file git does not track.
3. M4: the arm for a round recorded before its review row.
4. L1: the arm for check 6's `exclusion UNAVAILABLE` line.
5. M5: the arms for `write_flake_releases`, `write_held_asks` and `write_pin_ask` in
   `tools/unattended/unattended.test.sh`. They grade what `TOOL-dRedeemedHarness-10` built.
6. `tools/unattended/fixture-kits.sh` has one `path-subst` site and no `shell-role` row. Rewrite the
   site to the no-fork form, as the `shell hygiene (a fork spent on builtin work)` leg asks, and give the
   file its row through the widen door.

### Acceptance

- A record whose stop row carries an earlier round number, and one whose stop cites a tracked file outside
  the build's `prompts/` folder, each keep the unnamed-audit fault.
- Each new arm is seen red with its mechanism removed and green with it, by a probe that lifts the block.
- The assertion floors rise by the assertions added.

### Gates

The merge bar's legs, and the kit gate's and the driver's suites on the daily held job.

### Non-goals

M2, the kickoff stamp, and L2, unit 7's spec text: the main loop owns both. The three refuted findings.

### Limitations

No suite is started: the owner has not opted in.

### Reuse

`scan_chain_rounds`, `check_witness_sha` and `derive_chain_verdict`; the fixture helpers
`write_round_fixture` and `add_chain_row`; the held-reader arms' slicing of one driver function.
