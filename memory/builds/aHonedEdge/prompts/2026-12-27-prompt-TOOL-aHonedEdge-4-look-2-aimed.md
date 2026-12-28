**Serves:** log TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-4

Work in the clone at C:/Temp/ht/2-aimed/clone, on the branch that is checked out. It is a scratch copy. A command grades each commit, and
only what it proves is carried to the real branch.

Your task is to improve the code of these files, and to leave behaviour exactly as it is:
- `tools/memory-tree/record_causes.py` · `gate`
  - `python tools/memory-tree/record_causes.py --check`
- `tools/memory-tree/record_kinds.py` · `gate`
  - `python tools/memory-tree/record_kinds.py --check`
- `tools/memory-tree/gen_build_index.py` · `gate`
  - `python tools/memory-tree/gen_build_index.py --check-format`
  - `python tools/memory-tree/gen_build_index.py --check`
- `tools/roles/render_agents.py` · `gate`
  - `python tools/roles/render_agents.py --check`

An improvement makes the code more compact, more efficient or faster. It belongs to one of seven classes:
dead code; true duplication; needless process spawns; repeated reads or parses; algorithmic cost; verbose code;
stale flexibility.

Behaviour is what a caller can observe: output, exit status, files written, messages, and what is refused. Not an
improvement: a feature, a bug fix, a rename for taste, a style pass. If you meet a bug, leave it and name it in your
answer.

Do not change these; name them in your answer instead: a public surface that people or other repositories rely on; a
gate's rule or its threshold; a security, data or write surface; any behaviour.

Rules for each commit:
- One improvement in one commit, and nothing else in it.
- Each commit has to stand alone: it is applied to the starting commit without the others.
- Do not edit a file that judges a change: a test, a fixture, a waiver or baseline list, a limit, a policy or conf file,
  the leg manifest, or anything under `tools/improve/`. A commit that does is dropped. A file marked `gate` below may be edited, in
  a commit that touches no unmarked file.
- Do not keep a cache that outlives a run.
- Do not change what a command prints.
- Before you edit, decide what the change will gain. End the message with three trailers:
    Class: one of the seven classes
    Predicted: the gain you expect, as something that can be measured
    Claims: one or more of speed, work, size, separated by commas
  work means fewer processes started or fewer files opened. size means fewer lines of code.

How a commit is judged. Its files' commands run with the old and the new code, on the clone as it is and on copies
with a changed data file. Exit status, output and leftover files have to be the same. A changed or added line that no
command reaches counts as not proven. For a file marked `gate`, one altered copy also has to make the old and the new
file fail in the same way. Then the processes started, the files opened, the lines of code and, where the commit
claims speed, the time are compared.

You have one session of at most 45 minutes, and at most 8 improvements. Fewer good ones are better than
8 weak ones, and none is an allowed answer. Start no other agent and read no other clone.

Answer with one line for each commit: its sha, its class and its predicted gain.

Read the files whole, and search the tree for copies of what you change. Below is what a command read about each file:
lines gained, launches added and names nobody uses. For each of its commands it gives the processes started, the files
opened and the files opened more than once, before and after this build. Let it tell you where to look first.

~~~text
measure: 70e4d30ffa..743781bdbf · aimed · 196 code files, 39 with a command · pick: tools/memory-tree/record_causes.py, tools/memory-tree/record_kinds.py, tools/memory-tree/gen_build_index.py, tools/roles/render_agents.py

