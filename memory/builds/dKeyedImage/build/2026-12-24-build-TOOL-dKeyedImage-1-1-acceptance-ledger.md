# TOOL-dKeyedImage-1 — acceptance ledger

**Serves:** log TOOL-dKeyedImage-1
**Made-by:** lease-dKeyedImage
**Caused-by:** TOOL-dKeyedImage-1
**Origin:** written

The gov-builder pass made these observations on node d on 2026-12-24. Its base was `b316e0e0ce`, whose
`tools/` and `help/` are byte-equal to `8674b893`. Every probe ran over one scratch clone of the
worktree under the session scratchpad, with `ROW_DUPLICATE_PIN="3"` appended to `.memory-tree.conf`
and committed. The programs were spawned from the worktree's `tools/govkit/steps/`. The probes
were `phase_probe.py` (AC1 to AC3), `stage_probe.py fresh|pre` (AC5) and `refusal_probe.py` (AC6).
Each ran once at the base for the red-first reading and once at the tip for the green one.

The govkit selftest and `upgrade-walk` legs are held, and the owner typed no `slow suites:`, so the
pass ran neither of them. It ran no gate leg beyond the naming lexicon. `lexicon.py` exits 0 at the
tip, with its verb offenders at the pin's 1489.

**Evidences:** TOOL-dKeyedImage-1
- AC1 — `8674b893` — at the base, `conf_pins_home_dir.py up <clone> --key ROW_DUPLICATE_PIN` exited 0 and wrote `row-duplicate-pin-to-ledger.before.json`, with no `-2` image (`-2 image present: False · predecessor image present: True`). At the tip it exits 0 and writes `<clone>/.governance/steps/memory-tree/row-duplicate-pin-to-ledger-2.before.json`, with no predecessor image. The image's `step` field reads `memory-tree/row-duplicate-pin-to-ledger-2`.
- AC2 — `restored nothing` — at the base, `down` was a usage error (exit 2, `usage: python conf_pins_home_dir.py up <target> ...`). At the tip, `down` after the up exits 0 and prints `restored .memory-tree.conf, memory/project/row-duplicates.txt`. Then `git -C <clone> diff --quiet HEAD -- .memory-tree.conf` exits 0, and the `-2` image is gone. Over a clone where only `conf_pins_to_ledger.py up` ran, `down` exits 0 and prints `restored nothing: no before-image, no up applied`, and `git status --porcelain` is unchanged.
- AC3 — `--key ORPHAN_ID_PIN` — `up` and `down` with `--key ORPHAN_ID_PIN` each exit 2 at the tip. `up` over a `git init` scratch whose `.memory-tree.conf` assigns no pin exits 0 and creates no `memory/` and no `.governance/`. Over the clone with `memory/project` removed and committed, `up` exits 0 and `memory/project/row-duplicates.txt` exists. Its stderr holds no `no directory`, and the image is at the `-2` id.
- AC4 — `grep -n 'conf_pins_home_dir.py", "down"' tools/memory-tree/kit.toml tools/codebase-map/kit.toml` — prints three lines, `tools/memory-tree/kit.toml:1107` and `:1115` and `tools/codebase-map/kit.toml:237`, one on each `-2` row. `grep -c 'conf_pins_to_ledger.py", "witness"' tools/codebase-map/kit.toml` prints 1, and `git diff 8674b893 -- tools/govkit/steps/conf_pins_to_ledger.py` prints nothing (0 bytes).
- AC5 — `run_step_walk` — at the base, for both the fresh receipt and the predecessor-`applied` one, the walk recorded the step `applied`. Its staged set was empty, `image lists: []`, and after the commit `run_reverse_walk` recorded `rolled-back` with nothing staged. In the predecessor case the rollback also removed the predecessor's image. At the tip both receipts read `applied`, with `.memory-tree.conf` `M ` and the `-2` image `A `, read through `upgrade_walk.read_staged_paths`, and no path the image lists is left unstaged. After the rollback both read `rolled-back`, with `.memory-tree.conf` `M ` and the `-2` image `D `. The conf equals its pre-walk bytes and the predecessor's image is unchanged in both. The image also lists `memory/project/row-duplicates.txt`, which the cached diff omits because its seeded bytes equal gov's committed ones (deviation 1). The selftest arm `check_pin_successor_staging` and the `upgrade-walk` leg's `up` and `down` staging assertions over release-0 are OWED to the close, each with its RED-first run.
- AC6 — `its down is owed` — `upgrade_steps.derive_reverse_steps` over the tip, `--to` `60d90cb7`, the pin of `tools/govkit/fixtures/release-0/pin.txt`, with `memory-tree/row-duplicate-pin-to-ledger` recorded `applied`, raises a Refusal naming the id, `[[retired]]` row 6 and `its down is owed`. With the id recorded `rolled-back` it returns 40 rows. The two readings were the same at the base. `grep -n "row-duplicate-pin-to-ledger" help/upgrade-steps.md` finds line 302, the new "A retired counted pin's step" bullet under "Rolling back", which holds the refusal and its remedy. It found nothing at the base. `grep -n "staged" help/upgrade-steps.md` finds lines 579 and 582, the `up` and `down` case lines. The arm `check_retired_pin_rollback` is OWED to the close, its RED-first run being the refusal assertion run over the `rolled-back` twin.
- AC7 — `python tools/govkit/upgrade_steps.py frozen` — OWED: it and `python tools/govkit/step_gate.py` are gate legs, which the main loop runs after this commit.
- AC8 — `grep -n '("conf_pins_home_dir.py", "up"' tools/govkit/selftest.py` — prints nothing. The arms spell the program as `PIN_SUCCESSOR_PROGRAM`. `grep -n '("conf_pins_to_ledger.py", "down")' tools/govkit/selftest.py` prints line 6094 in `STEP_RUN_EXEMPT`. The census is OWED to the close, in the held govkit selftest.
- AC9 — `grep -n "pin-to-ledger-2" tools/govkit/steps/conf_pins_home_dir.py` — prints lines 2, 20 and 24. Line 20 is the up's image at `.governance/steps/<entry>/<pin>-pin-to-ledger-2.before.json`. Line 24 is THE DOWN's restore of only the `-pin-to-ledger-2` image, with no fallback, and the between-landings reason follows on lines 25 to 27.
