# DEPL-dShippedRelease-62 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-62
**Caused-by:** DEPL-dShippedRelease-62

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon. Each criterion
was seen by one case of the receipt step's own fixture, which builds a scratch gov and a scratch target under the temp folder and cuts
its tags there. No tag was cut in this repository.

**Evidences:** DEPL-dShippedRelease-62
- AC1 — `python receipt_schema_5.py --fixture --case refused-clean` — one commit past a tag, `apply` exits 2 naming the tag. `git status
  --porcelain` in the target prints nothing, and no file and no directory was added, `.governance/outbox/` and the mark of the target's own gate
  runner included. Let through by the harness variable, the same `apply` leaves the mark and the receipt, so the reading could have seen both.
- AC2 — `--case update-untagged` — an install at one release, asked to move to the untagged commit between it and the next, exits 2 naming the
  newest tag, as a preview and with `--write`, and the receipt and the whole tree keep their bytes. `update --to <tag>` exits 0 both ways, and
  the receipt then holds that release.
- AC3 — `--case source-update` — gov's own `update --write`, one commit past a tag and under a committed policy of `release-tag`, ends at exit 0. Its
  receipt reads `source`, and no `install.from` line is printed.

**What stood before this pass.** The cases were written first and run over the engine as DEPL-dShippedRelease-25 and DEPL-dShippedRelease-61
left it. `refused-clean` and `source-update` held. `update-untagged` did not: a preview exited 0, and `--write` refused after the write lock had
made `.governance/outbox/`, which the release of the lock leaves. Moving the check ahead of the lock, and asking it on a preview, are the repairs.

**What `adopt` does.** `adopt --write` from an untagged commit exits 2 naming the tag and writes no receipt. It takes the lock before it asks,
so `.governance/outbox/` is left, empty, and `git status` prints nothing. Its preview exits 0. Both are DEPL-dShippedRelease-104's to complete.

**A rollback.** A scratch probe moved an install from an untagged commit to a release and back by `update --rollback --write`. It exits 0
and records `any-commit`, though the policy says `release-tag`, as before this pass.

**Seen red.** Each case was run over a scratch gov whose engine copy held one planted defect. `refused-clean` fails with the check moved to the
writer, where the kit's files, the mark and a dirty status are left, and with the check beside `validate_gate_runner`, where the empty directory is.
`update-untagged` fails with the check at the writer, with no refusal at all, and with the check asked of HEAD and not of `--to`. `source-update` fails
with the check asked in source mode.
