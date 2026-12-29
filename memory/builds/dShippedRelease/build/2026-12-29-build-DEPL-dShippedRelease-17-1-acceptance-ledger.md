# DEPL-dShippedRelease-17 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-17
**Caused-by:** DEPL-dShippedRelease-17

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every case ran alone,
from `kit_walk.py`, over a scratch gov and scratch targets under the host temp dir. The two cases over the real kits ran from a clone
that held this unit's own tree as a commit, since an install takes its bytes from HEAD. No real target was installed into or updated, no
owner item was raised outside a stand-in, and no ref of this repository was written.

**Evidences:** DEPL-dShippedRelease-17
- AC1 — `python kit_walk.py --fixture --plant outcome-applied`, and the same for `attended`, `step-failed`, `downgrade-refused`, `held-edits`,
  `stale-edge` and `no-target` — each run's last line reads its word. `lock-reclaimed` reads `outcome: applied · also lock-reclaimed`. Under
  `step-failed` the receipt holds the first step applied and the second failed, and the stand-in for the mailbox got one `step-failed`
  with `rerun` and `rollback`. `--plant outcome-unknown`, an update that conflicts, prints `no outcome` and what conflicts, and `words`
  shows each word from a state of its own and three states refused by name.
- AC2 — `python kit_walk.py --fixture --plant empty-repo` — `install --all` over a repository with no commit exits 0 in one process, no line
  reads `unclassified`, `memory-tree` comes before `playbook-render`, `lib` and `govkit` are absent and the last line reads
  `outcome: attended`.
- AC3 — `memory/HYGIENE.md` of that tree carries `gov:kit memory-tree@`, with the kickoff manifest seeded in the same folder. The install's
  order names `process-monitor`, `playbook-render`, `loop`, `unattended` and `lexicon`, each in the adopter's own words, and `review-harness`
  with the files it did not render. `--plant foreign-memory` leaves a file of the owner's where it was, and the order holds the refusal.
- AC4 — `--plant hooks-install` and `hooks-update` — one order and one `open` row a hook, each with its whole command, and a second update
  writes them again and adds none. `check-receipt.py` prints an `order open` line for each.
- AC5 — `--plant no-hooks-run` — with canaries in `core.py` and `legacy_ledger.py`, neither ran under `install` nor under `update --write`.
- AC6 — `--plant attend-all --stub terminal` — each canary fired once with the build and the unit in its command, each row reads `applied`, and
  a second run starts nothing. With no stub, `attend` exits 2 and its message names the terminal, whole.
- AC7 — `--plant attend-fails` — the first row stays `applied`, the rest `open`, one item is raised under the build, and the run after the
  repair starts at the second row. `attend-dies` kills the run between a command's end and its record: the next one takes the dead lock over and
  starts at that row. `attend-strange` plants rows with a command of their own, and none is run.
- AC8 — `--plant backlog-step` — on `shards` and on a blank mode the walk stops `attended` with an order that holds `migrate_backlog.py --plan`
  and its `--write` form. On `builds` the step reads applied and there is no order.
- AC9 — `python loop_lib.py --check` — refused to this role by the hook, so it is owed at the close. The functions it is made of were called
  over the definition: the four `item.kits.*` rows stand in the `kits` program, and no declaration, route or seed is refused.
- AC10 — `grep -c attend install.md` and `grep -c backlog-shards-to-builds upgrade-steps.md` — each prints more than `1` from the `help`
  directory.

Seen beside them. `then`: a kit's first stop is run again to its end, and `apply`, `check` and `update` over the same kits print the same
with the key and without it. Over the real kits that gained a row, `apply`, `check` and `update` of this tree and of the commit this pass
began at end at the same exits, and only the words of a stop moved. `held-down` answers the ask DEPL-dShippedRelease-173: a rollback goes past a down that
was run, by hand or by `attend`, stops again at one that was not, and goes past a step nobody ran the up of. `install` twice over one target ends
the same both times.

Each case was seen to miss on a break of its own, made in the process that ran it: a default word, no order written, a hook run by the
verb, rows that pile up, one id for both adopts, the old question of a rollback, a command read off the receipt, nothing recorded, a step's check never
asked first, and a stop never run again.

What follows from a blank `BACKLOG_MODE` reading as `shards`, which the kit's own reader decides: a repository just installed into stops at
its first `update --write`, exit 1, its receipt not stamped at the release, until its owner makes the move. So does every adopter still on
shards at each update, an offer to one of them leaves orders alone, and `attend` runs none of the hooks behind that step.

Found and left alone: `adopt-lexicon.sh --scaffold` exits 1 over a declared tree, so a second plain `apply` fails there as it did. `adopt
declarations` is no verb of `core.py` until DEPL-dShippedRelease-28 adds it, so an update's row for it stays open.

Owed at the close: `kit walk selftest` seen red and its own reading for its budget and ceiling rows, `govkit selftest` with `check_walk_routes`
and the arms this unit moved, `govkit acceptance matrix`, the other legs the spec lists, `python tools/roles/check_roles.py`, and the held
`upgrade-walk`, whose sample adopter now says its backlog has moved.
