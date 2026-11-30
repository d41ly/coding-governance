# TOOL-aTetheredBrood-1 leg-tail 3 — govkit acceptance matrix failed in run unattended-179570549259491225845-1512045

**Serves:** leg-tail TOOL-aTetheredBrood-1

- **Leg:** govkit acceptance matrix
- **Hash:** 89e20e53711611bec3aebe49c6728a274add72f5
- **Run:** unattended-179570549259491225845-1512045
- **Sha:** b1513d01d97b3368ebe4233d0242f786c50d1c77
- **Cause:** run:aTetheredBrood

```
ok   blocking-hook repo: the install COMPLETES anyway — apply never commits
ok   blocking-hook repo: an order carries the hook's OWN output
ok   blocking-hook repo: the probe records the state by NAME, not by an exit code
ok   no-hook repo: recorded as no-hook, a state distinct from a refusing hook
ok   pre-existing-red repo: the install completes and REPORTS the red leg
ok   AC9: the emitted leg reached the target's manifest at all
ok   AC9: and it carries subject = 'kit', so the target HOLDS it by default
ok   AC9 control: the target's own pre-existing leg gains no subject
ok   pre-existing-red repo, policy=refuse: apply refuses NAMING the leg
ok   pre-existing-red repo, policy=refuse: and leaves NO receipt — the refusal is at the baseline, before any write
ok   scratch install: the charter template lands beside the renderer's engine
ok   scratch install: apply RENDERS the region into the target's own charter
ok   scratch install: leg 'playbook render wiring' argv resolves every token
ok   scratch install: leg 'playbook render selftest' argv resolves every token
ok   scratch install: leg 'micro-format definitions' argv resolves every token
ok   scratch install: leg 'micro-format gate selftest' argv resolves every token
ok   scratch install: leg 'line length' argv resolves every token
ok   scratch install: the declared leg set and the stated expectations are the same set
FAIL scratch install: leg 'playbook render wiring' prints its stated verdict where it was installed — tired   playbook_path — docs/PARALLEL.md is no input of the render, which reads C:/Temp/gate-work.NTa0nKCM/tmp/tmpp16tenhc/scratch-install/tools/playbook/coding-governance-agents.template.md
  budget    load-set — AGENTS.md · 14189 bytes · AGENTS.md unchecked
  budget    load-set — AGENTS.md · 14189 bytes of 32768 (CODEX_MAX)
render-playbook: DRIFT — the charter region differs from a fresh render

ok   scratch install: leg 'playbook render wiring' answers with a message, not a traceback
ok   scratch install: leg 'playbook render selftest' prints its stated verdict where it was installed
ok   scratch install: leg 'playbook render selftest' answers with a message, not a traceback
ok   scratch install: leg 'micro-format definitions' prints its stated verdict where it was installed
ok   scratch install: leg 'micro-format definitions' answers with a message, not a traceback
ok   scratch install: leg 'micro-format gate selftest' prints its stated verdict where it was installed
ok   scratch install: leg 'micro-format gate selftest' answers with a message, not a traceback
ok   scratch install: leg 'line length' prints its stated verdict where it was installed
ok   scratch install: leg 'line length' answers with a message, not a traceback
ok   default install: apply completes
ok   default install: scratch-guard.fragment.json is wired
ok   default install: scratch-guard-subagent.fragment.json is wired
ok   default install: orientation-card.fragment.json is wired
ok   default install: orientation-replay.fragment.json is wired
ok   default install: check-wiring.fragment.json is wired
ok   default install: the declined opt-in hook's fragment is `not wired`, naming the hook
ok   default install: no fragment lands UNWIRED and none is REFUSED
ok   default install: check-wiring reads `ok` for agent-cap
ok   default install: check-wiring reads `ok` for scratch
ok   default install: check-wiring reads `ok` for card
ok   aged gov: the clone builds and its registry default loses the three entries
ok   aged install: apply from the aged vintage completes
ok   aged update: prints default-gained agent-cap
ok   aged update: prints default-gained settings-merge
ok   aged update: prints default-gained check-wiring
ok   aged update: the receipt claims every gained entry
ok   aged update: the target's declared kits list gains every entry
ok   aged update: the gained scratch-guard.fragment.json is wired
ok   aged update: the gained scratch-guard-subagent.fragment.json is wired
ok   aged update: the gained orientation-card.fragment.json is wired
ok   aged update: the gained orientation-replay.fragment.json is wired
ok   aged update: the gained check-wiring.fragment.json is wired
ok   aged update: the adopter unwires the write gate's fragment
ok   aged update: a second update leaves the deliberate unwire alone
ok   aged update: the target's check-wiring names the unwired gate UNWIRED
govkit-matrix: 7 repo shape(s) exercised
govkit-matrix: 1 FAILED — scratch install: leg 'playbook render wiring' prints its stated verdict where it was installed
```
