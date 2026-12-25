# TOOL-dMendedShelf-1 — the shell-write scan reads comments, escapes and here-strings before it pairs quotes

**Status:** CLOSED · rev-4 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes TOOL-dBoundRoles-94

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedShelf-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-deviation-1.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-deviation-2.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-deviation-24.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-24.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-deviation-25.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-25.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-deviation-26.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-26.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-deviation-27.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-27.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-deviation-3.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-deviation-4.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-deviation-4.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-widen-1.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-widen-1.md) | widen | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-widen-2.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-widen-2.md) | widen | — |
| [2026-12-23-build-TOOL-dMendedShelf-1-widen-7.md](../build/2026-12-23-build-TOOL-dMendedShelf-1-widen-7.md) | widen | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-brief.md) | research | TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-closing-fix-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-closing-fix-brief.md) | research | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-fold.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dMendedShelf-1-revision.md](../prompts/2026-12-23-prompt-TOOL-dMendedShelf-1-revision.md) | research | — |
| [2026-12-24-prompt-TOOL-dMendedShelf-1-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-1-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedShelf-1-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-1-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedShelf-1-fold-2.md](../prompts/2026-12-24-prompt-TOOL-dMendedShelf-1-fold-2.md) | research | — |
| [2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md](../reviews/2026-12-23-review-TOOL-dMendedShelf-1-closing-diff-round1.md) | diff-review | TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |
| [2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md](../reviews/2026-12-24-review-TOOL-dMendedShelf-1-closing-diff-round2.md) | diff-review | TOOL-dMendedShelf-2 TOOL-dMendedShelf-3 TOOL-dMendedShelf-4 TOOL-dMendedShelf-5 TOOL-dMendedShelf-6 TOOL-dMendedShelf-7 TOOL-dMendedShelf-8 TOOL-dMendedShelf-9 TOOL-dMendedShelf-10 TOOL-dMendedShelf-11 |

<!-- /gen:spec-records -->

## 1. Goal

`buildCommandView` pairs quotes before anything blanks comments, so one apostrophe in a comment, a
backslash outside quotes, a PowerShell backtick or here-string, or an arithmetic shift hides every
later write from the role boundary. This unit makes the view one left-to-right reading in the
shell's own order, so a role agent's write behind any of those spellings yields its target.

## 2. Scope (IN)

- **S1** — `tools/hooks/scratch-guard.js#buildCommandView` reads its text in one left-to-right walk.
  Outside quotes, a comment, an escape and a heredoc opener are each read where they stand, before
  any later quote can pair. The walk's rules per tool are §4's table. Observed by AC1 and AC2.
- **S2** — `tools/hooks/scratch-guard.js#readHeredocBodies` finds an opener only where the same walk
  stands outside quotes, comments and an arithmetic `(( ))` or `$(( ))`. It keeps its
  `{ open, from, to, quoted }` shape, which `scanCommandHeads` and `tools/hooks/leak-rows.js` read.
  Observed by AC3.
- **S3** — `tools/hooks/scratch-guard.js#scanWriteTargets` passes its `tool` to `buildCommandView`, so
  the PowerShell write-call scan reads the PowerShell view (refuted findings 5 and 9). Observed by AC1.
- **S4** — `scanCommandHeads` reads a Bash comment as the view blanked it, so its own comment pass,
  which ran after the view paired quotes, has nothing left to blank and is not kept. Its
  backslash-newline continuation blanking stays where it is. Observed by AC2.
- **S5** — The edited scan refuses no command the BASE copy admits, unless the newly read target is a
  write the shell itself makes outside every scratch root. Each such command is listed in the unit's
  deviation record with its target and the spelling that hid it at BASE, judged under the temp root
  of the session that recorded it. Refusing a real write to `/tmp` or `$HOME/.ssh` that a comment
  apostrophe or an unread escape hid is the fix working, not a regression. Observed by AC4.
- **S6** — Suite rows in `tools/hooks/scratch-guard.test.sh` hold each spelling of §4's table, each
  red against the BASE hook. Observed by AC5.
