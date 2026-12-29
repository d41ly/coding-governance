# DEPL-dShippedRelease-67 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-67
**Caused-by:** DEPL-dShippedRelease-67

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. DEPL-dShippedRelease-17 had
built the rule, so `govkit.py` is untouched and only cases were added. Each case ran from `kit_walk.py` over scratch targets under the
host temp dir. No real target was installed into.

**Evidences:** DEPL-dShippedRelease-67
- AC1 — `python kit_walk.py --fixture --plant empty-repo` — after `install --all` the receipt's `kits` holds `memory-tree` and none of
  `check-line-length`, `check-install-prefix` and `check-placeholders`. The case had no check of it, and gained one.
- AC2 — `--plant kits-lib` — `install --kits lib` exits 2 on a target with no `deploy.toml` and on one that has it, its last line whole:
  the id, the `why_not_installable` of its descriptor, and that no target receives such an entry. Neither target is written to.
- AC3 — `--plant target-kits` — a no-flag `install` over a `deploy.toml` that names two kits leaves a receipt with those two and no other,
  where the scratch gov's default set names every kit it has.
- AC4 — `python kit_walk.py --fixture --plant install-order` — the `CONFIGURE` lines name the needed kit before the one that needs it, against
  the alphabet, as `read_kit_rows` returns them. Over this checkout's own kits the selection of `--all` equals `read_kit_rows` for the same
  ids, whole. A scratch probe around the one `empty-repo` run read its `CONFIGURE` lines too, and they stand in that order.

Each new case was seen to miss, on a break made in the process that ran it. A second selection from `read_kit_rows` in `cmd_install`'s two
calls installs nothing and exits 0 on `kits-lib`, and takes every kit of the scratch gov on `target-kits`. An order that ignores `requires`
fails each check of `install-order`. For AC1 the second selection was read by a call: it holds all three conditional kits, so the new check
would miss. The whole verb was not run again under that break.

`empty-repo` stays the dear case, minutes long, and the check it gained adds none. Each new case takes seconds.

Sentences of the spec that no longer hold: the Goal's "built as written" and the files of S1, since the verb stood already, and the one
failing case given for all four plants. Each has its deviation record.

Owed at the close: the checks above seen red by the main loop, `kit walk selftest` read for its budget row, and the other legs the spec
lists. The guard of that leg names neither `kit_factory.py` nor the `kit.toml` of `lib`, which two cases now read. `tools/gate-legs.json` is
outside this pass's write set, so it was left.
