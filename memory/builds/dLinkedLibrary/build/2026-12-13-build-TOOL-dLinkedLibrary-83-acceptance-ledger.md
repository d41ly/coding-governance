# TOOL-dLinkedLibrary-83 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-83
**Caused-by:** TOOL-dLinkedLibrary-83

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-13 from base
`80d8c2f498be0637a5e6f7d51bfe62e712185310` under `python3`: the criterion's own command,
`python3 tools/memory-tree/adopt_program.py --fixture --plant ci-census`, whose scratch trees the plant builds
under the system temp directory, and an in-process read of each `tools/memory-tree/adopt_program.py#FX_CI_DEFAULT_LINES`
tree through `tools/memory-tree/adopt_program.py#read_ci_jobs`. The red half read the same trees through the base
blob of `tools/memory-tree/adopt_program.py`, 76's below-the-line walk, copied to the run's scratch. Every line
marked OWED is the main loop's at the close, as are the legs of the spec's Gates section.

**Evidences:** TOOL-dLinkedLibrary-83
- AC1 — `refused: opaque step alias default:` — the plant printed `TOOL-dLinkedLibrary-83 AC1 · held`: both `test` and `lint` of the tree holding `default: *base` read that state through `adopt census`. Red when observed at base: the base blob read both jobs `None`, so `importable` (DERIVED). OWED: the arm's RED-first observation inside the plant, and `spec tokens (a spec's own names resolve)` and `memory hygiene`.
- AC2 — `refused: opaque step !reference default:` — the plant printed `TOOL-dLinkedLibrary-83 AC2 · held` for the tree holding `default: !reference [.defaults]`. Red when observed at base: both jobs read `None` (DERIVED). OWED: as AC1.
- AC3 — `refused: opaque step !reference default:before_script` — the plant printed `TOOL-dLinkedLibrary-83 AC3 · held` for the one-line flow mapping. Red when observed at base: both jobs read `None` (DERIVED). OWED: as AC1.
- AC4 — `default: { image: node:20 }` — the plant printed `TOOL-dLinkedLibrary-83 AC4 · held`: both jobs read `importable`. Red when staged: a scratch mutant of `read_flow_step` refusing on any opening bracket read both jobs `opaque step flow default:`, so the case speaks (DERIVED). OWED: as AC1.

Every plant case held, the 76 cases of `tools/memory-tree/adopt_program.py#FX_CI_GITLAB_DEFAULTS` included, and the plant closed `ci-census · held`.
