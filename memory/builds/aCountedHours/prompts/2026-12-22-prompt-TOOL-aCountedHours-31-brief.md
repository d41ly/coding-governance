# Brief — aCountedHours: the second review's fixes to the frame guard

**Serves:** research TOOL-aCountedHours-31
**Caused-by:** TOOL-aCountedHours-29

## The prompt

> Build a prompt-writer fix first. But what's with the rest of the proposed fixes?

— the owner, 2026-12-22. Round 2 of the closing diff review confirmed 6 items on units 29 and 30, and this unit repairs five of them.

## The brief

### Goal

Items H1, M1, M2, L1 and L2 of `memory/builds/aCountedHours/reviews/2026-12-22-review-TOOL-aCountedHours-29-diff-review-round2.md`
are repaired. That report holds each item's place, defect, fix and gate. Read it whole.

### Items

1. **TOOL-aCountedHours-31, order 6, Tier-2.** `tools/hooks/scratch-guard.js`, its suite, its README, and arm 28 of `tools/roles/render_agents.py`.
   - M1: a quoted word is walked as a command only where the same `argv` holds a program that runs its argument.
     The report's step 1 and 2 give the list, and `xargs` stays off it. This deletes `HANDOFF_READERS` if nothing
     else needs it. Prefer the shorter code.
   - H1: one left-to-right pass per tool settles comments, escapes, here-strings, heredocs and quotes, for this
     reader alone. An open quote at the end, in a command naming the script and either verb, refuses. Every other
     reader of `buildCommandView` keeps its present view, byte for byte.
   - M2: the five rows of the report. L1: the second own commit and the cut own list.
   - L2: a row that makes `checkRoleGate` throw, and the count of arms documented as failing closed against the
     rows that make one throw.

### Acceptance

- Every command the report lists under M1 as refused today is admitted, to the main session and to `gov-builder`.
- Every launch form of unit 29's AC3, and the added ones of M1 step 4, stay refused.
- Every form the report lists under H1 is refused, two apostrophes in comments around the call among them.
- The prompt writer's own `frame` call passes, with a framing on a heredoc and on a PowerShell here-string whose
  text holds an apostrophe, a quote, a `#` and the words `handoff.py render`.
- Each new row is seen red on a staged break, by a direct check.

### Gates

`scratch-guard self-test` · `roles render selftest` · `memory hygiene`. The full bar runs once, at the end.

### Non-goals

- M3, the four live-spawn criteria. The main loop runs them.
- `checkRoleGate`'s reading of a PowerShell assignment, filed as its own ask.
- A change to any arm but the frame caller's reading, the added rows aside.

### Limitations

- The hook runs on every Bash and PowerShell call of every session. A false refusal of daily work costs more than
  a form left on the list of escapes.
- A fixture repository goes under %TEMP%, never in the worktree.

### Reuse

- `tools/hooks/scratch-guard.js`: `scanHandoffCalls`, `scanCommandHeads`, `buildCommandView`, `scanLauncherOptions`.
- The suite's `SG26_FORMS`, `SG26_NEAR`, `run_writer`, `write_sw7_pointer` and `SG7_PRELOAD`.
- Classes: `command-guard-reads-one-spelling`, `a-view-fix-trades-one-blindness-for-another`,
  `rule-stated-with-no-check-that-fails`, `fixture-passes-by-finding-nothing`.
- Recall terms used: scratch-guard, buildCommandView, here-string, heredoc, quote pairing, frame caller, near-miss, executor.

## Owner confirmation

Asked: Should the specs get an adversarial review before any code is written?
Answer: No, go straight to code
