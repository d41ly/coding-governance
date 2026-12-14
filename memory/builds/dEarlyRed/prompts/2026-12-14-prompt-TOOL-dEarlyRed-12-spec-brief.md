# Spec brief — dEarlyRed units 12 and 13: the closing review's mediums and lows, batched by write set

**Serves:** research TOOL-dEarlyRed-12 TOOL-dEarlyRed-13
**Caused-by:** TOOL-dEarlyRed-12

Read first: the build README, whose build-level rules bound every unit's write set; the prompt record
`2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md`, whose Non-goals are the cut-line; and the two closing
review records under `reviews/`, round 1 (`...-TOOL-dEarlyRed-1-landing-diff-review-round1.md`, its
`## MEDIUM` and `## LOW` sections) and round 2 (`...-TOOL-dEarlyRed-8-landing-diff-review-round2.md`,
its `## MEDIUM` section). Each item there states its site, the skeptic's fix verdict, the fix to build
and its left-shift gate. The closing review converged at round 2, and under `review.findings`
`blocker-high-own` its mediums and lows are promoted into one batch, split in two here because they fall
into two disjoint write sets that build at once. These units are built and land; no review round reads
them. Write ONLY the unit your handoff names. Every fact below was read at `013532a0`; verify it against
source before building on it, and say in §10 where the two disagree.

## The units

| Unit | Closes | Writes (estimate; the spec owns the final list) |
|---|---|---|
| TOOL-dEarlyRed-12 | round 1 M2, M3, L3 | `tools/unattended/gate-guard.js`, `tools/unattended/gate-guard.test.sh`, `tools/unattended/unattended.sh` only if M3's driver-owned state needs a writer there, the shell-role row, the dEarlyRed backlog's ask |
| TOOL-dEarlyRed-13 | round 1 M1, M4 to M8, L1, L2; round 2 M1, M2 | `tools/run-gates/attr_cache.py`, `tools/run-gates/run-gates.sh`, `tools/run-gates/run-gates.test.sh`, `tools/run-gates/pass_shell.py`, `tools/run-gates/pass-legs.sh`, unit 5's acceptance ledger, the kickoff manifest re-stamp, the shell-role and spawn-idiom rows |

The two write sets are disjoint, so both build at once.

## Unit 12 — the suite grant admits only the kit's own tracked suite, on authority an agent cannot write

- **M2.** `writeTouchedSuiteGrants` grants by basename to any file under a touched kit that holds the
  text `check_suite_grant`. Grant only a file tracked at HEAD, and only one whose basename no other
  tracked suite outside its kit shares; the skeptic judged this SOUND. Its gate is a suite arm: an
  untracked decoy under a touched kit, named like another kit's suite, gets no grant line.
- **M3.** The grant arm reads the run branch, phase and base from `memory/builds/<slug>/RUN.md`, a file
  an agent can write. The skeptic's corrected fix reads that authority from driver-owned state under
  the git common dir, beside the run lease. Design where the driver already writes it, or the one line
  it must add, and say which. Scratch-guard's deny of agent writes to that state is
  `tools/hooks/scratch-guard.js`, a sibling session's file: add it to ask TOOL-dEarlyRed-11's scope by
  a new ask or a disposition row, and never edit the hook. Its gate is a suite arm: a hand-written
  RUN.md on a branch with no driver state gets no grant line.
- **L3.** GR5's label says "twice" but the arm sends the payload once. Send it twice and assert two
  parsing lines.

## Unit 13 — the attribution cache and the pass-time shell scan, each verdict armed

- **Round 1 M1** is closed by TOOL-dEarlyRed-8's header drop. Arm it: a 7c case where R exits 2 and L
  exits 1 with the same output reads INHERITED.
- **Round 1 M4 and round 2 M1.** The cache's staleness guards and `check_entry_bound`'s binding
  comparisons have no arm that can go red. One permanent arm for each refusal: a moved row hash, an
  edited entry script, a truncated entry, the 30-day prune, a dirty-tree writer skip, and each binding
  field (head, tree_clean, root, status, rc, both digests, the run-id shape). A module self-test that
  the run-gates canary runs is one acceptable shape; a 7c extension is the other.
- **Round 1 M5 and round 2 M2.** The cached `ok` branch, the cached MIXED counts, the cached L-side KF14
  guard and `derive_age`'s on-demand R worktree have no arm. One 7c sub-case each.
- **Round 1 M6.** Unit 5's AC6 ledger line cites a bound outside the function it grades. Re-grade it
  against the `add_attr_worktree` call inside `derive_attribution`, bounded by that function's closing
  brace, and correct the ledger line or record a deviation that moves the anchor.
- **Round 1 M7, L1, L2.** pass_shell.py's spawn-idiom mode, its `none` verdict and its refusals have no
  arm, a crash reads `shell red`, and a shrink is told to widen. Move the `--verdict-exit` codes off 1 and
  map every other code to refused in pass-legs.sh, catch a scan's exception into one refused finding,
  pick the remedy line by finding kind, and arm each verdict in 14h2 as round 1's M7 lists.
- **Round 1 M8.** Arm 14h2's layout-dependent skip counts toward the floor. Fail it when the source
  repository tracks the gate-lint kit and the resolution still fails.

## Shared rules

- Never edit a sibling session's file; the README's never-edit list is binding, and a fix there is an
  ask in `memory/builds/dEarlyRed/BACKLOG.md`.
- Each spec's §7 names its `New arm:` lines. The owner has ruled that this build lands with its suite
  observations owed, so the close records each new arm as owed rather than seeing it run; a probe in the
  pass still sees each behaviour red at `013532a0` and green after.
- A pass that grows a shell file past its row widens it through `ratchet.py widen`, sets the row to the
  measured count, and names the widen records in its Files touched; the widen door numbers records
  build-wide, from widen-11 on.
- A commit touching `tools/run-gates/run-gates.sh` re-stamps `memory/guides/SESSION-KICKOFF.md`'s
  `last-audit:` line and carries the manifest-audit line in its message; name the manifest in Files
  touched.
- Each spec's Files touched names its acceptance ledger, its own spec, and every generated map file a
  new symbol moves.
