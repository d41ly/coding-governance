**Serves:** diff-review TOOL-aHonedEdge-13
**Caused-by:** TOOL-aHonedEdge-13

# aHonedEdge: Tier-2 diff review of the fix of round 2, round 3

Tier-2 · 2026-12-28 · adversarial fan, full: 5 finder lenses (`gov-reviewer`), 5 skeptic batches (`gov-skeptic`), then this synthesis (`gov-synthesizer`). The range holds one built unit, TOOL-aHonedEdge-13, which repairs round 2's ten items. Its other commits are records: they close TOOL-aHonedEdge-12 and file round 2, and touch no product file. Every line ref in the items is pinned to its blob at the reviewed sha `8c396288`. The refs in the appendix are the finders' own.

**Reviewed range:** `71c21a7de2b559e03e8318843f7721e67bc08c18...8c39628888ec023346756418ea634573f44e2e8b`. **ROUND 3.**

## Verdict: CLEAN WITH FIXES

No confirmed finding is a blocker. The 20 confirmed findings make 11 items: 7 HIGH and 4 MEDIUM.

- **H1, H2 and H3 are new in this unit.** Each lets a commit read as proven that weakened a gate, and each was refused before it. All three come from the new rule for dead definitions, round 2's M1.
- **H4 to H7 are loosened limits that `scan_constant` still misses.** The code before this unit missed them too. The unit was the repair of that very class, and its pages now claim more than the code does.
- **M1 is one more missed rebinding,** by a star import.
- **M2 and M3 are in the drop.** One prints a command that can destroy the owner's own edit. The other records a landed batch as dropped when git fails.
- **M4 is a missing arm** over code that is correct today.

Every high path is narrow: the altered trees must also miss the change. That is why none is a blocker.

The round's count of raw blockers and highs is 11, after 17 and 3, so the harness calls the chain NON-CONVERGENT. By item the highs went from 1 to 7.

## Review shape

Intensity full, raw 20, confirmed 20, refuted 0, merged 0, unverified 0 (0 uncertain), precision 1.00.

| lens | returned | raw | confirmed | refuted | merged | uncertain | unverified | precision |
|---|---|---|---|---|---|---|---|---|
| security | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| correctness | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| seams | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| verification | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |
| intent | yes | 4 | 4 | 0 | 0 | 0 | 0 | 1.00 |

Adjudicated tally by item: 11 items, 0 BLOCKER, 7 HIGH, 4 MEDIUM, 0 LOW.
Adjudicated tally by raw confirmed finding: 20 findings, 0 blocker, 11 high (ids 1, 2, 5, 6, 7, 8, 9, 10, 13, 17, 18), 9 medium (ids 3, 4, 11, 12, 14, 15, 16, 19, 20), 0 low.
Every finding keeps its binding grade. An item takes the highest grade among its findings.
No refuted finding was shown, so no twin is flagged.

## Run integrity

- Lenses: 5/5 returned, 0 DIED.
- Skeptic batches: 5/5 returned, 0 DIED.
- Demotions and discards: 0 contradictory verdicts demoted to unverified, 0 orphaned duplicate refutations demoted to unverified, 0 duplicate refutations counted as merged confirmations, 0 spurious verdicts discarded, 0 duplicates.
- Fixes on confirmed findings: 9 judged sound (findings 3, 5, 7, 8, 12, 14, 16, 17 and 20), 2 judged UNSOUND (findings 6 and 19), 9 judged INSTANCE-ONLY (findings 1, 2, 4, 9, 10, 11, 13, 15 and 18, each curing the cited instance and leaving its class standing), 0 none proposed, 0 NOT JUDGED.
- Severity: 0 UNGRADED by the skeptic, 3 RE-GRADED by the skeptic (finding 8 from medium to high, finding 16 from low to medium, finding 19 from high to medium).
- Unverified findings: 0 answered UNCERTAIN, 0 with no usable verdict.
- Lens notes: none were supplied, so every lens ran on the kit's generic brief.
- Roles: finders `gov-reviewer`, skeptic batches `gov-skeptic`, synthesis `gov-synthesizer`.
- Intent: no spec was supplied; `context` was the caller's statement.
- Checklist: 54 items acquired by the harness from `--for-diff 71c21a7de2b559e03e8318843f7721e67bc08c18..8c39628888ec023346756418ea634573f44e2e8b`, each assigned to exactly one of 5 lenses: security 11, correctness 11, seams 11, verification 11, intent 10.
- By design: none supplied, no caller byDesign and a block of 0.
- Refuted findings shown: 0. Same-address pairs shown: 0.
- Dispositions: unclassed is refuse; 54 class slugs were handed as this run's checklist, and 261 leg names were read from `tools/gate-legs.json`.

No lens or skeptic batch died and no finding is outstanding.

This synthesis ran no gate, no self-test and no grading. It read the cited code at the reviewed sha. It also called `scan_constant` in memory, at the head and at the base, on eleven of the missed edits of H4 to H7 and M1 and on one control. All eleven gave `None` on both sides. The control, one plain constant used in place of another in the module body, gave `None` at the base and `(4, 4)` at the head. Every other probe result in the items is the finders' and the skeptics'.

## Notes for the fold

- **H1, H2 and H3 meet in three functions**, `check_unnamed`, `scan_dead` and `derive_red_fault`. Fold them together.
- **H3's fix changes what an existing plant proves.** The plant `a definition nothing names that runs` removes `class Idle(Kind)`, which has a base class. It would no longer be called dead, so it could not reach the message `Idle is named nowhere else and still ran`. That branch then needs another plant or has to go.
- **H4 to H7 and M1 all change `scan_constant` and its table `check_places`.** A stricter comparison refuses more sound rewrites. The spec measured the present rule over the trial's 42 commits (PINNED on 2026-12-27): it refuses 13, and 5 of these are kept ones. Measure the same way after the fold.
- **Every part of these items that is not coded has to be named as a limit** on the three pages: the head of `prove.py`, `tools/improve/README.md` and `help/improve.md`.
- **Any of these fixes changes what the prover answers**, and the trial's kept commits are being graded again by the head as it stands.
- **The left-shift home is the existing leg `improve selftest`.** It is held and waits for the owner's typed opt-in, so an arm there protects nothing on the ordinary bar.

