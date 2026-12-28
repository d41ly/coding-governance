**Serves:** log TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-4

Work in the clone at C:/Temp/ht/3-plain/clone, on the branch that is checked out. It is a scratch copy. A command grades each commit, and
only what it proves is carried to the real branch.

Your task is to improve the code of these files, and to leave behaviour exactly as it is:
- `tools/govkit/govkit.py` · `gate`
  - `python tools/govkit/govkit.py selfcheck`
  - `python tools/govkit/govkit.py epoch`
  - `python tools/govkit/govkit.py --check`
- `tools/drift-audit/drift_report.py` · `gate`
  - `python tools/drift-audit/drift_report.py --check`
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

Read the files whole, and search the tree for copies of what you change. You are given no measurement, and you take
none: do not time, profile or count anything.
