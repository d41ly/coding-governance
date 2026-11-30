# TOOL-aTetheredBrood-1 leg-tail 10 — policy check failed in run unattended-1795801130993636943-2440765

**Serves:** leg-tail TOOL-aTetheredBrood-1

- **Leg:** policy check
- **Hash:** d04f352343bd9e1e99ea8e8b1c49531e2e87adf5
- **Run:** unattended-1795801130993636943-2440765
- **Sha:** ddab0f4e147392bcf007ed415055c4bff22c6dae
- **Cause:** run:aTetheredBrood

```
# run-gates | leg policy check | exit 1
policy-check: arm_schema · 0 finding(s) · 6 key(s) of .governance/policy.toml against 277 row(s)
policy-check: arm_shape · 0 finding(s) · 277 row(s), 20 set-valued, 11 never-empty
policy-check: arm_summaries · 0 finding(s) · 205 of 277 row(s) unsummarised · base a9dcf9393441 (merge-base of HEAD and origin/main) carried 205, the list carries 205
policy-check: arm_direction · 0 finding(s) · 20 loop bound and deadline row(s)
policy-check: arm_on_invalid · 0 finding(s) · .governance/policy.toml at ddab0f4e is valid
policy-check: arm_mirror_parity · 0 finding(s) · 263 key(s) of .governance/policy.json against its render at HEAD
policy-check: arm_mirror_landed · 0 finding(s) · 6 key(s) the policy file sets at a9dcf939, the helper against the reader
policy-check: arm_mirror_readers · 0 finding(s) · 336 tracked code file(s) outside tools/policy/, the memory root, help/ and the self-tests
policy-check: arm_legacy_homes · 0 finding(s) · 116 row(s) derived from the legacy homes
reader coverage: graded 135 of 277 catalogue key(s); landed owners: aNimbleMend, aTrimmedWait, dDeclaredLoop, dFoldedAudit, dGroundRules, dKeptSession, dOrderedCharter, dPlacedRequest, dQuietDisk, dSafePassage, dTotalRecall, dWitnessedBar
reader coverage: deviation.approval (owner dDeclaredLoop) declared outside the scan at memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py: the chain applies the approval route in this instrument at the value PLAY-dClosedLoop-4 fixed, author-recorded; no tracked code passes the key to a policy reader
policy-check: arm_reader_coverage · 3 finding(s) · 135 of 277 catalogue key(s) graded for a reader
  reader coverage: help.atlas (owner dTotalRecall, landed at a9dcf939) has no reader
  reader coverage: memory.map-budget (owner dTotalRecall, landed at a9dcf939) has no reader
  reader coverage: memory.map-overflow (owner dTotalRecall, landed at a9dcf939) has no reader
policy-check: arm_reader_join · 0 finding(s) · 225 of 277 catalogue key(s) named on their owner's row · population unnamed-keys · 52 row(s) at memory/project/unnamed-keys.txt, graded against the base (merge-base of HEAD and origin/main)
policy-check: arm_limits_readers · 0 finding(s) · 336 tracked code file(s) outside tools/policy/, the memory root, help/ and the self-tests
policy-check: arm_cap_census · 0 finding(s) · 36 census row(s) joined to their enforcers and cases, 0 announced · 13 request(s) in 336 tracked code file(s) · 7 row(s) of tools/template-size-limits.txt
policy-check: arm_presets · 0 finding(s) · 4 preset(s), 244 presettable key(s) each · by-key half 4 load(s) · row-named half 0 refused pair(s) graded · presets-core-only · not graded · TOOL-dDeclaredLoop-2 S8 admits after-release-verifies
policy purposes: 45 awaiting review · actions, annotations, asks, attendance, build, builds, card, commits, context, currency, decisions, deploy, deps, design, deviation, driver, flow, hooks, integrations, kickoff, kits, landing, leases, lexicon, mailbox, maintain, notices, notify, observability, orient, patch, placement, plan, probe, prompts, release, resume, retrofit, reuse, roles, run, tests, trace, transitions, verdict
policy-check: arm_purposes · 0 finding(s) · 59 namespace(s), 14 purposed, 45 awaiting review · population unpurposed-namespaces · 45 row(s) at memory/project/unpurposed-namespaces.txt, graded against the base (merge-base of HEAD and origin/main)
```