- **S7** — The hook's header paragraph on what still escapes, the fifth-check section of
  `tools/hooks/README.md` and the write-gate paragraphs of `help/roles.md` state that a comment, an
  escape and a here-string are read before quotes pair. Observed by AC6.

## 3. Non-goals (OUT)

- The 13 failing arms of the scratch-guard self-test and its abort on an unbound `sgg_rc`, which are
  `TOOL-dMendedShelf-2`'s.
- What the header's "WHAT STILL ESCAPES" list names beyond these spellings: a computed target, a
  write inside a script file, a command that does not head its simple command.
- A full shell or PowerShell parser. The walk reads only what decides whether a later character is
  inside a quote, a comment or a heredoc body.
- Any change to what a role class admits; `TOOL-dBoundRoles-7` owns the boundary that reads the scan.
- Meeting `TOOL-dBoundRoles-94`'s accept line as written ("refuses no command of the node's recorded
  replay it admits today"). The ask closes with a recorded deviation from that line. The builder's
  replay of 2026-12-23 at base e0f261ed, PINNED to that run, found four commands the BASE copy admits
  and the edit refuses, each a write the shell makes outside every scratch root:
  - `> /tmp/x`, hidden at BASE by the apostrophe in a comment reading `tC's original claim`.
  - `> /tmp/blk.txt`, hidden at BASE by the apostrophe in a comment reading `the template's declaration`.
  - `cp` to `/tmp/a.k` and `/tmp/b.k`, after a nested `"$(bash -c "$(awk ...)" ...)"` whose `\"`
    escapes the walk now reads.
  - `touch "$HOME/.ssh/config"` in a malformed `bash -c '...'`, where an unescaped `node's` inside a
    python heredoc closes the outer single quote, as bash does.

  Keeping these admitted would mean keeping the old quote pairing for `checkCommand` alone, which is
  building the intersection of two readings.

### Edges

none

## 4. Design

### The walk

One index moves left to right over the command. At each position outside a quote, the first rule
that matches is applied, then the index moves past what it consumed. A consumed comment, quoted run
or heredoc body is blanked to spaces of the same length, so every offset still lines up with the
original, as today. The table holds the rules.

