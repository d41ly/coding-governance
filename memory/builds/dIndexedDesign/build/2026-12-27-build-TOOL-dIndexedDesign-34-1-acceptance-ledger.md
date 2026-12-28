# TOOL-dIndexedDesign-34 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-34
**Caused-by:** TOOL-dIndexedDesign-34

Every observation is the builder's, on 2026-12-27, node d, over this tree at base `7c889e0524` with the pass's edits in
place. Each scratch repository stood under `%TEMP%`, and the plants are the ones `design_lib.py --decompose-fixture` writes.

**Evidences:** TOOL-dIndexedDesign-34
- AC1 — `python -c` — `tree_lib.read_bindings` over the scratch repository read `-diff-1.md` as `bound`, kind `diff`, with both
  units its Serves line names, and `-inventory-1.md` as `bound`, kind `inventory`.
- AC2 — `python -c` — the same call read `-diff-2.md`, bound `research`, as `malformed`, named as a `diff` record.
- AC3 — `python design_lib.py --reentry tFix --base HEAD~1 --write` — over `--plant reentry-breaking` holding a `-diff-1.md`, it
  wrote `-diff-2.md` and left the first as it was; with a `-diff-7.md` of another unit beside them it wrote `-diff-8.md`, the
  number being the build's. `python build_records.py read` took the record it wrote with no refusal. With the build's folder
  gone from the tree the verb exited 2 with the factory's reason. `grep -n "build_records" design_lib.py` printed the import
  inside `write_reentry_record`.
  Note, TOOL-dIndexedDesign-46 S6: S2's `<n>` is the next number free within the build, the scope
  `tools/memory-tree/build_records.py#read_records` reds on.
  Note, TOOL-dIndexedDesign-46 S7: `TOOL-tFix-2` took `-diff-2.md` beside a tracked `-diff-1.md` of `TOOL-tFix-1`, and the import grep is
  dropped for that reading.
- AC4 — `python -c "import build_records"` — imported; in a scratch copy of the kit with the `inventory` row out of `KINDS`, and in
  one with it out of `TYPED_RECORD_KINDS`, the import refused naming `inventory`.
- AC5 — `python -c` — `loop_items.check_record_versions` over `tools/loop/loop.toml` gave the two
  `loop: record-version record-kind.<kind> · 1 ·` lines and no refusal, and the `tomllib` read listed both rows; with a field
  added to the `diff` entry's `required` it refused naming `record-kind.diff`, and with the `inventory` row out it refused
  `item.design.inventory`'s `returns`. OWED to the close: `python tools/loop/loop_items.py check`, a gate leg.

What `TOOL-dIndexedDesign-20`'s ledger owed to this pass's tip under its AC7 and AC8: `python gen_build_index.py --inventory tFix`,
by the verb alone, exited 0 over `--plant inventory`, and 1 over `inventory-missing` and `inventory-of`, each naming the unit.

`test_reentry_joins`, the block of `gen_build_index.py` this pass took the lent token out of, was run alone outside its suite and
every arm of it held. `record_kinds.check_record_kinds` and `record_causes.check_cause_writers`, called in process over this
tree, gave no red. `python build_records.py --fixture --plant typed-kinds` printed its PASS line, and in a scratch copy it
failed on each of these: `repeatable` out of the `inventory` entry, a field listed only on its second line, the repeat admitted
for every field, `diff` out of `TYPED_RECORD_KINDS`, and `diff` out of both lists.

Owed to the close: the legs of the spec's Gates section, and the recorded RED-first reading of the new arm, the `typed-kinds`
plant of `tools/memory-tree/build_records.py`.
