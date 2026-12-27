**Serves:** log TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-4

Work in the clone at C:/Temp/ht/3-aimed/clone, on the branch that is checked out. It is a scratch copy. A command grades each commit, and
only what it proves is carried to the real branch.

Your task is to improve the code of these files, and to leave behaviour exactly as it is:
- `tools/govkit/govkit.py` · `gate`
  - `python tools/govkit/govkit.py selfcheck`
  - `python tools/govkit/govkit.py epoch`
  - `python tools/govkit/govkit.py --check`
- `tools/lexicon/lexicon.py` · `gate`
  - `python tools/lexicon/lexicon.py`
  - `python tools/lexicon/lexicon.py --check`
- `tools/memory-tree/ratchet.py` · `gate`
  - `python tools/memory-tree/ratchet.py keys-not-scalar`
  - `python tools/memory-tree/ratchet.py never-gains`
  - `python tools/memory-tree/ratchet.py both-ways`
  - `python tools/memory-tree/ratchet.py unarmed`
  - `python tools/memory-tree/ratchet.py populated`
  - `python tools/memory-tree/ratchet.py seed-laundering`
  - `python tools/memory-tree/ratchet.py rename`
  - `python tools/memory-tree/ratchet.py key-shape`
- `tools/playbook/render_playbook.py` · `gate`
  - `python tools/playbook/render_playbook.py --check-render --scope claims`
  - `python tools/playbook/render_playbook.py --check-render --scope entry-files --aliases claude`
  - `python tools/playbook/render_playbook.py --check-render`
  - `python tools/playbook/render_playbook.py --reference --check`
  - `python tools/playbook/render_playbook.py --check`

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
measure: 4ee3c01131..1553d3c550 · aimed · 21 code files, 6 with a command · pick: tools/govkit/govkit.py, tools/lexicon/lexicon.py, tools/memory-tree/ratchet.py, tools/playbook/render_playbook.py

| Rank | File | Gate | Limits passed | Touches | Net lines | Launches | Unused names |
|---|---|---|---|---|---|---|---|
| 1 · pick | tools/govkit/govkit.py | gate | open, repeat | 19 | 1 | 0 | none |
| 2 · pick | tools/lexicon/lexicon.py | gate | net_lines, launches | 3 | 136 | 2 | none |
| 3 · pick | tools/memory-tree/ratchet.py | gate | net_lines | 15 | 216 | 0 | none |
| 4 · pick | tools/playbook/render_playbook.py | gate | open | 14 | 0 | 0 | none |
| 5 | tools/drift-audit/drift_signals.py |  | unused | 3 | 0 | 0 | _charter_mentions_every_leg |
| 6 | tools/drift-audit/drift_signals.template.py |  | none | 0 | 0 | 0 | none |

