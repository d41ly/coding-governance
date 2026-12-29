# DEPL-dShippedRelease-101 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-101
**Caused-by:** DEPL-dShippedRelease-101

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon. Each criterion
was seen by one case of the receipt step's own fixture, which builds a scratch gov and a scratch target under the temp folder and cuts
its tag there. No tag was cut in this repository.

**Evidences:** DEPL-dShippedRelease-101
- AC1 — `python receipt_schema_5.py --fixture --case update-no-to` — an install, a release after it and an untagged HEAD after that. `update
  --write` with no `--to` exits 2 with the whole refusal, which names that HEAD and the release, and the target keeps every byte and gains no
  directory. With `--to` at the release and the same HEAD, a preview exits 0. With the gov checkout moved to the release and its branch left
  further on, `update --write` with no `--to` installs the release.
- AC2 — `--case source-update` — gov's own `update --write`, one commit past a tag and under a committed policy of `release-tag`, ends at exit 0
  and prints no `install.from` line. DEPL-dShippedRelease-62 landed it.
- AC3 — `--case rollback-prior` — an install at an untagged commit, moved to a release. `update --rollback --write` to an older untagged
  ancestor exits 2 with the whole refusal, and the target keeps every byte. To `prior_commit` it exits 0, and the older files are back.

**What an `update` without `--to` installs.** The commit the gov checkout stands at, whatever its branches and its releases are. That commit is
resolved once, and the check, the write and the stamp all read the one answer.

**Two more rollbacks are let through**, both in `rollback-prior`. One undoes an update killed in the step's up: the receipt still names the untagged
commit it stood at, and `prior_commit` is not written yet. One is a rollback run again after a kill past the step's down, which
takes `prior_commit` out: the record it began says where it was going, and another untagged ancestor is still refused there.

**What stood before this pass.** The cases were written first and run over the engine as DEPL-dShippedRelease-62 left it. `update-no-to` and
`source-update` held. `rollback-prior` did not: a rollback to any untagged ancestor exited 0.

**Seen red.** Each case was run over a copy of the engine that held one planted defect. `update-no-to` fails with the check keyed on the flag, and with
it asked of HEAD whatever `--to` says. `rollback-prior` fails with `prior_commit` the only commit let through, and with the record not read.
`source-update` fails with the check asked in source mode.
