**Serves:** journal TOOL-dLinkedLibrary-12
**Caused-by:** TOOL-dLinkedLibrary-12

# Revision brief — TOOL-dLinkedLibrary-12, re-grounded at HEAD and the branch-side kit-version bump dropped before its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-12.md` (rev-6, base `5fede642`)
so it can be built as written at HEAD. Its two built siblings each diverged at their first pass on defects
a re-read would have found, so this revision re-reads every claim the spec makes about code at HEAD and
folds each one that no longer holds. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent). The status stays `DEFERRED`.

### Items

- **K1 — the kit-version bump.** Files touched names `tools/memory-tree/check-memory-hygiene.sh` for
  `KIT_MEMORY_TREE_VERSION` alone. `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) says kit
  versions are minted at landing and a branch owes no bump, and `tools/govkit/govkit.py#cmd_mint` writes
  them into the prepared merge. Drop the bump into §3 Non-goals, as spec 25 rev-4 and spec 18 rev-5 did.
  Keep the file in Files touched only if another scope item still edits it. Take any §7 leg that only
  that file tripped off the leg line (`python tools/check-spec-tokens.py --list`).
- **K2 — the lexicon.** `.lexicon.conf`'s `VERB_OFFENDER_PIN` is a two-sided equality, so a minted name
  the lexicon refuses or reads as unruled moves that leg red. Ask
  `python tools/lexicon/lexicon.py --suggest <name> --as <cell>` for every function, type, module and CLI
  verb the spec mints (`check_marker_words` and `annotations.py`'s `check` verb among them). Rename any it
  refuses, or put `.lexicon.conf` in Files touched with the pin re-measured; spec 18's F6 is the precedent.
- **K3 — the region factory.** TOOL-dLinkedLibrary-18 is CLOSED at `94a19caa5`. It added
  `tools/lib/region.py` and the census `python tools/lib/region.py --census`, which counts a module-level
  marker constant read by a string method outside a `region_py` block. If `annotations.py`, or any file
  this spec edits, reads a marker line, say whether it reads through the factory, or why the census does
  not count it.
- **K4 — every other code claim.** Re-read at HEAD each `path:line` and symbol the spec cites, among them:
  `.githooks/pre-commit`'s probe comment (S4), `tools/playbook/record_extract.py#extract_marker` (S3, F4),
  §4's census of words and readers, and AC6 and AC7's greps. Re-cite each as `path#symbol` or blob-pinned.
  Re-count the census at HEAD and mark it DERIVED.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-7 line.

### Acceptance

- The spec is at rev-7, with a §9 line naming K1 to K4 and this brief. Every item is either folded or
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
- Re-opening F1 to F4 beyond what K1 to K4 move.
