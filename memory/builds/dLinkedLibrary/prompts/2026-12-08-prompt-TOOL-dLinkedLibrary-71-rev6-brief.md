**Serves:** journal TOOL-dLinkedLibrary-71
**Caused-by:** TOOL-dLinkedLibrary-71

# Revision brief — TOOL-dLinkedLibrary-71, rev-6 for the divergence its first build pass returned

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Parallel builds: build units in parallel whenever their write sets don't overlap. The dispatch step already refuses overlaps, so it's safe.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-71.md` (rev-5) to rev-6 at the run branch's head `686fc820c`, so its build pass can build it as written. The build pass of run `wf_5dd1d7ad-898` committed nothing and returned a DIVERGENCE: section 6 AC3's staged break cannot go red, so the section 7 `New arm:` line claims a red it cannot produce. This is a narrow revision: every S-item, criterion and plant stays as written unless an item below moves it. The status stays `INPROGRESS`.

### Items

- **D1 — AC3's red case.** S4 plants the hidden job with an anchor on its head line, `.publish: &publish`; section 5's risks line says a head carrying an anchor is no head and yields no row; and AC3's "Red when" stages a head pattern of `tools/memory-tree/adopt_program.py#read_ci_jobs` patched to admit a `.`-led key. Both readings of that patch, `^([\w.][\w .-]*):\s*$` and `^(\.?[\w][\w .-]*):\s*$`, match `.publish:` and return no match on `.publish: &publish`, since `\s*$` refuses the trailing anchor (DERIVED by run `wf_5dd1d7ad-898`, re-probed at `686fc820c`). Settle under the delegated mandate, as a new fork, which of the three moves: AC3's staging (a patch that admits a `.`-led key and a trailing anchor, or one that drops the `\s*$` end), S4's plant (an un-anchored hidden job beside the anchored one), or both. Keep section 5's risks line, AC3 and the section 7 `New arm:` line consistent with the pick, and spell the staged pattern as a PINNED literal.
- **D2 — what the pass verified.** It confirmed at `686fc820c` every symbol the spec cites: `read_ci_jobs`, `read_block`, `read_job_refusal`, `GITLAB_KEYS` holding `include`, `CI_OPAQUE_KEYS`, `FX_CI_TREE`, `FX_CI_STATES`, `FX_CI_DEFAULT`, `check_ci_census_plant`, `tools/playbook/core.py#ADOPT_VERBS`, the `adopt program selftest` leg and its budget row, the `ci-job` row of `help/adopt.md`, and no tracked `.gitlab-ci.yml`. An in-process probe of `read_ci_jobs` over S4's texts gave `release`, `spliced`, `merged`, `aliased` and the include text's `test` no reason, as section 2 states; the lexicon admitted `derive_ci_file_refusal`. Keep those, every flag and each criterion's text, save what D1 moves.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List D1, D2 and this brief in the section 9 rev-6 line, with any Edges mirror moved; units 76, 93, 96 and 102 consume `derive_ci_file_refusal`, so rename none.

### Acceptance

- Unit 71 is at rev-6; its section 9 rev-6 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-71` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. The builder runs again after this.
- Any spec but unit 71, save an Edges mirror the revision moves, named in the return.
