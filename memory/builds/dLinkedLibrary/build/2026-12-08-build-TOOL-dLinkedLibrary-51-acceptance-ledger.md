# TOOL-dLinkedLibrary-51 — acceptance ledger

**Serves:** log TOOL-dLinkedLibrary-51
**Caused-by:** TOOL-dLinkedLibrary-51

No merge bar, no self-test suite and no gate leg ran in this pass but the naming lexicon, whose `--suggest`
answered OK for `derive_ci_line`, `read_ci_grant`, `read_job_refusal` and `check_ci_census_plant`, and whose
`--check` printed `lexicon OK`. Its probes ran on 2026-12-08 from base
`92225639ace8f78b0ffa215d27d2d3ffd6c020ec`, each the criterion's own fixture command or an in-process call of
`tools/memory-tree/adopt_program.py#read_ci_jobs`, the fixture repository built under the system temp
directory and removed after. Each red below is the head's reader, loaded in process from the base blob of
`tools/memory-tree/adopt_program.py`, or a staged break of this pass's reader loaded in process; neither
is the arm itself. Every line marked OWED is the main loop's at the close, as are the legs of the spec's
Gates section this ledger names nowhere else.

**Evidences:** TOOL-dLinkedLibrary-51
- AC1 — `refused: npm publish` — `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` held `one record per job` and `AC1`: the `release.yaml` job reads `refused: npm publish`; the plant took about 62 s wall (DERIVED by the criterion's own command). Red at the head's reader: its `scan_practices` path test leaves `.github/workflows/release.yaml` uncensused (DERIVED by the in-process probe). OWED: the `New arm:` arm seen RED at the close.
- AC2 — `run: |` — the same plant held `AC2`: the `block` job reads `refused: npm publish` (DERIVED). Staged red: with `read_block` patched in process to stop after a block scalar's first line, `read_ci_jobs` gave the `block` job no reason, `importable` (DERIVED by the in-process probe). OWED: the arm.
- AC3 — `refused: yarn publish` — the same plant held `AC3`: `yarn` reads `refused: yarn publish` and the `git -C x push` job reads `refused: git push` (DERIVED). Red at the head's reader: both read no reason, `importable` (DERIVED by the in-process probe). OWED: the arm.
- AC4 — `refused: contents: write` — the same plant held `AC4`: `granted` reads `refused: contents: write`, the `pkg.yml` job `refused: packages: write`, and `secret` `refused: secrets.npm_token` (DERIVED). Red at the head's reader: all three read no reason, `importable` (DERIVED by the in-process probe). OWED: the arm.
- AC5 — `importable` — the same plant held `AC5`: the test job, `contents: read`, `actions/checkout`, `pytest` and `secrets.GITHUB_TOKEN`, reads `importable` (DERIVED). Staged red: with the `secrets.github_token` exemption dropped in process, `read_ci_jobs` gave it `secrets.github_token` (DERIVED by the in-process probe). OWED: the arm.
- AC6 — `grep -n "ci-job" help/adopt.md` — the row names `.github/workflows/*.yaml`, `write-all`, `secrets.GITHUB_TOKEN` and `CI_REFUSE_PATTERNS`, and no `twine upload` (DERIVED). Red at base: the base blob's row types `twine upload` (DERIVED by the same grep over it). OWED: the `docs` leg.
