# TOOL-dFreeFlow-14 deviation 10 — the kickoff manifest's last-audit stamps the HEAD the pass commit sits on, since a commit cannot name its own sha

**Serves:** deviation TOOL-dFreeFlow-14

- **Departs from:** `TOOL-dFreeFlow-14@rev-2` [Acceptance criteria]
- **Hand-off:** spec-to-code
- **Before:** §6 AC9: `memory/guides/SESSION-KICKOFF.md`'s `last-audit` names the commit that changed `tools/gate-legs.json`.
- **After:** the pass commit changes `tools/gate-legs.json` and re-stamps `last-audit` in the same commit at the HEAD it was made on, its parent, under the manifest's stamp rule `sha = HEAD on any branch`; the manifest check's C5 passes a stamp bundled with the watched change.
- **Cause:** builder discovery
- **Reason:** a commit's sha is fixed by its own content, the stamp included, so no stamp can name the commit holding it; the bundled stamp is the form the stamp rule and C5 admit.
- **Evidence:** `skills/session-kickoff/manifest-check.sh`, C5 and `STAMP_SHA_RULE`.
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of dFreeFlow under build.divergence proceed-recorded
- **Follow-through:** usage spec-revised
- **Caused-by:** TOOL-dFreeFlow-14
- **Made-by:** lease-dFreeFlow
