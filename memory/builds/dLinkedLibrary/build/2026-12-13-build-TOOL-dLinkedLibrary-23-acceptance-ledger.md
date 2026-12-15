# TOOL-dLinkedLibrary-23 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-23
**Caused-by:** TOOL-dLinkedLibrary-23

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-13 from base
`acfaca2928c052064b38dcc4ab8b1083ad06b77c` under `python3`, the first pass's saved patch applied and checked
against rev-7. Each plant ran one by one as `python3 adopt_instructions.py --fixture --plant <case>` in
`tools/playbook/`, over a scratch adopter `tools/playbook/adopt_instructions.py#write_fixture_tree` builds
under the temp folder and removes after. Every line marked OWED is the main loop's at the close, as are the
legs of the spec's Gates section and the `New arm:` line's RED-first observation, staged by removing the count
compare of `tools/playbook/instruction_units.py#check_legacy_pairs`.

**Evidences:** TOOL-dLinkedLibrary-23
- AC1 — `--plant three-harness` — exited 0, every expectation `held`: the capture exits 0, one pair per file
  in `ALIAS_PATHS` order after the region, each body its file's bytes (the Copilot file's final newline
  added), `--check-render --scope entry-files` green, one row per pair counting its paragraphs, and
  `adopt-playbook.sh --target <fixture> --check` green over the committed capture. OWED: `playbook render
  wiring`, `playbook render selftest` and `adopt instructions selftest`.
- AC2 — `--plant today` — exited 0, every expectation `held`: the `entry-files` scope refused each of the
  three files naming `core.py adopt instructions`, their bytes kept, and after the capture the same command
  with no `--force` exited 0. OWED: `agent-instructions wiring`.
- AC3 — `--plant pair-join` — exited 0, every expectation `held`: green with no plant, a row with no pair red
  naming `AGENTS.md#legacy:.cursorrules`, a count one above the pair's paragraphs red naming
  `AGENTS.md#legacy:CLAUDE.md`, green again without the plant; and `--plant gained-row` exited 0 with
  `ratchet.py never-gains` green at the install and red naming the added row `gained`. OWED: `ratchet (never
  gains)`.
- AC4 — `--plant strict` — exited 0, every expectation `held`: under `instructions.legacy = "refuse"` the
  capture printed `legacy — refuse: 3 paragraph(s) to rule before the first landing` (PINNED by
  `tools/playbook/adopt_instructions.py#FX_HARNESS`), the charter scope's check was red naming
  `AGENTS.md#legacy:CLAUDE.md`, each paragraph's `--rule <key> retire` exited 0, the pair and the row were
  gone, and the check was green. The first two rulings rewrote the pair through `set_region`, the last
  dropped it whole. OWED: `policy check` and `policy fixtures`.
- AC5 — `--plant rule` — exited 0, every expectation `held`: `core.py adopt instructions --rule <key> import
  --reason r` with no owner proof was refused naming it; with the proof it exited 0, wrote one `ruling` record
  carrying `- **Origin:** imported:CLAUDE.md` and the ruling `import`, the overlay gained
  `repo.legacy.claude.1` holding the paragraph's text, the pair lost the paragraph and the row's count fell by
  one; a second `--rule` on the key was refused naming the first record. OWED: `playbook validity gate` and
  `instruction render (one renderer of record)`.
- AC6 — `--plant rerun` — exited 0, every expectation `held`: a second capture appended nothing and printed
  no `captured` line, and a `.cursorrules` holding the charter's own bytes was never captured.
- AC7 — `population = "instructions-legacy"` — `git grep -n` over `tools/playbook/kit.toml` and
  `tools/govkit/registry.toml` printed one line, in `tools/playbook/kit.toml`. OWED: `govkit selftest`.
- AC8 — `item.adopt.instructions` — a probe calling `tools/loop/loop_lib.py#check_program` over the
  definition read `item.adopt.instructions` in the `adopt` program; over an in-memory copy whose row drops
  its `none` route `check_loop` refused naming the item and the outcome `none`. `git grep -n 'word =
  "legacy"'` found the row; `tools/memory-tree/annotations.py#check_marker_words` returned 0 with no
  `legacy` line, and over a scratch copy of the registry without the row it returned 1 naming `unregistered
  gov: word legacy`. `record_kinds.py --write` and `kit-dogfood-parity.test.sh --render` re-rendered the
  `ruling` row, and `grep -n` found `item.adopt.instructions` in it in both
  `tools/memory-tree/HYGIENE.template.md` and `memory/HYGIENE.md`. OWED: `loop definition`, `annotations`,
  `record-kinds` and `kit/dogfood doc parity`.
- AC9 — `adopt instructions` — `grep -n` found the section `5. adopt instructions` of `help/adopt.md`, its
  bullets the block, the list, ruling a paragraph and the strict case, and no sentence naming the verb
  reserved; `grep -n "item.adopt.instructions" help/loop.md` found the adopt program's table row, the
  section counting six items (DERIVED from the `item.adopt.` rows of `tools/loop/loop.toml`). OWED: `memory
  hygiene` and `spec tokens (a spec's own names resolve)`.
- AC10 — `adopt instructions selftest` — a probe reading `tools/gate-legs.json` found one row by that name,
  `enforces` holding `practice.verify`, argv naming `adopt_instructions.py --selftest`, and `leg_factory.py
  --list` named its declaring file `tools/playbook/kit.toml`. OWED: `run-gates canary`, `run-gates gov
  canary` and `measure-legs selftest`.
