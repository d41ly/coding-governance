# DEPL-dShippedRelease-140 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-140
**Caused-by:** DEPL-dShippedRelease-140

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. No mint and no
lander ran over this repository: each mint ran in the clone its case builds under the temp folder, whose remote takes no push.

**Evidences:** DEPL-dShippedRelease-140
- AC1 — `--case mint-moved-kit` — run at gov's root it exits 0 and prints `mint: integrations · ci-not-declared · regenerate stopped`.
  Before this pass it exited 0 without that line. `--case nope` exits 2, names `nope` and lists the cases there are.
- AC2 — `check_answers_armed` — called by `python -c` over the tracked `.governance/deploy.toml` and a copy of the descriptor that
  holds the plant, it returns true and names `answers.stream_ownership`. With that answer respelled in the loaded dict it returns
  false, and so it does with no plant.
- AC3 — `git grep -n -e 'mint-' -e 'push-main.sh' -e 'target_context' -e 'read_descriptors' -e 'import govkit' -- ci_emit.py` — run
  in the `ci` folder of the integrations kit it prints nothing and exits 1.
- AC4 — `python tools/govkit/govkit.py apply` — by deviation with every required kit named, over a scratch project under the temp
  folder. It landed the kit and no folder of the deployer. In the installed copy each case of `ci_emit.py --fixture` was run by its
  name: each held, and no line has `mint-` in it. Each `apply-*` case and `stop-kit-file-absent` says `NOT DRIVEN` for want of the
  deployer. `baseline-red` exits 1 when it is named alone, as it is made to. OWED: the whole `--fixture` in one run, and its exit 0.
  The hook refuses that command to this role, in a scratch project too.

**What the install said.** That `apply` ended at exit 1, on kits other than this one. The unattended kit found no project layer, and
the renders of it and of the review harness were absent, as in any project that has not filled its answers in. The integrations kit
read its accepted stop, `ci-not-declared`.

**Seen to miss.** `mint-not-shipped` was driven by a probe that put its one child in the hands of the probe: the landing, the
project and the installed file were real.
- A `mint-` case written into the installed emitter, which is section 7's failing case, and that case run by its name: the row on
  the word missed, and it alone.
- An exit of 1: the row on the exit missed, and the row on what was not driven.
- `apply-not-declared` run by its name in the child's place: every row held.
- The first draft of the row on the deployer asked for no file of its folder. It missed on the tree as it stands, because the playbook
  kit ships the descriptors that stand there as data. The row asks for no program of that folder now.

OWED: both arms seen red by the main loop, and the first whole run of `mint-not-shipped`.

**What stood before this pass.** The door, the four cases of S2 and the liveness term were in `tools/govkit/matrix.py`, and the emitter
held none of them: DEPL-dShippedRelease-122, DEPL-dShippedRelease-126, DEPL-dShippedRelease-127 and DEPL-dShippedRelease-128 wrote them
there. Left to build were the line AC1 reads, the arm of AC4 and the cost of the leg.

**What the leg pays.** `matrix.py` with no argument is that leg, so it was not run here, and the figures are of its parts.
- The newest full run took 882 s, DERIVED from the last row of `gate-ledger.tsv` on this machine, of 2026-12-29. No case of `mint` was
  in the matrix then: DEPL-dShippedRelease-122 wrote the first one after it.
- `mint-regenerate-kits` took 214 s by itself, PINNED at `e1353e2b`. The leg names it and leaves it out now.
- `mint-moved-kit` took 15 s, `mint-no-outcome-kit` 28 s, `mint-answer-dash` 3 s and `mint-descriptors` 2 s, PINNED at `e1353e2b`.
- `mint-not-shipped` took 3 s at the least and 13 s at the most with one case in its child's place, PINNED at `e1353e2b`. Each case
  of that child that was timed took under 3 s, PINNED at `e1353e2b`.

No ceiling moved. What the leg no longer sees is a kit whose own regenerate stops a landing: `--case mint-regenerate-kits` shows it, and
so does the landing that moves that kit.

**Not driven.** The leg of `check_roles.py`, owed as the brief says.