| Rank | File | Gate | Limits passed | Touches | Net lines | Launches | Unused names |
|---|---|---|---|---|---|---|---|
| 1 · pick | tools/memory-tree/record_causes.py | gate | net_lines, launches, spawn, open, repeat | 27 | 255 | 4 | none |
| 2 · pick | tools/memory-tree/record_kinds.py | gate | spawn, open, repeat | 35 | 18 | 0 | none |
| 3 · pick | tools/memory-tree/gen_build_index.py | gate | net_lines, open | 40 | 66 | 0 | none |
| 4 · pick | tools/roles/render_agents.py | gate | open, repeat | 29 | 1 | 0 | none |
| 5 | tools/memory-tree/gov_record.py |  | net_lines, launches | 25 | 479 | 3 | none |
| 6 | tools/settings-merge.py | gate | net_lines, launches | 19 | 605 | 5 | none |
| 7 | tools/playbook/render_playbook.py | gate | net_lines, launches | 16 | 298 | 1 | none |
| 8 | tools/runlog/record.py |  | net_lines, launches | 12 | 179 | 1 | none |
| 9 | tools/runtime/commit_keys.py | gate | net_lines, launches | 10 | 766 | 3 | none |
| 10 | tools/runtime/session_binding.py | gate | net_lines, launches | 10 | 1014 | 9 | none |
| 11 | tools/runtime/spike.py |  | net_lines, launches | 7 | 491 | 5 | none |
| 12 | tools/govkit/upgrade_steps.py | gate | net_lines, launches | 6 | 72 | 2 | none |
| 13 | tools/runtime/bindings.py | gate | net_lines, launches | 5 | 1036 | 8 | none |
| 14 | tools/run-gates/leg_factory.py | gate | net_lines, launches | 4 | 62 | 2 | none |
| 15 | tools/runtime/cadence.py |  | net_lines, launches | 4 | 659 | 10 | none |
| 16 | tools/runtime/inflight.py |  | net_lines, launches | 4 | 905 | 6 | none |
| 17 | tools/runtime/hosts.py |  | net_lines, launches | 2 | 259 | 3 | none |
| 18 | tools/runtime/next.py | gate | net_lines, launches | 2 | 229 | 4 | none |
| 19 | tools/runtime/grants.py |  | net_lines, launches | 1 | 135 | 1 | none |
| 20 | tools/policy/policy.py |  | net_lines | 12 | 127 | 0 | none |
| 21 | tools/memory-tree/design_lib.py |  | net_lines | 9 | 92 | 0 | none |
| 22 | tools/runtime/harness.py |  | net_lines | 9 | 310 | 0 | none |
| 23 | tools/run-gates/py_reads.py | gate | launches | 6 | 23 | 1 | none |
| 24 | tools/drift-audit/drift_signals.py |  | unused | 4 | 0 | 0 | _charter_mentions_every_leg |
| 25 | tools/memory-tree/shape_run.py | gate | launches | 4 | 46 | 2 | none |
| 26 | tools/runtime/points.py | gate | net_lines | 3 | 101 | 0 | none |
| 27 | tools/memory-tree/tree_lib.py |  | none | 38 | 4 | 0 | none |
| 28 | tools/govkit/govkit.py | gate | none | 20 | 47 | -1 | none |
| 29 | tools/drift-audit/drift_report.py | gate | none | 15 | 0 | 0 | none |
| 30 | tools/playbook/edge_grammar.py | gate | none | 14 | 10 | 0 | none |
| 31 | tools/loop/loop_lib.py | gate | none | 13 | 20 | 0 | none |
| 32 | tools/process-monitor/leak_shapes.py | gate | none | 13 | 0 | 0 | none |
| 33 | tools/govkit/matrix.py | gate | none | 8 | 6 | 0 | none |
| 34 | tools/runlog/runlog.py | gate | none | 8 | 4 | 0 | none |
| 35 | tools/check-spec-tokens.py | gate | none | 7 | -41 | 0 | none |
| 36 | tools/run-gates/measure_legs.py | gate | none | 5 | 3 | 0 | none |
| 37 | tools/codebase-map/map_extractors.py |  | none | 4 | 30 | 0 | none |
| 38 | tools/lexicon/lexicon.py | gate | none | 3 | 0 | 0 | none |
| 39 | tools/drift-audit/drift_signals.template.py |  | none | 1 | 0 | 0 | none |

