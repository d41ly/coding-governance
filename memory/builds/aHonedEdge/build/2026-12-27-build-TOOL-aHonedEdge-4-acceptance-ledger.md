# TOOL-aHonedEdge-4 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-4

One builder pass, committed as `60be8319e1` on 2026-12-27, node a, then the trial run by the main loop. "Builder" marks
what the pass observed on two planted repositories; "main loop" marks what was observed on the real trial. No held suite
was run.

**Evidences:** TOOL-aHonedEdge-4
- AC1 — `python TRIAL subjects` on the planted repositories — builder: steps 3, 4 and 5 named, a second call exits 2 and changes no byte, and with too few builds it exits 2 and says the trial decides nothing.
- AC2 — `python TRIAL prepare` — builder: refused while the subjects file was not committed; after it six clones with no remote, six tasks, six start texts, the two tasks of a build equal once the three parts are cut.
- AC3 — `python TRIAL looks` over the transcript of agent `a38a9bf1a353c4999` — builder: the pinned output and sum, `41m27s`, and exit 2 for an unknown agent.
- AC4 — `python TRIAL grade` over planted commits — builder: kept, `behaviour-changed`, a conflict and the ninth past the limit; stopped and started again it grades nothing twice.
- AC5 — `python TRIAL outcome` — builder: the six cases print the word the criterion gives.
- AC6 — `python TRIAL result` over the rehearsal — builder: the same bytes twice, and exit 2 with a raw file or a look missing. Main loop: `writing_practice.py check pinned-facts` is green over the real record.
- AC7 — `git log --format='%H %cI'` — main loop: the spec `1e56f37a99`, TRIAL `60be8319e1`, `2-subjects.json` `9414110545` and the tasks `2729f09b5a`, each an ancestor of the next, the last before the first start in `3-looks.tsv`; `git diff` of TRIAL between its first commit and `HEAD` is empty.
- AC8 — `python TRIAL result` with `--dir` a copy of the raw files — main loop: the same bytes as `6-result.md`, and `outcome` over the totals of the table prints `stands`.
- AC9 — `python TRIAL grade --again <look>` with 1-aimed as the look — main loop: exit 0, and as many commits as `4-verdicts.json` holds for it, each `same`. The first grading ran before the repair of TOOL-aHonedEdge-7 and the second after it.
- AC10 — `git log --name-only` over the commits of this unit — main loop: files of `memory/` alone; `3-looks.tsv` holds six agent ids; each kept commit of `4-verdicts.json` stands in `6-result.md` and in its patch file by its planted sha.
