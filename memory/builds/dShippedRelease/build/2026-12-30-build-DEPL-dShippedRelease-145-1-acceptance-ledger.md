# DEPL-dShippedRelease-145 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-145
**Caused-by:** DEPL-dShippedRelease-145

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. No mint and no
lander ran over this repository. Each mint ran in the clone its case builds, made from a scratch clone of this tree with the change
committed, whose one remote was an empty bare repository beside it.

**Evidences:** DEPL-dShippedRelease-145
- AC1 — `python tools/govkit/matrix.py --case mint-regenerate-kits` — run at the root of that clean clone it exits 0, with one
  `accepted` line for each entry that carries a `[[regenerate]]` row and their count. The count is DERIVED from the registry of the
  clone: branch-reconcile, drift-audit, integrations, lexicon, memory-recall, memory-tree, playbook-render, policy,
  review-harness, roles, run-gates, runlog and unattended.
- AC2 — `target_context` — restored in `cmd_mint` as an uncommitted edit of the scratch clone. The case says that it copied
  `tools/govkit/govkit.py` and no other path, exits 1 and quotes the refusal of `answers.stream_ownership`. With the edit reverted it
  exits 0, which is the run of AC1.
- AC3 — `python tools/govkit/matrix.py --case mint-no-outcome-kit` — over that same edit it exits 1 and quotes the same refusal. Reverted it
  exits 0, and the version of `review-harness` has moved on its constant line.
- AC4 — `derive_home_ctx` — walked by `ast`, the call is in the body of the loop over the raised entries of `cmd_mint`, ahead of the
  regenerate loop that holds the one `subprocess.run`, and the read of the exit in that loop takes its value.

**What the break reaches.** The planted run stops at `branch-reconcile`, the first entry by name, since `mint` goes no further than its
first refusal. A second run over the same break, whose context was made to go on past a refusal and whose regenerate rows were
taken away, printed one refusal of `answers.stream_ownership` for each entry of the count. So the context is built for each,
ahead of any argv.

OWED: both arms seen red by the main loop, on that same edit.

**What stood before this pass.** S1, S2, S4 and S5 were built by DEPL-dShippedRelease-122 and DEPL-dShippedRelease-128, and all of
S3 but the read of a `FAILED` line. The engine is not changed. So the goal's words on the arm no longer hold: more than one criterion enters
`mint`, the clone does carry the working tree, and `mint-no-outcome-kit` has its case. Left to build were that read, the names of what the
clone copies, and the place of the case in the leg. Of the units after this one, S18 of DEPL-dShippedRelease-144 finds the one clone a run
built, and S20, S21, S25 and the clone half of S31 and S26 find their code.

**The case is in the leg again.** `MINT_HELD` is deleted, and `main` runs every entry of `MINT_CASES`.

**The clone.** Its root was listed before the first mint: it holds no `.process-monitor.conf`, and its push address is no repository. Its
`.governance/deploy.toml` is the blob gov tracks. What it copies is what `git status` lists under the tool root, so a file git
ignores is never among it, and the line of the case names each path. Over the clean clone it copied none.

**The two repairs.**
- The sentence check of `selfcheck`, its patterns read out of the engine by a probe over `tools/playbook/render_playbook.py`: one sentence
  that leaves out `GOVKIT_RERENDER` before, none after. The region of `WIRE-INTO-PROJECT.md` equals its render byte for byte, and
  `--plant runbook-order` holds. OWED: the exit of `govkit.py selfcheck`, before and after. The hook refuses that command to this role.
- `check_marker_words` of `tools/memory-tree/annotations.py`, called by its name over this tree: exit 1 before, on `runbook-order` and
  `other`, and exit 0 after. `--plant runbook-refusals`, which holds the changed case, is green.

**What the cases took**, each by itself on node d beside other sessions:
- `mint-regenerate-kits` took 388 s, PINNED at `31a8faee`, and 14 s over the break, PINNED at `31a8faee`.
- `mint-no-outcome-kit` took 31 s, PINNED at `31a8faee`, and 20 s over the break, PINNED at `31a8faee`.

No ceiling moved. `govkit acceptance matrix` pays them, under its ceiling of 7030, PINNED at `31a8faee`.

**Not driven.** `matrix.py` with no argument. The leg of `check_roles.py`, owed as the brief says.