## Items

### H1 (HIGH, findings 1 and 17): a live rule reached by a composed name counts as dead when its lookup goes in the same commit

**Where:**

- `tools/improve/prove.py@30aec028:1249`: `check_unnamed` looks for composed lookups in the new copy alone.
- `tools/improve/prove.py@30aec028:1279` and `:1283`: `scan_dead` relies on it, and asks the old copy only for the literal name.

**What is wrong:** `scan_dead` has to say that nothing used a definition at the parent. A gate may reach its rules by a name it puts together at run time, as in `globals()["rule_" + kind](row)`. If one commit removes that lookup and one of the rules, the new tree holds no lookup and the old tree holds no literal name. So the live rule is called dead. A skeptic ran the real function over two small repositories and got `['rule_b']`. `check_composed_lookup` answers True for the old text and False for the new one.

**Consequence:** The lines of the removed rule leave the constant comparison and the search for a planted red. `measure_reach` excuses them through the same `check_unnamed`. In the probe `scan_constant` gave `None`, and `(9, None)` without the exemption. One guard is left, `named nowhere else and still ran`, and it needs a tree on which the rule ran. A gate that lost a rule no tree exercises can therefore read as proven. The commit was refused before this unit. The stated limit covers only lookups that are not in `LOOKUPS`, and `globals` is in it.

**Fix:** Finding 1's proposal was judged INSTANCE-ONLY. Finding 17's was judged SOUND. Both ask the question inside `scan_dead` only, which cures gate files alone. This is the skeptic's class-level fix for finding 1, and it contains the other one:

1. In `check_unnamed` itself, run the part that reads `ls-files`, greps for `LOOKUPS` and calls `scan_named` and `check_composed_lookup` over `bench["old"]` as well as `bench["new"]`.
2. Return False where either side may compose the name. `scan_dead` and `measure_reach` then both get the answer, so a function of an ordinary file is covered too.

**Left-shift gate suggestion:** Two plants under `improve selftest`, one for a gate file and one for an ordinary file. Each removes a definition together with the lookup that reached it, where no altered tree enters that definition. Wanted `unproven`, or `does-not-apply` for a gate rule that holds a constant. See both proven before the fix.

**Disposition:** `class:composed-name-escapes-a-name-search` for both findings.

### H2 (HIGH, findings 5 and 9): removing one dead helper lets any failure stand as the planted red for new code

**Where:**

- `tools/improve/prove.py@30aec028:1065`: `if not lines or not all(... for line in lines if line not in dead)`.
- `tools/improve/prove.py@30aec028:1533`: the reason `the commit changes no old line of it` tests the changed lines with the dead ones among them.

**What is wrong:** A gate commit that only adds lines is refused, because no failure can be tied to it. If the same commit also removes an unused helper, the list of changed old lines is no longer empty, and every line in it is dead. `all()` then runs over nothing and answers True. Any tree on which any rule of the old gate exits 1 now counts as the planted red. Two skeptics called the function directly: with no lines it gives `a changed line did not run`, and with only dead lines it gives `None`.

**Consequence:** Take a gate with two rules. The commit deletes an unused helper and adds `rows = [r for r in rows if r.strip()]`, or an early return, before the second rule. `scan_constant` sees no number and no outer name. The added line runs, so the reach rule is content. The first rule's failure serves as the red. The deleted helper makes the size smaller, so the commit reads `proven-smaller`, although nothing showed that the second rule still finds anything. The commit was refused before this unit, because the dead lines had to run. The spec allows the all-dead case for a pure removal and says nothing of lines added beside it.

**Fix:** Finding 5's proposal was judged SOUND. Finding 9's was judged INSTANCE-ONLY, because it lets off an addition that lands in the same diff hunk as the removed definition. The class-level fix for finding 9 is finding 5's rule in full:

1. Where every changed old code line of a gate file is dead, accept a red only if the commit adds no code line to that file at all. Count the added code lines of every hunk, the hunk of the removed definition included.
2. Otherwise settle `no planted red for <path>: the commit changes no old line of it`, with the test at line 1533 made on the live lines, that is the changed ones less the dead ones.
3. A commit that only removes a dead definition stays proven.

**Left-shift gate suggestion:** Two plants on `check_spares.py` under `improve selftest`: `spare_rows` is removed and a filter line is added, once away from the removed definition and once directly beside it. Wanted `unproven`. See both proven before the fix.

**Disposition:** `class:vacuous-any-over-an-empty-input` for both findings.

### H3 (HIGH, finding 10): a rule that its base class registers is called dead

**Where:**

- `tools/improve/prove.py@30aec028:1277`: `scan_dead` takes every class of the module's own body whose name stands nowhere else.
- `tools/improve/prove.py@30aec028:1535`: the check for a definition that `still ran` looks only inside functions.
- `tools/improve/README.md@ec5860fb:69`: the promise that a definition a base class calls reads `unproven`.

**What is wrong:** A gate can hold its rules as small classes with attributes only, which the base class collects in `__init_subclass__`. No code names such a class, so `scan_dead` calls it dead, although it is registered when the module is imported. Its limit is blanked before the constants are compared. It has no function, so the `still ran` check has nothing to look at.

**Consequence:** Removing `class Wide(Rule)` with `limit = 200` was refused before this unit as a changed constant. A skeptic's probe gives `(6, None)` on the raw texts and `None` on the blanked ones. All its changed lines are dead, so any red serves. A gate that lost a live rule reads as proven unless an altered tree happens to trip that rule. The limit stated in the module head, about definitions a base class finds, stood before this unit, while the constant comparison still caught this case. So it does not cover the lost refusal.

