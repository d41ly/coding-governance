# TOOL-dLinkedLibrary-37 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-37
**Caused-by:** TOOL-dLinkedLibrary-37

No merge bar, no self-test suite and no gate leg ran in this pass but the naming lexicon's `--suggest`,
which answered `build_adopt_fixture` OK for the cell `py.function`. Its probes ran on 2026-12-08 on node a
from base `ec09996f4bae14225d8c38970d5724e4716137db` under `python`, each the criterion's own fixture
command, its fixture repository built under the system temp directory as `ro-<case>-*` and removed after.
The staged failing case of the spec's New arm line was probed in process, never in the tree:
`tools/memory-tree/record_origin.py#derive_origin` wrapped to answer `the stored value differs from the
derived one` for every stored `reconstructed` or `imported` value whose derived answer is `written`, unit
9's arm restored to both provenance branches. Every line marked OWED is the main loop's at the close, as
are the legs of the spec's Gates section this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-37
- AC1 — `reconstructed-in-landing-build` — `python tools/memory-tree/record_origin.py --fixture --plant reconstructed-in-landing-build` and `--fixture --plant imported-in-landing-build` each printed `origin — 1 of 1 records carry an origin line: 0 red, 0 unrecorded`, exit 0 (DERIVED). Under the staged break each exited 1, a FAIL for its `PLANTS` row (DERIVED). OWED: the `record origin selftest` arm seen RED on that break and GREEN.
- AC2 — `reconstructed-source-absent` — `--fixture --plant reconstructed-source-absent` printed one red line, `stored reconstructed@<sha8> absent.md · derived written · absent.md is no file at <sha8>`, exit 1; `--plant reconstructed-unresolved` exited 1 naming `reconstructed@00000000 names no commit` and `--plant imported-memory` exited 1 naming `memory/DECISIONS.md is under the memory root` (DERIVED). Under the staged break `reconstructed-source-absent` exited 1 without its needle, the stored value graded by the derived answer, a FAIL (DERIVED). OWED: the arm.
- AC3 — `adopt-routing` — `--fixture --plant adopt-routing` printed `adopt: wrote memory/builds/dAdoption/build/2026-12-08-build-TOOL-dAdoption-1-decision-routing.md · kappa 1.000 over 1 candidates · round 1`, then `: 0 red`, exit 0; `--fixture --plant adopt-ruling` printed `wrote memory/builds/dAdoption/build/2026-12-08-build-TOOL-dAdoption-1-ruling-1.md`, then `: 0 red`, exit 0 (DERIVED). Under the staged break each exited 1 (DERIVED). OWED: the arm.
- AC4 — `in any build folder` — `grep -n "in any build folder" help/record-origin.md` found the line of the section "How the check derives an origin" whose sentence names a stored `reconstructed` or `imported` value; `grep -c` of the old `holds on` phrase over `not-written` printed `0` (DERIVED). OWED: the `docs` leg.
