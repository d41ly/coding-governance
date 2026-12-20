# Spec brief — dGradedGrowth unit 17: the closing review's round 2, fixed by removing the two guesses

**Serves:** research TOOL-dGradedGrowth-17
**Caused-by:** TOOL-dGradedGrowth-17

Read first: the build README, whose build-level rules bound the write set; the review report
`2026-12-20-review-TOOL-dGradedGrowth-10-closing-diff-review-round2.md` WHOLE, its appendix included;
and the spec of TOOL-dGradedGrowth-10, rev-2, with its three deviation records. Unit 10 is built and
CLOSED: its spec stays as it is and this unit changes its code. The review loop
ended at round 2, so no round reads what this unit builds: the selftest and the comparison with bash are
the whole check, and a reading left to a guess is the failure to avoid. Verify every fact below against the code before
building on it.

## The unit

| Unit | Closes | Writes (estimate; the spec owns the final list) |
|---|---|---|
| TOOL-dGradedGrowth-17 | H1 (id 3), M1 (ids 1, 4, 10), M2 (id 5), M3 (ids 6, 7, 8, 11), M4 (id 9) | `tools/gate-lint/sh_hygiene.py`, `tools/gate-lint/README.md`, unit 10's acceptance ledger and deviation 10 under this build's `build/`, `memory/project/spawn-idiom-sites.txt` only where a count moves |

## The direction, prototyped over the tree

Both defects come from one habit: a pattern over the text before a word decides what the word is. The
main loop prototyped a replacement in which the walk itself carries that state. Over the 200 tracked
shell sources, every source read to the end before still is, the one refused before stays refused, and no
class count moves, so the registry owes nothing. It ran in memory and nothing of it is committed. Its diff, while this machine keeps it, is
`D:/tmp/claude/s/824332338774/scratchpad/r13/proto.diff`. Weigh it as a candidate, not as the answer.

- **A `case` matters only inside a `$(…)`.** In the top-level frame a `)` closes nothing the marks depend
  on, so a bare `case` or `esac` there needs no reading and no refusal. That alone ends the false red of
  M2 for `foo () { case …`, `function f { case …` and `echo a | case …` at the top level.
- **Inside a `$(…)`, `case` and `esac` are the keyword only where all of these hold**, and the source is
  refused otherwise:
  1. no parenthesis is open in the frame beyond its own, which rules out an array, a subshell, an extended
     glob and a group in a `[[ … ]]`;
  2. the frame is not between a bare `[[` and its `]]`, which the walk tracks as two tokens;
  3. a command can start there: the start of the logical line or a bare `;`, `&` or `|`, and after it only
     keywords that a command follows;
  4. for `case`, a bare `in` comes before any newline, `;`, `&`, `|`, parenthesis, comment or redirected
     heredoc in the frame, which rules out a pattern position; for `esac`, a `case` is open.
- **A `$(…)` never closes while a `case` is open in it**, because every `)` at its own depth then ends a pattern.
- **A `trap` handler is whatever quoted text follows a bare word `trap` in the same simple command.** The
  walk sets a flag at the word and clears it at a bare `;`, `&`, `|` or newline of the same frame. An `&`
  or `|` that belongs to a redirection clears nothing. No list of prefixes is left, so a redirection,
  `time -p`, `coproc`, `builtin`, `command` and an assignment before it are all read. A quote or an escape
  in a `${…}` of such a command refuses the source.
- **The price is one near miss.** `echo trap '$(pure a)'` becomes a site, because a doubt counts a site.
  Unit 10 has a row that expects the near miss: it flips, and the spec says so.
- The prototype turned every source in H1's and M1's lists into a site, and every other row of
  `quoting_cases` kept its value.

## What the spec settles

- **Look for what still hides a call.** Compare the new reading with bash on sources generated around
  `case`, `esac`, `[[`, arrays, extended globs, function headers, `trap`, redirections and continued lines.
  Name in the spec each shape the reading still misses, and put it in the README's list of what the scan
  does not see. An array subscript that spans lines is one to check.
- **M3 is closed by a check, not by a sentence.** The selftest gains a table of cuts over the walk: each
  entry names a rule, the text it replaces in an in-memory copy of the module's own source, and the row it
  must turn. The arm reds where a cut's text is absent or no row turns. Every refusal and every rule of the
  walk has an entry, and the report's M3 rows are added where no existing row turns. State in the spec what
  the table cannot see: a new rule nobody adds an entry for. Say whether that gap can be closed cheaply,
  by counting the refusals of the walk against the table, and close it if it can.
- **The table's cost.** Each cut compiles the module and runs the rows it names, so measure the arm's time
  against the leg's declared ceiling in `tools/gate-legs.json`, which this build does not edit.
- **M2.** The README's refusal bullet describes the result, by class, with a remedy that is right for each:
  quote the word where it is an argument or a pattern, and put a real keyword at the start of its own line.
- **M4.** The false sentences in unit 10's acceptance ledger and deviation 10 are corrected to name which
  rules no row covered and the unit that covers them.
- The dead patterns and their comments go with the rules they served: `TRAP_LEAD`,
  `COMMAND_LEAD` where nothing else reads it, and the `lead` text where only they used it.
- Each new row is red on the code as it stands, or red with its own rule cut, and `FLOOR_ASSERTIONS` moves
  by the assertions added.

## Non-goals

- The substring operand `${y:'…'}`, id 2, refuted as older than this range. File it in this build's backlog
  as an ask, or refuse the shape where that costs nothing over the tree; the spec says which.
- `tools/gate-legs.json`, `tools/gate-lint/kit.toml`, and any file outside the table above.
- Reopening the spec of TOOL-dGradedGrowth-10.
