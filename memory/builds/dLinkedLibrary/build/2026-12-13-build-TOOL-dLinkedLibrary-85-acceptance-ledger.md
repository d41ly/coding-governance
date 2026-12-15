# TOOL-dLinkedLibrary-85 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-85
**Caused-by:** TOOL-dLinkedLibrary-85

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-13 from base
`c78848eb834fd5afb244d59879abaca8d9316f76`: the criterion's own command,
`python3 tools/memory-tree/adopt_program.py --fixture --plant ci-census`, whose scratch trees the plant builds under
the system temp directory, and an in-process read of every `tools/memory-tree/adopt_program.py#FX_CI_TREE` file
through `tools/memory-tree/adopt_program.py#read_ci_jobs`, graded against
`tools/memory-tree/adopt_program.py#FX_CI_STATES`. The same command under `python` (3.12) returned nothing inside its
bound and was skipped. The red half read the same tree through a scratch copy of the pass's
`tools/memory-tree/adopt_program.py` whose `derive_block_lines` extent was put back to the header line's own
indentation, the dash-measured extent of the base. Every line marked OWED is the main loop's at the close, as are the
legs of the spec's Gates section.

**Evidences:** TOOL-dLinkedLibrary-85
- AC1 — `comment-run` — the plant printed `TOOL-dLinkedLibrary-85 AC1 · held`: `comment-run` and `anchor-run` each read `refused: npm publish` through `adopt census`. At base the header test already held (TOOL-dLinkedLibrary-78), so it is a regression plant, and the dash-measured copy read both refused too. Red when staged: a scratch mutant dropping the optional dash from the header test still read both `refused: npm publish`, because `read_job_refusal` tests every line of the block against `CI_REFUSE_PATTERNS` and the body line holds the verb whether or not the header is read, so the criterion's stated red case does not redden it; the main loop owes the spec writer that finding. OWED: `spec tokens (a spec's own names resolve)` and `memory hygiene`.
- AC2 — `refused: unreadable multi-line scalar run` — the plant printed `TOOL-dLinkedLibrary-85 AC2 · held`: no `ci.yml` job read that state, in process or through `adopt census`. A regression plant, green at base. Red when staged: the same dashless mutant read `next-run`, `fold-sibling` and `continued-run` that state, so the silence check speaks (DERIVED). OWED: as AC1.
- AC3 — `next-run` — the plant printed `TOOL-dLinkedLibrary-85 AC3 · held`: `next-run` reads `importable`, its block ending at the second step's dash. A regression plant, green at base and under the dash-measured copy. OWED: as AC1.
- AC4 — `fold-sibling` — the plant printed `TOOL-dLinkedLibrary-85 AC4 · held`: `fold-sibling` reads `refused: npm publish`, its `>` block folded with `shell: bash` outside it. Red when observed: the dash-measured scratch copy read `fold-sibling` `importable`, the one mismatch against `FX_CI_STATES` (DERIVED). OWED: the arm's RED-first observation at the close, and as AC1.

Every plant case held, the 76, 83 and 84 cases included, and the plant closed `ci-census · held`.
