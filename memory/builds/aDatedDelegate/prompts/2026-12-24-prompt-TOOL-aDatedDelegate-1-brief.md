# Brief — aDatedDelegate: the lander mints the version the verdict-epoch gate asks for

**Serves:** research TOOL-aDatedDelegate-1
**Caused-by:** TOOL-aBatchedPacket-3

## The prompt

> Fix a disagreement between two pieces of gov's landing machinery, in the `coding-governance` repo.

Those are the words of the session that started this one. It adds: "pick the smallest fix that makes the gate and the
minter agree, for example having the minter also owe a bump when a non-shipped delegate moved, with the delegate list read
from one source. Do not weaken the gate or drop the delegate without a recorded reason." BASE is local `main` at
`00ac1f245f`.

## The brief

### Goal
`govkit.py mint` and `govkit.py epoch` owe memory-tree a version whenever a delegate the verdict-epoch gate scans has moved,
whether or not a kit ships that delegate.

### Items
1. `version_from` in a kit descriptor gains one optional key, `delegates`: a file in the kit's home that holds a
   `DELEGATES="..."` line. `tools/memory-tree/kit.toml` names `check-verdict-epoch.sh`, so the gate's own line stays the one
   list and nothing is copied.
2. `derive_epoch_state` in `tools/govkit/govkit.py`, the one function `mint` and `epoch` share, adds the files that line
   names to the paths it measures. It resolves them as the gate does: `${_kit}` is the kit's home, a `..` segment is folded, a
   path outside the repository or absent from the tree is passed over.
3. A declared list that cannot be read answers `broken`, never clean: no such line, more than one, or a word that does not
   open with `${_kit}`.
4. The `DESCRIPTOR_KEYS` row, the docstrings of `derive_epoch_state`, `cmd_epoch` and `cmd_shipped`, the gate's comment above
   `DELEGATES`, and the checker's row in `tools/govkit/registry.toml` state the rule as built.
5. Arms in `tools/govkit/selftest.py`, in `check_mint_verb`, hold the case over a fixture kit, and one arm reads this
   repository's own descriptor.

### Acceptance
1. Over the real change `36c4a2ea80`, range `36c4a2ea80^..36c4a2ea80`, memory-tree reads `moved`. At BASE it reads clean.
2. In the fixture, a move of a file only the `DELEGATES` line names makes `epoch` FAIL at the push boundary, `mint` writes
   the next version, and `epoch` then reads clean. The arm is RED at BASE.
3. An unreadable list is a FAILED line and exit 1 from both verbs.
4. Over this repository, every path the gate prints after `scanned` is one the minter measures for memory-tree.

### Gates
The pass legs after the unit. The full bar runs at the push boundary. The held self-test suites are named as owed.

### Non-goals
Shipping `check-spec-tokens.py` with a kit. Changing what the gate counts, its base or its messages. Editing
`tools/push-main.sh`. Re-stamping the kickoff manifest when a mint moves a watched file, which is `TOOL-aMendedFleet-108`.
Making the minter tell a comment from behaviour. Changing what `govkit.py shipped --epoch` prints.

### Limitations
The diff stays small. No merge and no push. No version is bumped by hand: the lander mints it. The machine is shared with
other sessions and loaded.

### Reuse
`derive_epoch_state` is already the single verdict both verbs call (`TOOL-aMendedFleet-65` S2), and `version_from` already
names a file in the kit's home. `check_mint_verb` holds the fixture the arms extend.

## Drawn from the session

> 2.205 ('clean', 'clean · 2.205', '', 0)
— agent, `derive_epoch_state` for memory-tree over `36c4a2ea80^..36c4a2ea80` at BASE, 2026-12-24

> The lander's mint does not bump it, since govkit's epoch does not count the checker as the kit's shipped bytes
— agent, the text of `TOOL-aBatchedPacket-3`, filed 2026-11-14

## Owner confirmation

Asked: nothing. This session was started by another one with the whole task and no owner turn.
Answer: the task's own words, "Done means: a fixture that reproduces the case fails before the fix and passes after".
