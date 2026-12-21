**Serves:** journal TOOL-dWellOiledMachine-994
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 994 — a prefix allowance refuses a PowerShell call that runs an injected command

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The closing diff review's round 1 (`memory/builds/dWellOiledMachine/reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md`) exited CONVERGED with blockers 0, highs 3 and minors 4, disposition promote, to units (run-state review row 2026-12-19). BUILD-METHOD M4's diff-exit rule promotes every confirmed finding: one unit per HIGH, and the MEDIUMs and LOWs batched into one. This unit carries item H1 (finding id 1).

### Items

1. Write spec 994: ordered directly after unit 973, Tier-2, base `710b9f0c0`, status SPECCED, `advances TOOL-dWellOiledMachine-62`, with the `**Derived:**` line its siblings 991 to 993 carry.
2. Its one mechanism: `tools/runtime/dispatch.js#checkAllowance` judges a prefix allowance by the shell the call runs in. A PowerShell call is refused on every construct that runs a command inside an argument (`(`, `@(`, `$(`, a script block), or a PowerShell prefix rule matches only an exact command; pick one by M3 and state why. The `:*` suffix is anchored at a word boundary (`^<prefix>(?:\s.*)?$`), so `git log:*` no longer matches `git log-tree`. Read `COMPOUND_RE`, `checkAllowance`, `resolvePermission` and `tools/runtime/act-binding.js` rule 6 at HEAD.
3. Acceptance criteria with commands, including the three probes the review ran (`git log (Remove-Item x)` and `git log @(iex x)` under `PowerShell(git log:*)`, `git log-tree` under `Bash(git log:*)`), each false after the change. §7 declares the dispatch self-test's new RED arms on `New arm:` lines. Disposition `new:prefix-allowance-guard-speaks-one-shell`: §7 or §8 names the `memory/gotchas/` class the unit files if no gate covers the class.

### Acceptance

- Spec 994 is written with status SPECCED.
- `python tools/check-spec-tokens.py --spec <path>` and `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no suite runs.

### Non-goals

- No edit to any CLOSED spec (P19), and no edit to `tools/`.
- No finding outside the ones this brief names.

### Limitations

Write only spec 994 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-19. Do not commit: the main loop commits it with its records.

### Reuse

Specs 991, 992 and 993, each a unit added to this build during its run, show the header shape to follow. The review item's Fix and Left-shift paragraphs name the seam; read each cited file at HEAD before designing.
