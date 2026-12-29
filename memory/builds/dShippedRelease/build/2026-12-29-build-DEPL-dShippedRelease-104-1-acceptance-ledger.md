# DEPL-dShippedRelease-104 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-104
**Caused-by:** DEPL-dShippedRelease-104

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test suite and no gate leg but the naming lexicon. AC1 and AC2 were
each seen by one case of the receipt step's own fixture, which builds a scratch gov and a scratch target under the temp folder and cuts
its tag there. AC3 was seen by calling its one arm alone. No tag was cut in this repository.

**Evidences:** DEPL-dShippedRelease-104
- AC1 — `python receipt_schema_5.py --fixture --case adopt-untagged` — a target that holds a kit's file and no receipt, and a gov checkout one
  commit past its release. `adopt --write` exits 2 with the whole refusal, which names the commit and the release, and the target keeps every
  byte and gains no directory. So does `adopt` with no `--write`. With `--to` at the release and the checkout left where it is, the
  preview exits 0 and writes nothing, and `--write` records the release.
- AC2 — `--case update-preview` — a receipt at a release, with an untagged commit before it and one after. `update --to` the later one with no
  `--write` exits 2 with the whole refusal and writes nothing, and so does a preview of a rollback to the earlier one. With `--to` at the
  release it exits 0.
- AC3 — `read_receipt_writers` over `tools/govkit/govkit.py` answers `_cmd_apply`, `_cmd_update` and `_cmd_adopt`, each calling
  `check_install_from`, and not `derive_kit_attestations`. With the call cut from `_cmd_adopt` it names that one alone. A verb that builds an envelope,
  moves a receipt's commit or hands a receipt to the one writer is named where it never asks, and passes where it does.

**What the enumeration does not read.** That the check comes ahead of the first write, or on every path of a function. The cases observe
that for the verbs of today. It reads `govkit.py` alone, and a verb that carries none of the three signs is not counted.

**What stood before this pass.** The cases were written first and run over the engine as DEPL-dShippedRelease-101 left it. `update` refused both
previews of `update-preview` already, and only the words of the refusal were not the new ones. `adopt` did not: its preview exited 0, and
its `--write` refused and left an empty `.governance/outbox/` in the target.

**Seen red.** Each case was run over the engine holding one planted defect. `adopt-untagged` fails with the check asked on `--write` alone, asked after
the lock, asked of HEAD whatever `--to` says, and not asked. `update-preview` fails with the check of `update` asked on `--write` alone.

**The refusal's text.** It told its reader to check a release out, which changes nothing on a run whose `--to` names another commit. It now says
to name a release where the command names `--to`, and to check one out where it names none. A rollback may not reach the newest release, so
the text says "a release" there. Every arm that read the old words reads the whole text now.
