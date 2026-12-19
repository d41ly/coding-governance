**Serves:** journal TOOL-dLinkedLibrary-22
**Caused-by:** TOOL-dLinkedLibrary-22

# Revision brief — TOOL-dLinkedLibrary-22, re-grounded on its preconditions as they stand at HEAD before its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-22.md` (rev-6, base `5fede642`)
so it can be built as written at HEAD. Its §2 lists three build-run preconditions as specced and unbuilt at
base; read each at HEAD and restate the scope against what landed. Re-read every other claim the spec makes
about code at HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it
as an §8 item RESOLVED (agent). The status stays `DEFERRED`.

### Items

- **R1 — the trailer reader.** `tools/memory-tree/commit_trailers.py#read_commits` is landed, but no function
  named `decided` is: the kit's `Decided:` reader at HEAD is `tools/memory-tree/commit_trailers.py#check_message_decisions`,
  with a `decided <file>` CLI verb in `tools/memory-tree/commit_trailers.py#main`. Restate S5 and AC7 against
  the reader that exists, keeping one parse of the message.
- **R2 — the edge-target parser.** `parse_edge_target` lives in `tools/playbook/edge_grammar.py`, a sibling kit
  that `tools/memory-tree/row_grammar.py` may not import (PLAY-dOrderedCharter-7 §4). State how S6 parses a
  `decides=` target from inside the memory-tree kit, as a fork if no seam decides it.
- **R3 — the allowed-set read.** `policy.py get <key> --allowed` (§8 F4, owner-resolved) is not built at HEAD,
  and no ask row for it is filed in `memory/builds/dGroundRules/BACKLOG.md`. Restate S1's platform check so
  this unit builds at HEAD without it: name what S1 reads now, what the ask's landing changes, and whether the
  platform arm is deferred behind that ask. F4's owner choice stands; this is the build order beside it.
- **R4 — the kit version bump and F6's file.** Files touched names `KIT_MEMORY_TREE_VERSION` in
  `tools/memory-tree/check-memory-hygiene.sh`. A kit-version bump on the branch is not owed: kit versions are
  minted at landing by `tools/govkit/govkit.py#cmd_mint` (TOOL-aMendedFleet-65). Drop it, and drop
  `kit version markers` from §7 unless another touched file still trips it. §8 F6 resolved (a), which widens
  `tools/memory-tree/tree_lib.py#read_policy_value`: add `tools/memory-tree/tree_lib.py` to Files touched,
  or drop it if R3 removes the read.
- **R5 — every other code claim.** Re-read at HEAD each `path:line` the spec cites, among them
  `tools/memory-tree/gotchas.py#build_record`, `tools/memory-tree/gotchas.py#cmd_check`, `KINDS`,
  `tools/memory-tree/row_grammar.py#derive_row_re`, the `HYGIENE.template.md` sections S7 names,
  `tools/runlog/model.py#read_git_range` and the `platforms.supported` row of `tools/policy/catalogue.toml`.
  Re-cite each as `path#symbol` or blob-pinned, and re-derive the class-record and review-citing counts at HEAD.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-7 line.

### Acceptance

- The spec is at rev-7, with a §9 line naming R1 to R5 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check pinned-facts`
over the revised spec.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Filing the dGroundRules ask: the main loop files it if R3 keeps it.
- Re-opening a resolved fork beyond what R1 to R5 move.
