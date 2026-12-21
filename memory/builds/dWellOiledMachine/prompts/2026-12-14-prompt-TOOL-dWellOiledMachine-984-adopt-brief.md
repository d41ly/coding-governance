**Serves:** journal TOOL-dWellOiledMachine-984
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 984 — the loop kit's `request.py key -`, adopted ahead of unit 4

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Spec TOOL-dWellOiledMachine-4's §8 F3 is resolved (owner, 2026-10-29) to (b): the prompt-submit pack pipes the
owner's prompt into `request.py key -`, so an unredacted prompt is never written to disk to be keyed. The verb keys
a file only: `tools/loop/request.py#main` declares `key.add_argument("file")`. The ask was never filed. It is now
filed as TOOL-dPlacedRequest-113. This unit, TOOL-dWellOiledMachine-984, adopted as a discovery (M10), builds the
stdin mode ahead of unit 4, as unit 982 built a roles-kit verb ahead of unit 43.

### Items

1. Write the spec for unit 984 at order 39, ordered before unit 4, at the tier the kickoff engine assigns to a new
   read mode on a shared kit's verb. Its status header carries `closes TOOL-dPlacedRequest-113`.
2. `request.py key -` reads the text from stdin and prints the key `derive_request_content_key` gives for it. Read
   `read_request_text` and `derive_request_content_key` at HEAD, and state how stdin's bytes are decoded so that
   the key equals the key `request.py key <file>` prints for a file holding the same bytes. Decide from the code
   what an empty stdin does; if the code does not decide it, write a fork (M3).
3. Make the acceptance criteria direct probes: a fixture plant in `request.py`'s own `PLANTS`, keying the same
   bytes through a file and through stdin, and an empty stdin refused with exit 2.
4. Files touched: `tools/loop/request.py`, its help page, and `memory/map/generated/symbols.json` if a symbol
   moves. Run `check-spec-tokens.py --spec` and name in §7 every leg §4 trips.

### Acceptance

Spec 984 is written with status SPECCED. `python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it, and it carries the
`**Derived:**` line its sibling 982 carries.

### Gates

The spec-token checker and hygiene check 12 over the spec. No code is written, and no suite runs.

### Non-goals

- No edit to a CLOSED spec, and no edit to spec 4: a sibling spec pass revises it.
- No write in dPlacedRequest's folder. TOOL-dPlacedRequest-113 is closed by this spec's `closes` verb.
- No other verb of `request.py` changes.

### Limitations

Write only spec 984 under `memory/builds/dWellOiledMachine/spec/`.

### Reuse

Spec 982, the same adoption of a shared kit's verb ahead of the unit that reads it, as the shape to follow.