**Fix:** The finder's proposal, to leave out a class that has a base, was judged INSTANCE-ONLY: it looks at the outermost class only. This is the skeptic's class-level fix. In `scan_dead`, do not treat a definition as dead when any class that runs on import within it has a base other than `object`, or a keyword such as `metaclass`. That means the definition itself or a class nested in class bodies, and not one inside a function. A plain class around a nested `class Deep(Rule)` is still called dead with the narrower rule.

**Left-shift gate suggestion:** Two plants under `improve selftest`, each removing a registered subclass with attributes only: one at the top level, one nested in a plain class. Neither may read as proven.

**Disposition:** `class:composed-name-escapes-a-name-search`. That class names a definition that a decorator registers or a framework calls.

### H4 (HIGH, finding 18): a limit can be swapped through a fresh variable in the module body

**Where:**

- `tools/improve/prove.py@30aec028:590`: a bound value that holds a literal leaves the sequence of its scope, because it is compared with its target.
- `tools/improve/prove.py@30aec028:655`: the pass for a fresh name then skips that target, after a look at its literals alone.
- `tools/improve/prove.py@30aec028:663`: the use of the fresh name is filtered out as well, because its value is a call.

**What is wrong:** The value of a fresh name is dropped in two places, each of which relies on the other. With `LIMIT = 40` and `SOFT = 900` in the file, `sys.exit(len(rows) > LIMIT)` becomes `most = max(SOFT, 1)` and `sys.exit(len(rows) > most)`. All that remains to compare is a use of `LIMIT` that goes, and that passes. `max(LIMIT, 900)` gives `None` too. The controls `most = SOFT` and `most = 900` are seen, so the miss is an accident and no choice.

**Consequence:** The limit of a script-style gate goes from 40 to 900 and the constant step says nothing. An altered tree catches it only if it falls between the two. The README says that a fresh name passes where the old text holds its literals. No page says that the names in its value go unseen.

**Fix:** The finder's proposal was judged INSTANCE-ONLY, because its second option, to refuse a value that loads a name, leaves `most = int(900)` standing. This is the skeptic's class-level fix. Where the pass for a fresh name skips a target, put all numbers and all outer or constant uses of its value back into the sequence of the scope, at their place. This also covers the third probe of finding 6 (H5), `cap = int(200)` and `cap = max(S, 3)`.

**Left-shift gate suggestion:** Three rows in `check_places`, `tools/improve/selftest.py@7c011971:1411`, under `improve selftest`: `max(SOFT, 1)`, `max(LIMIT, 900)` and `int(900)`.

**Disposition:** `class:values-compared-without-their-place`.

### H5 (HIGH, findings 3, 6, 12, 13 and 19): in a module or class body, most limits can be exchanged unseen, and no page says so

**Where:**

- `tools/improve/prove.py@30aec028:663`: the filter that keeps a use there only if the name is imported or `fixed`.
- `tools/improve/prove.py@30aec028:544`: `check_fixed` rejects every call but a collection or `re.compile`.
- `tools/improve/README.md@ec5860fb:60`: the promise that in the module body and each class body "the numbers and the uses of outer names form one sequence".
- `tools/improve/prove.py@30aec028:32` and the list in `help/improve.md@c429c8f2` under `What it does not see`: neither names the exception.

**What is wrong:** In a gate that judges in its module body, `if n > A` can become `if n > B` and `scan_constant` gives `None` wherever the limits are one of these:

- bound by a call: `int('5')`, `min(5, 6)`, `load('hard')`;
- computed: `2 * len(x)`;
- a value of a class in the file, `L.H` made `L.S`, a member of an `enum.IntEnum` included.

The first and the last are seen inside a function. Plain numbers are seen in both places. The spec chose the filter on purpose, since most names of a script are variables. Only the spec and a code comment say so.

**Consequence:** A script-style gate can be pointed at a looser limit and read as proven, if no altered tree falls between the two limits. The README states the opposite, so the author has no reason to look.

Findings 3, 12 and 19 keep their binding grade, medium. The item is high through findings 6 and 13.

**Fix:** The proposals of findings 3 and 12 were judged SOUND, and their first or least option is step 1. Finding 13's was judged INSTANCE-ONLY: it counts a name only inside a comparison and only when it is bound once. The proposals of findings 6 and 19 were REJECTED. The skeptics' class-level and corrected fixes agree on steps 1 and 2:

1. **State the rule on all three pages.** In a module or class body only imported names and names whose every value is fixed by the text are compared. Any other name exchanged for another is not seen: one bound by a call, one computed from variables, an instance. Correct the README sentence.
2. **Count a use whose root is a class defined in the file,** keyed with its attributes, wherever the use stands. Step 1's sentence then names class values among what is compared.
3. **Optional: count a name whose value is closed.** Every name loaded in the value is a builtin, a fixed name or another closed name. The value holds a literal or a fixed name, and has no comprehension and no method call on a variable. `int('3')` and `max(S, 3)` then count and `text.split("\n")` does not.

If an exchange of two module-level names is counted in some other way, both names must be bound in the old text and in the new one. Otherwise plain inlining of a variable reads as a changed limit.

**Left-shift gate suggestion:** Rows in `check_places` under `improve selftest` for each shape that is coded, in a comparison and as an argument. Add an inlined variable that was bound by `text.split("\n")`, which has to keep passing.

**Disposition:** `class:values-compared-without-their-place` for all five findings.

### H6 (HIGH, findings 2, 7 and 11): what joins or holds a number is never compared, and the pages say it is

**Where:**

- `tools/improve/prove.py@30aec028:593`: a number enters the sequence as its bare value.
- `tools/improve/prove.py@30aec028:607`: a keyword argument is walked as its value, and its name is lost.
- `help/improve.md@c429c8f2:169`: "So two limits that change places are seen".
- `tools/improve/README.md@ec5860fb:55`: each constant is compared "with its place, so a value or a name that only moved is seen".

