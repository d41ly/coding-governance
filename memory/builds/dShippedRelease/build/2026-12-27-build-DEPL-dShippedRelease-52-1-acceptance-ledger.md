# DEPL-dShippedRelease-52 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-52
**Caused-by:** DEPL-dShippedRelease-52

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each criterion
was seen by one case run alone, over a bare remote and its clones.

**Evidences:** DEPL-dShippedRelease-52
- AC1 — `python deploy_items.py outcome <sha>` — run by `--case review-range-second-node`, another name of
  `engine-two-runs-queue`, in the clone whose outcome record the case deletes and in a second clone that never held one. The
  landed commit is a close on the merge `--prepare` made. Both print that merge's first parent, `T^1`, as `landing_prior_tip`,
  with `prior-source: prior-derived`. The value equals the tip the deleted record named, and is not the prepared merge.
- AC2 — `python review_pin.py --landing <sha>` — the same case, with the record deleted. The pin equals the one the recorded tip
  gave in every key but `base-source`, which reads `prior-derived`.
- AC3 — `derive_landing_prior_tip` — by `--case review-range-no-merge`, another name of `core-routes`, whose history holds no
  prepared merge. It raises naming the SHA, and `review_pin.py --landing <sha>` exits 2 with that SHA and prints no pin.

`check_derived_tips` asks the function about histories planted in one clone. A close that is itself a merge, and the
reconcile an attended landing makes, each answer the tip under the prepared merge. An octopus merge that the lander's subject
names answers its first parent. A merge that names another tip, and one of any other subject alone, are refused. A shallow
clone cut at the prepared merge is refused with that word, and answers once it holds the merge's parents. In the world of AC1 a
commit of the build's own branch keeps its class, with the tip `-` and the reason.

A scratch probe put another rule in the function's place and ran those plants alone. With `<sha>^1` every one missed. With the
nearest merge of any kind, the close that is a merge, the reconcile and the refusals missed. The staged break of section 7
is the main loop's at the close.

`class-gated`, `outcome-buried`, `outcome-unlanded` and `outcome-dead-remote` of `deploy_items.py --fixture`, and
`landing-takeover` of the deploy fixture, held after the change.
