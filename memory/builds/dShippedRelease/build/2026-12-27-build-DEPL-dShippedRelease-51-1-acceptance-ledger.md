# DEPL-dShippedRelease-51 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-51
**Caused-by:** DEPL-dShippedRelease-51

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Both
criteria were seen by one case run alone, over a bare remote and its clones, with the merge prepared and the landing pushed
by this tree's own lander.

**Evidences:** DEPL-dShippedRelease-51
- AC1 — `python review_pin.py --landing <sha>` — run by `--deploy review` in the case `review-range`, another name of
  `engine-two-runs-queue`. The landed commit is a close on the merge `--prepare` made. The pin prints `base` equal to the
  `landing_prior_tip` of the outcome record the lander wrote, and `base-source` reads `recorded`. The close's own parent
  is the prepared merge, another commit.
- AC2 — `python deploy_fixture.py --case review-range` — `git diff --name-only <base> <sha>` holds the build's own file,
  which came in through the merge, and the run record of the close. The same command from the close's own parent holds the
  run record alone, which is the failing case the spec names.

The case `core-routes` holds what the pin refuses: a record that names `-`, one that names a commit the clone lacks, one with
no such key, a landing with no record on this node, and an install with no loop kit. Each exits 2, prints no pin and names
its reason, and none reads the first parent.

A direct call of `check_sibling_edges` over this tree returned no red. With the descriptor's `resolves` row taken out of
memory it named `tools/workflows/review_pin.py#read_landing_prior`'s call, so the row is owed.
