# TOOL-aTetheredBrood-1 leg-tail 12 — govkit acceptance matrix failed in run unattended-1795801130993636943-2440765

**Serves:** leg-tail TOOL-aTetheredBrood-1

- **Leg:** govkit acceptance matrix
- **Hash:** 6c8005a822e4d5678eeb7eff0ae21812490c3d06
- **Run:** unattended-1795801130993636943-2440765
- **Sha:** ddab0f4e147392bcf007ed415055c4bff22c6dae
- **Cause:** run:aTetheredBrood

```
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
ok   scratch install: leg 'code record' argv resolves every token
ok   scratch install: leg 'micro-format definitions' argv resolves every token
ok   scratch install: leg 'micro-format gate selftest' argv resolves every token
ok   scratch install: leg 'line length' argv resolves every token
ok   scratch install: the declared leg set and the stated expectations are the same set
ok   scratch install: leg 'playbook render wiring' prints its stated verdict where it was installed
ok   scratch install: leg 'playbook render wiring' answers with a message, not a traceback
FAIL scratch install: leg 'playbook render selftest' prints its stated verdict where it was installed —  --explain\n" · verb 'preset — standard (the default) · 0 key(s) differ: policy.py preset --diff'
render_playbook.selftest FAILED — 2 of 203 arm(s)
instruction-map: preset — unread · policy.py preset --diff did not answer within 3s
instruction-map: preset — unread · policy.py preset --diff did not answer within 3s
instruction-map: preset — unread · policy.py preset --diff did not answer within 3s

ok   scratch install: leg 'playbook render selftest' answers with a message, not a traceback
ok   scratch install: leg 'code record' prints its stated verdict where it was installed
ok   scratch install: leg 'code record' answers with a message, not a traceback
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
govkit-matrix: 1 FAILED — scratch install: leg 'playbook render selftest' prints its stated verdict where it was installed
```
