**Serves:** journal TOOL-dLinkedLibrary-24
**Caused-by:** TOOL-dLinkedLibrary-24

# Revision brief — TOOL-dLinkedLibrary-24, re-grounded on the gotchas kit as built before its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-24.md` (rev-3, base `5fede642`)
so it can be built as written at HEAD. Its precondition, TOOL-dLinkedLibrary-22, is CLOSED at `ac4d3e28e` and
red-fixed at `896fcbd8d`. Since base, `tools/memory-tree/gotchas.py` has gained code that answers part of
what this spec designs, and every bare line citation in the spec has moved. Fold each change below, and
re-read every other claim the spec makes about code at HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record
it as an §8 item RESOLVED (agent) with its fork record. The status stays `DEFERRED`.

### Items

- **R1 — the class fields as unit 22 built them.** S1 adds `gate:`, `planted:`, `shape:` and `observed:`
  beside unit 22's keys in `build_record` and in `GOTCHA_FIELDS`' admitted set. Unit 22 landed
  `tools/memory-tree/gotchas.py#CLASS_FIELDS`, `#CAUSES` and `#check_class_fields`, and a per-cause section in
  `--report`. Restate S1, AC1 and S7's `--report` line against that code: which tuple admits the new keys,
  whether `check_class_fields` or a sibling validates `shape:`, and where S7's lines sit in the report unit
  22 reshaped.
- **R2 — the prose predicate already in the tree.** `tools/memory-tree/gotchas.py#check_ungated`,
  `#extract_gated_scope` and `#check_gate_token` (TOOL-dFairHearing-23 S21) read a class's prose gate and
  resolve its backticked tokens against tracked paths and leg names; no live path calls `check_ungated`, and
  `--all-ungated` is still absent. S2 derives the status, and S4 retires `DECLARES_RE`, `declares()` and
  `--declares`, while `check_ungated` cuts the body as `declares()` does. State one answer to "is this class
  gated": whether `check_ungated` is retired, re-pointed onto `derive_gate_status`, or kept, and what S5 and
  §8 F5 say about `--all-ungated` now. Two predicates answering one question is the
  `two-answers-to-one-question` class.
- **R3 — the occurrence reader as dDeclaredLoop built it.** TOOL-dDeclaredLoop-20 is CLOSED.
  `measure_class_occurrences` lives in `tools/workflows/review_dispose.py#measure_class_occurrences`, a
  different kit from `gotchas.py`, and `review.left-shift` is a key of `tools/policy/catalogue.toml`. Restate
  S7 and AC9 against that: how `gotchas.py` reads the count across kits in an adopter's install (the
  install-prefix posture: a kit derives a path from its own location or through `resolve_kit_dir`, and no
  shipped file spells a kit path), what "not installed" means, and whether §8 F6's ask still stands against
  the as-built `review_dispose.py classes`.
- **R4 — every other code claim.** `gotchas.py` is 1814 lines at HEAD (DERIVED), and every `:NNN` the spec
  cites has moved; the `resolve_prefix_token` parity row is now at a different line of
  `tools/lib/resolve-python.test.sh`; `DECLARES_RE` now also matches `documented check`. Re-cite each claim as
  `path#symbol` or blob-pinned, including the `HYGIENE.template.md` check 18 and 19 entries and the catalogue
  prose. Re-measure the 64, 57, 88 and 7 class counts at HEAD and pin each DERIVED or PINNED at a named sha.
  If §7's leg line misses a leg a touched file's guard trips, add it.
- **R5 — the build's scale.** The spec spans nine scope items and eleven criteria (DERIVED from rev-3).
  `doc.build-method#m2-the-spec-set-decompose-detect-classify-act` asks for one mechanism per spec. State
  whether it stays one unit or splits, for example the status and the check, the cut and the tiers, and the
  backfill. A split records the new unit ids in §9 and leaves each part buildable alone.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-4 line.

### Acceptance

- The spec is at rev-4, with a §9 line naming R1 to R5 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-24` admits it.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/check-spec-tokens.py` for the spec's own names, and
`python tools/playbook/positional.py check` with `python tools/playbook/writing_practice.py check pinned-facts`
over the revised spec. A fork mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` exactly, outside any code
span, followed on its item by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Re-opening a resolved fork beyond what R1 to R5 move.
