# TOOL-aDatedDelegate-1 deviation 2 — the fix pass changes two paths past Files touched, one of them on the kickoff manifest's watch line, and leaves the old wording standing in three other kits' texts

**Serves:** deviation TOOL-aDatedDelegate-1

- **Departs from:** TOOL-aDatedDelegate-1@rev-1 [4]
- **Hand-off:** spec-to-code
- **Before:** section 4 of the spec, under Files touched, names six paths and says that no path there is on the kickoff manifest's `watch:` line, so no re-stamp is owed. The Texts names no text outside `tools/govkit/` and `tools/memory-tree/`.
- **After:** the fix pass also changes `tools/gate-legs.json`, rendered from `tools/govkit/registry.toml` for the wider guard of the `govkit selftest` row and the purpose of the `kit epoch` row, and `memory/guides/SESSION-KICKOFF.md`. The first is on the `watch:` line, so the no-re-stamp sentence no longer holds, and the second carries the re-stamp and the new wording. Four texts keep the old wording: `tools/runtime/points.toml` (the `kits.version` purpose), `tools/push-main.sh` (the comment of `run_minter`), `tools/run-gates/README.md` (the held-tier paragraph) and `tools/run-gates/run-gates.sh` (the selection comment).
- **Cause:** review finding
- **Reason:** round 1 of the closing review found the guard short of two files the new arm reads (M4) and the wording left behind (L2), and both are cured in the registry the leg manifest is rendered from. Each of the four texts is another kit's, and the fix brief leaves them out.
- **Evidence:** `git grep -n 'shipped bytes moved' -- tools/runtime/points.toml tools/push-main.sh` and `git grep -n 'shipped --epoch' -- tools/run-gates`
- **Risk:** editorial
- **Approver:** author, the gov-builder fix pass of aDatedDelegate under build.divergence proceed-recorded
- **Follow-through:** gap run-gates-measured-set-text
- **Caused-by:** TOOL-aDatedDelegate-1
- **Made-by:** owner
- **Origin:** written
