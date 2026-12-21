**Serves:** journal TOOL-dWellOiledMachine-58
**Caused-by:** TOOL-dWellOiledMachine-58

# Brief: dWellOiledMachine's build run amends spec 58 after its builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 58's builder handed the unit back before any write (run wf_368ca33e-8e5). Built as written, the record door
reds three legs its own section 7 names, through files §4 does not list. Amend spec 58 so the door can be built with
every leg it names kept green, and settle the one design choice the spec left open: how a test fixture's
coordination write passes the door.

### Items

1. S2, AC7 and §4 Files touched: the `gov_ref_sh` block has five byte-identical copies at HEAD, not three. They are
   `tools/lib/gov-ref.sh`, `tools/unattended/unattended.sh`, `tools/run-gates/post-merge.sh`,
   `tools/memory-tree/gov-claim.sh` and `tools/runtime/bindings.sh`. The parity table in
   `tools/lib/resolve-python.test.sh` reds a copy that drifts. Name all five, and confirm the count at HEAD by grep
   before you write it.
2. The canonical block's behaviour arm in `tools/lib/resolve-python.test.sh` writes and removes a `refs/gov/runs/`
   ref through `write_gov_ref` with no `GOVREF_DOOR` set. Under S2's deny-by-default rule that write is refused
   `door — not wired`. Say how that arm gets a door, and add the suite to Files touched.
3. The fixture binding: the door refuses every coordination write whose writer has no session binding under
   `<git-common-dir>/gov/session-bindings/`. Fixtures in `tools/push-main.test.sh`, `tools/runtime/selftest.py` and
   the waived `tools/unattended/unattended.test.sh` take leases and write run refs under session ids no binding
   names. Unit 60's arms `run_build_push` and `test_queue_fence` are among them. Choose how a fixture's writer is
   admitted, by BUILD-METHOD's fork rule, and record the pick as a §8 fork with its reason. The two candidates the
   builder named are a binding planted in each suite's fixture through the binding store's own writer, or one
   admitted path for fixtures. The second must not open a hole a real writer can use. Then list every suite whose
   fixture writes a coordination ref in Files touched, found by grep over the tree at HEAD, not only the three named
   here.
4. S9: `write_gov_ref` now refuses an empty source unless `remove_gov_ref` calls it, so the prune goes through
   `remove_gov_ref`. Re-cite it.
5. Re-cite the owner-terminal check in `.githooks/pre-commit` by symbol or a blob-pinned line, since its old line
   number moved.
6. Keep the two items the run added in rev-8's Files touched: the `read_dependents` fix in
   `tools/loop/loop_transition.py` and the runtime README's `run_build_push` paragraph.
7. Section 7: for every suite Files touched gains, add its leg to the leg line, and run the spec-token checker until
   its guards join reads no hit.
8. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
9. Cite code by `path#symbol`, a section heading or a blob-pinned line, never a bare line number. Cite a guide's
   section by its alias tag, never a bare `M<n>`. Pin every figure with (PINNED 2026-12-08) or DERIVED.
10. Run `python tools/check-spec-tokens.py --spec <path>` and
    `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 58 reads one revision higher, and:
- S2, AC7 and Files touched name the five block copies.
- The canonical block's arm has a stated door, and its suite is in Files touched.
- A §8 fork records how fixture writers are admitted, and every fixture-writing suite is in Files touched with its
  leg on the §7 line.
- S9 prunes through `remove_gov_ref`, and the pre-commit check is cited as at HEAD.
- Both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 58. No change to the door's design beyond the five copies, the fixture admission, the prune's
call and the re-citations named here.
