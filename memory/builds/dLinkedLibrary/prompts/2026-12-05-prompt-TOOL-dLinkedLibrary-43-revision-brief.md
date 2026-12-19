**Serves:** journal TOOL-dLinkedLibrary-43
**Caused-by:** TOOL-dLinkedLibrary-43

# Revision brief — TOOL-dLinkedLibrary-43, re-grounded on TOOL-dLinkedLibrary-18 as built before its build

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-43.md` (rev-2, base `5fede642`)
so it can be built as written at HEAD. It consumes TOOL-dLinkedLibrary-18's factory and census. That unit is
now CLOSED at `94a19caa5` and red-fixed at `ae7e9561b`, and at its rev-6 it renamed and re-scoped what this
spec names. Fold each change below, and re-read every other claim the spec makes about code at HEAD. Settle
each fork under the delegated mandate (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`,
principle.p18), and record it as an §8 item RESOLVED (agent). The status stays `DEFERRED`.

### Items

- **R1 — the renamed factory names.** Unit 18 rev-6 renamed the factory's functions for the lexicon:
  `is_marker_line` became `check_marker_line`, `find_pair` became `scan_pair`, `splice_region` became
  `set_region`, `iter_regions` became `scan_regions`, `iter_family` became `scan_family`, and the shell
  `region_nth` became `print_block`. `print_block` sits outside the parity blocks of `tools/lib/region.sh`,
  so only gov-internal suites source it. Replace every old spelling here, the Edges block's included, and
  ask `python tools/lexicon/lexicon.py --suggest <name> --as <cell>` for every name this spec mints.
- **R2 — the census as built.** Read `tools/lib/region.py#scan_census` and `tools/lib/region.py#read_block_lines`
  at HEAD. The census exempts the factory's three files (derived from its own location) and every line
  inside a `region_py`, `region_sh`, `gen_region_awk` or `region_js` block. At the unit-18 pass tip it
  printed 65 sites (DERIVED by `python tools/lib/region.py --census`). Re-run it at HEAD, and state this
  spec's predicate and exclusions against that output rather than the rev-2 population.
- **R3 — what unit 18 handed here.** Unit 18's §3 hands this unit the install-site scan,
  `tools/codebase-map/map_lib.py#_INSTALL_MARKER_RE`, as an opener read that counts and slices nothing (its
  §8 F7). Its §8 F9 hands this unit's census arm the tree-wide `region census — 0 site(s)` assertion, the
  arm in `tools/lib/resolve-python.test.sh` part `2s`, beside the plants unit 18 added. Fold both into scope
  and acceptance.
- **R4 — every other code claim.** Re-read at HEAD each `path:line` and symbol the spec cites, among them
  `tools/check-microformats.sh` and `tools/run-gates/run-gates.test.sh` (S3). Re-cite each as `path#symbol`
  or blob-pinned. A kit-version bump on the branch is not owed (`tools/push-main.sh`'s head comment,
  TOOL-aMendedFleet-65); if the spec names one, drop it into §3.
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
