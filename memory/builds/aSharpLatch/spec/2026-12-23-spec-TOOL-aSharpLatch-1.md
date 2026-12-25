# TOOL-aSharpLatch-1 — the role gate reads the command a PowerShell assignment runs

**Status:** CLOSED · rev-2 · 2026-12-23 · node a · Tier-2 · base 2199c446 · streams tooling · order 1 · closes TOOL-aCountedHours-32

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aSharpLatch-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aSharpLatch-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-agent-ledger.md) | log | TOOL-aSharpLatch-2 TOOL-aSharpLatch-3 |
| [2026-12-23-build-TOOL-aSharpLatch-1-deviation-1.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-aSharpLatch-1-deviation-4.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-deviation-4.md) | deviation | — |
| [2026-12-23-build-TOOL-aSharpLatch-1-red-fix-1.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-red-fix-1.md) | red-fix | — |
| [2026-12-23-build-TOOL-aSharpLatch-1-red-fix-2.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-red-fix-2.md) | red-fix | — |
| [2026-12-23-build-TOOL-aSharpLatch-1-red-fix-3.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-red-fix-3.md) | red-fix | — |
| [2026-12-23-build-TOOL-aSharpLatch-1-red-fix-4.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-red-fix-4.md) | red-fix | — |
| [2026-12-23-build-TOOL-aSharpLatch-1-red-fix-5.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-red-fix-5.md) | red-fix | — |
| [2026-12-23-build-TOOL-aSharpLatch-1-widen-1.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-widen-1.md) | widen | — |
| [2026-12-23-build-TOOL-aSharpLatch-1-widen-3.md](../build/2026-12-23-build-TOOL-aSharpLatch-1-widen-3.md) | widen | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-4-builder.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-6-builder.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-6-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-7-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-7-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-8-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-8-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-brief.md) | research | TOOL-aSharpLatch-2 TOOL-aSharpLatch-3 |
| [2026-12-23-prompt-TOOL-aSharpLatch-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aSharpLatch-1-fold.md) | research | TOOL-aSharpLatch-2 TOOL-aSharpLatch-3 |
| [2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md) | diff-review | TOOL-aSharpLatch-2 TOOL-aSharpLatch-3 |
| [2026-12-24-review-TOOL-aSharpLatch-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aSharpLatch-1-diff-review-round2.md) | diff-review | TOOL-aSharpLatch-2 TOOL-aSharpLatch-3 |

<!-- /gen:spec-records -->

## 1. Goal

In PowerShell, a role agent that saves the bar's output in a variable runs a bar the gate refuses it. The role gate reads
the variable as the command name. This unit makes the gate rows and the polling rows read the command after the `=`.

## 2. Scope (IN)

- **S1** — `scanCommandHeads` takes one more option, `assigned`. For PowerShell it steps a leading assignment before it
  reads the head, in every form of section 4's table. Observed by AC1.
- **S2** — An assignment whose value opens as an expression is not stepped, so a path stored as text stays admitted. Such
  a value opens, past any casts, with a quote, a dollar sign, a comma, an exclamation mark, a plus, a minus, a hashtable
  or a number and a comma. Observed by AC2.
- **S3** — `checkRoleGate` passes the option, and so does the `checkPollWait` call it makes. Observed by AC1.
- **S4** — Every other caller gets the answer it gets today, the frame caller and the leak rows included. Observed by AC3.
- **S5** — The hook's comments and `tools/hooks/README.md` state the rule and its limits. Observed by AC5.

## 3. Non-goals (OUT)

- Any change to what another guard answers for an assignment, or to the pattern `opts.words` uses.
- `$p="<gate path>"` with no space around the `=`. It is refused today, in error, and stays refused.
- An assignment whose left side holds a parenthesis, `$h[(Get-X)] = ...`, or opens with no `$`, `[Console]::Title = ...`.
  Both stay admitted.
- A gate path glued to a variable that opens the value, by a plus or a comma with no space, is no limit. The hook's header
  and the README listed it as a false refusal until commit `7be5ab922e`, which admits the form and took it off both lists.
- A new refusal row, a new message key or a new policy key.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| A leading assignment is stepped only under `opts.words`, for PowerShell | `tools/hooks/scratch-guard.js#scanCommandHeads` |
| The frame caller's walk alone passes `opts.words` | `tools/hooks/scratch-guard.js#scanHandoffReading` |
| The role gate scans with the tool name alone | `tools/hooks/scratch-guard.js#checkRoleGate` |
| The polling rows scan with `reserved` and the tool name | `tools/hooks/scratch-guard.js#checkPollWait` |
| The leak rows call `checkPollWait` with one argument | `tools/hooks/leak-rows.js` |

