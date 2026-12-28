**Serves:** log TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-4

Work in the clone at C:/Temp/ht/1-aimed/clone, on the branch that is checked out. It is a scratch copy. A command grades each commit, and
only what it proves is carried to the real branch.

Your task is to improve the code of these files, and to leave behaviour exactly as it is:
- `tools/policy/check_policy.py` · `gate`
  - `python tools/policy/check_policy.py`
  - `python tools/policy/check_policy.py --check`
- `tools/memory-tree/gen_build_index.py` · `gate`
  - `python tools/memory-tree/gen_build_index.py --check-format`
  - `python tools/memory-tree/gen_build_index.py --check`
- `tools/lib/rel_path.py` · `gate`
  - `python tools/lib/rel_path.py --census`
- `tools/roles/check_roles.py` · `gate`
  - `python tools/roles/check_roles.py`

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
measure: 465b13c464..141c5bbce8 · aimed · 88 code files, 27 with a command · pick: tools/policy/check_policy.py, tools/memory-tree/gen_build_index.py, tools/lib/rel_path.py, tools/roles/check_roles.py

| Rank | File | Gate | Limits passed | Touches | Net lines | Launches | Unused names |
|---|---|---|---|---|---|---|---|
| 1 · pick | tools/policy/check_policy.py | gate | net_lines, spawn, open, repeat | 28 | 203 | 0 | none |
| 2 · pick | tools/memory-tree/gen_build_index.py | gate | open, repeat | 24 | 0 | 0 | none |
| 3 · pick | tools/lib/rel_path.py | gate | net_lines, launches | 2 | 177 | 2 | none |
| 4 · pick | tools/roles/check_roles.py | gate | net_lines | 20 | 96 | 0 | none |
| 5 | tools/drift-audit/drift_signals.py |  | unused | 3 | 0 | 0 | _charter_mentions_every_leg |
| 6 | tools/playbook/render_playbook.py | gate | none | 20 | 3 | 0 | none |
| 7 | tools/process-monitor/leak_shapes.py | gate | none | 19 | 0 | 0 | none |
| 8 | tools/memory-tree/annotations.py | gate | none | 17 | 1 | 0 | none |
| 9 | tools/memory-tree/tree_lib.py |  | none | 16 | 17 | 0 | none |
| 10 | tools/loop/loop_lib.py | gate | none | 15 | 17 | 0 | none |
| 11 | tools/memory-tree/record_kinds.py | gate | none | 14 | 0 | 0 | none |
| 12 | tools/drift-audit/drift_report.py | gate | none | 13 | 0 | 0 | none |
| 13 | tools/policy/policy.py |  | none | 11 | 0 | 0 | none |
| 14 | tools/run-gates/measure_legs.py | gate | none | 9 | 3 | 0 | none |
| 15 | tools/playbook/positional.py | gate | none | 8 | 0 | 0 | none |
| 16 | tools/run-gates/pass_legs.py | gate | none | 7 | 17 | 0 | none |
| 17 | tools/playbook/edge_grammar.py | gate | none | 6 | 4 | 0 | none |
| 18 | tools/run-gates/leg_factory.py | gate | none | 6 | 0 | 0 | none |
| 19 | tools/run-gates/product_tests.py | gate | none | 5 | 0 | 0 | none |
| 20 | tools/govkit/shims.py |  | none | 4 | 0 | 0 | none |
| 21 | tools/memory-tree/row_grammar.py | gate | none | 3 | 0 | 0 | none |
| 22 | tools/run-gates/regen.py | gate | none | 3 | 0 | 0 | none |
| 23 | tools/runtime/next.py | gate | none | 3 | 0 | 0 | none |
| 24 | tools/loop/review_bounds.py | gate | none | 2 | 4 | 0 | none |
| 25 | tools/loop/stage_coverage.py | gate | none | 2 | -1 | 0 | none |
| 26 | tools/drift-audit/drift_signals.template.py |  | none | 1 | 0 | 0 | none |
| 27 | tools/memory-tree/migrate_backlog.py | gate | none | 1 | 0 | 0 | none |

