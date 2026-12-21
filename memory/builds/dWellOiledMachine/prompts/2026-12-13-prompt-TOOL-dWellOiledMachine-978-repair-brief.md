**Serves:** journal TOOL-dWellOiledMachine-978
**Caused-by:** TOOL-dWellOiledMachine-34

# Brief: unit 34's pass-leg repair — trace.py's four nested names and three kit-path spellings

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 34 was CLOSED at `f1a29f6db`. Its pass legs then went red on three counts in product code. Unit 34 is a
CLOSED Tier-2 unit, so the repair is this new Tier-1 unit, TOOL-dWellOiledMachine-978. The unit was adopted
with `--rescope --act add`, after a `--fix-pass` row on unit 34 with reds 3.

1. **Lexicon, both the naming-predicates leg and the wiring leg.** The new file `tools/runtime/trace.py` defines
   four nested functions whose leading token is not in the declared VERBS table: `walk` (line 405), `git` (481),
   `put` (485) and `filled` (494). Together they lift the verb offenders to 1469 over the pin of 1465 in
   `.lexicon.conf`.
2. **install-prefix.** There are three literal kit-path spellings:
   - `tools/runtime/trace.py@a8cf52f2:574` joins `"unattended"` onto the absolute git dir.
   - `tools/unattended/stall-recorder.test.sh@59901906:303` spells `../runtime/journal.py` in a comment.
   - `tools/unattended/stall-recorder.test.sh@59901906:340` spells `$TMP/kit/runtime/journal.py`.

   The leg is a pure ban, with no waiver.

### Items

1. Write a Tier-1 micro-spec for unit 978, with order 33. In it, rename the four nested functions to names that
   `python tools/lexicon/lexicon.py --suggest <name> --as py.function` answers OK for, and update every call site.
2. Re-spell the three kit paths:
   - Derive each one from a variable that already holds the kit's directory, such as stall-recorder.test.sh's
     `RT_SRC`, which comes from `resolve_kit_dir`, or the copy dir it names.
   - Rephrase the comment so it spells no kit directory.
   - For trace.py's sidecar path, use whatever the install-prefix leg accepts for the unattended kit's state
     directory name, read at HEAD.
3. Make the acceptance criteria direct probes:
   - `python tools/lexicon/lexicon.py --offenders` lists no `tools/runtime/trace.py` row.
   - The install-prefix check names none of those three lines.
   - `python tools/runtime/trace.py --fixture` still passes.
   - `bash -n` passes on the test file.
4. Files touched lists only `tools/runtime/trace.py` and `tools/unattended/stall-recorder.test.sh`, plus the
   map render `memory/map/generated/symbols.json` if a symbol moves.

### Acceptance

Spec 978 is written READY at Tier-1. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No edit to unit 34's CLOSED spec.
- No re-pin of `.lexicon.conf`.
- No behaviour change in trace.py or the suite.
