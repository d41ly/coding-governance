**Serves:** journal TOOL-dWellOiledMachine-58
**Caused-by:** TOOL-dWellOiledMachine-58

# Brief: dWellOiledMachine's build run amends spec 58 after its builder's second hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 58's builder handed rev-9 back before any write (run wf_0c366df6-242). Four routes the spec names cannot be
reached at HEAD. Amend spec 58 so every write it specifies has a named route the builder can take, and every
acceptance criterion has an expected line the fixture can observe.

### Items

1. S9, AC6 and S4 (c): the closing verb tombstones a unit lease another session holds. The route the spec names is
   `--lease release unit <slug> <id> --as withdrawn`. `tools/unattended/unattended.sh#run_lease_verb` calls
   `check_claim_writable` first, which classes a lease another session holds as `foreign-live` or `foreign-stale`.
   Both refuse a release with `live-holder`, before `write_gov_ref` and so before the door. Section 3 forbids a change
   to that table. Name the route, decided by BUILD-METHOD's fork rule and recorded as a new §8 fork. The builder named
   two candidates. One is a closing act in `check_claim_writable`'s lease table, which amends the section 3 non-goal.
   The other is a separate tombstone writer for S9 that skips the holder classes and leaves the door as the only gate.
   Whichever you pick must leave no route by which a non-closing writer tombstones a lease it does not hold.
2. AC2: run as `s2` on `s1`'s live lease, `--lease release ... --as withdrawn` exits 1 printing `live-holder`, not
   exit 2 printing `forged-tombstone`. Its "Red when" stays green with the door removed, so AC2 is no gate as written.
   Say what the fixture plants to reach the door, or split AC2 so that one case expects `live-holder` from the verb
   and another case reaches the door and expects `forged-tombstone`. The door case must red when the door is removed.
3. AC1 and S10: `write_mail_post` derives the mail ref from `CLAUDE_CODE_SESSION_ID`, the same variable the door
   reads as its writer. So `--mail post` run as `s2` cannot target `s1`'s ref. Name the plant: which driver function
   the fixture overrides, and that the override is sourced in the fixture only.
4. S3 and section 5's migration line: `write_claim`, handed a run-state file, copies the record's `session` from that
   file, not from `CLAUDE_CODE_SESSION_ID` (the comment above `write_claim`, TOOL-aGraftedHelix-11). A due beat
   written by a Workflow child whose session differs from the run's is then refused `cross-session` by S3. Decide by
   the fork rule whether S3 compares the run-state session for a run claim, or states this refusal as accepted, and
   record the pick in §8. Comparing the run-state session must not let a writer forge a run claim by planting a
   run-state file.
5. Size: the spec is 49031 bytes against the 49152-byte spec-token ceiling (PINNED 2026-12-08). Trim so the amended
   spec stays under the ceiling. Cut repetition, never a requirement.
6. Keep everything rev-9 settled, and the two side items in Files touched. Add a file to Files touched, and its leg to
   section 7, only where an item above needs it.
7. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
8. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number. Cite a guide's
   section by its alias tag. Pin every figure with (PINNED 2026-12-08) or DERIVED.
9. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 58 reads one revision higher, and:
- S9 and AC6 name a route that reaches the door, recorded as a §8 fork.
- AC2 has a case that reaches the door and reds when the door is removed.
- AC1 names its plant.
- A §8 fork records S3's rule for a run claim.
- The spec is under the size ceiling, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 58. No change to the door's design beyond the routes, plants and forks named here.
