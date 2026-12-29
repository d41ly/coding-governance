# DEPL-dShippedRelease-29 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-29
**Caused-by:** DEPL-dShippedRelease-29

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every case ran alone,
over a scratch adopter and, where an update ran, a scratch gov, all under the host temp dir. No repository of anybody's was updated and
no ref of this one was written.

**Evidences:** DEPL-dShippedRelease-29
- AC1 — `python update_report.py --plant states` — each of the six states holds its one row, and the tally reads `1` for each. Then a
  second kind is registered in the scratch tree's own `kinds.toml`, and its row prints with nothing else changed.
- AC2 — `--plant repository-rows` — one row of each of two kinds prints under `repository` with its kind and its tag. Then
  `govkit.py update --write` over a release that moves the rows' own kit alone prints the row under its `composition` heading, with the
  row that the release added, and the tally follows. With the renderer's kit left out of the touched ones the case misses.
- AC3 — `--plant upstream-new` — the row that a repository row reaches over two `needs`, the second inside a list of its own, prints
  under `review` and names it. The other new row does not, and both print a state. `git worktree list` names one worktree, and the refs,
  the objects and the index are as they were. A hook of three kinds and a filter were planted, and none ran, where a `git worktree add` in the same
  repository runs them. `--plant killed` ends the process inside the block, with the same reading after it.
- AC4 — `--plant drop-add`, `drop-remove` and `drop-raise` — each exits 1 and prints `report — missing widening` with the row, the field, the
  op and the value, and no charter is written. `all-three` exits 0 with each value on a line of its own. `invented` exits 1 on a line that no patch makes.
- AC5 — `--plant lost-orphaned` — the update prints one `lost` line for the patch and exits 3, with a kit beside it whose hole is open and
  whose finding prints too. `lost-restored` exits 3 on the leg put back. `unrelated-hole`, that kit alone, prints no `lost` line and
  exits 1. `lost-once` holds a patch that is held out for a field, and one that HEAD had said already, which does not print again.
- AC6 — `python kit_walk.py --fixture --plant outcome-lost-change` — the last line reads `outcome: lost-change` at exit 3, the next update
  reads `applied`, and an install over it says the word at its own exit. `loop_lib.py --check` is refused to this role by the hook, so it is owed
  at the close. The functions it is made of were called over the definition: no route and no declaration is refused.
- AC7 — `grep -c "exit 3" overlay-rows.md` — it prints `1` from the `help` directory, and the page's table gives the four exits.

Each case was seen to miss on a break of its own: the kit that prints the report not joined, the comparison taken out, the report read at
HEAD, HEAD's own losses not asked, one `needs` followed and not the next, the exit left at the findings', and a leg put back in silence.

The kits were installed whole into an empty repository from a clone that held this unit's tree as a commit. Its charter rendered over the
staged install and again once landed. An update that moved `loop.toml` alone then printed the report of every row, and a value of the adopter's
overlay that held a line break and a `lost` line of its own printed as one line. A leg taken out of the list came back at exit 3.

An offer prints `composition: not read, since the offer mode is on`, and its order gives the render as a command. `offer.py --fixture --plant
canary` holds that the render is not started, and `canaries-off` that it is with the mode out. `--plant lost-leg` ends an offer at 3: it is an update, its
order has the heading `Changes of yours that are gone`, and the line of the run says so.

The readers of the exit. `offer.py` read a 3 as undeliverable and now reads it by its findings. `kit_walk.py` gives it its word. The lander runs source mode
alone, which returns ahead of any of it, and takes any exit but 0 as a refusal. `upgrade_walk.py` reads a 3 as a walk that did not
return, by its exit, which its sample adopter cannot reach: it holds no overlay and deletes no leg. The other callers are fixtures of the same kind.

The five cases of `kit_walk.py` that counted one hook too few hold again, each run alone: `hooks-install`, `install`, `attend-all`,
`attend-fails` and `attend-dies`. Every observation they made is still made. The guard of `kit walk selftest` names the two files it lacked, and the
one of `playbook render selftest` the files of the deployer that the four update plants run.

What it cost. A plant with no update ends within about ten seconds and one with an update within about thirty, on a node that other sessions were using.
They run side by side in `playbook render selftest`. DEPL-dShippedRelease-29 moves no ceiling. The budget row of that suite was priced before them, so its next reading
has to say whether it still fits.

Owed at the close: `playbook render selftest` with `drop-add` seen red, `govkit selftest` with the arm of the four exits seen red, `kit walk selftest`,
`offer selftest`, `loop item kind`, `docs`, the other legs the spec lists, and `python tools/roles/check_roles.py`.