`opts.words` cannot be passed instead. It also changes the view, the entries and the words of a parenthesis.

### The option

`lead`, the text stepped at the start of a segment, comes from a new constant under `opts.assigned`, and from today's
pattern under `opts.words`. Nothing else in `scanCommandHeads` changes. Its recursion spreads the options, so a script
block is read the same way. The body of a `-c` is shell text, where no assignment is stepped.

`checkPollWait(cmd, tool, assigned)` hands its third argument on. `checkRoleGate` passes `true` there.

The constant and its parts, as `tools/hooks/scratch-guard.js` holds them:

```js
const ASSIGN_CASTS = String.raw`(?:\[[\w.,+\x60[\]\s]*\]\s*)?`
const ASSIGN_QUOTED = String.raw`'[^']*'|"[^"]*"`
const ASSIGN_INNER = String.raw`${ASSIGN_QUOTED}|[^\[\]'"]`
const ASSIGN_INDEX = String.raw`\[(?:${ASSIGN_INNER}|\[(?:${ASSIGN_INNER}|\[(?:${ASSIGN_INNER})*\])*\])*\]`
const ASSIGN_TARGET = String.raw`${ASSIGN_CASTS}\$(?:\{[^}]*\}|[\w:]+)(?:${ASSIGN_INDEX}|\.(?:\$?\w+|${ASSIGN_QUOTED}))*`
const ASSIGN_LEAD = new RegExp(String.raw`^(?:\s*${ASSIGN_TARGET}(?:\s*,\s*${ASSIGN_TARGET})*\s*[-+*/%?]*=(?!=))+(?!\s*${ASSIGN_CASTS}(?:[-+!,"'$]|@\{|\.?\d[\w.]*\s*,))`)
```

- `ASSIGN_TARGET` is one target: an optional run of casts, the variable, then any index and property.
- A cast also holds a comma, a plus and a backtick, as a generic or a nested type does. An index nests three brackets deep.
  A property is a word, a quoted text or a variable.
- The outer group repeats, so a chain is stepped to its last command.
- The last lookahead is S2. It stands after the whole chain, so it reads the last value alone. It looks past any casts,
  since `[string]"<path>"` is a text too.
- A number opens an expression only with a comma after it, since `3rd/<script>` runs.
- A run of casts is one character class, and a name holds no dot. With a dot in both places the draft's first form took
  over 600 ms on 5,000 properties, and this form took under 10 ms (PINNED 2026-12-23). A nested group for the casts
  would backtrack the same way.

### The forms

`BAR` is the bar's command as the ask spells it, and `PATH` is its script's path.

```text
refused, admitted today      $o = BAR          $o=BAR            $o += BAR
                             [string]$o = BAR  [string[]]$o = BAR
                             $env:X = BAR      ${x} = BAR        $a = $b = BAR
                             $h['k'] = BAR     $o.P = BAR        $a, $b = BAR
                             $o = bash <a suite>                 $o = sleep 30
refused today and after      $o = & BAR        $o = $(BAR)
admitted today and after     $p = "PATH"       [string]$p = 'PATH'
                             $p = [string]"PATH"                 $p = ,"PATH"
                             $a = $b = "PATH"  $o = git status
                             $o = BAR, from the Bash tool
```

The draft was a copy of the hook in the scratchpad. It gave each verdict above on 2026-12-23. The builder writes its own.

### The limits

These are the limits the hook's header states. Not stepped, so what they run is admitted:

- a left side that holds a parenthesis, `$h[(Get-X)] = ...`;
- a left side that opens with no `$`, `[Console]::Title = ...` and the key of `@{ k = ... }`;
- an index over three brackets deep, or one that holds an escaped quote or bracket;
- a property that is a block, `$h.{k}`, or a braced variable, `$h.${k}`, or that stands after a space or a `?`;
- a `::` after a property, an index or `${x}`;
- a name with a letter outside ASCII.

Refused in error, though they run nothing:

- `$p="<gate path>"` with no space around the `=`, and `@("<gate path>")`, both as before this unit;
- a gate path glued by an operator to a number, `1+"<gate path>"`, or to a type's member, `[T]::P+"<gate path>"`.

### Inventory

| Name | Kind | Graded by |
|---|---|---|
| `ASSIGN_LEAD` | constant in `tools/hooks/scratch-guard.js` | not graded |
| `ASSIGN_CASTS`, `ASSIGN_QUOTED`, `ASSIGN_INNER`, `ASSIGN_INDEX`, `ASSIGN_TARGET` | constants there, the parts of `ASSIGN_LEAD` | not graded |
| `assigned` | option of `scanCommandHeads`, third parameter of `checkPollWait` | not graded |

### Files touched (estimate)

- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/hooks/README.md`
- `memory/project/shell-role.txt`
- `memory/map/generated/symbols.json`

