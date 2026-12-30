# DEPL-dShippedRelease-128 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-128
**Caused-by:** DEPL-dShippedRelease-128

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. No mint and no
lander ran over this repository: each mint ran in a scratch clone under the temp folder, whose remote takes no push.

**Evidences:** DEPL-dShippedRelease-128
- AC1 — `python tools/govkit/matrix.py --case mint-regenerate-kits` — by deviation the case is the matrix's and not the emitter's. It
  exits 0 with one `accepted` line for each entry that carries a `[[regenerate]]` row, and its count is that of the registry read.
  They are branch-reconcile, drift-audit, integrations, lexicon, memory-recall, memory-tree, playbook-render, policy, review-harness,
  roles, run-gates, runlog and unattended.
- AC2 — `python tools/govkit/matrix.py --case mint-no-outcome-kit` — by deviation there too. A script of `tools/workflows/` is moved in
  the clone, `mint --base <rev>` exits 0, and the version of `review-harness` has moved on its constant line.
- AC3 — `check_regenerate_tokens` — called by `python -c` over the tree it returns no row. With `{stream_ownership}` planted in one
  `must_exist` it returns that entry and token, and so it does with the token in an argv. `--case mint-descriptors` holds the three.

**Seen to miss.** Each break was made in a second scratch clone of this tree, never in a file of it.
- `target_context` restored in `cmd_mint`, uncommitted, which is section 7's failing case: `mint-regenerate-kits` and
  `mint-no-outcome-kit` each exit 1 and quote the refusal of `answers.stream_ownership`.
- The walk reading argvs alone, section 7's other one: `mint-descriptors` misses on the planted `must_exist`. Reading probes alone, it
  misses on the planted argv.
- `{stream_ownership}` written in a `must_exist` of the branch-reconcile descriptor: `mint-descriptors` names that entry and token.
- A regenerate of drift-audit refused at its exit: `mint-regenerate-kits` quotes the line of `mint` that names it.
- Two entries left out of the move: both read `refused`, and the row on the raise names them.
- An empty population: `mint-regenerate-kits` and `mint-descriptors` each exit 1 on the row that asks for one entry.

OWED: both arms seen red by the main loop, on the first two of them.

**What stood before this pass.** The route, its context and the clone were there, and no case ran more than the integrations kit.
All of S1, S2 and S3 was left to build. S1 has the shape that DEPL-dShippedRelease-145 gives it. Section 4's evidence was read
again: no string of the population misses, and `playbook-render` has an outcome row now, so `review-harness` is the one kit of S2.

**The clone.** One run builds it once, and a later case gets it put back to its first commit. `mint-no-outcome-kit`,
`mint-moved-kit` and `mint-no-outcome-kit` again held over one clone in one process. Its root was listed before the first
mint: it holds no `.process-monitor.conf`, and a push from it fails for want of a repository.

**What the cases took**, each by itself on node d beside other sessions:
- `mint-descriptors` took under 1 s, PINNED at `86d7d2d6`.
- `mint-no-outcome-kit` took 13 s, PINNED at `86d7d2d6`.
- `mint-regenerate-kits` took 163 s at the least and 399 s at the most, PINNED at `86d7d2d6`.

No ceiling moved. `govkit acceptance matrix` pays them, under its ceiling of 7030, PINNED at `86d7d2d6`.

**Not driven.** `matrix.py` with no argument. The leg of `check_roles.py`, owed as the brief says.
