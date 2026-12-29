# aParaphrasedWitness - run state

Created by `unattended.sh --preflight`. The unit list is NOT copied here — it is DERIVED
from the build README on every read, so it cannot go stale between them. This file holds
only what nothing else does: the phase and its witness, the keepalive id and the lease — the
session and pid holding the run — the pinned BASE with its anchor evidence, and the parked decisions.

<!-- run:generated -->
<!-- /run:generated -->

## Run facts
asks-at-landing: TOOL-aParaphrasedWitness-2=OPEN TOOL-aParaphrasedWitness-3=OPEN
units-at-landing: TOOL-aParaphrasedWitness-1
gates-run: unattended-179857233707255726086-1128720 ee886e0d
parked-surfaced: yes
keepalive-reaped: yes
gate-backstop: 29400 (wall 21600 + queue 7200 + margin 600)
witness: 8f346409fe2bae5d43dd276a1f7b643ae7128348
phase: LANDING
may: none
mode: prompt
run-branch: refs/heads/branch/aParaphrasedWitness
anchor-kind: local
cli-version: 2.1.357
lease-utc: 2026-12-29T14:38:47Z
pid-image: claude.exe
host: desktop-v6fbsjd
pid: 50916
session: 6b479739-1863-4042-94e3-1220e2837740
keepalive: 14f96969
anchor-url: https://github.com/d41ly/coding-governance.git
anchor-sha: 80db9c1edd9969584d7abfb2d7b89a0ffbf9398f
anchor-ref: refs/heads/main
base: ffd7631fd53b20d3199111aa68f31e7c3b7250ca

## Parked

2026-12-29T15:14:12Z dispatch · item 6d7cd47c TOOL-aParaphrasedWitness-1 · reason tools/govkit/steps/kickoff_facts_moved.py tools/govkit/registry.toml tools/govkit/entries/kickoff-manifest.kit.toml tools/govkit/selftest.py memory/project/landed-steps.txt help/upgrade-steps.md help/orientation-card.md memory/map/generated/symbols.json memory/project/code-purpose-pending.txt

2026-12-29T15:14:33Z brief · item TOOL-aParaphrasedWitness-1 · reason 69c9e795d767 memory/builds/aParaphrasedWitness/prompts/2026-12-29-prompt-TOOL-aParaphrasedWitness-1-build-brief.md
2026-12-29T16:04:15Z budget · frozen · 1 unit(s) · 6
2026-12-29T16:04:15Z draw · fix-pass · TOOL-aParaphrasedWitness-1 · 1/6 · 20261229T160415Z-8f6bb1

2026-12-29T16:04:15Z dispatch · item 48c56677 TOOL-aParaphrasedWitness-1 · reason tools/govkit/steps/kickoff_facts_moved.py tools/govkit/entries/kickoff-manifest.kit.toml tools/govkit/selftest.py help/upgrade-steps.md memory/map/generated/symbols.json memory/project/code-purpose-pending.txt

2026-12-29T16:04:18Z brief · item TOOL-aParaphrasedWitness-1 · reason c12b381e805a memory/builds/aParaphrasedWitness/prompts/2026-12-29-prompt-TOOL-aParaphrasedWitness-1-fix-round1.md

2026-12-29T16:38:02Z review · item aParaphrasedWitness · reason verdict CLEAN WITH FIXES · blockers 0 · round-highs 4 · round-minors 7
2026-12-29T16:53:01Z draw · fix-pass · TOOL-aParaphrasedWitness-1 · 2/6 · 20261229T165301Z-32e86b

2026-12-29T16:53:01Z dispatch · item bc9117b1 TOOL-aParaphrasedWitness-1 · reason tools/govkit/steps/kickoff_facts_moved.py tools/govkit/entries/kickoff-manifest.kit.toml tools/govkit/selftest.py help/upgrade-steps.md memory/map/generated/symbols.json memory/project/code-purpose-pending.txt

2026-12-29T16:53:04Z brief · item TOOL-aParaphrasedWitness-1 · reason e75c2ad21ca2 memory/builds/aParaphrasedWitness/prompts/2026-12-29-prompt-TOOL-aParaphrasedWitness-1-fix-round2.md
2026-12-29T17:32:47Z draw · fix-pass · TOOL-aParaphrasedWitness-1 · 3/6 · 20261229T173247Z-4f2aa9

2026-12-29T17:32:47Z dispatch · item e688caee TOOL-aParaphrasedWitness-1 · reason tools/govkit/steps/kickoff_facts_moved.py tools/govkit/selftest.py help/upgrade-steps.md memory/map/generated/symbols.json memory/project/code-purpose-pending.txt

2026-12-29T17:32:50Z brief · item TOOL-aParaphrasedWitness-1 · reason f537368d4dd0 memory/builds/aParaphrasedWitness/prompts/2026-12-29-prompt-TOOL-aParaphrasedWitness-1-fix-round3.md

2026-12-29T17:57:54Z fix-pass · item TOOL-aParaphrasedWitness-1 · reason reds 0 · CONVERGED
2026-12-29T17:58:07Z draw · review-round · aParaphrasedWitness · 4/6 · 20261229T175807Z-fcea77

2026-12-29T17:58:07Z review · item aParaphrasedWitness · reason verdict CLEAN WITH FIXES · blockers 0 · CONVERGED · highs 0 · minors 0
