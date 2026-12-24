# Question — owner-only policy keys, and a run that settles on its product merge

**Serves:** research TOOL-aPunctualDriver-4 TOOL-aPunctualDriver-5
**Caused-by:** TOOL-aPunctualDriver-4

Read items 4 and 5 of `memory/builds/aPunctualDriver/prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md`, and row 40 of
`memory/builds/aCountedHours/build/2026-12-22-build-TOOL-aCountedHours-25-research-where-the-hours-went.md`.
The case is the landing of dLinkedLibrary in December 2026: its product was on main and two policy values only the owner may write kept
the bar red for 24.3 hours. Answer from the code and from that build's committed records, each claim with its function name and line.

A. What happened. Which two keys, which check turned the bar red and with what words, which verb would not settle the run, and which commit
   ended it. Name the unit that added each key and what its pass could have seen.
B. The owner-only guard. How `tools/policy/` decides that a key or a file is the owner's alone, what an agent may write, and what a new key
   in the catalogue owes in `.governance/policy.toml` or elsewhere before the bar is green.
C. Grading at the unit. The cheapest place that can tell a pass, at its commit or in its pass legs, that it added a key whose value only the
   owner can write. Compare at least two places. Which leg of the bar grades it today, and is it among the fast legs?
D. The list before the run. What `--preflight` or `--plan` could read to list every owner-only write the specs of a build will need, and
   whether a spec states it today. A new header field is the last resort.
E. Settling. The phases and the witness by which a run becomes LANDED, what `--settle` or its equivalent asks, and which of its conditions an
   owed owner value blocks. The smallest change with which the product merge settles the run and the owed value is carried as an open ask
   that names the key, the file and the command the owner runs.
F. The line that must hold. Show that no candidate lets an agent write the value, waives a red for any other cause, or reads a red as green.

Test each candidate in a scratch repository under `%TEMP%` with a short path. Read no live run, and write nothing under `.governance/`.
