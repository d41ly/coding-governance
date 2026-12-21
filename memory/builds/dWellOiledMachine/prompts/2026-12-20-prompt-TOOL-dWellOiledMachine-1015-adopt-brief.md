**Serves:** journal TOOL-dWellOiledMachine-1015
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: unit 1015 — one suite that dies on its own scratch folder, and one table that claims other builds' asks

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

The non-suite legs ran again over the run branch at `60c8b7807`, every unit built. Two faults of the tree are left, both
this build's own. No fix pass can hold them: every unit's loop has converged.

### Items

1. Write spec 1015: order 106, Tier-2, base the HEAD you read, status SPECCED, `advances TOOL-dWellOiledMachine-62`, with
   the `**Derived:**` line its siblings carry. It is mechanical and both fixes are found, so keep it as short as the
   template lets it be.
2. `settings-merge selftest`: case 14 of `tools/settings-merge.py` makes the folder `k` under the pack's scratch root, and
   case 13b makes `k` again, so the suite ends in a `FileExistsError` traceback and prints no verdict. A merge of main
   brought the two together. Case 14's folder takes a name no other case uses, `q`. The main loop probed that one change
   in a throwaway clone: the suite then prints `settings-merge selftest: PASS`.
3. `memory hygiene` check 13: the table of thirteen asks in section 4 of spec 997 opens each row with the ask's id, and
   the grammar reads an id in a table's first cell as a claim of that id by the folder, so thirteen ids read as claimed by
   two builds. Put the row's home column first and the ask second, changing the order and no word. Spec 997 is CLOSED, so
   the spec of this unit states the edit in Scope, and the unit's builder makes it. A `claims` value on the `spec` record
   kind is NOT the fix: spec TOOL-dUnclaimedCitation-1 rules it out and the corpus selftest holds an arm against it.
4. List in Files touched every file the repair writes.

### Acceptance

- Spec 1015 is written with status SPECCED, and names for each item the leg, the cause, the fix and the leg's own command.
- `python tools/check-spec-tokens.py --spec <path>` and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` each exit 0 on it.

### Gates

The spec-token checker and hygiene check 12 over the spec written. No code is written, and no slow suite runs.

### Non-goals

- No edit to spec 997 or to `tools/` in this pass.
- No change to what a leg counts as a finding.
- The `leak shapes` red, which comes from wedged shells on this node, and the legs that want the owner's opt-in.

### Limitations

Write only spec 1015 under `memory/builds/dWellOiledMachine/spec/`, dated 2026-12-20. Open no table row and no bullet of it
with an ask id of another build. Pin every figure on its line. Do not commit: the main loop commits it with its records.

### Reuse

Spec 1013 for the form.