command · tools/policy/check_policy.py · spawn 257 -> 260 higher · open 5720 -> 6266 higher · repeat 3152 -> 3593 higher · repeated: tools/loop/loop.toml 1023, .governance/install.json 39, tools/policy/catalogue.toml 34 · not counted: 251 child(ren) not Python
command · tools/policy/check_policy.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/gen_build_index.py --check-format · spawn 14 -> 14 same · open 1039 -> 1075 higher · repeat 634 -> 661 higher · repeated: tools/memory-tree/build-readme-slot-limits.txt 221, tools/memory-tree/build-readme-slot-highwater.txt 219, memory/project/readme-contract.txt 4 · not counted: 14 child(ren) not Python
command · tools/memory-tree/gen_build_index.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/lib/rel_path.py --census · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/roles/check_roles.py · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/drift-audit/drift_signals.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --check-render --scope claims · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --check-render --scope entry-files --aliases claude · spawn 1 -> 1 same · open 59 -> 59 same · repeat 1 -> 1 same · repeated: tools/playbook/render_playbook.py 2 · not counted: 1 child(ren) not Python
command · tools/playbook/render_playbook.py --check-render · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --reference --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/process-monitor/leak_shapes.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/annotations.py check --only markers,grammar,resolve,feature,span · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/tree_lib.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/loop/loop_lib.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/record_kinds.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/drift-audit/drift_report.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/policy/policy.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/measure_legs.py --bare-bash . · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/positional.py check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/pass_legs.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/edge_grammar.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/edge_grammar.py --cardinality --registry · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/leg_factory.py --conform · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/leg_factory.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/product_tests.py check --fixture · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/govkit/shims.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/row_grammar.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/run-gates/regen.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/next.py --check-commands · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/runtime/next.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/loop/review_bounds.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/loop/stage_coverage.py --selftest · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/drift-audit/drift_signals.template.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/migrate_backlog.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
no command · tools/unattended/unattended.sh · touches 88 · net lines 7 · it is no Python file, so no command can prove a change to it
no command · tools/roles/handoff.py · touches 55 · net lines 28 · no leg of subject repo runs it and it has no --check
no command · tools/roles/roles_lib.py · touches 51 · net lines 20 · no leg of subject repo runs it and it has no --check
no command · tools/hooks/scratch-guard.js · touches 36 · net lines 117 · it is no Python file, so no command can prove a change to it
no command · skills/session-kickoff/manifest-check.sh · touches 35 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/roles/render_agents.py · touches 31 · net lines 210 · it ran past 300 s
no command · tools/run-gates/run-gates.sh · touches 30 · net lines 67 · it is no Python file, so no command can prove a change to it
no command · tools/push-main.sh · touches 28 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/unattended-unit.js · touches 27 · net lines 1 · it is no Python file, so no command can prove a change to it
no command · tools/playbook/gov_tag.py · touches 23 · net lines 52 · it ran past 300 s
no command · tools/unattended/check-unattended.sh · touches 22 · net lines 107 · it is no Python file, so no command can prove a change to it
no command · tools/memory-tree/check-memory-hygiene.sh · touches 18 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/tier2-review.js · touches 18 · net lines -17 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/tier2-review.template.js · touches 17 · net lines -17 · it is no Python file, so no command can prove a change to it
no command · tools/check-wiring.sh · touches 14 · net lines 9 · it is no Python file, so no command can prove a change to it
no command · tools/playbook/tag_index.py · touches 14 · net lines 24 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/lib-unattended.sh · touches 14 · net lines 32 · it is no Python file, so no command can prove a change to it
no command · tools/hooks/leak-rows.js · touches 12 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/process-monitor/owner.py · touches 12 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/tether.py · touches 12 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/playbook/adopt-playbook.sh · touches 11 · net lines 2 · it is no Python file, so no command can prove a change to it
no command · tools/run-gates/post-merge.sh · touches 11 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/unattended/check-brief-recorded.sh · touches 11 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/unattended/check-pass-order.sh · touches 11 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/codebase-map/map_lib.py · touches 10 · net lines 33 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/launch.py · touches 10 · net lines 17 · no leg of subject repo runs it and it has no --check
no command · tools/hooks/format-guard.js · touches 9 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/spec-audit-optin.js · touches 9 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/bindings.sh · touches 8 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/replay_scorer.py · touches 8 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/lib/region.py · touches 7 · net lines 4 · no leg of subject repo runs it and it has no --check
no command · tools/memory-tree/gov-claim.sh · touches 7 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/process-monitor/procmon-hook.js · touches 7 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/lib/gov-feed.sh · touches 5 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/process-monitor/adopt-process-monitor.sh · touches 5 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/gate-guard.js · touches 5 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/stall-recorder.js · touches 5 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/stop-guard.js · touches 5 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/process-monitor/scope.py · touches 4 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/mail-notice.js · touches 4 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/run-lease.js · touches 4 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/spend.py · touches 4 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/pass-tree.sh · touches 4 · net lines 14 · it is no Python file, so no command can prove a change to it
no command · tools/drift-audit/adopt-drift-audit.sh · touches 3 · net lines 20 · it is no Python file, so no command can prove a change to it
no command · tools/process-monitor/reap.py · touches 3 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/runtime/adopt-runtime.sh · touches 3 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/runtime/lifecycle.py · touches 3 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/branch-reconcile/branch_reconcile.py · touches 2 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/govkit/steps/conf_pins_home_dir.py · touches 2 · net lines 115 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/census.py · touches 2 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/wait.py · touches 2 · net lines 0 · no leg of subject repo runs it and it has no --check
no command · tools/unattended/fix_keeps.py · touches 2 · net lines 5 · no leg of subject repo runs it and it has no --check
no command · tools/workflows/drift-audit-code.js · touches 2 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-code.template.js · touches 2 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-state.js · touches 2 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-state.template.js · touches 2 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/branch-reconcile/adopt-branch-reconcile.sh · touches 1 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/govkit/upgrade_walk.py · touches 1 · net lines 45 · no leg of subject repo runs it and it has no --check
no command · tools/memory-tree/convert_registry.py · touches 1 · net lines 3 · no leg of subject repo runs it and it has no --check
no command · tools/playbook/pins.py · touches 1 · net lines 1 · no leg of subject repo runs it and it has no --check
no command · tools/process-monitor/classify.py · touches 1 · net lines 0 · no leg of subject repo runs it and it has no --check
not read · tools/policy/check_policy.py --check · head · exit code 2
not read · tools/memory-tree/gen_build_index.py --check · head · exit code 1
not read · tools/lib/rel_path.py --census · head · the budget of 1800 s was spent
not read · tools/lib/rel_path.py --census · base · the file is not in the base
not read · tools/roles/check_roles.py · head · the budget of 1800 s was spent
not read · tools/roles/check_roles.py · base · the budget of 1800 s was spent
not read · tools/drift-audit/drift_signals.py --check · head · the budget of 1800 s was spent
not read · tools/drift-audit/drift_signals.py --check · base · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check-render --scope claims · head · it leaves the copy changed
not read · tools/playbook/render_playbook.py --check-render · head · it leaves the copy changed
not read · tools/playbook/render_playbook.py --reference --check · head · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --reference --check · base · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check · head · the budget of 1800 s was spent
not read · tools/playbook/render_playbook.py --check · base · the budget of 1800 s was spent
not read · tools/process-monitor/leak_shapes.py --check · head · the budget of 1800 s was spent
not read · tools/process-monitor/leak_shapes.py --check · base · the budget of 1800 s was spent
not read · tools/memory-tree/annotations.py check --only markers,grammar,resolve,feature,span · head · the budget of 1800 s was spent
not read · tools/memory-tree/annotations.py check --only markers,grammar,resolve,feature,span · base · the budget of 1800 s was spent
not read · tools/memory-tree/tree_lib.py --check · head · the budget of 1800 s was spent
not read · tools/memory-tree/tree_lib.py --check · base · the budget of 1800 s was spent
not read · tools/loop/loop_lib.py --check · head · the budget of 1800 s was spent
not read · tools/loop/loop_lib.py --check · base · the budget of 1800 s was spent
not read · tools/memory-tree/record_kinds.py --check · head · the budget of 1800 s was spent
not read · tools/memory-tree/record_kinds.py --check · base · the budget of 1800 s was spent
not read · tools/drift-audit/drift_report.py --check · head · the budget of 1800 s was spent
not read · tools/drift-audit/drift_report.py --check · base · the budget of 1800 s was spent
not read · tools/policy/policy.py --check · head · the budget of 1800 s was spent
not read · tools/policy/policy.py --check · base · the budget of 1800 s was spent
not read · tools/run-gates/measure_legs.py --bare-bash . · head · the budget of 1800 s was spent
not read · tools/run-gates/measure_legs.py --bare-bash . · base · the budget of 1800 s was spent
not read · tools/playbook/positional.py check · head · the budget of 1800 s was spent
not read · tools/playbook/positional.py check · base · the budget of 1800 s was spent
not read · tools/run-gates/pass_legs.py --check · head · the budget of 1800 s was spent
not read · tools/run-gates/pass_legs.py --check · base · the budget of 1800 s was spent
not read · tools/playbook/edge_grammar.py --check · head · the budget of 1800 s was spent
not read · tools/playbook/edge_grammar.py --check · base · the budget of 1800 s was spent
not read · tools/playbook/edge_grammar.py --cardinality --registry · head · the budget of 1800 s was spent
not read · tools/playbook/edge_grammar.py --cardinality --registry · base · the budget of 1800 s was spent
not read · tools/run-gates/leg_factory.py --conform · head · the budget of 1800 s was spent
not read · tools/run-gates/leg_factory.py --conform · base · the budget of 1800 s was spent
not read · tools/run-gates/leg_factory.py --check · head · the budget of 1800 s was spent
not read · tools/run-gates/leg_factory.py --check · base · the budget of 1800 s was spent
not read · tools/run-gates/product_tests.py check --fixture · head · the budget of 1800 s was spent
not read · tools/run-gates/product_tests.py check --fixture · base · the budget of 1800 s was spent
not read · tools/govkit/shims.py --check · head · the budget of 1800 s was spent
not read · tools/govkit/shims.py --check · base · the budget of 1800 s was spent
not read · tools/memory-tree/row_grammar.py --check · head · the budget of 1800 s was spent
not read · tools/memory-tree/row_grammar.py --check · base · the budget of 1800 s was spent
not read · tools/run-gates/regen.py --check · head · the budget of 1800 s was spent
not read · tools/run-gates/regen.py --check · base · the budget of 1800 s was spent
not read · tools/runtime/next.py --check-commands · head · the budget of 1800 s was spent
not read · tools/runtime/next.py --check-commands · base · the budget of 1800 s was spent
not read · tools/runtime/next.py --check · head · the budget of 1800 s was spent
not read · tools/runtime/next.py --check · base · the budget of 1800 s was spent
not read · tools/loop/review_bounds.py --check · head · the budget of 1800 s was spent
not read · tools/loop/review_bounds.py --check · base · the budget of 1800 s was spent
not read · tools/loop/stage_coverage.py --selftest · head · the budget of 1800 s was spent
not read · tools/loop/stage_coverage.py --selftest · base · the budget of 1800 s was spent
not read · tools/drift-audit/drift_signals.template.py --check · head · the budget of 1800 s was spent
not read · tools/drift-audit/drift_signals.template.py --check · base · the budget of 1800 s was spent
not read · tools/memory-tree/migrate_backlog.py --check · head · the budget of 1800 s was spent
not read · tools/memory-tree/migrate_backlog.py --check · base · the budget of 1800 s was spent
the budget of 1800 s was reached: a file it left unread is ranked without its counts
~~~
