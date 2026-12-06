**Serves:** journal TOOL-dWellOiledMachine-69
**Caused-by:** TOOL-dWellOiledMachine-69

# Brief: dWellOiledMachine's build run aligns spec 69 with the base unit 10 built

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 69 was specced at base 0689e7fa against unit 10's rev-1 design. TOOL-dWellOiledMachine-10 is now built and
CLOSED (`abdeec3d3` and its red-fixes), and its built shape differs from what spec 69 assumes:
`tools/check-wiring.sh#check_hooks` writes the trusted copy and `core.hooksPath` only in the primary tree, with a
plain `git config core.hooksPath`, and in a linked worktree it writes neither and prints a `note` line instead (spec
10 rev-10, §4 Rollout and F11). `tools/push-main.sh` compares the effective `git config core.hooksPath` with
`<git-common-dir>/gov/hooks` and refuses a landing on a mismatch once that copy exists.

Finding 29 still holds at this base: in this worktree `git config --show-origin core.hooksPath` names its own
`config.worktree` with the primary tree's `.githooks`, and `extensions.worktreeConfig` reads `true`. So the
primary tree's plain write never reaches a linked worktree, and once the trusted copy exists the lander refuses
every landing from a worktree. Spec 69's S1 writes from the worktree's own session arm, which unit 10 now forbids,
and its S3 rewrites spec 10, which is CLOSED. Its citations into code are bare line numbers, which have drifted.
Revise spec 69 so that it closes finding 29 on top of the built shape, and so that it builds and commits from its
own text at this base.

### Items

The one spec to revise is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-69.md`.

1. Edges and S1 to S3: state that the edge on TOOL-dWellOiledMachine-10 is built, and seam each S-item into the
   symbol unit 10 built, named by `path#symbol` after reading it in the tree (`check_hooks`,
   `resolve_trusted_hooks`, `write_trusted_hooks`, `check_into_checkout`, and the lander's hooks-path block in
   `tools/push-main.sh`). Reconcile S1 with unit 10's rule that a linked worktree never moves the shared key or
   the copy: decide by `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority` which scope is written, from which tree, and when, so that a linked worktree
   whose `config.worktree` names a checkout ends up running the trusted copy. Record that decision as a fork in
   section 8, in the form spec 14's F5 uses. Keep the alternative already rejected, rewriting every worktree's
   config, rejected unless the decision says why it no longer holds.
2. S3: spec 10 is CLOSED, and built work is never rewritten in place (principle P19). Either carry the correction
   of spec 10's "one per clone" statement in this spec's own §4 Evidence and its edge, or name the step the tree
   allows for a CLOSED spec. Correct AC4 to match whichever it is.
3. Files touched names every path the change writes, renders included: each fixture or test file the AC arms
   plant, `help/runtime.md` if its trusted-copy section changes, `memory/map/generated/symbols.json` for any new
   or renamed symbol, and `memory/LIVE.md`, `memory/backlog/TOOL.md` and the build README, which closing the spec
   moves. Section 7's leg line gains any leg whose guard a path in Files touched trips. Change nothing else on
   that line.
4. Re-cite every bare line citation the spec makes into code or another spec (the bare line numbers it cites into
   `tools/check-wiring.sh` and spec 10) as `path#symbol` (a shell function by its name), a section heading, or a
   blob-pinned line. Re-probe the §4 Evidence values at this base and correct any that no longer hold.
5. Bump `rev-1` to `rev-2` once, leave the status word `DEFERRED` (the main loop moves it), and add one
   revision-log line in the log's form naming the sections moved and this brief by its file stem.
6. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 69 reads rev-2. The edge on unit 10 reads built, and S1 to S3 name the built symbols they extend by
`path#symbol`. Section 8 holds the scope decision as a RESOLVED fork, and S1 no longer contradicts unit 10's
linked-worktree rule. Spec 10 is not edited. Files touched names every render the change moves. No bare line
citation remains. Section 9 ends with the rev-2 line, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs
once, at the close.

### Non-goals

No code. No other spec, spec 10 included. No status word moved, no unit added, retired or superseded. No change
to `extensions.worktreeConfig`, and no change to what the trusted copy holds or where it is copied from.

### Limitations

Write only spec 69. Commit nothing: the main loop commits, then dispatches unit 69.

### Reuse

Spec 10 rev-10, the sibling whose built shape this spec now extends; spec 31 rev-5's alignment over the same
kind of drift; spec 14 rev-7's F5, the form of a fork resolved inside the spec.
