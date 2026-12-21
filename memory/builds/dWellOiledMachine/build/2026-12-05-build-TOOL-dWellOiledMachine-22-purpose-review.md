**Serves:** research TOOL-dWellOiledMachine-22
**Caused-by:** TOOL-dWellOiledMachine-22

# TOOL-dWellOiledMachine-22 — the hook purpose review

The lines `python tools/runtime/purposes.py review --write --ask TOOL-dWellOiledMachine-963` printed at the
repository root on 2026-12-05, from base `6366befea`, over the 17 fragments `git ls-files '*.fragment.json'`
listed; copied from its output by script, never retyped. The one `derived` line cites its source, the
script header line the sentence was read from. Each `none` line says what was found; ask
TOOL-dWellOiledMachine-963 in this build's `BACKLOG.md`, filed before the write, puts those sixteen to the
owner, and each of their fragments carries `{"pending": "TOOL-dWellOiledMachine-963"}`. A second `review`
then printed `review — nothing to review · 17 member(s) carry a purpose`.

```
none hook.orientation-card · skills/session-kickoff/manifest-check.sh is shared with hook.orientation-replay: one header cannot say what each entry is for
none hook.orientation-replay · skills/session-kickoff/manifest-check.sh is shared with hook.orientation-card: one header cannot say what each entry is for
none hook.check-wiring · tools/check-wiring.sh's header holds no line opening `check-wiring — `
none hook.format-guard · tools/hooks/format-guard.js@ac61d317:3 opens `format-guard — ` with a sentence of 272 bytes, over 120
none hook.scratch-guard-prompt · tools/hooks/scratch-guard.js is shared with hook.scratch-guard-subagent, hook.scratch-guard: one header cannot say what each entry is for
none hook.scratch-guard-subagent · tools/hooks/scratch-guard.js is shared with hook.scratch-guard-prompt, hook.scratch-guard: one header cannot say what each entry is for
none hook.scratch-guard · tools/hooks/scratch-guard.js is shared with hook.scratch-guard-prompt, hook.scratch-guard-subagent: one header cannot say what each entry is for
derived hook.recall-opened · PostToolUse observer that INFERS which recall hit was read · tools/memory-recall/recall-opened.js@17e45cf9:3
none hook.procmon-report · tools/process-monitor/procmon-hook.js is shared with hook.procmon-session: one header cannot say what each entry is for
none hook.procmon-session · tools/process-monitor/procmon-hook.js is shared with hook.procmon-report: one header cannot say what each entry is for
none hook.return-check · tools/roles/return-check.sh's header holds no line opening `return-check — `
none hook.spawn-guard · tools/roles/spawn-guard.js@4178dd37:3 opens `spawn-guard — ` with a sentence of 123 bytes, over 120
none hook.gate-guard · tools/unattended/gate-guard.js@753568ec:3 opens `gate-guard — ` with a sentence of 248 bytes, over 120
none hook.mail-notice · tools/unattended/mail-notice.js@ac10d410:3 opens `mail-notice — ` with a sentence of 176 bytes, over 120
none hook.stall-recorder · tools/unattended/stall-recorder.js@3b948df4:3 opens `stall-recorder — ` with a sentence of 149 bytes, over 120
none hook.stop-guard · tools/unattended/stop-guard.js@2d23f1c4:3 opens `stop-guard — ` with a sentence of 165 bytes, over 120
none hook.spec-audit-optin · tools/workflows/spec-audit-optin.js's header holds no line opening `spec-audit-optin — `
review — wrote 1 purpose(s) and 16 pending on TOOL-dWellOiledMachine-963
```
