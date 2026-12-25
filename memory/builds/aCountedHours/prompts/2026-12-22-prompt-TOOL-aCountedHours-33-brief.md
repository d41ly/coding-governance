# Brief — aCountedHours: the third review's fixes to the frame guard

**Serves:** research TOOL-aCountedHours-33
**Caused-by:** TOOL-aCountedHours-31

## The prompt

> Build a prompt-writer fix first. But what's with the rest of the proposed fixes?

— the owner, 2026-12-22. Round 3 of the closing diff review ended the review NON-CONVERGENT with ten items on unit 31. By
the build method each is promoted and none is reviewed again, so this unit closes all ten.

## The brief

### Goal

Items H1, H2, M1 to M5 and L1 to L3 of
`memory/builds/aCountedHours/reviews/2026-12-22-review-TOOL-aCountedHours-31-diff-review-round3.md` are closed. That
report holds each item's place, defect, fix and gate. Read it whole.

### Items

1. **TOOL-aCountedHours-33, order 7, Tier-2.** `tools/hooks/scratch-guard.js`, its suite and its README.
   Two reviews in a row found one more spelling that a single reading of the command gets wrong. A third list of
   spellings would leave a fourth. So look first for a rule that FAILS SAFE, and take the report's own fix only where
   such a rule does not cover the item:
   - **More than one reading (H1, M3, and M2 where it fits).** Where the lexer cannot tell a comment's `#` from a
     word's, read the command each way, and refuse where any reading holds a call. Answer open only where every
     reading ends open. Two whole readings, every unclear `#` a comment and every unclear `#` text, bound the cost;
     the reading unit 29 shipped is a third candidate. This needs no model of the PowerShell parser's modes. A clear
     `#`, one after whitespace or a separator, stays a comment in each.
   - **A runner counts only where a command can stand (M1), and its argument in parentheses is read (H2).** Build the
     two together. Take the report's joined rule as the start, and settle by a draft whether a shorter one passes
     every row the report names.
   - **The rows (M2, M4, M5, L2, L3)** as the report lists them. Drop a row whose rule the first point deletes.
   - **L1** by the documentation option, with its one row.
   State in the spec which items the fail-safe rule closes and which took their own rule.

### Acceptance

- Every form the report names as hidden is refused, to the callers it names.
- Every form the report names as refused in error is admitted, to the main session and to `gov-builder`.
- Every row the suite holds today keeps its verdict.
- The replay of the recorded shell commands, as unit 31's AC11 ran it, admits everything unit 31's hook admits, a
  real call aside, and each command refused before and admitted now is listed and judged.
- Each branch of the lexer the unit leaves in place has a row that reds with that branch cut.
- Each new row is seen red on a staged break, by a direct check.

### Gates

`scratch-guard self-test` · `memory hygiene`. The full bar runs once, at the end.

### Non-goals

- The four live-spawn criteria of units 25, 26, 27 and 30. The main loop runs them.
- `checkRoleGate`'s reading of a PowerShell assignment, which is TOOL-aCountedHours-32.
- A change to `buildCommandView` or to a verdict of any other arm.
- Any change under `tools/roles/`.

### Limitations

- The hook stops a wrong command and not a determined evader. An odd spelling may stay on the list of escapes, named
  there, where closing it costs more code than the harm it prevents.
- The hook runs on every Bash and PowerShell call of every session. A false refusal of daily work costs more than
  such an escape.
- The shipped suite may spell no kit path: `bash tools/check-install-prefix.sh` refuses one in a row.
- A fixture repository goes under %TEMP%, never in the worktree.

### Reuse

- `tools/hooks/scratch-guard.js`: `buildLexedView`, `LEX_RULES`, `COMMAND_RUNNERS`, `scanHandoffCalls`,
  `scanCommandHeads`, `buildCommandView`.
- The suite's `SG26_FORMS`, `SG26_NEAR`, `SG31_QUOTES`, `check_command_runners`, `check_closed_arms`, `run_writer`.
- Classes: `command-guard-reads-one-spelling`, `a-view-fix-trades-one-blindness-for-another`,
  `observed-by-claim-no-arm-discharges`, `rule-stated-with-no-check-that-fails`.
- Recall terms used: scratch-guard, buildLexedView, comment hash, PowerShell parser mode, runner position, carrier,
  parenthesised argument, fail-safe reading, near-miss.

## Owner confirmation

Asked: Should the specs get an adversarial review before any code is written?
Answer: No, go straight to code