The suite grows, so its row in `memory/project/shell-role.txt` needs a widen record. The pass commit also carries the
unit's own records and the indexes the pre-commit hook asks for.

### Alternatives rejected

- **Widen the pattern of `opts.words` and share it.** It would move the frame caller's answers, which the brief keeps.
- **Step every assignment.** `$p = "PATH"` would then be refused, and it runs nothing.
- **Always step, with no option.** The write scan and the leak rows would answer differently.

## 5. Production-readiness checklist

- security — The guard sees calls it missed. It stops a wrong command and not a determined evader.
- perf / scale — One pattern per segment, and only for PowerShell calls of a role agent. AC4 bounds it.
- error / empty / loading states — A throw refuses a role agent, as today.
- observability — The refusal has the bare command's row, and quotes the whole assignment.
- risks — A false refusal of a stored text. S2 and its rows hold that off.
- testing — One suite gains two tables. Every criterion is a direct probe.
- migration — N/A: no stored shape changes.
- user docs — `tools/hooks/README.md`. No page under `help/` names a command form of this gate.

## 6. Acceptance criteria

- **AC1** — When a node probe calls the hook's exported `checkRoleGate` as `gov-builder` with tool `PowerShell` on each
  refused form of section 4, each answers `deny`. The row is the one the command after the `=` gets alone.
  Red when: `assigned` is cut from the scan in `checkRoleGate`, or from its `checkPollWait` call for the `sleep` form.
- **AC2** — When the same probe runs each admitted form, `checkRoleGate` answers no `deny`.
  Red when: the quote lookahead is cut from `ASSIGN_LEAD`, which refuses `$p = "PATH"`.
- **AC3** — When the probe runs every form through `scanCommandHeads` without `assigned`, through `checkPollWait` with
  two arguments, and through `checkFrameCaller`, the answers equal those of the hook at `2199c446`.
  Red when: the step is taken without the option.
- **AC4** — When `checkRoleGate` reads 5,000 repeats of a cast, an index, a property and a list member, each call returns
  in under 100 ms.
  Red when: the property dot is admitted in the name too, so one text matches in many ways.
  figure: PINNED, a ceiling well over the draft's times.
- **AC5** — When `grep -n "assigned" tools/hooks/scratch-guard.js` runs and the role-gate section of
  `tools/hooks/README.md` is read, both state the step, the quote rule and the limits of section 3.
  Red when: either text leaves out the step or a limit.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`scratch-guard self-test` · `memory hygiene` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `codebase-map coverage + freshness` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `recall floor` · `recall floor arms`

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 · one row per refused form, through `run_role_bash`; staged by `assigned` cut from `checkRoleGate`'s scan, then from its `checkPollWait` call · FLOOR_ASSERTIONS up by the rows added
New arm: tools/hooks/scratch-guard.test.sh · covers AC2 · one row per admitted form; staged by the quote lookahead cut from `ASSIGN_LEAD`, which reds the quoted rows · FLOOR_ASSERTIONS up by the rows added

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · S2 · §3 · §4 The option, The limits, Inventory · folds two deviation records:
  `2026-12-23-build-TOOL-aSharpLatch-1-deviation-1` (a gate path glued to a variable is admitted, so no limit stands),
  `2026-12-23-build-TOOL-aSharpLatch-1-deviation-4` (the pattern as shipped, its openers and its left sides).
  By the second record, the inventory gains the parts of the pattern, and section 4 gains the limits the hook's header states.

## 10. Reuse audit

The seam is the leading-assignment step of `scanCommandHeads` in `tools/hooks/scratch-guard.js`, which
TOOL-aCountedHours-29 added for the frame caller. This build has no scout record. The step and its place are reused, and
no existing seam fits the pattern itself: today's one knows no chain, index, list or quoted value, and the brief keeps
it as it is. The suite's `run_role_bash` holds the new rows.

`gotchas.py --for-paths` over the touched files selects `command-guard-reads-one-spelling`, answered by the forms table,
`fixture-passes-by-finding-nothing`, answered by the staged breaks, and `floor-left-below-the-arms-it-guards`, answered
by the floor in each arm line.

Recall terms used: scratch-guard scanCommandHeads checkRoleGate checkPollWait leading-assignment near-miss PowerShell quoted-path opts.words
