# Spec brief — dBlankedReceipt: the shared design every unit's spec is written against

**Serves:** research DEPL-dBlankedReceipt-1 DEPL-dBlankedReceipt-2
**Caused-by:** DEPL-dBlankedReceipt-1

Read first: the build README and the prompt record `2026-12-14-prompt-DEPL-dBlankedReceipt-1-brief.md`.
Its D1 to D5 are the definition of done, its T1 to T3 the testing criteria, its Non-goals the cut-line;
every spec carries the criteria it owns, verbatim in meaning, and no criterion twice. Write ONLY the
unit your handoff names.

## The defect, measured at BASE `2a194c4b1`

- `tools/memory-tree/kit.toml@2ef1a5d9:23-31` declares two `[[files]]` rules with `path = "<file>"` and
  `role = "seed"`: `build-readme-slot-limits.txt` and `build-readme-slot-highwater.txt`.
- govkit reads a rule's sources through `rule_sources` (`tools/govkit/govkit.py@3a0eeb2c:421-438`), which reads
  `include` and `root_relative` only. Both rules therefore name no source, claim nothing, and the
  kit's `include = "**"` engine rule installs both files as `engine`.
- `apply`'s writes channel (`tools/govkit/govkit.py@3a0eeb2c:8195-8222`) records each engine row with the `sha256` of gov's
  bytes. The kit's adopter, `tools/memory-tree/adopt-memory-tree.sh@a125ead8:796-825`, then blanks every
  ceiling value in the installed `build-readme-slot-limits.txt`, as the `slot-budget-ceilings` hole
  (`tools/memory-tree/kit.toml@2ef1a5d9:221-226`) says it must.
- `tools/run-gates/check-receipt.py` grades every `engine` row's bytes against its `sha256` and skips
  `seed` rows by contract (its docstring, lines 16-17). So the blanked file reds the adopter's
  `receipt sync` leg permanently. The high-water file reds the same way the first time
  `gen_build_index.py --bump` writes it in an adopter.
- `selfcheck` grades a rule's `role` against `ROLE_KINDS` (check 3b, `tools/govkit/govkit.py@3a0eeb2c:1879-1890`) and no
  rule's keys, so nothing refused the typo. The deferred ask **TOOL-aScouredKit-18** measured the
  class on 2026-08-30: `read_descriptors` is `load_toml` and nothing else, a `bogus_key` and a
  `gaurd` typo both left `selfcheck` at exit 0, and it named dead declarations
  (`requires_config_first` in the unattended descriptor, `placeholders` on `[[files]]`, a
  `kit = "cross-os"` naming a `[[block]]`, `drop_blocks` documented in `WIRE-INTO-PROJECT.md`).
- A crude probe at BASE (every key a descriptor table spells, against every quoted string in
  `tools/**/*.{py,sh,js}`) flags `<top>.why_two_ids`, `[adopt] requires_config_first` and
  `[[files]] delegate`. It did NOT flag `[[files]] path`, because `path` is quoted for other tables:
  a global string search cannot see this class, which is why the key sets must be declared per table.

## The units, in order

Each spec's header tail carries `order <n>`, and each declares its `### Edges` to the other.

| Order | Unit | Writes (estimate; the spec owns the final list) |
|---|---|---|
| 1 | DEPL-dBlankedReceipt-1 | `tools/memory-tree/kit.toml`, the memory-tree version line, `tools/govkit/govkit.py` only if `update` does not already rewrite a re-resolved role onto the receipt row, govkit's fixtures or self-test arms, the govkit version line |
| 2 | DEPL-dBlankedReceipt-2 | `tools/govkit/govkit.py` (one declared key set per descriptor table, a selfcheck arm), govkit's self-test arms, each descriptor holding a dead key the arm finds, `WIRE-INTO-PROJECT.md`, the govkit version line |

Both write `tools/govkit/govkit.py`, and unit 2's gate reds the BASE tree until unit 1 lands, so they
sequence (M6 clause 1): unit 2 depends on unit 1.

## Unit 1 — what its spec must settle

- The two rules spell `include`, keeping `role = "seed"` and their `why`. Confirm by a fixture, not by
  reading, that a `seed` rule beside the `**` engine rule takes the file out of the engine pool.
- The adopter already holding a receipt that says `engine` for either file: `cmd_update` re-resolves
  a row's role from the descriptor rule (`tools/govkit/govkit.py@3a0eeb2c:10829-10836` reads `role` there). The spec must
  establish from source whether the re-resolved role is written back onto the receipt row. If it is,
  unit 1 writes no govkit code and D2 is a fixture over the existing path. If it is not, the spec
  chooses between extending `update` and an upgrade step under `tools/govkit/steps.toml`, by M12:
  the test that discriminates is D2's fixture run at BASE. Either way the file's bytes are never
  written: `seed` rows are `report-reseed` in `update`.
- Acceptance it owns: D1, D2; testing criteria T1, T2.

## Unit 2 — what its spec must settle

- ONE declaration of the keys each descriptor table admits, in govkit beside `ROLE_KINDS`, read by a
  new selfcheck arm that refuses an undeclared key naming the entry, the table and the key. A key
  that only documents (`why`, `note`) is declared as such, not read as an install input.
- A `[[files]]` rule that names no source (no `include`) is refused, naming the entry and the rule.
- Run the arm over the real tree first ([class]): every key it reds is either declared with the
  reader that reads it, cited by path, or removed from its descriptor. The candidates above
  (`why_two_ids`, `requires_config_first`, `delegate`, `placeholders`) and the ask's
  `drop_blocks` documentation each get one disposition in the spec; none stays undecided.
- `closes` TOOL-aScouredKit-18's allowlist half. That ask's second half, the `UNGUARDED` warning
  predicated on `dropped and not guards`, is a different mechanism and is OUT of this build.
- The descriptor key documentation in `WIRE-INTO-PROJECT.md` states the declared sets' source.
- Acceptance it owns: D3, D4, D5; testing criterion T3, observed red at BASE (where the two `path`
  rules still stand) and on a planted unknown key.

## Rules every spec keeps

- Tier-2: both edit shipped kits.
- Run `python tools/check-spec-tokens.py --list` before dating the spec, and name every leg it lists.
- Run `pinned-facts` on every figure the spec pins.
- No pass runs the merge bar or a self-test suite; each unit verifies with its own fixture or probe.
