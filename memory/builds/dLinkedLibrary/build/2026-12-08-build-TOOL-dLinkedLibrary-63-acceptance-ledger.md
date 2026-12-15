# TOOL-dLinkedLibrary-63 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-63
**Caused-by:** TOOL-dLinkedLibrary-63

No merge bar, no self-test suite and no gate leg ran in this pass but the naming lexicon, whose `--check`
printed `lexicon OK`; the pass adds no function name, only the constants `GITLAB_DEFAULT_KEYS`,
`CI_OPAQUE_KEYS`, `CI_CREDENTIAL_WORDS`, `CI_VARIABLE_RE` and `FX_CI_DEFAULT`. Its probes ran on 2026-12-08
from base `b0836ca38d36bce6c0bb65343a1474d402117166`, each the criterion's own fixture command or an in-process
call of `tools/memory-tree/adopt_program.py#read_ci_jobs`, the fixture repository built under the system temp
directory and removed after. Each red below is the head's reader, loaded in process from the base blob of
`tools/memory-tree/adopt_program.py`, or a staged break of this pass's reader loaded in process; neither is the
arm itself. Every line marked OWED is the main loop's at the close, as are the legs of the spec's Gates section
this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-63
- AC1 — `refused: npm publish` — `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` held `one record per job` and `TOOL-dLinkedLibrary-63 AC1`: `.gitlab-ci.yml#publish` reads `refused: npm publish` (DERIVED by the criterion's own command). Staged red: with `read_block` patched in process to keep a job's head and its `run:` and `uses:` lines alone, `read_ci_jobs` gave `publish` no reason, `importable` (DERIVED by the in-process probe). OWED: the `New arm:` arm seen RED at the close.
- AC2 — `refused: cargo publish` — the same plant held `TOOL-dLinkedLibrary-63 AC2`: `azure-pipelines.yml#crates` reads `refused: cargo publish` (DERIVED). Staged red: the same patched `read_block` gave `crates` no reason (DERIVED by the in-process probe). OWED: the arm.
- AC3 — `held` — the same plant printed `TOOL-dLinkedLibrary-63 AC3 · held`: the in-process `read_ci_jobs` over `FX_CI_DEFAULT` gives its `test` job `npm publish` (DERIVED). Red at the head's reader: it gave `test` no reason, `default:` joining no job (DERIVED by the in-process probe). OWED: the arm.
- AC4 — `refused: opaque step trigger group/downstream` — the same plant held `TOOL-dLinkedLibrary-63 AC4`: `.gitlab-ci.yml#child` reads it and `azure-pipelines.yml#nuget` reads `refused: opaque step task nugetcommand@2` (DERIVED). Red at the head's reader: both read no reason, `importable` (DERIVED by the in-process probe). OWED: the arm.
- AC5 — `refused: unreadable credentials ci_release_token` — the same plant held `TOOL-dLinkedLibrary-63 AC5`: `.gitlab-ci.yml#ship` reads it and `azure-pipelines.yml#feed` reads `refused: unreadable credentials nuget_api_key` (DERIVED). Red at the head's reader: both read no reason, `importable` (DERIVED by the in-process probe). OWED: the arm.
- AC6 — `importable` — the same plant held `TOOL-dLinkedLibrary-63 AC6`, `.gitlab-ci.yml#test` reading `importable`, and every unit 51 key of `FX_CI_STATES`, `AC1` to `AC5`, held (DERIVED). Staged red: with S3's word filter dropped in process, `read_ci_jobs` gave `test` `unreadable credentials ci_commit_sha` (DERIVED by the in-process probe). OWED: the arm.
- AC7 — `grep -n "before_script\|unreadable credentials\|opaque step" help/adopt.md` — it prints the `ci-job` row (DERIVED). Red at base: the same grep over the base blob of `help/adopt.md` matched nothing (DERIVED). OWED: the `docs` leg.
