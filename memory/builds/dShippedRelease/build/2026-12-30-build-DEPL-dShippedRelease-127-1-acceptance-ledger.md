# DEPL-dShippedRelease-127 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-127
**Caused-by:** DEPL-dShippedRelease-127

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. No mint and no
prepare ran in this repository: each ran in a scratch clone under the temp folder, and the lander's `origin` was a bare scratch remote.

**Evidences:** DEPL-dShippedRelease-127
- AC1 — `python tools/govkit/matrix.py --case mint-moved-kit` — by deviation the case is the matrix's and not the emitter's. Run in this
  tree and again in a scratch clone of it, it exits 0: the clone holds the blob of `.governance/deploy.toml` that gov tracks, `mint`
  goes on past `ci-not-declared`, and the kit's version line has moved.
- AC2 — `stream_ownership` — respelled with a comma where its em dash was, and committed in a scratch clone of this tree. The case run
  there prints `not armed · deploy.toml refuses nothing` and exits 1, and no `mint` runs.
- AC3 — `bash tools/push-main.sh --prepare --slug tMint` — in a scratch clone whose descriptor carries the plant, the kit's move
  committed on a run branch, it exits 0. The branch's tip is a merge of the advertised tip and the move, it holds the raised version
  line, and the tree is clean. By deviation no arm holds this run.

**Seen to miss.** Each break was made in a scratch clone or in the process of a probe, never in a file of this tree.
- A minimal `deploy.toml` written over the clone's, section 7's failing case: the row on the tracked blob missed, and so did the
  row on the refused answer.
- `target_context` restored in `cmd_mint`, uncommitted: both rows of the state held, and the row on `mint` missed, quoting the refusal.
- The same break under the lander: `--prepare` exits 1, quotes the refusal of `answers.stream_ownership`, leaves the run branch at the
  move and drops its ticket.
- `check_answers_armed` called alone by `python -c`: true over gov's answers with the plant, and false without the plant, with the answer
  respelled, and where the refusal is of another key, which its line then quotes.

OWED: the arm seen red by the main loop, on the first of them.

**What stood before this pass.** The clone, its plant and the case were built by DEPL-dShippedRelease-122. The correction S3 states stands
too: section 5 of that unit's spec says since its fold that a refused exit is one the lander routes, and that no target context is
built in `mint`. No record was written for it. Only S2's term and the row on the tracked blob were left to build.

**What the case does not see.** The clone holds what is committed, so a respelling of gov's `deploy.toml` reds the case once it is
committed and not before. The term reads one answer, as AC2 asks.

**What each run took**, by itself on node d beside other sessions:
- `mint-moved-kit` took 12 s at the most, PINNED at `e5c9f664`.
- `--prepare` on the clone took 123 s, PINNED at `e5c9f664`, and no suite pays it.

No ceiling moved. `govkit acceptance matrix` pays the case, and the two rows add no child but two reads of git.

**One run left out.** A first `--prepare` ran on a clone that still held `.process-monitor.conf`, because the shell had rewritten the
pattern that leaves it out. It started the kit's watcher over that clone. The watcher had ended no process, and it was stopped by
its own id. The run is no evidence here: AC3 is the run after it, on a clone seen to hold no such file and to start none.

**Not driven.** `matrix.py` with no argument. The leg of `check_roles.py`, owed as the brief says.