| Spelling | Bash and every other tool | PowerShell |
|---|---|---|
| `\` outside quotes | escapes the next character; neither opens a quote | a literal character |
| `` ` `` outside quotes | a literal character | escapes the next character; a backtick before a newline is blanked, as today |
| `'` | a run to the next `'`, no escape inside | a run to the next `'` not doubled as `''` |
| `$'`, its `$` not itself escaped | an ANSI-C run to the next `'` no `\` escapes, so its `\'` closes nothing | no rule |
| `"` | a run to the next `"` no `\` escapes; a `$(` or backtick pair inside it is read by the walk to its own closer | a run to the next `"` not doubled as `""` and not after a backtick |
| `#` at a word start | a comment to the end of the line | a comment to the end of the line |
| `<#` | no rule | a block comment to the next `#>` |
| `@'` or `@"` ending its line | no rule | a here-string body to a line opening `'@` or `"@` |
| `<<` or `<<-` then a tag | a heredoc opener, its body consumed at the next unquoted newline | no rule |
| `<<<` | a here-string, never an opener | no rule |
| `((` or `$((` | an arithmetic span to its balancing `))`, where `<<` is a shift | no rule |

A word start is the command's start, or a position after whitespace or one of `;&|()<>`, the class
the comment blanking of `scanCommandHeads` reads today.

A Bash `$(` or backtick pair inside a `"` run is read by the same walk to its own closer, so a
heredoc, a comment, a here-string and an escape inside it are read as bash reads them, and a `"` it
holds closes nothing outside. The whole run is still blanked, and a heredoc opened there is no entry
of `bodies` (`tools/hooks/scratch-guard.js#readCommandWalk`). Eight SW94 scan rows and one SW94 body
row of `tools/hooks/scratch-guard.test.sh` hold the family, PINNED to pass commit cbac46b375; the
heredoc, comment and here-string rows are red at 6a242d2483.

A quote left open still takes the rest of the text, and the walk still blanks it. The walk also
reports `unread` when a substitution inside a `"` run, or the run holding one, is left open.
`tools/hooks/scratch-guard.js#checkShellWrites` throws on it for a role agent, which main refuses
through its `guard-threw.shell-arm` refusal, and the main loop is never judged by it. A shell refuses
to run such a command, so the refusal costs no real write, while a misread close would hide every
later write. One SW94 row holds it.

The `$'` rule is the walk's reading of bash's ANSI-C quoting, read in
`tools/hooks/scratch-guard.js#readCommandWalk`. One SW94 row of `tools/hooks/scratch-guard.test.sh`
holds the spelling, red against the BASE hook, and the fifth-check section of `tools/hooks/README.md`
names it.

### What every caller sees

Every caller of the view now sees a Bash comment blanked. Those callers are `checkCommand`,
`checkOriented`, `deriveActClass`, `scanCommitShape`, `checkPollWait`, `scanCommandHeads`,
`scanWriteTargets` and `tools/hooks/leak-rows.js`. That is how the shell reads a comment, and AC4
bounds the change to refusing only writes the shell makes outside every scratch root.

### The probe spellings

Each refuted finding of `memory/builds/dBoundRoles/reviews/2026-11-24-review-TOOL-dBoundRoles-86-closing-diff-review-round2.md`
gives the spellings below. The BASE column was measured on 2026-12-23 against blob `f35df1aa` of
`tools/hooks/scratch-guard.js` through `scanWriteTargets`, and is PINNED to that blob. Finding 4's
here-string spelling already yields at BASE (`TOOL-aTetheredBrood-4`). It stays a row so the walk
cannot lose it.

| Finding | Tool | Command | BASE |
|---|---|---|---|
| 1 | Bash | `# don't` newline `cp a tools/x` | none |
| 1 | Bash | `# don't` newline `echo x > tools/F` | none |
| 1 | PowerShell | `<# it's #>` newline `Set-Content tools/F x` | none |
| 2 | PowerShell | a `@'` here-string holding `don't`, piped to `Set-Content tools/F` | none |
| 2 | PowerShell | `` "a`"b" > tools/F `` | none |
| 3 | Bash | `ls # don't` newline `sed -i s/a/b/ tools/x` | none |
| 3 | Bash | `echo it\'s > tools/x` | none |
| 3 | Bash | `grep 'it'\''s' f` newline `sed -i s/a/b/ tools/x` | none |
| 3 | PowerShell | `# don't` newline `Set-Content tools/F x` | none |
| 4 | Bash | `grep -q a <<<word` newline `cp a tools/x` | `tools/x` |
| 4 | Bash | `(( n = 1<<k ))` newline `cp a tools/x` | none |
| 5, 9 | PowerShell | `ls "C:\x\";` then a `[IO.File]::WriteAllText('a.py','x')` call | none |
| 8 | Bash | `# don't` newline `bash tools/run-gates/run-gates.sh`, read for heads | no head |

### Rollout

Units 1 and 2 write `tools/hooks/scratch-guard.test.sh` both, so `parallel-when-disjoint` sequences
them: this unit first, as the build README states. The hook is live for this session at the next
tool call after the edit (`memory/gotchas/settings-edit-takes-effect-mid-session.md`), so the builder
keeps a copy of the BASE hook under the run's scratch for AC1's BASE column and AC4's replay.

### Files touched (estimate)

- `tools/hooks/scratch-guard.js` — the walk, `readHeredocBodies`, `scanWriteTargets` and the header.
  `KIT_AGENT_CAP_VERSION` stays at its BASE value `1.63` on the branch, PINNED to base e0f261ed, and
  no marker carrier moves: the kit epoch leg asks a branch for no bump, and the lander mints it
  (the docstring at tools/govkit/govkit.py#cmd_epoch, a file this unit does not touch).
- `tools/hooks/leak-rows.js` — `#buildLeakView` returns `buildCommandView` alone, its comment naming
  the walk, since its own copy of the comment pass S4 removes had nothing left to blank
- `tools/hooks/scratch-guard.test.sh` — the rows of S6
- `tools/hooks/README.md` — the fifth-check section
- `help/roles.md` — the write-gate paragraphs

### Alternatives rejected

- Blanking comments before `buildCommandView` runs, with a regex. A regex cannot tell a `#` inside
  quotes from one outside them without pairing quotes first, which is the defect.
- Only reordering the two passes inside `scanCommandHeads`. The view's other callers would keep the
  defect, and the PowerShell branch already blanks its comments after pairing, with the same result.

## 5. Production-readiness checklist

- security — the change widens what the role boundary reads and never what it admits. AC4 holds the
  scratch verdict to refusing no command the BASE copy admits, unless the newly read target is a
  write the shell itself makes outside every scratch root. Each such command is listed in the unit's
  deviation record with its target and the spelling that hid it at BASE, judged under the temp root
  of the session that recorded it.
- perf / scale — one linear walk replaces one linear walk; no process is added.
- error / empty / loading states — an empty command yields an empty view; an unterminated quote takes
  the rest, as today.
- observability — N/A: the scan prints nothing of its own; a refusal names its target as today.
- risks — the hook governs this session, so a defect in the walk refuses or admits live commands at
  once; the builder edits it last in the pass and keeps the BASE copy for rollback.
- testing — AC1 to AC5 are probes and suite rows, each seen red on the BASE hook.
- migration — N/A: no stored shape moves.
- user docs — `help/roles.md` states what the write gate now reads.

## 6. Acceptance criteria

- **AC1** — When `scanWriteTargets` runs from a node probe that loads `tools/hooks/scratch-guard.js`,
  each command of §4's table returns its write's target, `tools/x`, `tools/F` or `a.py`. Against the
  BASE copy, every row except finding 4's here-string returns none.
  Red when: the walk pairs a quote before it reads a comment, an escape or a here-string.
  fixture: a copy of the BASE hook under the run's scratch, taken before the edit.
- **AC2** — When `checkShellWrites` runs each Bash and PowerShell command of AC1 for
  `agent_type` `gov-researcher`, in a fixture repository whose `.claude/roles.json` classes that role
  `none`, it returns a deny naming the command's target.
  Red when: `scanCommandHeads` still reads the view its own comment pass built after pairing.
  fixture: a repository under `%TEMP%` shaped as `TOOL-dBoundRoles-7`'s acceptance ledger describes.
- **AC3** — When `readHeredocBodies` reads `(( n = 1<<k ))` and a newline then `cp a tools/x`, it returns
  no body. Over `echo "<<EOF"` and a newline it returns none. Over a real `cat <<EOF` heredoc it
  returns the same `{ open, from, to, quoted }` as the BASE copy.
  Red when: an opener inside quotes or an arithmetic span still opens a body.
- **AC4** — When the replay probe feeds every recorded Bash and PowerShell command under
  `~/.claude/projects` through `checkCommand` of the BASE copy and of the edited hook, it prints 0
  new throws. Each command it moves from refused to admitted was refused at BASE on a target that
  BASE's misread close read out of a quoted string, which no shell writes. Each command it moves from
  admitted to refused is either admitted again under the temp root of the session that recorded it,
  or a write the shell makes outside every scratch root.
  The builder's replay of 2026-12-23 (PINNED) moved 6 of 684472 distinct recorded commands from
  admitted to refused (PINNED), 0 the other way, with 0 new throws (PINNED).
  2 of the 6 are admitted again under the temp root of the session that recorded them (PINNED), an
  older TEMP than the replaying session's.
  The other 4 stay refused (PINNED), the four writes §3 lists with their targets and the spellings
  that hid them at BASE.
  The closing fix's replay of 2026-12-23 (PINNED), over 689579 distinct recorded commands (PINNED),
  with 0 new throws (PINNED), moves two more:
  - 1 more stays refused (PINNED), admitted at BASE and at 6a242d2483: a run of the unattended bar
    script redirected to /tmp/bar6.txt, after a `git commit -m "$(printf '%s\n' ...)"` whose
    first inner quote closed the outer run at both. Bash reads the printf substitution as a command
    of its own, and the target lies under no scratch root of any session.
  - 1 moves from refused to admitted (PINNED): an `echo "...$(grep -c "in that run's record dir" ...)"`
    then a `python -c "..."` whose body holds a single-quoted python literal, refused at BASE and at
    6a242d2483 on the redirect target `/, left`. The `>` lies inside that literal inside the
    double-quoted `-c` body, and BASE read it out when the grep substitution's inner quote closed the
    outer echo run; the tip reads that text as quoted.
  The two commands' full spellings are the records'
  (`2026-12-23-build-TOOL-dMendedShelf-1-deviation-26`, `2026-12-23-build-TOOL-dMendedShelf-1-deviation-27`).
  Red when: the edit throws where BASE did not, admits a command BASE refuses on a target the shell
  itself writes, or refuses a command BASE admits whose newly read target lies inside a scratch root
  of its recording session.
  cost: minutes over the node's transcripts.
  figure: the command count and the count of each verdict move are DERIVED at the run and printed
  beside the verdict; the counts above are PINNED to the builder's replay of 2026-12-23 at base
  e0f261ed and to the closing fix's replay of 2026-12-23.
- **AC5** — When `grep -c "SW94" tools/hooks/scratch-guard.test.sh` runs, it prints at least the count of
  §4's probe rows, one row per spelling.
  Red when: a spelling of the table has no row.
  figure: the row count is DERIVED from §4's table at the observation.
- **AC6** — When `grep -n "before quotes pair" tools/hooks/README.md help/roles.md tools/hooks/scratch-guard.js`
  runs, each file answers with the sentence naming a comment, an escape and a here-string.
  Red when: any of the three still describes the old order or omits a spelling.

## 7. Gates

`scratch-guard self-test` · `hook destinations self-test` · `verifier fan-out self-test` · `review-join self-test` · `leak shapes (every leftover ends within its bound)` · `lexicon naming predicates` · `kit epoch (shipped bytes move, the version moves)` · `kit version markers` · `memory hygiene` · `writing practice (records and units)`

New arm: tools/hooks/scratch-guard.test.sh · covers AC1 AC2 AC3 AC5 · the SW94 rows run against the BASE copy of scratch-guard.js · its assertion floor

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · S5 · §3 · §4 · §5 · AC4 · restated S5, §4's caller paragraph, the security
  line and AC4 to admit a refusal of a write outside every scratch root, and recorded `TOOL-dBoundRoles-94`'s deviation from its
  accept line, per `2026-12-23-prompt-TOOL-dMendedShelf-1-revision`.
- rev-3 · 2026-12-23 · §4 Files touched · §4 The walk · AC4 · folds
  `2026-12-23-build-TOOL-dMendedShelf-1-deviation-1`, `2026-12-23-build-TOOL-dMendedShelf-1-deviation-2`,
  `2026-12-23-build-TOOL-dMendedShelf-1-deviation-3` and `2026-12-23-build-TOOL-dMendedShelf-1-deviation-4`.
- rev-4 · 2026-12-24 · §4 The walk · AC4 · folds
  `2026-12-23-build-TOOL-dMendedShelf-1-deviation-24`, `2026-12-23-build-TOOL-dMendedShelf-1-deviation-25`,
  `2026-12-23-build-TOOL-dMendedShelf-1-deviation-26` and `2026-12-23-build-TOOL-dMendedShelf-1-deviation-27`.

## 10. Reuse audit

Beyond the function this unit edits, no existing seam fits. The seam is
`tools/hooks/scratch-guard.js#buildCommandView`, extended in place, with `#readHeredocBodies`
re-derived from the same walk; the brief's reuse line names both. The replay of AC4 reuses the
census instrument `tools/hooks/README.md` names, the recorded commands fed through the exported
functions. No reuse scout record exists for this build, and the recall probe returned only the
held-red ask filings, which is the evidence that no other seam was found.

Recall terms used: `held self-test daily job runner fixture default branch init GOV_DEFAULT_BRANCH environment red`
