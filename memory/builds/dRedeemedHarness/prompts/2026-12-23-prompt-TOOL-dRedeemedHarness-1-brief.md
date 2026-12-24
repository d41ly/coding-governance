# Brief — dRedeemedHarness: the unattended kit's held suites, red on the daily held job

**Serves:** research TOOL-dRedeemedHarness-1
**Caused-by:** TOOL-aBriskPreflight-16

## The prompt

Relayed from the reviewing session of 2026-12-23 (node d, worktree nostalgic-wing-da7063, BASE
e0f261ed = origin/main), which split the open held-red asks into six builds at the owner's request.
Open and carry one gov build for the HIGH "held red" asks on `tools/unattended/`. Each was filed by
`write_held_asks` and is still red on the latest daily held job, remote-ci.yml run 51049694464 at
`dcfa9270` (2026-12-22). Triage first, from `gh run view 51049694464 --log-failed`, and class each
suite OWN-code vs runner-environment before fixing anything. Slow suites run locally only on the
owner's typed `slow suites:` opt-in; without it, warn that the run is owed and fix from the logs and
the code. Another session builds mail fixes in `tools/unattended/unattended.sh` (`write_mail_post`,
`derive_message_id`): reconcile with it at landing, and do not take those asks. Done means each suite
green, or classed environment with the CI fix, and its asks closed by their accept lines.

## Triage — every suite is OWN code

Read from the failed-job logs of run 51049694464 at `dcfa9270`, split per job. No suite fails for a
reason of the runner's own. The two environment-looking lines are fixture cascades:

- `UNATTENDED check 2 FAILED — the working tree is dirty` (driver shard 8/8) follows an untracked
  `memory/builds/tLn/BACKLOG.md` the fixture itself left after an earlier refused step.
- `MANIFEST env ERROR` appears in no log of this build's suites.

The causes, each shared by several suites:

| Cause | Evidence in the logs | Suites |
|---|---|---|
| C1 — a fixture tree resolves no slug grammar | `lib-unattended: the memory-tree kit's slug grammar did not answer --print-slug-re`, then `UNATTENDED check 1 FAILED — the slug is not a build-folder name … tRun` on legal slugs, and exit 2 on every graded arm. `load_slug_class` (`tools/unattended/lib-unattended.sh`, TOOL-dTotalRecall-5, 2026-11-22) resolves `id_grammar.py` beside the kit's own copy, and a fixture that copies only `tools/unattended/` carries none | driver shards, gate shards, cross-component, brief-recorded, pass-order, runlog-writer |
| C2 — a fixture tree resolves no review bounds | `check 2 grades each subject's review rounds against the driver's REVIEW_*_DEFAULT kit defaults, because python, the loop kit's review_bounds.py or the policy kit it reads does not resolve beside this kit`, printed where the arm wants silence | gate shards, cross-component |
| C3 — the shipped kit fails its own gate | the kit gate over the real tree: check 16 (`others-work` in the DoD table, no driver item), check 26 (`--restart-prompt` absent from the verbs carrier and the Skill, `--request-publish` absent from the Skill, `--with-key` documented with no parser token, `--verify` parsed with no header line, `--any-status` and `--deadline` on no line of `unattended.test.sh`), check 28 (five sha reads without the replace-ref pin: `lib-unattended.sh` 383, 426, 458, 484 and `unattended.sh` 21430), check 39 (`print_restart_prompt` reads the recorded phase outside the allow-list), check 52 (claim mode `draw`, an arm at `unattended.sh` 3034). Fixtures copy the real kit, so every "conforming tree" arm inherits these | kit gate, gate shards, cross-component, driver shards |
| C4 — records the kit gate reds on | check 2 (`aTetheredBrood-21` round 1 audits with no spec-audit record; `dPlacedRequest-11` rounds 1-3 dispose fewer findings than their terminal rows count), check 6 (witness `03ace026…` in `aMeasuredDrag/RUN.md` resolves to no commit), check 24 (`TOOL-dPlacedRequest-24` WONTDO in `dWellOiledMachine/RUN.md` with no rescope row) | kit gate |
| C5 — the run-log writer's census | AC2 names unmarked exit sites `tools/unattended/unattended.sh#refuse_wrong_shell` (its call at file scope) and `lib-unattended.sh` 338-360; AC7 counts two python execs the writer did not have (C1's resolver); AC1/AC3/AC4 fail on the refused verbs | runlog-writer |
| C6 — the pass-tree merge fixture | pass 3's `--merge` exits 1 on a conflicting region, its worktree and branch stay, and `?? tools/run-gates/__pycache__/` dirties the tree | pass-tree |
| C7 — the build harness's prompt text | `scratch:` arms want `goes under /tmp/s`, `a bare mktemp, or any OTHER path outside the repository` and the `%TEMP%/<short-name>` clone clause in spec-write and audit prompts; `one dead writer` wants `DEGRADED — 1 of 3 writer(s) returned nothing` | unattended-build self-test |
| C8 — the driver suite's own residue | `tools/unattended/unattended.test.sh: eval: line 23356: syntax error near unexpected token` 200 times in shard 8/8, plus arms whose expected text moved (settle claim retries, drift-delta, preflight ceiling, spec-token cache) that C1 and C3 do not explain | driver shards |

## The asks, by suite

- driver selftest shards 1/8 to 8/8: TOOL-dTrueNorth-106, TOOL-aLevelledCopy-20, TOOL-dTrueNorth-104,
  TOOL-dCalibratedLens-54, TOOL-aBriskPreflight-16, TOOL-aPairedSlots-19, TOOL-aPrimedIndex-14,
  TOOL-dWitnessedBar-1000, TOOL-aBriskPreflight-17, TOOL-aPairedSlots-20, TOOL-aPrimedIndex-15,
  TOOL-aLevelledCopy-21
- gate selftest shards 1/8 to 8/8: TOOL-aLevelledCopy-22, TOOL-dGroundRules-102 to -107,
  TOOL-dHomedResolver-6
- cross-component: TOOL-dHomedResolver-7
- brief-recorded: TOOL-dTrackedAtlas-15
- pass-order: TOOL-dTrackedAtlas-16
- pass-tree: TOOL-dTrackedAtlas-17
- runlog-writer: TOOL-dCalibratedLens-55
- unattended-build self-test: TOOL-aLevelledCopy-23
- unattended kit gate: TOOL-aMeasuredDrag-13

The failed-job log is too large to keep here. It is re-read with
`gh run view 51049694464 --repo d41ly/coding-governance --log-failed`, split on the first tab field.
