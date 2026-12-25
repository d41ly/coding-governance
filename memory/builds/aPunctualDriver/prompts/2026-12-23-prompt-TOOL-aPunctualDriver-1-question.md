# Question — the wake's claim and main's changes on a resume

**Serves:** research TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-3
**Caused-by:** TOOL-aPunctualDriver-1

Read items 1 and 3 of `memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md`, and rows 5 and 46 of
`memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md`.
Both items are in `tools/unattended/unattended.sh`. Answer from the code, each claim with its function name and line.

A. The wake's claim.
1. Every condition that makes `--wake` answer FULL and not HEALTHY, in the order asked, and what each reads and costs.
2. How "the claim falls due" is decided, what `--beat` writes, to which ref, with which refusals, and who may call it.
3. What a full resume does for the claim that `--beat` does not, so that nothing is lost when a wake renews it.
4. The smallest change that makes a tick whose claim alone is due renew it and answer HEALTHY. Say what happens on a failed
   push, on a claim another session holds, with `RUN_CLAIMS` off, and on a stalled run, which must still read FULL.
5. Who reads the output of `--wake`: the Skill, the verbs guide, the protocol, `resume-tick.sh`, `tools/runtime/`, `tools/hooks/`.

B. What main changed under the build's own folder.
1. What a full resume prints and does today, whether it fetches, and which ref names the default branch.
2. The smallest way to name every path under `memory/builds/<slug>/` that main changed and the run's branch does not hold, with
   the subject and date of its commit. A landed copy of the run's own commits must not appear. Say what the run does with it.
3. Whether a script can bring those changes in, or the run only reads them, and which rule in the guides decides that.

Test each candidate in a scratch repository under `%TEMP%` with a short path, with a bare remote. Read no live run.
