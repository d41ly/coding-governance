# TOOL-dFurnishedOrders-1 leg-tail 2 — policy check failed in run unattended-17981456351177884791-627495

**Serves:** leg-tail TOOL-dFurnishedOrders-1

- **Leg:** policy check
- **Hash:** fe61a90874c0850634e2a2ea24489a6ecfdfe32a
- **Run:** unattended-17981456351177884791-627495
- **Sha:** d3c093d9c659d5882d9187cd049ccdb1e4a150d4
- **Cause:** run:dFurnishedOrders

```
# run-gates | leg policy check | exit 1
policy-check: arm_schema · 0 finding(s) · 9 key(s) of .governance/policy.toml against 283 row(s)
policy-check: arm_shape · 0 finding(s) · 283 row(s), 24 set-valued, 11 never-empty
policy-check: arm_summaries · 0 finding(s) · 191 of 283 row(s) unsummarised · base 88098babbf44 (merge-base of HEAD and origin/main) carried 191, the list carries 191
policy-check: arm_direction · 0 finding(s) · 20 loop bound and deadline row(s)
policy-check: arm_on_invalid · 0 finding(s) · .governance/policy.toml at d3c093d9 is valid
policy-check: arm_mirror_parity · 0 finding(s) · 269 key(s) of .governance/policy.json against its render at HEAD
policy-check: arm_mirror_landed · 0 finding(s) · 9 key(s) the policy file sets at 88098bab, the helper against the reader
policy-check: arm_mirror_readers · 0 finding(s) · 459 tracked code file(s) outside tools/policy/, the memory root, help/ and the self-tests
policy-check: arm_legacy_homes · 0 finding(s) · 111 row(s) derived from the legacy homes
reader coverage: graded 213 of 283 catalogue key(s); landed owners: aNimbleMend, aTrimmedWait, dBoundRoles, dDeclaredLoop, dFoldedAudit, dFreeFlow, dFurnishedOrders, dGroundRules, dKeptSession, dLinkedLibrary, dOrderedCharter, dPlacedRequest, dQuietDisk, dSafePassage, dTotalRecall, dWellOiledMachine, dWitnessedBar
reader coverage: deviation.approval (owner dDeclaredLoop) declared outside the scan at memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-deviations.py: the chain applies the approval route in this instrument at the value PLAY-dClosedLoop-4 fixed, author-recorded; no tracked code passes the key to a policy reader
reader coverage: help.atlas (owner dTotalRecall) has no reader, and every spec carrying it is DEFERRED: memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-26.md
reader coverage: build.divergence (owner dFreeFlow) declared outside the scan at .claude/skills/build/SKILL.md: the main loop runs policy.py get build.divergence before the first unit dispatch, as the build skill's step 3 orders, and passes the printed value to the unit harness as `divergence`; beside it, handoff.py render reads the key for a role whose text cites it by looping over roles_lib.HANDED_POLICY_KEYS, a tuple no reader shape binds, so the scan reads neither
reader coverage: memory.map-budget (owner dTotalRecall) has no reader, and every spec carrying it is DEFERRED: memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-14.md
reader coverage: memory.map-overflow (owner dTotalRecall) has no reader, and every spec carrying it is DEFERRED: memory/builds/dTotalRecall/spec/2026-10-26-spec-TOOL-dTotalRecall-14.md
policy-check: arm_reader_coverage · 4 finding(s) · 213 of 283 catalogue key(s) graded for a reader
  reader coverage: roles.trust (owner dFurnishedOrders, landed at 88098bab) has no reader
  reader coverage: roles.answered-calls (owner dFurnishedOrders, landed at 88098bab) has no reader
  reader coverage: roles.verifier-context (owner dFurnishedOrders, landed at 88098bab) has no reader
  reader coverage: roles.on-contradiction (owner dFurnishedOrders, landed at 88098bab) has no reader
policy-check: arm_reader_join · 0 finding(s) · 225 of 283 catalogue key(s) named on their owner's row · population unnamed-keys · 58 row(s) at memory/project/unnamed-keys.txt, graded against the base (merge-base of HEAD and origin/main)
policy-check: arm_limits_readers · 0 finding(s) · 459 tracked code file(s) outside tools/policy/, the memory root, help/ and the self-tests
policy-check: arm_cap_census · 0 finding(s) · 36 census row(s) joined to their enforcers and cases, 0 announced · 12 request(s) in 459 tracked code file(s) · 7 row(s) of tools/template-size-limits.txt
policy-check: arm_presets · 0 finding(s) · 4 preset(s), 250 presettable key(s) each · by-key half 4 load(s) · row-named half 0 refused pair(s) graded · presets-core-only · not graded · TOOL-dDeclaredLoop-2 S8 admits after-release-verifies
policy purposes: 45 awaiting review · actions, annotations, asks, attendance, build, builds, card, commits, context, currency, decisions, deploy, deps, design, deviation, driver, flow, hooks, integrations, kickoff, kits, landing, leases, lexicon, mailbox, maintain, notices, notify, observability, orient, patch, placement, plan, probe, prompts, release, resume, retrofit, reuse, roles, run, tests, trace, transitions, verdict
policy-check: arm_purposes · 0 finding(s) · 60 namespace(s), 15 purposed, 45 awaiting review · population unpurposed-namespaces · 45 row(s) at memory/project/unpurposed-namespaces.txt, graded against the base (merge-base of HEAD and origin/main)
```