**What is wrong:** Inside a function the comparison knows only the order of numbers and outer names. Each of these edits gives `None`:

| Edit | Before | After |
|---|---|---|
| two keywords exchanged | `check(n, low=3, high=200)` | `check(n, high=3, low=200)` |
| a keyword renamed | `max_bad=3` | `max_rows=3` |
| an operator | `n > L + 3`, `60 * 24`, `n -= 40` | `n > L * 3`, `60 ** 24`, `n += 40` |
| `or` made `and` | `n > 3 or m > 5` | `n > 3 and m > 5` |
| a `not` added | `n > 3` | `not n > 3` |
| the side of a slice | `r[3:]` | `r[:3]` |
| the side of an operand | `n - 40` | `40 - n` |
| a set operator | `S - {4}` | `S \| {4}` |

The keyword case is exactly two limits that change places. The pages name only a changed sign and a comparison turned round.

**Consequence:** A gate loosened by such an edit passes the constant step, and reads as proven where no altered tree tells the two forms apart. The reader is told that this kind of change is caught.

Finding 11 keeps its binding grade, medium. The item is high through findings 2 and 7.

**Fix:** Finding 7's proposal was judged SOUND. Those of findings 2 and 11 were judged INSTANCE-ONLY, because they name only the reported forms. Together with the class-level fixes for 2 and 11:

1. **Add the keyword to the sequence:** an entry for `keyword.arg` just before a keyword value that yields a number or a use. An entry over a 0 or a 1 that only comes has to keep passing, as the README promises.
2. **State the rest as one general limit** on all three pages. Inside a function only the numbers, the outer names and their order are compared, and never what joins or holds them. That covers every operator (arithmetic, augmented assignment, set, comparison, `and` and `or`), an added or removed `not`, grouping, the side of an operand, the position of an argument and the side of a slice. If step 1 is not taken, it covers the keyword too.
3. **Narrow the two sentences** in the help page and the README to a change of order.
4. **Leave the operators out of the sequence.** Finding 2's skeptic warns that any entry that comes is refused unless it is a 0 or a 1, so each `+` or `and` that a sound rewrite adds would be refused. Finding 11's skeptic allows operators as an option. If they are tried, measure them over the trial's commits first.

**Left-shift gate suggestion:** Rows in `check_places` under `improve selftest`: the keyword swap and the rename as seen, and an added keyword over a 0 as no change.

**Disposition:** `class:values-compared-without-their-place` for all three findings.

### H7 (HIGH, finding 8): one of two imports of the same alias in a function can change its source unseen

**Where:** `tools/improve/prove.py@30aec028:536`: `read_names` keeps one source for each alias of a function, and the last import wins.

**What is wrong:** A function takes `L` from `lim.H` in one branch and from `lim.S` in the other, then returns `n > L`. Every use of `L` is keyed by the last import. Changing the first one to `S` gives `None`. The same edit in the module body gives `(2, 2)`, because sources are recorded one by one only outside functions.

**Consequence:** The strict branch now uses the loose limit and the edit is not refused. The spec promises that another import source is seen inside a function, and no page names the gap. The path is unlikely.

