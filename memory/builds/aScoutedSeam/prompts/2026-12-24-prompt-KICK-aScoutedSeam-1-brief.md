# Brief — aScoutedSeam: two retirement reasons corrected to what the successor holds

**Serves:** log KICK-aScoutedSeam-1 DEPL-aScoutedSeam-1
**Caused-by:** KICK-aScoutedSeam-1

## The prompt

> Run a review of the 'Nothing built at all' list and tell me if any builds still apply to the current state of the product. Retire every outdated build.

## The brief

### Goal

Both specs were retired on 2026-12-24 with a reason that claims more than the successor holds. The diff review of that
commit confirmed it, items M2 and M3 of
`memory/builds/aMendedLedger/reviews/2026-12-24-review-TOOL-aMendedLedger-1-diff-review-round1.md`. Correct the reason.
The status stays WONTDO, and nothing is designed or decided here.

### Items

In each spec, replace the header's `retired:` tail, bump the header's rev by one with the date 2026-12-24, and add one
last line to section 9 for the new rev that names the header and says the earlier reason was wrong and why. Leave the
earlier section 9 lines as they are: they are dated history.

1. `memory/builds/aScoutedSeam/spec/2026-10-11-spec-KICK-aScoutedSeam-1.md`, rev-5 to rev-6. The true reason: the
   `reuse-probed` check of TOOL-dLinkedLibrary-3 covers the unattended half, and the attended kickoff question (S1) and
   the READY card's graded `## reuse` section (S3) are retired with no successor.
2. `memory/builds/aScoutedSeam/spec/2026-10-11-spec-DEPL-aScoutedSeam-1.md`, rev-6 to rev-7. The true reason: the scout
   ships through TOOL-dLinkedLibrary-2, whose house index has only a `--host` flag, and host-tree resolution (S1 to S3)
   and the runbook section (S4) are retired with no successor.

The header stays one line, and its tail stays one short sentence.

### Acceptance

Both headers read WONTDO with the corrected reason, and the diff touches only the header line and the end of section 9.

### Gates

`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` for each of the two.

### Non-goals

No change to any scope item, criterion, fork or status. No edit to the other three specs of this build. No commit and no
staging: the main loop commits.
