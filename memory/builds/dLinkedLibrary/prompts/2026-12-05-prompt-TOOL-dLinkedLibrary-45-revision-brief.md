**Serves:** journal TOOL-dLinkedLibrary-45
**Caused-by:** TOOL-dLinkedLibrary-45

# Revision brief — TOOL-dLinkedLibrary-45, re-grounded on TOOL-dLinkedLibrary-18 and TOOL-dLinkedLibrary-43 as built before its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-45.md` (rev-2, base `5fede642`)
so it can be built as written at HEAD. It consumes TOOL-dLinkedLibrary-18's factory and census, CLOSED at
`94a19caa5`, and TOOL-dLinkedLibrary-43's exclusion rules on that census, CLOSED at `3c727a05f`. Both renamed or
re-scoped what this spec names. Fold each change below, and re-read every other claim the spec makes about
code at HEAD. Settle each fork under the delegated mandate
(`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`, principle.p18), and record it
as an §8 item RESOLVED (agent). The status stays `DEFERRED`.

### Items

- **R1 — the renamed factory names.** Unit 18 rev-6 renamed the factory's functions for the lexicon:
  `is_marker_line` became `check_marker_line`, `find_pair` became `scan_pair`, `splice_region` became
  `set_region`, `iter_regions` became `scan_regions`, `iter_family` became `scan_family`, and the shell
  `region_nth` became `print_block`. Replace every old spelling here, the Edges block and §4's sketch
  included, and ask `python tools/lexicon/lexicon.py --suggest <name> --as <cell>` for every name this spec
  mints.
- **R2 — the census as unit 43 left it.** Read `tools/lib/region.py#scan_census` and
  `tools/lib/region.py#check_exclusion` at HEAD: the census now prints rules X2 to X6 and exits 0 with no
  site outside the factory (DERIVED by `python tools/lib/region.py --census`). State S2's behavioural arm
  against that code: where it joins `scan_census`, which rules apply to its hits, and that the tree-wide
  zero-site assertion in part `2s` of `tools/lib/resolve-python.test.sh` stays green at this pass's tip
  once govkit is re-pointed. Re-run the arm's predicate over HEAD by a read-only probe and name every hit it
  would print.
- **R3 — the kit version bump.** S4 bumps `KIT_GOVKIT_VERSION`. A kit-version bump on the branch is not owed:
  `tools/push-main.sh`'s head comment (TOOL-aMendedFleet-65) says kit versions are minted at landing by
  `tools/govkit/govkit.py#cmd_mint`. Drop S4 into §3, and drop `kit version markers` from §7 unless another
  touched file still trips it.
- **R4 — every other code claim.** Re-read at HEAD each `path:line` and symbol the spec cites, among them
  `find_block` and `write_block` in `tools/govkit/govkit.py`, `marker_pair`, and the `region_py` block
  `tools/govkit/shims.py` now carries (unit 43). Re-cite each as `path#symbol` or blob-pinned.
- Cite code as `path#symbol` or blob-pinned, never a bare `path:line`. Write no numeric fact without an id,
  a path#symbol, PINNED or DERIVED on its line. List each folded item in the §9 rev-3 line.

### Acceptance

- The spec is at rev-3, with a §9 line naming R1 to R4 and this brief. Every item is either folded or
  answered in §8.
- Files touched and §7 match the revised scope, and `python tools/check-spec-tokens.py` resolves the
  spec's names.

### Gates

Run no gate leg, no suite and no bar. Verify each fold with a read-only probe at HEAD: `lexicon.py --suggest`
for every minted name, `python tools/lib/region.py --census` for the population, `python tools/check-spec-tokens.py`
for the spec's own names, and `python tools/playbook/positional.py check` with
`python tools/playbook/writing_practice.py check pinned-facts` over the revised spec.

### Non-goals

- Code. This is a spec revision; the builder runs after it.
- Re-opening a resolved fork beyond what R1 to R4 move.