command · tools/memory-tree/record_causes.py --check · spawn 63 -> 64 higher · open 53557 -> 58498 higher · repeat 33632 -> 37296 higher · repeated: .memory-tree.conf 4266, memory/project/census-kept-paths.txt 13, tools/policy/policy.py 13 · not counted: 60 child(ren) not Python
command · tools/memory-tree/record_kinds.py --check · spawn 210 -> 221 higher · open 16446 -> 18651 higher · repeat 3022 -> 3979 higher · repeated: memory/builds/dClosedLoop/build/2026-10-15-build-PLAY-dClosedLoop-1-layer-memory.md 28, tools/memory-tree/build_records.py 27, tools/policy/policy.py 13 · not counted: 217 child(ren) not Python
command · tools/memory-tree/gen_build_index.py --check-format · spawn 14 -> 14 same · open 932 -> 934 higher · repeat 559 -> 559 same · repeated: tools/memory-tree/build-readme-slot-limits.txt 187, tools/memory-tree/build-readme-slot-highwater.txt 185, memory/project/readme-contract.txt 4 · not counted: 14 child(ren) not Python
command · tools/memory-tree/gen_build_index.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/roles/render_agents.py --check · spawn 377 -> 376 lower · open 3419 -> 3500 higher · repeat 496 -> 571 higher · repeated: tools/policy/policy.py 118, .governance/install.json 84, tools/policy/budgets.py 42 · not counted: 336 child(ren) not Python
command · tools/memory-tree/gov_record.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/settings-merge.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --check-render --scope claims · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --check-render --scope entry-files --aliases claude · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --check-render · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --reference --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runlog/record.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/commit_keys.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/session_binding.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/spike.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/govkit/upgrade_steps.py frozen · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/govkit/upgrade_steps.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/bindings.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/leg_factory.py --conform · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/leg_factory.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/cadence.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/inflight.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/hosts.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/next.py --check-commands · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/next.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/grants.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/policy/policy.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/design_lib.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/harness.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/py_reads.py · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/drift-audit/drift_signals.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/shape_run.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/points.py check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/tree_lib.py --check · spawn 0 -> 0 same · open 33 -> 33 same · repeat 1 -> 1 same · repeated: tools/memory-tree/tree_lib.py 2 · not counted: 0 child(ren) not Python
command · tools/govkit/govkit.py selfcheck · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/govkit/govkit.py epoch · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/govkit/govkit.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/drift-audit/drift_report.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/edge_grammar.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/edge_grammar.py --cardinality --registry · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/loop/loop_lib.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/process-monitor/leak_shapes.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/govkit/matrix.py · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/govkit/matrix.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runlog/runlog.py check-records · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/check-spec-tokens.py · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/check-spec-tokens.py --pass-spec · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/check-spec-tokens.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/measure_legs.py --bare-bash . · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/codebase-map/map_extractors.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/lexicon/lexicon.py · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/lexicon/lexicon.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/drift-audit/drift_signals.template.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
no command · tools/unattended/unattended.sh · touches 83 · net lines 337 · it is no Python file, so no command can prove a change to it
no command · tools/roles/handoff.py · touches 53 · net lines 527 · no leg of subject repo runs it and it has no --check
no command · skills/session-kickoff/manifest-check.sh · touches 42 · net lines 377 · it is no Python file, so no command can prove a change to it
no command · tools/hooks/scratch-guard.js · touches 41 · net lines 31 · it is no Python file, so no command can prove a change to it
no command · tools/roles/roles_lib.py · touches 39 · net lines 269 · no leg of subject repo runs it and it has no --check
no command · tools/policy/check_policy.py · touches 36 · net lines 158 · exit code 1
no command · tools/runtime/supervise.py · touches 30 · net lines 2637 · no leg of subject repo runs it and it has no --check
no command · tools/memory-tree/build_records.py · touches 27 · net lines 214 · exit code 2
no command · tools/playbook/gov_tag.py · touches 27 · net lines 54 · it ran past 300 s
no command · tools/playbook/tag_index.py · touches 21 · net lines 60 · no leg of subject repo runs it and it has no --check
no command · tools/run-gates/run-gates.sh · touches 20 · net lines 21 · it is no Python file, so no command can prove a change to it
no command · tools/loop/loop_transition.py · touches 19 · net lines 37 · no leg of subject repo runs it and it has no --check
no command · tools/memory-tree/check-memory-hygiene.sh · touches 19 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/runlog/extract.py · touches 19 · net lines 42 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/resume-tick.sh · touches 19 · net lines -252 · it is no Python file, so no command can prove a change to it
no command · tools/push-main.sh · touches 17 · net lines 217 · it is no Python file, so no command can prove a change to it
no command · tools/loop/placement.py · touches 16 · net lines 65 · no leg of subject repo runs it and it has no --check
no command · tools/playbook/adopt-playbook.sh · touches 16 · net lines 13 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/unattended-unit.js · touches 16 · net lines 156 · it is no Python file, so no command can prove a change to it
no command · tools/check-wiring.sh · touches 15 · net lines 356 · it is no Python file, so no command can prove a change to it
no command · tools/loop/position.py · touches 15 · net lines 69 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/lib-unattended.sh · touches 15 · net lines 506 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/unattended-build.js · touches 15 · net lines 453 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/unattended-build.template.js · touches 15 · net lines 453 · it is no Python file, so no command can prove a change to it
no command · tools/memory-tree/gov-claim.sh · touches 14 · net lines 29 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/tier2-review.js · touches 13 · net lines 1269 · it is no Python file, so no command can prove a change to it
no command · tools/memory-tree/record_find.py · touches 12 · net lines 58 · no leg of subject repo runs it and it has no --check
no command · tools/workflows/tier2-review.template.js · touches 12 · net lines 1269 · it is no Python file, so no command can prove a change to it
no command · tools/run-gates/post-merge.sh · touches 11 · net lines 25 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/act.py · touches 11 · net lines 674 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/commit_queue.py · touches 11 · net lines 359 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/check-unattended.sh · touches 11 · net lines -29 · it is no Python file, so no command can prove a change to it
no command · tools/hooks/format-guard.js · touches 10 · net lines -2 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/slots.py · touches 10 · net lines 859 · no leg of subject repo runs it and it has no --check
no command · .githooks/pre-commit · touches 9 · net lines 50 · it is no Python file, so no command can prove a change to it
no command · tools/hooks/leak-rows.js · touches 9 · net lines -1 · it is no Python file, so no command can prove a change to it
no command · tools/process-monitor/owner.py · touches 9 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/check-pass-order.sh · touches 9 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/loop/budget.py · touches 8 · net lines 254 · no leg of subject repo runs it and it has no --check
no command · tools/memory-tree/backlog.py · touches 8 · net lines 20 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/act_binding.py · touches 8 · net lines 903 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/conformance.py · touches 8 · net lines 838 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/intake.py · touches 8 · net lines 884 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/check-brief-recorded.sh · touches 8 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/spec-audit-optin.js · touches 8 · net lines 39 · it is no Python file, so no command can prove a change to it
no command · tools/runlog/memory_measure.py · touches 7 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/bindings.sh · touches 7 · net lines 1004 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/dispatch.js · touches 7 · net lines 435 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/launch.py · touches 7 · net lines 439 · no leg of subject repo runs it and it has no --check
no command · tools/govkit/steps/unattended_dissolve.py · touches 6 · net lines 563 · no leg of subject repo runs it and it has no --check
no command · tools/lib/gov-feed.sh · touches 6 · net lines 2 · it is no Python file, so no command can prove a change to it
no command · tools/loop/breakpoints.py · touches 6 · net lines 61 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/procmon-hook.js · touches 6 · net lines 16 · it is no Python file, so no command can prove a change to it
no command · tools/roles/spawn-guard.js · touches 6 · net lines 44 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/act-binding.js · touches 6 · net lines 221 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/admission.py · touches 6 · net lines 607 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/pick.py · touches 6 · net lines 449 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/workspace.py · touches 6 · net lines 832 · no leg of subject repo runs it and it has no --check
no command · .githooks/commit-msg · touches 5 · net lines 75 · it is no Python file, so no command can prove a change to it
no command · .githooks/pre-push · touches 5 · net lines 55 · it is no Python file, so no command can prove a change to it
no command · tools/lib/gov-ref.sh · touches 5 · net lines 16 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/beat.py · touches 5 · net lines 530 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/journal.py · touches 5 · net lines 562 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/ledgers.py · touches 5 · net lines 857 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/resume-tick.sh · touches 5 · net lines 1212 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/shape.py · touches 5 · net lines 752 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/adopt-unattended.sh · touches 5 · net lines -93 · it is no Python file, so no command can prove a change to it
no command · tools/lib/commit_trailers.py · touches 4 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/memory-tree/commit_trailers.py · touches 4 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/memory-tree/seen_red.py · touches 4 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/adopt-process-monitor.sh · touches 4 · net lines 6 · it is no Python file, so no command can prove a change to it
no command · tools/process-monitor/tether.py · touches 4 · net lines 3 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/discover.py · touches 4 · net lines 236 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/lease_store.py · touches 4 · net lines 310 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/owner_items.py · touches 4 · net lines 527 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/returns-block.js · touches 4 · net lines 53 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/returns.py · touches 4 · net lines 453 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/secret_scan.py · touches 4 · net lines 567 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/waits.py · touches 4 · net lines 524 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/commit_trailers.py · touches 4 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/workflows/orient-counterfactual.js · touches 4 · net lines 70 · it is no Python file, so no command can prove a change to it
no command · .githooks/pre-rebase · touches 3 · net lines 32 · it is no Python file, so no command can prove a change to it
no command · tools/branch-reconcile/branch_reconcile.py · touches 3 · net lines 22 · no leg of subject repo runs it and it has no --check
no command · tools/govkit/steps/gov_session.py · touches 3 · net lines 157 · no leg of subject repo runs it and it has no --check
no command · tools/govkit/steps/spawn_guard_pack.py · touches 3 · net lines 24 · no leg of subject repo runs it and it has no --check
no command · tools/policy/presets.py · touches 3 · net lines 43 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/scope.py · touches 3 · net lines 23 · no leg of subject repo runs it and it has no --check
no command · tools/runlog/model.py · touches 3 · net lines 15 · no leg of subject repo runs it and it has no --check
no command · tools/runlog/prose.py · touches 3 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/runlog/runlog_lib.py · touches 3 · net lines 11 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/breaker.py · touches 3 · net lines 350 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/facts.py · touches 3 · net lines 451 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/gate-guard.js · touches 3 · net lines 1306 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/mirror.py · touches 3 · net lines 813 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/preflight.py · touches 3 · net lines 729 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/ratify.py · touches 3 · net lines 541 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/spend.py · touches 3 · net lines 462 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/stall-recorder.js · touches 3 · net lines 191 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/step.py · touches 3 · net lines 331 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/stop-guard.js · touches 3 · net lines 480 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/trace.py · touches 3 · net lines 601 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/unit_holder.py · touches 3 · net lines 421 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/fix_keeps.py · touches 3 · net lines -5 · no leg of subject repo runs it and it has no --check
no command · tools/workflows/drift-audit-code.js · touches 3 · net lines 4 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-code.template.js · touches 3 · net lines 4 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-state.js · touches 3 · net lines 35 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-state.template.js · touches 3 · net lines 35 · it is no Python file, so no command can prove a change to it
no command · .githooks/prepare-commit-msg · touches 2 · net lines 65 · it is no Python file, so no command can prove a change to it
no command · tools/drift-audit/adopt-drift-audit.sh · touches 2 · net lines 1 · it is no Python file, so no command can prove a change to it
no command · tools/govkit/steps/node_salt.py · touches 2 · net lines 221 · no leg of subject repo runs it and it has no --check
no command · tools/lib/health-log.sh · touches 2 · net lines 8 · it is no Python file, so no command can prove a change to it
no command · tools/loop/loop_parents.py · touches 2 · net lines 13 · no leg of subject repo runs it and it has no --check
no command · tools/policy/policy-mirror.js · touches 2 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/process-monitor/reap.py · touches 2 · net lines 11 · no leg of subject repo runs it and it has no --check
no command · tools/roles/adopt-roles.sh · touches 2 · net lines 1 · it is no Python file, so no command can prove a change to it
no command · tools/runlog/adopt-runlog.sh · touches 2 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/driver.sh · touches 2 · net lines 245 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/lifecycle.py · touches 2 · net lines 680 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/locks.py · touches 2 · net lines 103 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/mail-notice.js · touches 2 · net lines 188 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/progress.py · touches 2 · net lines 392 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/purposes.py · touches 2 · net lines 187 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/pyrun.sh · touches 2 · net lines 211 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/run-lease.js · touches 2 · net lines 279 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/run.py · touches 2 · net lines 568 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/session-binding.sh · touches 2 · net lines 216 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/session_node.py · touches 2 · net lines 340 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/tickets.py · touches 2 · net lines 78 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/visual-capture.js · touches 2 · net lines 171 · it is no Python file, so no command can prove a change to it
no command · tools/branch-reconcile/adopt-branch-reconcile.sh · touches 1 · net lines 1 · it is no Python file, so no command can prove a change to it
no command · tools/check-install-prefix.sh · touches 1 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/govkit/steps/kickoff_card_into_binding.py · touches 1 · net lines 73 · no leg of subject repo runs it and it has no --check
no command · tools/hooks/render-message.js · touches 1 · net lines 80 · it is no Python file, so no command can prove a change to it
no command · tools/lexicon/adopt-lexicon.sh · touches 1 · net lines 1 · it is no Python file, so no command can prove a change to it
no command · tools/lib/health_log.py · touches 1 · net lines 11 · no leg of subject repo runs it and it has no --check
no command · tools/lib/node_home.py · touches 1 · net lines 47 · no leg of subject repo runs it and it has no --check
no command · tools/lib/resolve_bash.js · touches 1 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/lib/run_tree_kill.py · touches 1 · net lines 1 · no leg of subject repo runs it and it has no --check
no command · tools/loop/loop_witness.py · touches 1 · net lines -5 · no leg of subject repo runs it and it has no --check
no command · tools/loop/request.py · touches 1 · net lines 25 · no leg of subject repo runs it and it has no --check
no command · tools/memory-recall/adopt-memory-recall.sh · touches 1 · net lines 2 · it is no Python file, so no command can prove a change to it
no command · tools/memory-recall/recall_conf.py · touches 1 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/census.py · touches 1 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/wait.py · touches 1 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/adopt-runtime.sh · touches 1 · net lines 282 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/breaker-gate.js · touches 1 · net lines 52 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/map-reads.js · touches 1 · net lines 43 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/map_reads.py · touches 1 · net lines 256 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/mirror_standin.py · touches 1 · net lines 158 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/profile.py · touches 1 · net lines 468 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/redaction.py · touches 1 · net lines 168 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/visual_capture.py · touches 1 · net lines 370 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/wait_graph.py · touches 1 · net lines 325 · no leg of subject repo runs it and it has no --check
no command · tools/workflows/check-workflow-syntax.js · touches 1 · net lines 2 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/unit-harness-probe.js · touches 1 · net lines 38 · it is no Python file, so no command can prove a change to it
no command · tools/lexicon/canon.py · touches 0 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/classify.py · touches 0 · net lines 0 · no leg of subject repo runs it and it has no --check
not read · tools/memory-tree/gen_build_index.py --check · head · exit code 1
not read · tools/memory-tree/gov_record.py --check · head · the budget of 1800 s was spent
not read · tools/memory-tree/gov_record.py --check · base · the budget of 1800 s was spent
not read · tools/settings-merge.py --check · head · the budget of 1800 s was spent
not read · tools/settings-merge.py --check · base · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check-render --scope claims · head · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check-render --scope claims · base · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check-render --scope entry-files --aliases claude · head · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check-render --scope entry-files --aliases claude · base · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check-render · head · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check-render · base · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --reference --check · head · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --reference --check · base · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check · head · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check · base · the budget of 1800 s was spent
not read · tools/runlog/record.py --check · head · the budget of 1800 s was spent
not read · tools/runlog/record.py --check · base · the budget of 1800 s was spent
not read · tools/runtime/commit_keys.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/commit_keys.py --check · base · the file is not in the base
not read · tools/runtime/session_binding.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/session_binding.py --check · base · the file is not in the base
not read · tools/runtime/spike.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/spike.py --check · base · the file is not in the base
not read · tools/govkit/upgrade_steps.py frozen · head · the budget of 1800 s was spent
not read · tools/govkit/upgrade_steps.py frozen · base · the budget of 1800 s was spent
not read · tools/govkit/upgrade_steps.py --check · head · the budget of 1800 s was spent
not read · tools/govkit/upgrade_steps.py --check · base · the budget of 1800 s was spent
not read · tools/runtime/bindings.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/bindings.py --check · base · the file is not in the base
not read · tools/run-gates/leg_factory.py --conform · head · the budget of 1800 s was spent
not read · tools/run-gates/leg_factory.py --conform · base · the budget of 1800 s was spent
not read · tools/run-gates/leg_factory.py --check · head · the budget of 1800 s was spent
not read · tools/run-gates/leg_factory.py --check · base · the budget of 1800 s was spent
not read · tools/runtime/cadence.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/cadence.py --check · base · the file is not in the base
not read · tools/runtime/inflight.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/inflight.py --check · base · the file is not in the base
not read · tools/runtime/hosts.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/hosts.py --check · base · the file is not in the base
not read · tools/runtime/next.py --check-commands · head · the budget of 1800 s was spent
not read · tools/runtime/next.py --check-commands · base · the file is not in the base
not read · tools/runtime/next.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/next.py --check · base · the file is not in the base
not read · tools/runtime/grants.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/grants.py --check · base · the file is not in the base
not read · tools/policy/policy.py --check · head · the budget of 1800 s was spent
not read · tools/policy/policy.py --check · base · the budget of 1800 s was spent
not read · tools/memory-tree/design_lib.py --check · head · the budget of 1800 s was spent
not read · tools/memory-tree/design_lib.py --check · base · the budget of 1800 s was spent
not read · tools/runtime/harness.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/harness.py --check · base · the file is not in the base
not read · tools/run-gates/py_reads.py · head · the budget of 1800 s was spent
not read · tools/run-gates/py_reads.py · base · the budget of 1800 s was spent
not read · tools/drift-audit/drift_signals.py --check · head · the budget of 1800 s was spent
not read · tools/drift-audit/drift_signals.py --check · base · the budget of 1800 s was spent
not read · tools/memory-tree/shape_run.py --check · head · the budget of 1800 s was spent
not read · tools/memory-tree/shape_run.py --check · base · the budget of 1800 s was spent
not read · tools/runtime/points.py check · head · the budget of 1800 s was spent
not read · tools/runtime/points.py check · base · the file is not in the base
not read · tools/govkit/govkit.py selfcheck · head · the budget of 1800 s was spent
not read · tools/govkit/govkit.py selfcheck · base · the budget of 1800 s was spent
not read · tools/govkit/govkit.py epoch · head · the budget of 1800 s was spent
not read · tools/govkit/govkit.py epoch · base · the budget of 1800 s was spent
not read · tools/govkit/govkit.py --check · head · the budget of 1800 s was spent
not read · tools/govkit/govkit.py --check · base · the budget of 1800 s was spent
not read · tools/drift-audit/drift_report.py --check · head · the budget of 1800 s was spent
not read · tools/drift-audit/drift_report.py --check · base · the budget of 1800 s was spent
not read · tools/playbook/edge_grammar.py --check · head · the budget of 1800 s was spent
not read · tools/playbook/edge_grammar.py --check · base · the budget of 1800 s was spent
not read · tools/playbook/edge_grammar.py --cardinality --registry · head · the budget of 1800 s was spent
not read · tools/playbook/edge_grammar.py --cardinality --registry · base · the budget of 1800 s was spent
not read · tools/loop/loop_lib.py --check · head · the budget of 1800 s was spent
not read · tools/loop/loop_lib.py --check · base · the budget of 1800 s was spent
not read · tools/process-monitor/leak_shapes.py --check · head · the budget of 1800 s was spent
not read · tools/process-monitor/leak_shapes.py --check · base · the budget of 1800 s was spent
not read · tools/govkit/matrix.py · head · the budget of 1800 s was spent
not read · tools/govkit/matrix.py · base · the budget of 1800 s was spent
not read · tools/govkit/matrix.py --check · head · the budget of 1800 s was spent
not read · tools/govkit/matrix.py --check · base · the budget of 1800 s was spent
not read · tools/runlog/runlog.py check-records · head · the budget of 1800 s was spent
not read · tools/runlog/runlog.py check-records · base · the budget of 1800 s was spent
not read · tools/check-spec-tokens.py · head · the budget of 1800 s was spent
not read · tools/check-spec-tokens.py · base · the budget of 1800 s was spent
not read · tools/check-spec-tokens.py --pass-spec · head · the budget of 1800 s was spent
not read · tools/check-spec-tokens.py --pass-spec · base · the budget of 1800 s was spent
not read · tools/check-spec-tokens.py --check · head · the budget of 1800 s was spent
not read · tools/check-spec-tokens.py --check · base · the budget of 1800 s was spent
not read · tools/run-gates/measure_legs.py --bare-bash . · head · the budget of 1800 s was spent
not read · tools/run-gates/measure_legs.py --bare-bash . · base · the budget of 1800 s was spent
not read · tools/codebase-map/map_extractors.py --check · head · the budget of 1800 s was spent
not read · tools/codebase-map/map_extractors.py --check · base · the budget of 1800 s was spent
not read · tools/lexicon/lexicon.py · head · the budget of 1800 s was spent
not read · tools/lexicon/lexicon.py · base · the budget of 1800 s was spent
not read · tools/lexicon/lexicon.py --check · head · the budget of 1800 s was spent
not read · tools/lexicon/lexicon.py --check · base · the budget of 1800 s was spent
not read · tools/drift-audit/drift_signals.template.py --check · head · the budget of 1800 s was spent
not read · tools/drift-audit/drift_signals.template.py --check · base · the budget of 1800 s was spent
the budget of 1800 s was reached: a file it left unread is ranked without its counts
~~~