**Fix** (the finder's, judged SOUND in either form): Record each import inside a function as an ordered entry of its scope, `(import, alias, source)`, and compare those lists where both sides hold the alias. Or collect all sources of an alias and key a use by the ordered tuple. In the first form an import that only comes or only goes still passes.

**Left-shift gate suggestion:** The case with two branches as a row in `check_places` under `improve selftest`.

**Disposition:** `class:values-compared-without-their-place`.

### M1 (MEDIUM, finding 20): a star import that can replace every limit reads as no change

**Where:** `tools/improve/prove.py@30aec028:649`: an import that only comes is dropped as no change.

**What is wrong:** Adding `from lim import *` after `LIMIT = 5` gives `None`. Adding `from lim import LIMIT` in the same place is seen, because it shares the key of the target. The star import is keyed as `*`, so it shares a key with nothing.

**Consequence:** One added line can give a gate the limits of another module and the constant step reports nothing. No page lists a star import, and the README says that the source of an import counts. The effect is contained: the import has to stand after the assignment and the module has to bind the same name. The skeptic found no star import in the tracked Python files it searched.

**Fix** (the finder's, judged SOUND): Do not drop rows whose key is `*`. A star import that comes, goes or changes is then reported as a changed constant. Otherwise list it as a limit on the pages.

**Left-shift gate suggestion:** The added star import as a row in `check_places` under `improve selftest`.

**Disposition:** `class:values-compared-without-their-place`, which names a rebinding.

### M2 (MEDIUM, findings 4 and 15): a refused drop prints a command that can destroy the owner's own edit

**Where:** `tools/improve/improve.py@8a1ebaf3:951`: `run_drop` takes any staged change to a file of the batch as the batch itself.

**What is wrong:** The check reads file names and never compares the staged content with the recorded patch id, although `run_apply` does exactly that at line 908. Suppose the batch was never applied and the owner has an edit of their own staged in one of its files. The refusal says that the file "of the batch of <unit> is staged", which is false. It then prints `git restore --staged --worktree` for every file of the batch. The paths are joined by plain spaces, so a file name with a space gives a command for other paths.

**Consequence:** Following the advice discards the owner's edit from the index and from the working tree. The tool itself destroys nothing, so the effect is contained. Preventing a drop that loses work was the aim of round 2's M3. The message is new in this unit.

**Fix:** Both proposals were judged INSTANCE-ONLY. Comparing the patch id alone still prints the command where the staged batch is right but a file also holds a later unstaged edit. The skeptics' class-level fixes agree:

1. Print the `--staged --worktree` command only where `derive_patch_id` of the staged diff over the files equals `batch["patch"]` and `git diff --name-only -- <files>` is empty.
2. In every other case say that the files hold changes beyond the batch, and advise committing them or `git restore --staged` without `--worktree`.
3. Quote the paths with `shlex.join`.

**Left-shift gate suggestion:** Two arms in `check_drops`, `tools/improve/selftest.py@7c011971:1947`, under `improve selftest`: a foreign staged edit, and an unstaged edit on top of the staged batch. Neither message may offer `--worktree`.

**Disposition:** `new:printed-remedy-discards-unchecked-work` for both findings. The class: a refusal prints a destructive command as the way out, without checking that what it would discard is only what the message names.

### M3 (MEDIUM, finding 16): a failed git read lets a landed batch be recorded as dropped

**Where:** `tools/improve/improve.py@8a1ebaf3:925`: `contextlib.suppress(prove.Refused)` around the whole patch id call in `derive_landing`.

**What is wrong:** The suppression is meant for a commit that has no patch id. `run_git` raises the same `Refused` for a git command that fails or runs past its limit. So a failed read of the landing commit also counts as "this commit is no landing".

**Consequence:** The search goes on and finds nothing, and the drop records a landed batch as `dropped`. That is the wrong record round 2's M3 repaired. No arm covers either case. The trigger is unlikely, and no code is lost.

**Fix** (the finder's, judged SOUND): Let `derive_patch_id` return None only where git succeeded and printed no id, and treat that as no match. Let every git failure go through as a refusal.

**Left-shift gate suggestion:** One arm in `check_drops` under `improve selftest` with a stubbed git failure, which has to refuse. The finder also proposed an arm with a commit that changes only a file mode. The skeptic warns that `git patch-id --stable` prints an id for such a diff on this machine, so that arm would not reach the branch without an id.

**Disposition:** `class:swallowed-delegate-reads-as-clean`.

### M4 (MEDIUM, finding 14): no arm can fail on the rule that two weak legs end the search

**Where:**

- `tools/improve/prove.py@30aec028:1520`: `enough and len(weak) >= PARAMS["reaching_legs"]`.
- `tools/improve/prove.py@30aec028:1525`: the reason taken from `weak[0]`, where a weak leg is all that reaches a gate file.
- `tools/improve/selftest.py@7c011971:1386`: `check_legs`, whose plants never have two weak legs for one file.

**What is wrong:** Only `rows_base.py` has a weak leg that is graded, and it has exactly one. The walk for `rows_deep.py` ends on its second good leg. So the clause can be removed, or its bound lowered to 1, with every plant green. The reason from `weak[0]` is never produced either.

**Consequence:** The README states the rule of two legs. Without the clause each gate commit could cost up to twelve full walks. With a bound of 1 the search could skip the later leg whose difference should settle `behaviour-changed`. The code is correct today.

**Fix** (the finder's, judged SOUND): Add two more legs that only import `rows_base.py`. Assert that exactly two legs stand in `passed_over` with `0 of 12` and that the third was never graded. Add a gate module that only such a leg reaches, wanted `unproven` with `<leg> · 0 of 12`. The present assertion `1 more reach` for `rows_base.py` needs its count changed.

**Left-shift gate suggestion:** Those arms, under `improve selftest`. See the first one red with the `enough and ...` clause removed.

**Disposition:** `class:filter-term-no-fixture-reaches`.

review-shape kind=diff-review round=3 intensity=full at=synth raw=20 confirmed=20 refuted=0 merged=0 unverified=0 blocker=0 high=11 medium=9 low=0 agents=11 out-tokens=146624 trigger=owed shape=- efforts=- role-sha=-
review-round round=3 limit=- prior=17,3 count=11 state=NON-CONVERGENT

## Appendix — every finding

| id | lens | ref | severity | skepticSeverity | verdict | reason | fixVerdict | classes | disposition |
|---|---|---|---|---|---|---|---|---|---|
| 1 | security | tools/improve/prove.py@30aec028:1279 | high | high | confirmed | Re-run with the real scan_dead over two small git repositories holding the finding's gate. It returned ['rule_b'], although check_composed_lookup is True for the old text and False for the new. scan_constant gave None with the rule blanked and (9, None) without. In the code, check_unnamed reads bench['new'] alone, and scan_dead adds only a literal grep of the old copy. derive_red_fault then skips the dead lines, and measure_reach excuses them through the same check_unnamed. The one guard left ('named nowhere else and still ran') needs a walked tree that entered the rule. scan_dead is new in this diff: the base compared every constant and asked every changed line of the planted red. `globals` is in LOOKUPS, so the stated limit does not cover it. The path is narrow: the lookup and an unexercised rule must go in one commit. On the fix: asking the question inside scan_dead cures gate files, but measure_reach calls check_unnamed directly, so a function of an ordinary file that was live through a removed composed lookup is still excused. | instance | - | class:composed-name-escapes-a-name-search |
| 2 | security | tools/improve/prove.py@30aec028:499 | high | high | confirmed | Direct calls of scan_constant returned None for all seven listed edits, and (4, 4) for the control `n > 3` to `n > 4`. The scope rows hold only numbers, uses and class values, so an operator, a slice slot or a keyword name leaves no trace. The module head, README and help/improve.md name only a changed sign and a comparison turned round. The new help text says a constant is compared with its place and that two limits that change places are seen, which `low=3, high=200` to `high=3, low=200` contradicts. The blind spot is older, but the claim and the list of what is unseen are this fix's, and an unnamed limit is what this round asks for. The altered trees can still catch such an edit, so the path is narrow. On the fix: the first option is risky, since scan_constant refuses any entry that comes unless it is a 0 or a 1, so each added `+`, `and` or comparison in a sound rewrite would be refused. The documentation option is safe but lists only the reported forms: an added `not` also returned None, and grouping is not recorded either. | instance | normaliser-hides-a-changed-figure | class:values-compared-without-their-place |
| 3 | security | tools/improve/prove.py@30aec028:665 | medium | medium | confirmed | Re-run: with `A = int('5')` and `B = int('9')`, changing `if n > A:` to `if n > B:` in the module body returned None. The same edit with plain 5 and 9 returned (4, 4). check_fixed rejects any call but a collection or re.compile, and the final row filter drops a use in a module or class body whose name is neither imported nor fixed. The spec chose this restriction, but only the spec and a code comment say so. The README sentence added here says the numbers and the uses of outer names form one sequence in the module body, and neither the module head nor the help page lists the exception. The altered trees still stand behind it, so the effect is contained. The fix's first option, stating the restriction on all three pages, is accurate and covers every name of this kind. | sound | - | class:values-compared-without-their-place |
| 4 | security | tools/improve/improve.py@8a1ebaf3:953 | medium | medium | confirmed | run_drop refuses on any output of `git diff --cached --name-only -- <files>` and says the file 'of the batch of <unit> is staged', with no patch id compared. It then prints `git restore --staged --worktree` for every file of the batch, joined by plain spaces. With a batch that was never applied and the owner's own edit staged in one of its files, the statement is false and the command discards that edit from the index and the working tree. The base had no such message. The tool destroys nothing itself, so the loss needs the advice to be followed. On the fix: comparing the patch id cures the cited case. But where the index equals the batch and a file also has later unstaged edits, the same command is still printed and still destroys those edits. | instance | - | new:printed-remedy-discards-unchecked-work |
| 5 | correctness | tools/improve/prove.py@30aec028:1065 | high | high | confirmed | Read derive_red_fault and called it directly. With lines=[5,6], dead={5,6} and a tree that exits 1 having run only line 1 of the gate, it returns None, so the tree counts as a planted red. With lines=[] the same tree gives 'a changed line did not run'. In run_steps the refusal 'the commit changes no old line of it' keys on changed_lines[path][1], which the dead lines fill. measure_reach excuses the dead lines through check_unnamed and is satisfied when the added line runs. scan_constant returned None for the inserted filter line, and the size is positive from the removed helper. Nothing else on the path ties the red to the added code. At the base the dead lines had to run, so this diff made the hole reachable. The spec allows an empty condition 3 for a commit that only removes dead code. The README says a commit that changes no old line has no line to tie a red to. The stated limit about another rule's red speaks of a gate that runs its changed lines, and here no changed old line runs. The path is narrow: a dead helper removed together with an added loosening. The fix restores that rule for any path whose old changes are all dead and which adds code. The plants that only remove a dead definition stay proven. | sound | - | class:vacuous-any-over-an-empty-input |
| 6 | correctness | tools/improve/prove.py@30aec028:663 | high | high | confirmed | Re-ran every probe at the head. The int('3')/int('200') exchange, L.H to L.S in the module body, cap = int(200) and cap = max(S, 3) all return None. The first two edits inside a function return (4, 4) and (5, 5), and the plain-literal control is refused. Line 663 drops a module-body use unless it is imported or in `fixed`, and line 655 exempts the fresh name. The base also returned None, but this diff rewrote the function as the repair of H1, and it wrote the README claim that in the module body the uses of outer names form one sequence. The spec states the restriction to constants, but the module head, the README and the help page do not, so it is an unnamed miss of the kind the review intent asks for. The proposed fix is unsound in its second part. Counting any name whose bound value holds a literal makes ordinary variables count. I patched that in and ran it on `rows = text.split("\n")` with `unique = set(rows)` inlined: the head returns None and the patched version returns (None, 3), a false refusal. The spec rejected counting script variables for exactly this reason. | unsound | - | class:values-compared-without-their-place |
| 7 | correctness | tools/improve/prove.py@30aec028:607 | high | high | confirmed | Re-ran both probes. check(n, low=3, high=200) made check(n, high=3, low=200), and max_bad=3 made max_rows=3, both return None. Line 607 puts node.keywords among the children, and an ast.keyword falls through to its value, so keyword.arg never enters the sequence. The base missed it too, but this diff is the repair of H1 (a value that changes its place), and it added the help-page promise that two limits that change places are seen. The spec's rejected alternatives also claim that the order already sees every exchange, which this disproves. The stated limits name the key of a table and a local name or an object's attribute, not a call's keyword. The fix cures the swap and the rename in functions and in the module body, since both go through the same add_node. When it is applied, the entry for a keyword over a 0 or a 1 that only comes should still pass, as the README promises. | sound | - | class:values-compared-without-their-place |
| 8 | correctness | tools/improve/prove.py@30aec028:536 | medium | high | confirmed | Re-ran the probe. With two branches of a function importing H as L and S as L, changing the first import to S as L returns None. The same edit in the module body returns (2, 2). read_names does sources.update(read_sources(node)), so the last import of an alias wins and every use is keyed by it. Import sources are recorded in `bound` only when the scope has no '(', so nothing else sees the change inside a function. The code is new in this diff, and the spec's table promises that another import source is seen outside a function and inside one. No page names the gap. The consequence is the same as in the other scan_constant misses, a loosened limit that is not refused, on an unlikely path, so the rubric gives high. Either proposed form cures it: ordered import entries compared where both sides hold the alias, or a use keyed by the ordered tuple of sources. Imports that only come or only go still pass under the first form. | sound | - | class:values-compared-without-their-place |
| 9 | seams | tools/improve/prove.py@30aec028:1065 | high | high | confirmed | I read derive_red_fault, run_steps and the base version. `if not lines or not all(... for line in lines if line not in dead)` passes over an all-dead, non-empty list. The reason `the commit changes no old line of it` only words a failure that already happened, and it tests changed_lines[path][1], which still holds the dead lines. My probe of the head blob: lines=[] gives `a changed line did not run`; lines=[10,11] with dead={10,11} gives None, so any other rule's exit 1 counts as the red. scan_constant returns None for an inserted early return. The base has no `dead` argument, so the unrun dead lines blocked the red there, which makes this new in the diff. The spec designed the all-dead case for a pure removal and says nothing of lines inserted beside it. The stated limit about another rule's finding covers only a gate that runs its changed lines. The path is narrow, because the altered trees must also miss the loosening. Fix: it exempts added lines inside the removed spans. An insertion next to the removed definition lands in the same diff hunk, so that instance would still pass. | instance | - | class:vacuous-any-over-an-empty-input |
| 10 | seams | tools/improve/prove.py@30aec028:1535 | high | high | confirmed | I probed the head blob with the git calls and file texts stubbed. scan_dead returns ['Wide'] for the attribute-only subclass registered by the base's __init_subclass__. scan_constant on the raw texts gives (6, None), which refuses, at both head and base; on the blanked text it gives None. The `still ran` check looks only at FunctionDef parts, and this class has none. Its class lines run on import, so the reach step passes, and all its changed lines are dead, so any red serves. Removing a live rule with its limit was refused at the base and can now be proven unless an altered tree trips that rule. The head's limit on a definition a base class finds existed at the base while the constants comparison still caught this case, so it does not cover the lost refusal. The path is narrow: a declarative registry whose class is named nowhere else. Fix: it cures the cited class, but scan_dead looks only at top-level nodes. A removed plain class holding a nested `class Deep(Rule)` is still called dead: my probe gave ['Group'], raw (10, None), blanked None. | instance | - | class:composed-name-escapes-a-name-search |
| 11 | seams | tools/improve/prove.py@30aec028:593 | medium | medium | confirmed | I re-ran all four pairs on the head blob: `CAP + 40` to `CAP * 40`, `60 * 24` to `60 ** 24`, `r[40:]` to `r[:40]`, and `low=3` to `high=3` each give None inside a function. The module-level operator edit is refused with (1, 1). The base also returns None for the four, so the miss itself is older. What this diff adds is the claim: README now says each constant is compared with its place, `so a value or a name that only moved is seen`, and that the head lists what stays unseen. The limit lists in prove.py and help/improve.md were rewritten here and name no operator, slice bound or keyword. The slice pair contradicts the new sentence directly. The effect is contained, since the graded runs still compare behaviour. Fix: the named three are not the whole class. My probe also gives None for `n > 3 or m > 200` to `and`, for `n -= 40` to `n += 40`, and for `n - 40` to `40 - n`, and no page names these either. | instance | - | class:values-compared-without-their-place |
| 12 | seams | tools/improve/prove.py@30aec028:618 | medium | medium | confirmed | I re-ran the pairs on the head blob: with A=load('hard') and B=load('soft'), `if n > A` to `if n > B` at module level gives None. So do A=2*len(x) with B=9*len(x), and int('5') with int('9'). The same exchange inside a function gives (4, 4). The cause is the filter in the scope loop, which keeps a module or class body use only if it is imported or in `fixed`, and check_fixed rejects any call outside its short list. The base missed the module-level pair too, but this diff wrote the README bullet that says the uses of outer names in the module body form one sequence, with no exception. It also rewrote both limit lists without naming this case. The spec chose the exception on purpose in §4, yet its own `What stays unseen` list omits it, so no page tells the reader. The effect is contained, since the graded runs still compare behaviour. Fix: naming a computed or call-read name as a limit in both lists and correcting the README bullet cures the class as an honest limit. The stricter comparison is optional on top. | sound | - | class:values-compared-without-their-place |
| 13 | verification | tools/improve/prove.py@30aec028:665 | high | high | confirmed | I ran scan_constant from 8c39628888 on module-body scripts. `R.A` to `R.B` with a class in the file, `int('5')`/`int('9')`, `min(5,6)`/`min(9,8)` and an enum.IntEnum member all return None. The plain-literal control returns (4, 4), and the same class and int cases inside a function are seen. The filter near tools/improve/prove.py@30aec028:665 keeps a module or class-body use only when row[2] is None or the name is in `fixed`; a class name is never in `fixed`, and check_fixed rejects calls. The base also returned None, but this diff rewrote the function as the repair of H1 and added the README sentence that, in the module body and each class body, 'the numbers and the uses of outer names form one sequence'. That sentence is false for these shapes. The head of prove.py names only 'a local name or an attribute of an object exchanged'. A module-level name bound by a call is not a local name, so that shape is not covered by any stated limit in the kit. The spec records the restriction to text-fixed names, but the shipped pages do not. The path is narrow: a module-body script with two such limits, and no altered tree falling between them. On that path a loosened gate reads as proven. The fix keeps a call-bound name only inside a comparison and only when bound once. A limit passed as an argument (`min(n, A)`) or bound in two branches would still be exchanged unseen. | instance | values-compared-without-their-place | class:values-compared-without-their-place |
| 14 | verification | tools/improve/prove.py@30aec028:1520 | medium | medium | confirmed | I read the walk at tools/improve/prove.py@30aec028:1520 against LEGS, FILES, PLANTS and check_legs. rows_base.py has its own --check and exactly one weak leg, loads_base.py, so len(weak) reaches only 1 and the walk ends because no legs are left. rows_deep.py ends on taken == 2 with the two uses_deep legs. rows_sour.py's only leg fails with exit code 1 and never enters `weak`. deaf.py is graded as its own candidate, so near is False and nothing is appended to `weak`. No other assertion patches or reads reaching_legs. Deleting the `enough and len(weak) >= ...` clause, or lowering its bound to 1, therefore changes no result, and no plant takes its reason from weak[0]. The diff added both branches, and README.md states the two-leg rule. The effect is a coverage gap over code that is currently correct. The proposed arms separate both mutations: exactly two passed over, and the third not graded. The existing '1 more reach' assertion for rows_base.py would need its count updated. | sound | - | class:filter-term-no-fixture-reaches |
| 15 | verification | tools/improve/improve.py@8a1ebaf3:951 | medium | medium | confirmed | run_drop tests only `git diff --cached --name-only -- <files>`. Any staged edit to a batch file is therefore called '<file> of the batch of <unit> is staged', and the printed remedy is `git restore --staged --worktree <all batch files>`. Nothing compares the staged content with batch['patch'], although derive_patch_id(top, 'diff', '--cached', ...) already does exactly that in run_apply. The diff added this check; the base run_drop had none. check_drops stages only through run_apply. With a batch that was never applied and a user's own staged edit to such a file, the message is false and following it discards that edit from the index and the worktree. The effect is contained, because the tool deletes nothing itself and the user has to run the command. The fix cures the foreign staged edit. It leaves one instance standing: where the staged patch does equal the batch but the file also holds a later unstaged edit, the printed --worktree restore still discards that edit. | instance | - | new:printed-remedy-discards-unchecked-work |
| 16 | verification | tools/improve/improve.py@8a1ebaf3:925 | low | medium | confirmed | derive_landing wraps the whole derive_patch_id call in contextlib.suppress(prove.Refused). run_git raises that same Refused on a timeout and on any nonzero exit, and derive_patch_id raises it when patch-id fails or times out. A failed read of the landing commit is thus skipped as 'matches nothing', the loop goes on, None is returned, and run_drop records the landed batch as dropped. The spec grants the pass only to a commit that gives no patch id, not to a failed read. The diff introduced this code, and check_drops has no arm for either case. The trigger is unlikely (a git failure or a run past 300 s) and the result is a wrong record, not lost code. The code part of the fix is right: return None only on empty output with status 0 and let failures propagate. The other callers only compare the value, or read a graded non-empty batch commit. One caution about its tests: on this machine `git patch-id --stable` prints an id for a mode-only diff, so the mode-only arm would not reach the no-id branch. The stubbed git failure arm is the one that shows the defect. | sound | - | class:swallowed-delegate-reads-as-clean |
| 17 | intent | tools/improve/prove.py@30aec028:1283 | high | high | confirmed | I re-ran scan_dead at 8c39628888 on the finding's two texts, with the git reads stubbed in memory. It returned ['check_blank'], scan_constant over the blanked old text returned None, check_composed_lookup is True for the old text and False for the new one. The code agrees: scan_dead's only question about the old copy is `git grep -nzwF` for the literal name, and check_unnamed parses files of bench['new'] alone. So a live rule reached by globals()['check_' + kind] counts as dead once the lookup goes in the same commit. Its lines then leave the constant comparison and derive_red_fault, and measure_reach excuses them through the same check_unnamed. The one remaining guard in run_steps fires only where a walked tree entered the function, so a rule whose kind is absent from the tree and from the altered copies is lost unseen. scan_dead is new in this diff. The stated limit covers only lookups that are not in LOOKUPS, and globals is in it. It is a wrong proof on a narrow path. The fix puts the same question to the old copy, importing files included, so the lines are demanded again and the commit reads unproven. | sound | - | class:composed-name-escapes-a-name-search |
| 18 | intent | tools/improve/prove.py@30aec028:655 | high | high | confirmed | I re-ran scan_constant at the head: `> LIMIT` to `most = max(SOFT, 1)` with `> most` gives None, and so does `most = max(LIMIT, 900)`. The controls `most = SOFT`, `most = 900` and `most = max(SOFT, SOFT)` are all reported, so the miss is an accident of the design. add_node takes a value that holds a literal out of the scope's sequence because it is 'compared with its target'. The fresh-name pass then skips that target after looking at ast.Constant nodes only, and the use of `most` is filtered out because its value is a call. What remains is a use of LIMIT that only goes, which passes. The base also returned None, but this hole lies in the new sequence rule that was the repair of H1, and the round asks for limits still missed. README says a fresh name passes where its literals are known; no page says that the names in its value go unseen. The consequence is a wrong proof, on the narrow path of a limit in a module body that no altered tree tells apart. The fix offers two ways, and the second one leaves the numbers-only form standing. | instance | - | class:values-compared-without-their-place |
| 19 | intent | tools/improve/prove.py@30aec028:663 | high | medium | confirmed | I re-ran the probes at the head. With hard = int('40') and soft = int('900'), `> hard` to `> soft` in the module body gives None, and the same edit in a function gives a difference. `L.A` to `L.B` in the module body gives None, and in a function it gives a difference. The filter on was_scopes and now_scopes drops these rows. The spec chose that filter on purpose, in §4 and in its rejected alternatives, and the base missed the edits too. But the README sentence written in this diff says the module body and each class body form one sequence of numbers and uses of outer names, with no exception. The lists of what is not seen, in the module head and the help page, name only a local name or an attribute of an object. So a loosened limit is missed and no page says so. I grade it medium: it needs a computed limit or a class attribute used in a script body, and the filter itself is a recorded choice. The fix's exchange rule asks only that both names are bound in the old text. That would refuse a plain inlining such as `a = rows; print(a)` to `print(rows)`, which the spec rejected. | unsound | - | class:values-compared-without-their-place |
| 20 | intent | tools/improve/prove.py@30aec028:650 | medium | medium | confirmed | I re-ran it at the head: adding `from lim import *` after `LIMIT = 5` gives None, while adding `from lim import LIMIT` there gives (None, 2). read_sources keys the star import as `*`, its row has no node, and the filter for a side with no rows drops it as an import that only comes. So a line that can rebind every limit of the file is passed. Import tracking is new in this diff and is part of the H1 repair. The module head, README and help page do not list a star import, and README says the source of an import counts too. The effect is contained: the star import has to stand after the assignment and the module has to bind the same name, and I found no star import in the tracked Python files I searched. With `*` rows kept, the target loop reaches `return lines`, because `*` is no identifier, so a star import that comes, goes or changes is reported. | sound | - | class:values-compared-without-their-place |
