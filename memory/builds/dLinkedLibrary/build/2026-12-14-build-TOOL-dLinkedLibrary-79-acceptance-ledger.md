# TOOL-dLinkedLibrary-79 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-79
**Caused-by:** TOOL-dLinkedLibrary-79

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 in the
pass tree cut from `91ecacd53`, each the criterion's own command or a `python -c` probe of the code it
names, every fixture under the system temp directory. The `New arm:` line of the spec's Gates section is
OWED to the main loop at the close: its red on the staged break named there, then its green. Every line
marked OWED belongs to the main loop at the close.

**Evidences:** TOOL-dLinkedLibrary-79
- AC1 — `ci-census` — `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` printed `held`, its cases `TOOL-dLinkedLibrary-79 AC1 variables` and `TOOL-dLinkedLibrary-79 AC1 default` of `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS` among them: the GitLab `release` job beside a top-level `TWINE_PASSWORD: $PYPI_TOKEN` read `refused: unreadable credentials twine_password`, and the `test` job beside a `default:` carrying `id_tokens:` read `refused: unreadable credentials id_tokens`. A probe of `tools/memory-tree/adopt_program.py#read_ci_jobs` as `git show` prints it at `91ecacd53` read both jobs importable. OWED: the `adopt program selftest` leg and the arm's red, the job-only credential read of TOOL-dLinkedLibrary-74 S18.
- AC2 — `ci-census` — the same run held `TOOL-dLinkedLibrary-79 AC2 pipeline` and `TOOL-dLinkedLibrary-79 AC2 stages`: the Azure `publish` job beside a pipeline-level `NUGET_API_KEY` read `refused: unreadable credentials nuget_api_key`, stage `a`'s `test_a` read `refused: unreadable credentials deploy_token`, stage `b`'s `test_b` read `refused: unreadable credentials group release-vars`, and stage `c`'s `test_c` read `importable`. The same base probe read every one of those jobs importable. OWED: the `adopt program selftest` leg and the arm's red.
- AC3 — `ci-census` — the same run held `TOOL-dLinkedLibrary-79 AC3`: the GitHub `release` job of `.github/workflows/release.yml`, its workflow granting `contents: read` and its workflow-level `env:` mapping `NPM_TOKEN: ${{ secrets.NPM_TOKEN }}`, read `refused: secrets.npm_token`; the base probe read it importable. A `python -c` probe of `read_ci_jobs` over every in-process and scratch-tree text of the plant, the base module beside this pass's, printed no difference for any of them, so every reason the census gave before keeps its spelling (spec F2). OWED: the `adopt program selftest` leg and the arm's red.
- AC5 — `workflow-level` — `grep -n 'workflow-level' help/adopt.md` printed the `ci-job` row holding "Credentials in a top-level, pipeline-level or stage-level `variables:` block, in GitLab's `default:`, or in a workflow-level `env:` refuse every job that block applies to.", and the same grep over `git show 7834c75f9:help/adopt.md` printed nothing.

## Held rows

Copied from the spec's Scope table; this pass writes nothing for them.

- AC4 — held by unit 84 — `tools/memory-tree/adopt_program.py#FX_CI_JOB_WIDE`'s case `TOOL-dLinkedLibrary-84 AC4`, a top-level `variables:` mapping `NODE_ENV: test` between a `release` and a `test` job, printed `held` in the same `ci-census` run, both jobs `importable`.
