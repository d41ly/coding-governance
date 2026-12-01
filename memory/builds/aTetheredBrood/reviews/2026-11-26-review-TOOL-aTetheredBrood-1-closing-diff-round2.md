**Serves:** diff-review TOOL-aTetheredBrood-1 TOOL-aTetheredBrood-2 TOOL-aTetheredBrood-3 TOOL-aTetheredBrood-4 TOOL-aTetheredBrood-5 TOOL-aTetheredBrood-6 TOOL-aTetheredBrood-7 TOOL-aTetheredBrood-8 TOOL-aTetheredBrood-9 TOOL-aTetheredBrood-10
**Caused-by:** TOOL-aTetheredBrood-1

# aTetheredBrood — closing diff review, round 2

*2026-11-26. A Tier-2 adversarial review of the round-1 fix range only: unit 8 (the round-1 prerequisites), unit 9 (the rule-2 owner-rule arm breaks each part of a keeping predicate alone) and unit 10 (the fixes for M1, M2, M3, M5 and L1; M4's runs and L2's edit fall to the main loop), plus their records. Five finder lenses ran, then four skeptic batches prompted to refute, then this synthesis. The security model was the review's first concern. Roles: finders gov-diff-reviewer, skeptic batches gov-skeptic, synthesis gov-synthesizer.*

Range: `0a8c61518a7d7053fa8fed39230520b4048b1092...5fea1f0cb544f7fab5c6391e6a9a7abd6a4b0975`. **Round: 2.**

## Verdict: CLEAN WITH FIXES

There are 8 items from 9 raw confirmed findings.
By item: 0 blocker, 2 high, 4 medium, 2 low.
By raw confirmed finding: 0 blocker, 3 high, 4 medium, 2 low.
The two tallies differ because ids 3 and 5 describe one defect and form one item.
No confirmed finding says the build ends a process it must not end.
Seven of the nine confirmed findings sit in round-1 M5's fix, the new `scanExpansions` walk in leak-rows.js and its test table.
That fix does not yet close its class: a heredoc body holding a `$(...)` is falsely refused, can stall a tool call for tens of seconds, and can fail the hook open.
One finding (id 11) is round-1 M2's fix leaving its documentation behind.
The review-round line reads NON-CONVERGENT: round 2 confirmed more findings than round 1, and the fixes themselves introduced them.
AC11 to AC13 being owed at the main loop, and unit 10's spec reading CLOSED in its pass commit, are by design and are not re-reported.

