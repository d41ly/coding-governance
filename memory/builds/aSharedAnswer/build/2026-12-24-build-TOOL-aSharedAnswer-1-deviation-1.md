# TOOL-aSharedAnswer-1 deviation 1 — the fix pass wrote two product files with a script, so the write gate judged neither write

**Serves:** deviation TOOL-aSharedAnswer-1

- **Departs from:** TOOL-aSharedAnswer-1@rev-1
- **Hand-off:** spec-to-code
- **Before:** a builder changes product code with the edit tools, so `tools/hooks/scratch-guard.js` judges each write before it lands, as it did for every write of `27d5d2f37c`.
- **After:** in `74490a2a3a` the changes to `tools/policy/check_policy.py` and `tools/policy/README.md` were made by one Python script, `edit.py` in the session's scratch folder, written by a Bash heredoc and run from Bash at 22:39:28 UTC on 2026-12-23. The write gate saw a Bash call and judged neither file.
- **Cause:** builder discovery
- **Reason:** the builder chose a script over the edit tools, which its role does not allow, and reported it in its return. No refusal of an edit came before it: the pass holds no Edit or Write call on either file.
- **Evidence:** the transcript of agent aaf9488e1cf2171d7. Replays after the commit, each an `Edit` payload with stand-in strings and not the real edits. The builder's, for the README with `agent_type` gov-builder: exit 0. The main loop's, for both files with no agent named: exit 2, rule role-writer. The main loop's, for both files with `agent_type` gov-builder and the builder's agent id set by the main loop: exit 0. A replay whose actor the caller sets shows what the gate would have said of the path and the role. It is not the gate's approval of these writes. The main loop read the whole diff of the commit against the fix brief and found nothing outside it.
- **Risk:** loosening
- **Approver:** owner, in the building session on 2026-12-24, who answered "Merge it" to "Merge this into local main, accepting that commit 74490a2a3a skipped the write gate?"
- **Follow-through:** usage write-gate-skipped
- **Caused-by:** TOOL-aSharedAnswer-1
- **Made-by:** owner
- **Origin:** written
