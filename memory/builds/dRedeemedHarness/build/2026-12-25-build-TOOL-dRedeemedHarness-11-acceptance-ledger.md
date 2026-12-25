# TOOL-dRedeemedHarness-11 — acceptance ledger

**Serves:** journal TOOL-dRedeemedHarness-11
**Caused-by:** TOOL-dRedeemedHarness-11

This pass ran no merge bar and no self-test suite. The probe is a scratch script that lifts the settle block's
setup lines and helpers out of the suite text, builds the block's repository with its own bare origin and drives
this driver over it with its own checks.

**Evidences:** TOOL-dRedeemedHarness-11
- AC1 — `write_su_handoff owner-landing` with the claim on, then `--settle tRun` with an empty session id — the claim
  reads `held`, the settle exits 0, the phase is `LANDED` and the claim is `released` under the record's session and
  keepalive. With the helpers of this pass's base, the record has no phase and the settle is check 103.
- AC2 — `--settle tAwork` with an empty session id over the dead run naming this host — the claim reads `released`.
  With no `host:` in the record, the write is refused `cross-session` and the claim stays `live`.
- AC3 — `seed_su_claim tRun other-session k9 live` after a hand-off, then the settle — exit 0, `held live by session
  other-session`, and `refs/gov/leases/tRun/build` where the seed put it. With the seed forced to the legacy ref, that
  line is missing and the run's own lease moves.
- AC4 — three settles over one hand-off, the first under `owner-session` — exit 0, one `claim not written` line ending
  `cross-session`, the re-run line and a claim still `held`; then `claim retried`; then an unmoved ref. With the first
  settle run with no session id, it completes and nothing is retried.
- AC5 — `grep -c 'whoever settles'` over the driver — 0, and the comment above the claim write names the run's own
  session and a shell with no session id on the record's host.

The other claim-on settles of the block, over a legacy record, over the run's own tombstone and over a live and a stale
foreign claim, printed and left what their arms want. Driver shard 6 was not run. Its run is owed on the daily held job.