Review shape: intensity full, raw 11, confirmed 9, refuted 2, merged 0, unverified 0 (0 uncertain), precision 0.82.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |
| correctness | yes | 2 | 2 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 1 | 1 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 2 | 1 | 1 | 0 | 0 | 0 | 0.50 |

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 4/4 returned, 0 DIED.
- Verdict handling: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 8 judged sound, 1 judged UNSOUND (id 1), 0 judged INSTANCE-ONLY, 0 none proposed, 0 NOT JUDGED.
- Severity on confirmed findings: 0 UNGRADED by the skeptic, 1 RE-GRADED by the skeptic (id 7, from high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none supplied, so every lens ran on the kit's generic brief.
- Intent: 5 spec documents were supplied as `specs`, beside the range's commit messages.
- Checklist: 50 items were acquired from `--for-diff 0a8c61518a7d7053fa8fed39230520b4048b1092..HEAD`, split across the lenses as security 10, correctness 10, seams 10, verification 10, intent 10.
- By design: the caller's byDesign list.
- Refuted findings shown: 2 (ids 2 and 10). Same-address pairs shown: 0.
- Neither refuted finding describes the same defect as a confirmed one, so no twins are flagged.
- Every count above is zero where zero is required, so this run is complete.

## HIGH

### H1. A `$(` inside an unquoted heredoc body re-enters its own span and never closes (ids 3, 5)

- **Where:** `tools/hooks/leak-rows.js@6b69a7d2:184`, which calls `scanCode(i+2, null, true)` from `scanQuoted`, and the span lookup at `tools/hooks/leak-rows.js@6b69a7d2:198`. The hook calls `checkLeak` on every Bash call at `tools/hooks/scratch-guard.js@d6fb43ad:2392`.
- **What is wrong:** When the walk meets a `$(` inside the body of an unquoted heredoc, `scanQuoted` opens a nested `scanCode` level.
- On its first step, that level's span lookup finds the same heredoc span, because its position is inside the span and the span's opener is already recorded.
- It walks the span again to `span.to` and then keeps searching for the closing `)` past the heredoc's terminator, to the end of the command.
- The substitution's body therefore becomes everything after the `$(`. `scanLevel` (line 227) then reads every later line as an unread command level.
- `scanExpansions('cat <<EOF\n$(date)\nEOF\nls')` returns the body `date)\nEOF\nls`, where it should be `date`.
- The base 0a8c615 has no `scanExpansions`, so this diff introduced the defect.
- **Consequence:** There are three effects, all on ordinary commands.
  - False refusal (id 3). `cat > watch.sh <<EOF\nLOG=$(pwd)/app.log\ntail -f "$LOG"\nEOF` is refused as R2. `cat <<EOF > r.txt\nBuilt $(date)\nread x < <(sleep 5)\nEOF` is refused as R1. bash only writes these bodies as text. Without the `$(...)` line, or with the tail line placed before it, both answer `[]`.
  - Fail-open (id 3). The re-entry repeats at every later `$(`, so recursion depth grows with the number of flat substitutions, not with nesting. A body of 20000 `echo $(date)` lines throws RangeError. The hook's try/catch at `tools/hooks/scratch-guard.js@d6fb43ad:2393` reads the throw as no hit, so a real `tail -f x` placed before the heredoc passes. The same count in double quotes does not throw. The ponytail note at line 192 covers deep nesting only.
  - Stall (id 5). Each further heredoc holding a `$(` doubles the cost. `checkLeak` on N repeats of `cat <<EOF\nline $(date) j\nEOF\n` took about 53-68 ms at N=10, 2.4 s at N=16, 9.4 s at N=18 and 39.6 s at N=20, and N=50 did not finish within 110 s. The same 18 repeats take 4 ms with backticks and 1 ms with a double-quoted `$(...)`. `.claude/settings.json` sets no hook timeout, so a script writing about 20 files through such heredocs stalls the tool call for tens of seconds to minutes. That breaks the rule that a monitoring fault never blocks a tool call (PINNED).
- Both skeptics graded high, not blocker: the path needs a heredoc holding a `$(...)` plus a later idiom, or many such heredocs.
- **Fix (skeptic judged it SOUND, for both findings):**
  - Keep a substitution opened inside a heredoc body within that body. Pass the active span (or an end limit) into the nested `scanCode`, so the lookup at line 198 skips a span that contains the position the level opened at, the inner walk stops at `span.to`, and the closing `)` is returned.
  - Add AC1 miss rows for `cat <<EOF\nX=$(pwd)\ntail -f x\nEOF` and its R1 twin.
  - Add a row to the scratch-guard.test.sh AC1-AC3 table asserting that the body of `cat <<EOF\n$(date)\nEOF\nls` is `date`.
  - Add a flat-count row (for example 5000 substitutions in one heredoc) that must not throw.
  - Add a bound case: 30 such heredocs, with `checkLeak` timed under 1 s. It must go red against the current `scanCode` (PINNED).
- **Left-shift gate:** Give the scratch-guard self-test a cost and depth row for every recursive walk in leak-rows.js: N flat repeats of each construct (unquoted, double-quoted, backtick, heredoc), timed under a fixed bound and required not to throw. Every nested walk then has a row that reds when it re-enters the region it is already walking. Recorded as `new:nested-walk-re-enters-the-span-it-is-in`.

### H2. The comment row never reaches the comment skip, so the skip has no check (id 6)

- **Where:** `tools/hooks/scratch-guard.test.sh@d153adda:2036` (the generated row `ls # $(<idiom>)`), against the comment branch at `tools/hooks/leak-rows.js@6b69a7d2:204`.
- **What is wrong:** `scanCode` never reports an unquoted `$(`, so the row `ls # $(...)` answers null whether or not the comment branch exists.
- In a copy of leak-rows.js with the comment branch made a no-op, `ls # $(tail -f x | grep -m1 y)` and `ls # $(read -t 5 < <(tail -f /dev/null))` still answered null.
- In that copy, `ls # see \`tail -f log\`` and `ls # "$(tail -f x)"` answered R2. The real file answers null for both.
- The leak table stayed green, 58/58 lines `ok`.
- The `steps` twin "the comment cut" breaks `buildLeakView`'s comment replace, not `scanExpansions`' comment branch, so no red twin covers line 204.
- Both the branch and the row came with this diff.
- **Consequence:** AC7 and help/process-cleanup.md both say text in a comment is not refused, and the table claims to show it while never exercising the branch. If the branch regresses, ordinary commented commands are refused for every caller and nothing turns red.
- **Fix (skeptic judged it SOUND):**
  - Write the comment context in a form the walk would otherwise report: a backtick pair or a double-quoted `$(...)` after the `#`, e.g. the generated rows ``ls # "$(<idiom>)"`` and ``ls # `<idiom>` ``.
  - Add a `steps` red twin that removes the comment branch at line 204.
  - Raise the line count in `check_leak_lines` to match.
- **Left-shift gate:** For every skip branch in a scanner, the self-test's miss row must carry a twin with that branch removed, and the twin must go red. A miss row that stays null under its branch's removal is a fixture that passes by finding nothing. This is the `fixture-passes-by-finding-nothing` class.

## MEDIUM

### M1. A here-string `<<<` or an arithmetic `<<` opens a heredoc span, so single-quoted text is refused (id 1)

- **Where:** `tools/hooks/scratch-guard.js@d6fb43ad:319` (the opener regex `/<<-?\s*(['"]?)([A-Za-z_][A-Za-z0-9_]*)\1/g` in `scanHeredocBodies`). Its callers in the new walk are `tools/hooks/leak-rows.js@6b69a7d2:207`, which records the opener, and `tools/hooks/leak-rows.js@6b69a7d2:202`, which walks the span as an unquoted heredoc body.
- **What is wrong:** The opener regex also matches the last two characters of a here-string `<<< word`, and the `<<shift` inside `$((n<<shift))`.
- Either one opens a heredoc body that runs to the end of the command.
- `scanExpansions` then walks that span with `scanQuoted(..., '')`, which ignores single quotes, so `$(...)` and backticks inside single quotes are read as command substitutions.
- Before this diff the view blanked the span, so the same commands were never refused. The base copies of leak-rows.js and scratch-guard.js return `[]` for all three probes below.
- **Consequence:** An ordinary command is falsely refused, though help/process-cleanup.md now says single-quoted text "is not run, and is not refused". The hook passes `scanHeredocBodies` into `checkLeak` at `tools/hooks/scratch-guard.js@d6fb43ad:2392`, so this reaches the main loop and every agent. Probes at 5fea1f0cb:
  - `grep a <<< hello\ngit commit -m 'docs: never $(tail -f x) here'` gives R2 `tail -f x`, and `checkLeak` refuses it.
  - `grep a <<< hello\necho 'see \`tail -f y\`'` gives R2.
  - `echo $((n<<shift))\necho 'x $(tail -f z)'` gives R2.
- The path is narrow (a here-string or a shift, then a single-quoted idiom on a later line), and the effect is one refused command with a message, so the grade is medium.
- The same mis-opened span also hides real commands after it as heredoc text. That part is pre-existing: `grep a <<< hello\ntail -f log` returns `[]` at both base and head.
- **Fix (the skeptic judged the finder's fix UNSOUND; this is the skeptic's corrected fix):**
  - Anchor the opener as `(?<!<)<<(?!<)` in `scanHeredocBodies`, and make `openers.add` in `scanExpansions` skip `<<<`.
  - In addition, have `scanCode` skip an arithmetic `$((`...`))` or `((`...`))` to its closing `))` without recording openers, so a `<<` inside arithmetic opens no span.
  - Add scratch-guard.test.sh rows: the here-string case and the `$((n<<shift))` case are not refused, and `grep a <<< hello\ntail -f log` is refused as R2.
- **Left-shift gate:** Test the heredoc opener both ways. The scratch-guard self-test must carry miss rows for every non-heredoc `<<` the shell has (here-string, arithmetic shift, `((...))`), each followed by a single-quoted idiom, beside the hit rows for real heredocs. This is the `containment-tested-one-way` class.

### M2. A span's opener is recovered by `lastIndexOf`, so a quoted `<<` on the opener line hides a quoted heredoc (id 4)

- **Where:** `tools/hooks/leak-rows.js@6b69a7d2:169`, read by the filter at `tools/hooks/leak-rows.js@6b69a7d2:198`.
- **What is wrong:** Each span's opener is taken as `text.lastIndexOf('<<', s.from - 1)`, the LAST `<<` before the body.
- When a quoted or commented `<<` follows the real opener on its line, the opener names that inner `<<`.
- The walk skips single quotes (line 201), so it never adds that index to `openers`. The span is ignored, and a QUOTED heredoc's body is walked as code (line 203).
- Probe at 5fea1f0cb: `cat <<'EOF' | sed 's/<</x/' > a.md\nuse \`tail -f log\` to watch\nEOF` gave R2 `tail -f log`. The same command without the `sed` gave `[]`.
- The base 0a8c615 has no `scanExpansions`, so this diff introduced the defect.
- **Consequence:** A quoted heredoc that bash never runs is falsely refused. An apostrophe in such a body also desyncs the rest of the walk. The shape is narrow, so the grade is medium.
- **Fix (skeptic judged it SOUND):**
  - Have `scratch-guard.js#scanHeredocBodies` return the match index it already holds (`hm.index`) as the opener, and test `openers.has(s.opener)` against that index instead of recovering it with `lastIndexOf`.
  - Add an AC2 miss row whose opener line carries a quoted `<<` after the real opener.
- **Left-shift gate:** A position the producer already holds is carried in its return value, never searched for again by the consumer. The scratch-guard self-test's AC2 miss rows should cross every heredoc form with a second `<<` (quoted, commented) later on its opener line. Recorded as `new:position-recovered-by-search-instead-of-carried`.

### M3. The `unread` flag has no check that fails (id 7)

- **Where:** `tools/hooks/leak-rows.js@6b69a7d2:231` (`if (!t && (depth === 0 || unread || bodies.length))`).
- **What is wrong:** `unread` is the only thing that applies R2 to a substitution body below depth 0, and nothing checks it.
- With `unread ||` removed, `bash -c 'x="$(tail -f y)"'` and `bash -c 'x=\`tail -f y\`'` answer null. The real file answers R2 for each.
- Against that copy, all 50 non-twin rows of the committed leak table still answer `ok`. None of the eight `steps` twins removes `unread`.
- The only `-c` row with R2 inside a substitution, `timeout 60 bash -c 'x="$(tail -f y)"'`, takes the timeout path and is a miss under both files.
- **Consequence:** This is round-1 M5's class (an idiom hidden in a quoted substitution) one `-c` level down. Its regression would ship unseen. The finder graded it high. The skeptic graded it medium because today's behaviour is correct and the harm is a missing check, not a wrong result. This report keeps the skeptic's medium.
- **Fix (skeptic judged it SOUND):**
  - Add hit rows `bash -c 'x="$(tail -f y)"'` -> R2 and `bash -c 'x=\`tail -f y\`'` -> R2.
  - Add a `steps` red twin that replaces `(depth === 0 || unread || bodies.length)` with `(depth === 0 || bodies.length)`.
  - Raise the line count.
- **Left-shift gate:** Every disjunct of a refusal predicate in leak-rows.js gets a `steps` twin that removes it alone and a hit row only it decides, as unit 9 did for owner.py's rule 2. This is the `rule-stated-with-no-check-that-fails` class.

### M4. The heredoc-opener filter has no check in either direction (id 8)

- **Where:** `tools/hooks/leak-rows.js@6b69a7d2:198` (`&& openers.has(s.opener)`: read a span only if its `<<` was met unquoted).
- **What is wrong:** No table row puts a `<<` inside quotes or a comment. With the filter removed, the table stays 58/58 `ok`, and no twin removes it.
- Without the filter, `echo '<<E'\necho '$(tail -f x)'\nE` answers R2, a false refusal of single-quoted text. The real file answers null.
- Without the filter, `# <<'E'\nx="$(tail -f y)"\nE` answers null, a missed refusal. The real file answers R2.
- **Consequence:** Both directions of this guard can regress silently. The effect is contained: the current code behaves correctly.
- **Fix (skeptic judged it SOUND):**
  - Add the two commands to the table: the first as a miss and the second as an R2 hit.
  - Add a `steps` red twin that removes ` && openers.has(s.opener)`.
  - Raise the line count.
- **Left-shift gate:** As for M3: every guard clause in the walk gets a removal twin and a row in each direction it decides. This is the `rule-stated-with-no-check-that-fails` class.

## LOW

### L1. Spec 10 says the new arm covers AC6 and AC7, but two of their clauses have no row (id 9)

- **Where:** `tools/hooks/scratch-guard.test.sh@d153adda:2042`, against the New-arm line at `memory/builds/aTetheredBrood/spec/2026-11-26-spec-TOOL-aTetheredBrood-10.md@599298e6:360` and AC6 at line 304 of the same spec.
- **What is wrong:** AC6 names the review's here-string command `read -t 5 <<< "$(tail -f /dev/null)"`, and it is not a row. The only `<<<` in the test file is on the `# <<<` marker comments.
- AC7 requires that `buildCommandView` answers the same view as at the base for every command of the cross. Nothing in the suite compares views; the only mention of `buildCommandView` is the "quoted-text view" twin at line 2065.
- The acceptance ledger (line 20) records both only as scratch probes.
- **Consequence:** The `<<<` form, where `<<` also feeds the opener set, and the `scanHeredocBodies` refactor of `buildCommandView` have no lasting check, while the spec says AC6 and AC7 are covered. The `<<<` command answers R2 today, so behaviour is correct.
- **Fix (skeptic judged it SOUND):**
  - Add `read -t 5 <<< "$(tail -f /dev/null)"` -> R2 as a hit row.
  - Add one verdict line per command of the cross that compares `sg.buildCommandView(c)` with the base algorithm's view, either inlined or read from `git show 0a8c6151:tools/hooks/scratch-guard.js`.
  - Raise the line count to match.
- **Left-shift gate:** A spec's New-arm line names, per criterion, the committed row that discharges it, and a check refuses a criterion whose only evidence in the ledger is an observation. This is the `observed-by-claim-no-arm-discharges` class.

### L2. The hook's state table and the kit README still describe the old `off` heartbeat (id 11)

- **Where:** `tools/process-monitor/procmon-hook.js@f4b48ba7:21`, against the changed test at `tools/process-monitor/procmon-hook.js@f4b48ba7:193`. The README's "Taking it out" step 2 is at `tools/process-monitor/README.md@47c8658c:64`, with the unwiring step at line 67.
- **What is wrong:** Round-1 M2's fix made an `off` heartbeat read as off only while it is at most three ticks old (`hb.mode === 'off' && age <= 3 * hb.tick`). An older one falls to `stale`, and line 268 then calls `tether.py register --watch`.
- The header's closed first-match table still reads `off  its mode is off: one line.`, with no age bound, so it now contradicts the code.
- Under `off`, the watcher writes an exiting beat and exits (tether.py `run_tick`, line 609), and nothing refreshes that beat. So after three ticks, every hook run on a live session registers a watcher again, which exits at once.
- README step 2 assumes that setting `off` stops watchers for good and says nothing of this. The help page was updated; these two were not.
- **Consequence:** Documentation only; behaviour is unchanged. The next person to change the hook will read the header as the hook's closed state set and get the `off` row wrong.
- **Fix (skeptic judged it SOUND):**
  - Change the header line to `off  its mode is off and it is at most three ticks old: one line; an older one is stale.`
  - Add to the README's step 2 that a session still running starts a watcher again every three ticks under `off`, and that each one exits at once until the hook fragments are unwired.
- **Left-shift gate:** When a fix changes a first-match condition, re-read every restatement of that table (header, README, help page) in the same commit. A hook self-test could also parse the header's state table and assert that each row's condition matches the classification it tests. This is the `amendment-leaves-its-other-half-standing` class.

review-shape kind=diff-review round=2 intensity=full at=synth raw=11 confirmed=9 refuted=2 merged=0 unverified=0 blocker=0 high=3 medium=4 low=2 agents=10 out-tokens=111486 trigger=- shape=- efforts=- role-sha=-
review-round round=2 limit=- prior=1 count=3 state=NON-CONVERGENT

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/hooks/scratch-guard.js@d6fb43ad:319 | medium | medium | confirmed | At 5fea1f0cb, scanHeredocBodies' opener `/<<-?\s*(['"]?)([A-Za-z_]...)\1/` (tools/hooks/scratch-guard.js@d6fb43ad:319) matches the last two characters of `<<<` and the `<<shift` inside `$((n<<shift))`. scanExpansions' scanCode (leak-rows.js) records the unquoted `<<` as an opener, then walks that span with scanQuoted(..., quote ''), which ignores single quotes. I ran scanLeaks in the foreground. `grep a <<< hello\ngit commit -m 'docs: never $(tail -f x) here'` gives R2 'tail -f x'. The backtick case gives R2 'tail -f y'. The `$((n<<shift))` case gives R2 'tail -f z'. The base copies (0a8c615 leak-rows.js and scratch-guard.js) return [] for all three, so this diff introduced the false refusal. The hook passes scanHeredocBodies into checkLeak at tools/hooks/scratch-guard.js@d6fb43ad:2392, so the refusal reaches every Bash call. The path is narrow (a here-string or shift, then a single-quoted idiom on a later line) and the effect is one refused command with a message, so medium. The claim that real commands after the span are hidden is pre-existing: `grep a <<< hello\ntail -f log` returns [] at both base and head. | unsound | containment-tested-one-way | class:containment-tested-one-way |
| 2 | security | tools/process-monitor/owner.py@c38580a9:935 | low | - | refuted | The duplication is real: tools/process-monitor/owner.py@c38580a9:874/:880 and :935-936 carry the same two literals. The claimed consequence, a silent miscount if only :874 is reworded, cannot land without a failing check. selftest.py test_tether_counts_no_protected_row_under_a_leftover (around line 2150) reads rule 2's text from fixture row 104, i.e. the :874 copy. It then asserts that PROTECTED_REASON matches every reason exactly when that reason contains the rule-2 text, and that verdicts[617] starts with 'step 3 under leftover 610, 2 '. If :874 alone is renumbered or reworded, the 617 reason no longer contains rule2 and that assertion fails. With low grading, no consequence beyond what the suite already pins. | sound | two-answers-to-one-question | - |
| 3 | correctness | tools/hooks/leak-rows.js@32f7cc74:184 | high | high | confirmed | In scanQuoted, a `$(` inside a heredoc body calls scanCode(i+2, null, true). On its first step, scanCode's span lookup finds the same heredoc span, because its opener is already in openers. It calls scanQuoted again up to span.to and then keeps searching for `)` past the terminator. I ran this in the foreground at 5fea1f0cb. 'cat > watch.sh <<EOF\nLOG=$(pwd)/app.log\ntail -f "$LOG"\nEOF' gives R2, and 'cat <<EOF > r.txt\nBuilt $(date)\nread x < <(sleep 5)\nEOF' gives R1 'sleep 5'. Without the `$(date)` line the same body gives []. Base 0a8c615 gives [] for both, so this diff introduced it. A body of 20000 'echo $(date)' lines after a real `tail -f x` makes scanLeaks and checkLeak throw RangeError, while base returns R2. The hook's try/catch at tools/hooks/scratch-guard.js@d6fb43ad:2393 turns the throw into no hit, so a real leak passes. Writing a script through a heredoc that holds a `$(...)` and then a tail or a process substitution is ordinary, and the brief says such commands must not be refused, so high. | sound | - | new:nested-walk-re-enters-the-span-it-is-in |
| 4 | correctness | tools/hooks/leak-rows.js@32f7cc74:169 | medium | medium | confirmed | tools/hooks/leak-rows.js@6b69a7d2:169 sets opener with text.lastIndexOf('<<', s.from - 1), and line 198 reads a span only when openers.has(s.opener). In the opener line cat <<'EOF' \| sed 's/<</x/' the last `<<` is the one inside the sed quotes. The walk skips single quotes (line 201), so it never adds that index, the span is ignored, and line 203 walks the backtick in the quoted body. Probe at HEAD 5fea1f0cb: scanLeaks on that command returned [{R2,'tail -f log',at:40}], and the same command without the sed returned []. The base 0a8c615 has no scanExpansions, so this diff introduced the defect. The effect is a false refusal of a narrow shape of command, so the grade is medium. | sound | - | new:position-recovered-by-search-instead-of-carried |
| 5 | seams | tools/hooks/leak-rows.js@32f7cc74:198 | high | high | confirmed | In an unquoted heredoc body, scanQuoted (line 184) calls scanCode(i+2, null, true). The first lookup at line 198 finds the same span, because i is inside it and its opener is recorded. It then calls scanQuoted to span.to and keeps walking past the body, so the `)` that closes the substitution is never returned. The body runs on, and scanLevel (line 227) recurses over it. Timed probe of checkLeak on N repeats of `cat <<EOF\nline $(date) j\nEOF\n`: N=10 took 68 ms, 14 took 659 ms, 16 took 2437 ms. The time roughly doubles with each repeat, as the finder said. tools/hooks/scratch-guard.js@d6fb43ad:2392 calls checkLeak on every Bash call. The base has no scanExpansions, so the diff introduced this. A monitoring step can stall an ordinary tool call, but only for scripts with many such heredocs. That is a narrow path, so the grade is high, not blocker. | sound | - | new:nested-walk-re-enters-the-span-it-is-in |
| 6 | verification | tools/hooks/scratch-guard.test.sh@95d98e16:2036 | high | high | confirmed | The generated idle row at tools/hooks/scratch-guard.test.sh@d153adda:2036 is `ls # $(...)`. I made a copy of leak-rows.js with the comment branch at line 204 replaced by a no-op and compared it with the real file. The rows `ls # $(tail -f x \| grep -m1 y)` and `ls # $(read -t 5 < <(tail -f /dev/null))` answered null in both, so the row cannot see the branch. `ls # see \`tail -f log\`` and `ls # "$(tail -f x)"` answered R2 in the copy and null in the real file. In the steps table, 'the comment cut' breaks buildLeakView's comment replace and not scanExpansions' comment branch, so no red twin covers line 204. Both the branch and the row came with this diff. The table certifies comment handling it never exercises, so a regression that refuses ordinary commented commands would ship green. | sound | - | class:fixture-passes-by-finding-nothing |
| 7 | verification | tools/hooks/leak-rows.js@32f7cc74:231 | high | medium | confirmed | The flag is real: at tools/hooks/leak-rows.js@6b69a7d2:231, `unread` is the only thing that lets scanLevel apply R2 to a substitution body below depth 0. I made a scratch copy with `unread \|\|` removed. In that copy `bash -c 'x="$(tail -f y)"'` and `bash -c 'x=`tail -f y`'` both answer null, while the real file answers R2 for each. I ran the committed LEAKJS table (extracted from scratch-guard.test.sh) against the copy: all 50 non-twin rows still answer ok. None of the eight `steps` twins removes `unread`. The only -c row with R2 inside a substitution is the timeout row, which is a miss under both files. So a regression ships unseen. I graded it medium, not high: today's behaviour is correct, and the harm is a missing check, not a wrong result. | sound | - | class:rule-stated-with-no-check-that-fails |
| 8 | verification | tools/hooks/leak-rows.js@32f7cc74:198 | medium | medium | confirmed | I made a scratch copy without ` && openers.has(s.opener)` (tools/hooks/leak-rows.js@6b69a7d2:198). In that copy `echo '<<E'\necho '$(tail -f x)'\nE` answers R2, where the real file answers null: a false refusal of single-quoted text. `# <<'E'\nx="$(tail -f y)"\nE` answers null, where the real file answers R2: a missed refusal. Run against the copy, the committed table keeps all 50 non-twin rows ok, and no twin removes the filter. Both directions can therefore regress unseen. The effect is contained: the current code behaves correctly. | sound | - | class:rule-stated-with-no-check-that-fails |
| 9 | verification | tools/hooks/scratch-guard.test.sh@95d98e16:2042 | low | low | confirmed | Spec 10 line 360 says the new arm in scratch-guard.test.sh covers AC6 and AC7. AC6 (spec line 304) names `read -t 5 <<< "$(tail -f /dev/null)"`, and that command is not a row: grep finds `<<<` in the test file only on the `# <<<` marker comments. AC7 requires `buildCommandView answers the same view as at the base`. The only mention of buildCommandView in the test file is the 'quoted-text view' twin at line 2065, and nothing compares views. Ledger line 20 records the view comparison only as an observation. The `<<<` command answers R2 today, so behaviour is correct. The defect is a coverage claim with no lasting check. | sound | - | class:observed-by-claim-no-arm-discharges |
| 10 | intent | tools/process-monitor/selftest.py@b3ec3e7c:506 | medium | - | refuted | Pre-existing, so out of scope. At base 0a8c6151, tools/process-monitor/selftest.py main() (line 495) already ran every test_* in globals() and failed only on a FAIL. The base has no FLOOR or floor of any kind (grep finds none), and the leg entry in tools/gate-legs.json carries no assertion floor either. Every arm in this suite, old or new, could already be deleted or renamed without the leg going red. The diff adds arms to that suite but does not create the floorless shape and does not make it reachable. The spec's 'none' in the New arm lines is accurate: this suite has no floor to raise. | sound | floor-left-below-the-arms-it-guards | - |
| 11 | intent | tools/process-monitor/procmon-hook.js@f4b48ba7:21 | low | low | confirmed | The diff changed procmon-hook.js line 193 to `hb.mode === 'off' && age <= 3 * hb.tick`, so an older off beat now falls through to the stale branch on line 194. Line 268 treats 'stale' as lost and calls runRegister (`tether.py register --watch`). The header's closed first-match table at line 21 still reads `off  its mode is off: one line.`, with no age bound, so it now contradicts the code. Under off, tether.py run_tick (line 609) sets status 0, writes an exiting beat and the watcher exits. Nothing refreshes that beat, so after 3 ticks every hook run on a live session re-registers a watcher, which exits at once. README step 2 at line 64 is silent about this. The effect is limited to documentation, and behaviour is unchanged. | sound | amendment-leaves-its-other-half-standing | class:amendment-leaves-its-other-half-standing |