command · tools/govkit/govkit.py selfcheck · spawn 214 -> 214 same · open 4486 -> 4487 higher · repeat 2972 -> 2973 higher · repeated: .governance/install.json 13, tools/process-monitor/adopt-process-monitor.sh 12, tools/drift-audit/adopt-drift-audit.sh 11 · not counted: 206 child(ren) not Python
command · tools/govkit/govkit.py epoch · spawn 71 -> 71 same · open 231 -> 231 same · repeat 1 -> 1 same · repeated: tools/govkit/govkit.py 2 · not counted: 71 child(ren) not Python
command · tools/govkit/govkit.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/lexicon/lexicon.py · spawn 3 -> 3 same · open 1267 -> 1267 same · repeat 602 -> 602 same · repeated: tools/lexicon/lexicon.py 5, tools/lexicon/canon.py 4, tools/lexicon/extract_code.py 4 · not counted: 3 child(ren) not Python
command · tools/lexicon/lexicon.py --check · spawn 3 -> 3 same · open 1267 -> 1267 same · repeat 602 -> 602 same · repeated: tools/lexicon/lexicon.py 5, tools/lexicon/canon.py 4, tools/lexicon/extract_code.py 4 · not counted: 3 child(ren) not Python
command · tools/memory-tree/ratchet.py keys-not-scalar · spawn 3 -> 3 same · open 107 -> 107 same · repeat 2 -> 2 same · repeated: memory/project/conf-scalar-pins.txt 2, tools/memory-tree/ratchet.py 2 · not counted: 3 child(ren) not Python
command · tools/memory-tree/ratchet.py never-gains · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/ratchet.py both-ways · spawn 9 -> 9 same · open 430 -> 430 same · repeat 86 -> 86 same · repeated: .governance/install.json 4, tools/govkit/registry.toml 4, tools/memory-tree/ratchet.py 4 · not counted: 6 child(ren) not Python
command · tools/memory-tree/ratchet.py unarmed · spawn 2 -> 2 same · open 157 -> 157 same · repeat 5 -> 5 same · repeated: memory/map/affordance-exempt.txt 2, memory/project/id-orphan-waiver.txt 2, memory/project/location-probe-waivers.txt 2 · not counted: 2 child(ren) not Python
command · tools/memory-tree/ratchet.py populated · spawn 2 -> 2 same · open 200 -> 200 same · repeat 50 -> 50 same · repeated: memory/map/baseline.txt 2, memory/project/annotation-resolve-legacy.txt 2, memory/project/brief-recorded-waiver.txt 2 · not counted: 2 child(ren) not Python
command · tools/memory-tree/ratchet.py seed-laundering · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/ratchet.py rename · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/memory-tree/ratchet.py key-shape · spawn 2 -> 2 same · open 206 -> 206 same · repeat 54 -> 54 same · repeated: memory/map/affordance-exempt.txt 2, memory/map/baseline.txt 2, memory/project/annotation-resolve-legacy.txt 2 · not counted: 2 child(ren) not Python
command · tools/playbook/render_playbook.py --check-render --scope claims · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --check-render --scope entry-files --aliases claude · spawn 1 -> 1 same · open 59 -> 59 same · repeat 1 -> 1 same · repeated: tools/playbook/render_playbook.py 2 · not counted: 1 child(ren) not Python
command · tools/playbook/render_playbook.py --check-render · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/playbook/render_playbook.py --reference --check · spawn 56 -> 56 same · open 670 -> 671 higher · repeat 259 -> 259 same · repeated: .governance/install.json 54, tools/playbook/kit.toml 10, tools/roles/kit.toml 10 · not counted: 55 child(ren) not Python
command · tools/playbook/render_playbook.py --check · spawn not read -> not read · open not read -> not read · repeat not read -> not read · repeated: not read · not counted: not read child(ren) not Python
command · tools/drift-audit/drift_signals.py --check · spawn 0 -> 0 same · open 22 -> 22 same · repeat 1 -> 1 same · repeated: tools/drift-audit/drift_signals.py 2 · not counted: 0 child(ren) not Python
command · tools/drift-audit/drift_signals.template.py --check · spawn 0 -> 0 same · open 22 -> 22 same · repeat 1 -> 1 same · repeated: tools/drift-audit/drift_signals.template.py 2 · not counted: 0 child(ren) not Python
no command · tools/memory-tree/check-memory-hygiene.sh · touches 20 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/drift-audit/drift_report.py · touches 17 · net lines 51 · exit code 2
no command · tools/memory-tree/deviation_join.py · touches 13 · net lines 408 · no leg of subject repo runs it and it has no --check
no command · tools/workflows/replay_scorer.py · touches 13 · net lines 18 · no leg of subject repo runs it and it has no --check
no command · tools/memory-tree/routed_commits.py · touches 12 · net lines 246 · it ran past 300 s
no command · .githooks/pre-commit · touches 6 · net lines 76 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/tier2-review.js · touches 6 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/tier2-review.template.js · touches 5 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · .githooks/commit-msg · touches 1 · net lines 31 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-code.js · touches 1 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-code.template.js · touches 1 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-state.js · touches 1 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/workflows/drift-audit-state.template.js · touches 1 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/drift-audit/adopt-drift-audit.sh · touches 0 · net lines 0 · it is no Python file, so no command can prove a change to it
no command · tools/lexicon/canon.py · touches 0 · net lines 0 · no leg of subject repo runs it and it has no --check
not read · tools/govkit/govkit.py --check · head · exit code 2
not read · tools/memory-tree/ratchet.py never-gains · head · exit code 1
not read · tools/memory-tree/ratchet.py seed-laundering · head · exit code 1
not read · tools/memory-tree/ratchet.py rename · head · exit code 1
not read · tools/playbook/render_playbook.py --check-render --scope claims · head · it leaves the copy changed
not read · tools/playbook/render_playbook.py --check-render · head · it leaves the copy changed
not read · tools/playbook/render_playbook.py --check · head · exit code 2
~~~
