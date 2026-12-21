**Serves:** journal TOOL-dWellOiledMachine-81
**Caused-by:** TOOL-dWellOiledMachine-81

# Brief: spec 81's payload key spelled in the journal's key grammar, and its fixture named in the runtime kit

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 81's builder handed the unit back unbuilt a second time on 2026-12-16, at `8cdecdcc5`, with two blocking
defects in spec 81 rev-5.

First, the stall line's new key `payload-keys` (S2, the §4 Inventory row, AC3) is outside the runtime journal's key
grammar. `tools/runtime/journal.py` admits keys matching `_KEY_RE`, `[a-z][a-z0-9_]*` with an optional dotted suffix
and no hyphen, and `write_journal_line` refuses any other key. The builder probed it on a scratch repository:
`journal.py write stall ... payload-keys=error,session_id` was refused with exit 2 and wrote nothing, and the same
call with `payload_keys` wrote the line. Built as written, the recorder would lose every stall line, AC3 and AC5 could
never pass, and unit 65's hold would never fire.

Second, §4 Files touched omits `tools/runtime/kit.toml`. Its project-owned `[[files]]` list names each fixture under
`tools/runtime/fixtures/`, and the runtime self-test asserts that list equals the files there, so S3's new
`tools/runtime/fixtures/stall/limit-transcript.jsonl` needs a row in it, or the `runtime selftest` leg §7 names goes
red.

The main loop resolved both by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority. The key
grammar is the runtime kit's line contract, which every journal reader shares, so the key changes and the grammar
does not: the key is spelled `payload_keys`. The fixture gets its row in the kit descriptor, as every other fixture
under `tools/runtime/fixtures/` has.

### Items

1. S2, the §4 Inventory row and AC3 spell the key `payload_keys`, and AC3 expects
   `payload_keys=error,session_id,transcript_path`. Say in S2 that the key obeys `tools/runtime/journal.py`'s key
   grammar, citing it by `path#symbol`.
2. §4 Files touched gains `tools/runtime/kit.toml`, for S3's fixture row in the project-owned `[[files]]` list, and S3
   says the fixture is named there.
3. Bump the rev to rev-6 and the date to 2026-12-16, keep the status INPROGRESS, and record the revision in §9 with a
   citation of this brief.

### Acceptance

The following checks pass over spec 81:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "payload-keys" <that path>` prints only §9's revision line, if anything.
- `grep -n "kit.toml" <that path>` prints the Files touched row and S3.

### Gates

The spec-token checker and hygiene check 12, over spec 81. No code is written, and no suite runs.

### Non-goals

- No code, and no change to the journal's key grammar.
- No edit to any other spec: spec 65 and spec 47 are CLOSED and frozen.
- Rev-5's S5, AC4 and AC5 stand; they are not re-opened.
- §8 stays with no open questions; the forks above are resolved, and their resolution is recorded in §9.

### Limitations

Write only spec 81, at `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-81.md`.

### Reuse

Spec 81's own rev-5 is the shape to follow: a hand-back resolved by the main loop's M3 decision, the affected items
rewritten in place, and the revision recorded in §9 citing its brief.
