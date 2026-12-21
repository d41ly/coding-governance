**Serves:** journal TOOL-dWellOiledMachine-999
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 999 — the closing review's round 2 minors, in one unit

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Round 2 of the closing diff review confirmed six findings over units 994 to 998: two MEDIUM and four LOW, none of them
wrong runtime behaviour. `doc.build-method` M4's severity rule promotes a diff review's minors into one batched unit, and
that unit is built and not reviewed again. The report is
`memory/builds/dWellOiledMachine/reviews/2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2.md`.

### Items

1. Write spec 999: order 91, after unit 998, Tier-2, base `1304074ed`, status SPECCED,
   `advances TOOL-dWellOiledMachine-62`, with the `**Derived:**` line its siblings carry. Its scope is the report's six
   items, M1, M2 and L1 to L4, each closed by the fix the report gives as binding. Where the report says a finder's fix
   was judged instance-only, the skeptic's fix is the binding one.
2. M1 names three kits for one leg's guard. Read what the fixture and the shell files it runs resolve, and say whether
   the three are all of them. The report's wider check, a shell-home reader in `py_reads.py`, is a left-shift proposal:
   decide it by M3, and where it is left out, say so as a non-goal with its reason.
3. M2, L1 and L3 each add one committed arm or case. Declare each on a `New arm:` line with its staged break, as the
   report's left-shift lines give them.
4. L2 changes one row of `tools/run-gates/selftest-budgets.txt`. Say how the row reads until the close measures it.
5. L4 is a false sentence in spec 997, which is CLOSED and frozen. The correction is stated in spec 999's own text: unit
   998, and now this unit, were adopted after 997 was written as last, and ask TOOL-dWellOiledMachine-62 closes through
   997's header. Say how the ask is observed to read CLOSED with no CLOSED spec edited.
6. List in Files touched every file the repair writes, the rendered leg table, the kickoff manifest's re-stamp and any
   map render included.

### Acceptance

- Spec 999 is written with status SPECCED, and names where each of the six items is closed.
- `python tools/check-spec-tokens.py --spec <path>` and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no suite runs.

### Non-goals

- No edit to any CLOSED spec (P19), and no edit to `tools/`.
- The report's three refuted findings, which concern the 'runtime selftest' guard.

### Limitations

Write only spec 999 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-19. Do not commit: the main loop
commits it with its records.

### Reuse

Spec 996 for the guard seam in the kit descriptors, spec 994 for the PowerShell probe tuple, and spec 997 for the
workspace plants. The six runtime fixtures' per-case `except Exception` is the form L1 copies.
