# DEPL-dShippedRelease-68 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-68
**Caused-by:** DEPL-dShippedRelease-68

The builder pass of 2026-12-27, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every
criterion was seen over a bare remote and its clones, `RUN_CLAIMS` on, by one case or one plant run alone.

**Evidences:** DEPL-dShippedRelease-68
- AC1 — `python deploy_fixture.py --case engine-late-close` — another name of `engine-records`. `--deploy unlease` ends the
  build's lease while the landed commit has no verdict, and `close` is held on `check_core_settled`. With the verdict green,
  `--deploy close` runs from a session's tree that is dirty and ahead of main by another build's commit. This tree's own
  lander prints `fence — none · terminal build` and no notice line, the default branch gains the transition with
  `release-outcome=verified` and nothing outside the build's folder, and the driver prints `close — fixture · closed`.
- AC2 — `python deploy_items.py --fixture --plant records-after-close` — over a prepared merge the lander exits 1 with the
  remote's tip where it was: for no lease, a live one, one live again before the push, one that does not read, a product file
  in the range, and no loop kit beside it. The flag given twice, without `--land` or without `--slug` exits 2.
- AC3 — `python deploy_fixture.py --case engine-late-close-held` — another name of `engine-close`. A planted lander that exits 5
  at `--prepare`, then one that exits 6 at `--land`, each leave `--deploy close` at exit 3 with `records — held · landing queue`
  and `records — held · landing turn`.

After each of these closes the worktree and the branch it made are gone, a worktree of somebody else's beside it stands, and
the session's tree reads as it did. The second held one began beside the worktree of a killed run and took it away. A
directory, a branch and a live lock of the build's name that are not a late close's own are each left, with no lander run.

The fix pass of 2026-12-27 holds that for a directory whose `.git` names another clone's git dir. `engine-late-close-held`
plants one that is gone: the close exits 2 with both files there. Asked alone, `check_wake_leftover` refuses a relative
`gitdir:` line of a live worktree and takes one of this clone's that is gone, and `engine-late-close` lands over a leftover of
that last kind. On `6754a041db`'s driver the case read MISSED, the lander run and the directory deleted, and both answers of
the function were yes. A scratch probe ran the whole late landing, its lander stubbed, over twelve such paths: another clone's,
gone or live, absolute or relative, and this clone's live one on another branch each exit 2 untouched, and this clone's own,
gone or standing, absolute or relative, are taken away. A git dir that is gone shows its clone and not its branch, which is
the one leftover deviation 905's `on that branch` does not reach.

`check_unqueued_ask` reads `test_queue_entry_owed` over a build that left the queue and whose HEAD no landing holds: it is
owed an entry, as DEPL-dShippedRelease-59 S2 states and nothing drove before.

Seen to fail: with the records test cut out of `check_records_after_close` the product file landed, `landed-gated`, and the
plant read MISSED. The first run of the late landing read MISSED too, refused for the card commit that follows a terminal
move, which `test_records_landing` did not admit. With a lander that drops the flag, the plain `--land --slug`,
the fence answers `lease refused — tombstone`, the close is held and AC1 reads MISSED.

**Owed.** The hook refuses `--all`, `--selftest` and every suite to this role. So the legs over `deploy_fixture.py`,
`deploy_items.py` and `push-main.test.sh`, its row 104 included, are owed their own reading at the close, with the RED and the
green of both `New arm:` lines: the plain `--land --slug` for the first, the records test cut out for the second.
