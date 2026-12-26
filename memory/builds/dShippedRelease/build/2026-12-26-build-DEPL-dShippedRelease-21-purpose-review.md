# DEPL-dShippedRelease-21 — the purpose review over every kit descriptor

**Serves:** log DEPL-dShippedRelease-21
**Caused-by:** DEPL-dShippedRelease-21

The pass's own review (spec S4, F7), run over this tree with every descriptor's `purpose` still absent:

```text
python tools/memory-tree/record_kinds.py --purpose-review --from memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md --write
```

A kit whose README opens `# <name> — <what it is for>` takes its purpose from that line. The kits below have no
such line: a flat entry has no README of its own, nor has a directory no target receives, and the README of
`drift-audit`, `run-gates` and `unattended` opens with the kit's name alone. Each row's purpose is condensed from the words of the file it names, and
the verb reads the row as the `--from` table. Whether a purpose describes its kit is the owner's to read.

| Kit | Taken from | Purpose |
|---|---|---|
| drift-audit | `tools/drift-audit/drift_report.py`, the module's opening line | a measured report of where a repository's records and code no longer match |
| run-gates | `tools/run-gates/README.md`, "What this is" | the merge-bar runner over a leg manifest, its harnesses, and the adopter that wires it |
| unattended | `memory/guides/UNATTENDED-PROTOCOL.md` | the driver and the contract of a run that nobody is watching |
| check-agent-cap-restatement | `tools/check-agent-cap-restatement.sh`, its head | no live prose states the fan-out bound as a bare number |
| check-install-prefix | `tools/check-install-prefix.sh`, its head | no shipped file spells a kit path as if every project installed under one directory |
| check-line-length | `tools/check-line-length.sh`, its head | a declared maximum line length for agent-instruction prose |
| check-microformats | `tools/check-microformats.sh`, its head | grades the charter's micro-format definitions against their own grammar |
| check-placeholders | `tools/check-placeholders.sh`, its head | no placeholder survives in a filled charter |
| check-testsuite-counts | `tools/check-testsuite-counts.sh`, its head | every self-test the bar runs prints the assertion count it executed, against a floor |
| check-wiring | `tools/check-wiring.sh`, its head | detects tools installed but not wired in this repository, and wires the safe ones |
| kickoff-manifest | `skills/session-kickoff/manifest-check.sh`, its head | holds a project's kickoff manifest to what the repository shows |
| playbook | `tools/govkit/entries/playbook.kit.toml`, the comment over its tables | the charter's placeholder and block declarations, which the renderer reads |
| push-main | `tools/push-main.sh`, its head | the sanctioned lander for a push to the default branch |
| settings-merge | `tools/settings-merge.py`, the module's opening line | wires a hook into a repository's agent settings, once however often it runs |
| lib | the unit's spec, "The descriptor" | the canonical copy of every primitive a shipped kit carries inline |
| govkit | `tools/govkit/govkit.py`, the module's opening line | the deployer that installs, checks and updates the kits in a target |

## What the review printed

