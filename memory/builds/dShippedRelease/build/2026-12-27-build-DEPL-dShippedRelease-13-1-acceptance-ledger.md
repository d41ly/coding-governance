# DEPL-dShippedRelease-13 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-13
**Caused-by:** DEPL-dShippedRelease-13

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_fixture.py --case <name>`, over a bare remote and its clones, `RUN_CLAIMS` on, but
AC10's, which names its own commands.

**Evidences:** DEPL-dShippedRelease-13
- AC1 — `core-record` — the post-merge script runs a stub bar on a landed commit in one clone, and `read-core-verdict` in
  the other prints `verdict`, `published` and `run_id`. A later landing's run leaves that record as it was.
- AC2 — `core-record` — with the remote refusing `refs/gov/bar-red` beside a red, the record reads `RED` and `failed`. A bar
  that moves its tree's HEAD leaves `REFUSED`, read from the other clone. `--publish` with the ref free again reads
  `pushed`, the run id kept, and the bar's own counter does not move.
- AC3 — `core-undeclared` — `--deploy core` on a tree with no `GATE_POST_MERGE` starts a run, and `gate-post-merge.start`
  names the commit. Asked again while the bar waits, it prints `already shows` and the counter reads one run. Once the
  bar ends, `core` reads `green` from the other clone. With the remote gone and no copy, `read-core-verdict` exits 2.
- AC4 — `core-routes` — a planted green sets `core` to `green`; a planted red sets `red` and the `patch-key`; a planted run
  exits 3 on `running`, and with its start older than `runtime.act-ceiling` exits 4 with one `core-verdict` item open.
- AC5 — `core-ci` — a remote `RED` stands at `refs/gov/bar-red` and on the record, its source `remote-ci`. `HELD` and
  `DEAD PROBE` exit 2 and `NONE` exits 3, `core` still `pending` after each. A claimed green starts the local run, a
  witnessed one sets `green`. With no backend row the default exits 2 naming the key, and `fallback-reported` starts the
  local run and says why.
- AC6 — `core-republish` — a planted red with a failed publication sets `core` first, is published once more and raises one
  item, and a second call tries nothing again. A planted `REFUSED` is run once more after a fetch, by a bar that refuses
  again, and the next call sets `core` to `refused` and raises one.
- AC7 — `core-routes` — two runs over one red leave one intake record, named by the key `derive-red-key` prints, and
  `intake.py ratifies` prints `ratifies · landing`.
- AC8 — `core-routes` — `core-settled` exits 1 on `open · unfiled` over a red with no filing, and 0 on `settled · green`.
- AC9 — `core-settled-filed` — a filed red reads `open · filed <key>` on a node that filed nothing. A green landing of an
  unrelated build on top of it changes nothing. The same landing reads `settled · patch-green` once that build's claim
  carries the key, and `open` again once its own bar reads red. An exception on `landing:<sha>` reads
  `settled · excepted`, and `open` under `core.exceptions = "none"`.
- AC10 — `loop_table.py check` and `termination.py check` — each exits 0, the first with no line for `item.deploy.core`,
  whose row holds `deadline = "policy.runtime.act-ceiling"`.
- AC11 — `core-routes` — the filed landing ratifies. A receipt for a landing nobody recorded, and one for a build that did
  not land the commit, each print `does not ratify · landing`. A second filing for one build and commit exits 2.

`core-settled-filed` reads MISSED with the green join unkeyed in a scratch process: the unrelated build's green then
reads `settled · patch-green`. The other cases' breaks were not staged here.

**The two flags.** `push-main.sh --post-merge` and `post-merge.sh --publish` were driven by hand over a throwaway
repository too: a value outside `local` and `ci` starts nothing and exits 1, a commit that is none and a missing value
exit 2, and a commit with no verdict publishes nothing.

**Owed.** The hook refuses the suites and `--all` to this role, so rows pm10 to pm12 of the lander's suite and the leg
`deploy items` are owed their readings, and both `New arm:` lines their RED and their green, at the close. The ask
DEPL-dShippedRelease-41, whose accept line AC11 is, is the main loop's to close.
