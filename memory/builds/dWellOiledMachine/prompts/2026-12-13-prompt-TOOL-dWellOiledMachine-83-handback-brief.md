**Serves:** journal TOOL-dWellOiledMachine-83
**Caused-by:** TOOL-dWellOiledMachine-83

# Brief: dWellOiledMachine's build run amends spec 83 after its builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 83's builder handed rev-4 back before any write (run wf_38f77c6d-916, base `ab3acb5b2`). The lock rev-4 lifts was
already lifted by another build under other names, so S1, S2, AC3 and fork F1 rest on code that no longer exists, and
S3 cannot be built on the factory as it stands. Amend spec 83 so it can be built at HEAD, keeping its purpose: the
supervisor start claim taken and broken through the tree's one guarded mkdir lock, with no unguarded rename break.

### Items

1. The landed factory. `check_claim_push_lock_stale`, `write_claim_push_lock` and `remove_claim_push_lock` exist nowhere
   under `tools/` or `skills/`. TOOL-dPlacedRequest-24 landed them as `write_dir_lock`, `remove_dir_lock`,
   `check_dir_lock_stale`, `write_dir_lock_wait` and `write_dir_lock_pid` in the byte-identical `gov_feed_sh` block,
   whose canonical copy is `tools/lib/gov-feed.sh`. Inline copies sit in `tools/unattended/unattended.sh`,
   `tools/memory-tree/gov-claim.sh`, `tools/push-main.sh`, `tools/run-gates/post-merge.sh`, `tools/runtime/bindings.sh`
   and `skills/session-kickoff/manifest-check.sh`. `tools/lib/resolve-python.test.sh#check_feed_copies` holds the copies
   identical. Retire S1 and S2, or recast them as reusing that factory; drop every `claim_push_lock` citation.
2. Re-decide F1. Its resolution assumed TOOL-dPlacedRequest-24 was DEFERRED and would re-point to this unit's names;
   that unit has landed. Record the re-decision as a new resolution of F1, or a new fork, with its options. The options
   the builder found: how the tick reaches the factory (`tools/unattended/resume-tick.sh` sources
   `tools/unattended/lib-unattended.sh`, which does not carry `gov_feed_sh`): (a) move or copy the block into the
   library, adding a carrier under the parity arm; (b) have the tick carry the block itself; or another route the code
   admits. Decide it by BUILD-METHOD's fork rule, the most capable option the core admits; its resolution mark reads
   `RESOLVED (agent, 2026-12-13, delegated): (<x>).` exactly, since the dispatch grader reads no other spelling.
3. S3 and the factory's signature. `write_dir_lock <dir> <owner> <seconds> <stem>` takes seconds to hold, not an
   until-epoch, and always re-runs `check_dir_lock_stale`, taking no stale function. Its staleness rule (deadline
   passed, or every recorded process gone, or no deadline and older than two minutes) differs from 78 S4's (pid not
   alive and stamp older than two beats) and from unit 80's incomplete-claim arm (directory older than two beats), so
   adopting it unchanged would break section 3's non-goal "No change to which claims are stale". State S3's call in the
   factory's real signature, and how the claim's own stale test is kept: for example an optional fifth stale-function
   argument to `write_dir_lock`. Any change to the block touches `tools/lib/gov-feed.sh` and every carrier in item 1,
   so Files touched lists each file the decision changes, and section 7 names the parity arm's leg.
4. AC3 and S4. Restate AC3's observation in names that exist; the old grep for `claim_push_lock` is vacuous. S4 (the
   rename break in `tools/unattended/resume-tick.sh#run_supervisors` replaced by the guarded break) and AC2 follow from
   S3; keep them, re-cited by symbol.
5. Section 3 and the edges. The non-goal naming TOOL-dPlacedRequest-24 as DEFERRED and the `consumes-from` edge on
   TOOL-aGraftedHelix-37's functions are stale; restate them against the landed factory. The `hands-off` edges to
   TOOL-dWellOiledMachine-92 and TOOL-dWellOiledMachine-94 name S1's lifted factory and S3's claim layout: keep each
   edge true to what rev-5 hands, and note in the revision log any edge whose payload changed. Do not edit specs 92 or
   94.
6. Unit 89 builds beside this revision on `tools/unattended/resume-tick.sh` and `tools/runtime/supervise.py`. Cite
   functions by `path#symbol`, never by line number, so its pass does not stale this spec.
7. Keep everything rev-4 settled that items 1 to 6 leave standing. Add a file to Files touched, and its leg to section
   7, only where an item above needs it.
8. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
9. Cite a guide's section by its alias tag. Pin every figure with (PINNED 2026-12-13) or DERIVED.
10. Run `python tools/check-spec-tokens.py --spec <path>` and
    `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 83 reads one revision higher, and:
- No `claim_push_lock` name remains; S1 and S2 are retired or recast onto `write_dir_lock` and its siblings.
- F1 is re-decided with its options and a conforming resolution mark.
- S3 states its call in `write_dir_lock`'s real signature, and how 78 S4's and unit 80's stale tests are kept.
- Files touched lists every file the decision changes, and section 7 names the legs their guards need.
- AC3 observes names that exist, and no bare line number is cited.
- Both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 83. No edit to a CLOSED spec, units 78 and 80 included, nor to specs 92 or 94. No change to which
claims are stale.