```text
record-kinds: purpose · memory.map-purpose review
none record-kind:spec-audit · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:diff-review · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:research · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:change · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:red-fix · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:widen · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:leg-tail · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:gate-health · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:orientation-cards · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:unattended-sidecars · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:runlog-journal · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:drift-history · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:gate-ledger · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:history-verdicts · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:health-logs · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:hook-state · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:recall-cache · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:review-lenses · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:transition-cache · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:recovery-manifests · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:gov-index · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:gov-feed · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:handoff-calls · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:index-render-stamp · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:git-client-state · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:request-records · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:session-registry · no H1: a record kind lives in the shared registry; no row of the --from table names it
none record-kind:lander-marker · no H1: a record kind lives in the shared registry; no row of the --from table names it
derived kit:branch-reconcile · which branches and worktrees landed, and which still hold work · tools/branch-reconcile/README.md:1
derived kit:codebase-map · a self-verifying feature/inventory map for any repo · tools/codebase-map/README.md:1
derived kit:drift-audit · a measured report of where a repository's records and code no longer match · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:19
derived kit:gate-lint · drop-in source-hygiene scans · tools/gate-lint/README.md:1
derived kit:govkit · the deployer that installs, checks and updates the kits in a target · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:34
derived kit:agent-cap · the hooks kit: the write gate, the turn-end format guard, and the grammar the guards enforce · tools/hooks/README.md:1
derived kit:lexicon · a declared naming vocabulary, gated · tools/lexicon/README.md:2
derived kit:lib · the canonical copy of every primitive a shipped kit carries inline · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:33
derived kit:loop · the loop's definition: the gov steps, and where each workflow sits in them · tools/loop/README.md:2
derived kit:memory-recall · ask your decision corpus a question, get the records that answer it · tools/memory-recall/README.md:1
derived kit:memory-tree · structured, machine-linted project memory · tools/memory-tree/README.md:1
derived kit:playbook-render · the charter renderer · tools/playbook/README.md:1
derived kit:policy · one file for a repository's policy, and the catalogue that is its schema · tools/policy/README.md:2
derived kit:process-monitor · find, report and kill the processes an agent session forgot · tools/process-monitor/README.md:1
derived kit:pytest-parallel-guardrails · bounded, attributable parallel test runs · tools/pytest-parallel-guardrails/README.md:1
derived kit:roles · the role catalogue: one agent definition per role, the workflow table, and the checker · tools/roles/README.md:2
derived kit:run-gates · the merge-bar runner over a leg manifest, its harnesses, and the adopter that wires it · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:20
derived kit:runlog · one line grammar for run logs, and one reader for them · tools/runlog/README.md:1
derived kit:runtime · the one act launcher, and the spike that measured what it launches · tools/runtime/README.md:1
derived kit:unattended · the driver and the contract of a run that nobody is watching · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:21
derived kit:review-harness · the review harness and the gates over it · tools/workflows/README.md:1
derived kit:check-agent-cap-restatement · no live prose states the fan-out bound as a bare number · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:22
derived kit:check-install-prefix · no shipped file spells a kit path as if every project installed under one directory · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:23
derived kit:check-line-length · a declared maximum line length for agent-instruction prose · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:24
derived kit:check-microformats · grades the charter's micro-format definitions against their own grammar · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:25
derived kit:check-placeholders · no placeholder survives in a filled charter · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:26
derived kit:check-testsuite-counts · every self-test the bar runs prints the assertion count it executed, against a floor · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:27
derived kit:check-wiring · detects tools installed but not wired in this repository, and wires the safe ones · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:28
derived kit:kickoff-manifest · holds a project's kickoff manifest to what the repository shows · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:29
derived kit:playbook · the charter's placeholder and block declarations, which the renderer reads · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:30
derived kit:push-main · the sanctioned lander for a push to the default branch · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:31
derived kit:settings-merge · wires a hook into a repository's agent settings, once however often it runs · memory/builds/dShippedRelease/build/2026-12-26-build-DEPL-dShippedRelease-21-purpose-review.md:32
ask record-kind · record-kind:spec-audit (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:diff-review (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:research (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:change (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:red-fix (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:widen (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:leg-tail (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:gate-health (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:orientation-cards (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:unattended-sidecars (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:runlog-journal (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:drift-history (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:gate-ledger (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:history-verdicts (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:health-logs (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:hook-state (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:recall-cache (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:review-lenses (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:transition-cache (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:recovery-manifests (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:gov-index (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:gov-feed (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:handoff-calls (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:index-render-stamp (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:git-client-state (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:request-records (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:session-registry (no H1: a record kind lives in the shared registry; no row of the --from table names it); record-kind:lander-marker (no H1: a record kind lives in the shared registry; no row of the --from table names it)
record-kinds: purpose · writes tools/branch-reconcile/kit.toml
record-kinds: purpose · writes tools/codebase-map/kit.toml
record-kinds: purpose · writes tools/drift-audit/kit.toml
record-kinds: purpose · writes tools/gate-lint/kit.toml
record-kinds: purpose · writes tools/govkit/kit.toml
record-kinds: purpose · writes tools/hooks/kit.toml
record-kinds: purpose · writes tools/lexicon/kit.toml
record-kinds: purpose · writes tools/lib/kit.toml
record-kinds: purpose · writes tools/loop/kit.toml
record-kinds: purpose · writes tools/memory-recall/kit.toml
record-kinds: purpose · writes tools/memory-tree/kit.toml
record-kinds: purpose · writes tools/playbook/kit.toml
record-kinds: purpose · writes tools/policy/kit.toml
record-kinds: purpose · writes tools/process-monitor/kit.toml
record-kinds: purpose · writes tools/pytest-parallel-guardrails/kit.toml
record-kinds: purpose · writes tools/roles/kit.toml
record-kinds: purpose · writes tools/run-gates/kit.toml
record-kinds: purpose · writes tools/runlog/kit.toml
record-kinds: purpose · writes tools/runtime/kit.toml
record-kinds: purpose · writes tools/unattended/kit.toml
record-kinds: purpose · writes tools/workflows/kit.toml
record-kinds: purpose · writes tools/govkit/entries/check-agent-cap-restatement.kit.toml
record-kinds: purpose · writes tools/govkit/entries/check-install-prefix.kit.toml
record-kinds: purpose · writes tools/govkit/entries/check-line-length.kit.toml
record-kinds: purpose · writes tools/govkit/entries/check-microformats.kit.toml
record-kinds: purpose · writes tools/govkit/entries/check-placeholders.kit.toml
record-kinds: purpose · writes tools/govkit/entries/check-testsuite-counts.kit.toml
record-kinds: purpose · writes tools/govkit/entries/check-wiring.kit.toml
record-kinds: purpose · writes tools/govkit/entries/kickoff-manifest.kit.toml
record-kinds: purpose · writes tools/govkit/entries/playbook.kit.toml
record-kinds: purpose · writes tools/govkit/entries/push-main.kit.toml
record-kinds: purpose · writes tools/govkit/entries/settings-merge.kit.toml
record-kinds: purpose · wrote 0 registry rows, 0 of them pending, 0 chain rows and 32 kit descriptors
```
