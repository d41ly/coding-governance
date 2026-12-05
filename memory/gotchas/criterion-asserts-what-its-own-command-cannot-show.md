---
name: criterion-asserts-what-its-own-command-cannot-show
description: an acceptance criterion names a command and then asserts a figure that command never prints, a field nothing the change moves, a state that holds when the scope item is skipped, an absence its own records break by quoting the pattern, an input respelled shorter to pass a join so it no longer probes what its scope item names, an error text its tool never emits, a base run compared with a built run when the two read different HEADs, or a phrase-absence grep that cannot see a phrase wrapped across a line
kind: class
universal: false
cause: method
language: none
platform: any
from: none — names its review by build and round, not by a review record and finding
---

# The criterion names a command that cannot answer it

## Symptom

An acceptance criterion looks rigorous — it names a real command, gives a real number, reads like an
observation. It cannot fail, or cannot pass, in the ways below, and a spec set usually has more than
one:

- **The command does not print that.** The criterion asserts on a per-subject set or a breakdown the
  named invocation never emits, so nobody can run it as written and the nearest printed total moves
  for unrelated reasons.
- **The field is the wrong one.** The criterion asserts on a population that nothing the unit does
  can move, where the thing that actually moves is a different field two lines away. Often a sibling
  criterion then demands the first field stay put, so the two contradict on one number.
- **It holds when the scope item is skipped.** Every clause asserts residue — what still exists —
  rather than removal, so never doing the work satisfies it.
- **Its own records answer it.** A "prints nothing" search with no pathspec spans the spec and the
  ledger that quote its pattern, so it never holds for a correct build, and read loosely it also
  misses a real carrier.
- **The input was respelled to pass a join.** A criterion's literal argument — a fixture path, a
  Python literal, a sourced file — was shortened so a join over the spec would pass, and the
  shortened literal no longer probes what its scope item names: the path a bare basename stands for
  is not the path the command reads, so the criterion fails on a correct build or passes on nothing.
- **It reads what the check reads, and never runs the check.** A criterion that names a scope item
  observes it through a side probe of the table, fixture or file the check grades, so the item is
  certified while the check's own code never runs. A side probe that misreads the input's spelling
  prints nothing, and the criterion still reads as an observation.
- **Its ledger line lands in the commit it observes.** A criterion graded on `HEAD` names a diff
  whose far end is the commit its own ledger line lands in, so that commit does not exist while the
  line is written. The command prints the tree before it, and the line either claims an output
  nobody saw or records another form. A spec audit asks of each such criterion which commit its
  ledger line lands in, and wants a form observable before that commit or a line landing after it.
- **The tool does not say that.** The criterion quotes an error text or an exit status that the
  named tool never produces, often borrowed from a library the tool does not use: a parser's
  "unrecognized arguments" from a tool that reads its arguments by hand. No line emits the text, so
  the criterion cannot pass on a correct build and cannot tell a shipped flag from an absent one.
- **The base run and the built run read different HEADs.** A criterion compares a checker at the
  base with the built checker and wants only the unit's lines to move, but never says what each run
  resolves HEAD to. Run from two checkouts, each grades its own HEAD, so every HEAD-derived line
  moves too and the criterion cannot pass on a correct build.
- **The phrase wraps across a line.** A criterion wants a phrase-absence `grep -c` over a
  hard-wrapped file to print 0 once the phrase is dropped. Wherever the phrase wraps across a line,
  the grep prints 0 at the base as at the build, so the criterion cannot go red.

## Where it bit

One build's spec set produced this five times across two adversarial rounds, and it was the round's
dominant class both times. A drainability proof named two annotations where five survived the unit's
own scope items, and asserted on the judgeable population, which counts specs, three lines above a
criterion demanding that same population stay non-empty. A deletion criterion asserted only that
each edited record still carried its class name, which is true if the deletion never happens. A
prose-only-citation criterion named an orphan count that structurally cannot see the failure mode it
was written for.

Every one of them was written by someone who had just read the code.

A later build's closing review found two more, review items L5 and L6. `TOOL-aOrientedCast-21` AC2
said a line with its run field cut blocks on the charter shape, and the command does not print
that: a line with the field cut whole names no agent and gets the missing-line message instead, and
the deviation lived only in a commit trailer. `TOOL-aOrientedCast-22` AC6 said a search for the old
version marker prints nothing, and its own spec answered the search, since the spec and its ledger
quote the pattern.

One leg keeps being cited for this: `tools/check-testsuite-counts.sh` asserts a suite's SHAPE and
never a count. It runs nothing, and it only reads that a `PASS ($n assertions)` echo, a non-zero
`FLOOR_ASSERTIONS` pin and a reference to that pin exist. A criterion that names it as the witness
that a floor ROSE therefore cannot go red. Observe the suite itself instead: its printed count at
the bar that runs it, and a static count of its arm calls against the pin. It was recorded against
this leg in TOOL-aLoosenedCeiling-1's review (finding 5), TOOL-aJoinedCanon-1's spec audit round 2
(H7), and TOOL-dDerivedDocket-37's G6 spec audit round 1 (H1).

The respelled input bit dGroundRules twice. Finding 37 of its round-4 spec audit named two criteria
whose candidate paths had lost their prefixes, and the unit promoted to close that corruption,
`TOOL-dGroundRules-34`, was itself committed corrupted: commit `b9f7b5c4e` records in its own
trailer that fourteen criterion paths were respelled as basenames before the first commit, because
the paths join of `tools/check-spec-tokens.py` reds a backticked path `git ls-files` cannot resolve.
Its AC11, AC12, AC15, AC16 and AC32 could then never pass — a sourced library by bare name, a
Python literal that no longer parsed, a candidate list missing the depth it named — which the
round-5 audit of units 33 and 34 confirmed as its H3. The join itself is the open ask
`TOOL-aKeyedAnnotation-9`.

The next round copied it. The round-6 spec audit, of units 35 to 43, confirmed as its H1 (review
ids 1, 10 and 20) that TOOL-dGroundRules-40, promoted to repair TOOL-dGroundRules-34, promised its
probes restated whole and copied AC16's stripped PAIRS_SH literal instead: a library sourced by
bare name and two pairs cut to basenames, so the copy printed 127 twice from the root and could
never pass. It landed one round after TOOL-dGroundRules-42 recorded the respelled form, and
TOOL-dGroundRules-43 AC1 inherited it by naming the same literal. Writing a literal whole does not
repair one copied whole from a corrupted source.

The side read bit dGroundRules at its closing diff review, round 1, as item H1.
`TOOL-dGroundRules-44` AC3 read `OVERLAP_PAIRS` in Python, through `TRAP_PROBE`, to certify the row
check of its S2, and never ran the check. On the built tree that read printed nothing because of a
closing quote: the table was then one single-quoted shell string, so its last line ended in the word
disjoint with the string's closing quote attached, and a probe that blanked no single quote matched
no row. The respelled staging was not the cause. The revised `TRAP_PROBE` of `TOOL-dGroundRules-44`
blanks the single quote and lists the row, and a probe that lists the row still never runs the
check. `TOOL-dGroundRules-56`, which runs the row check itself, is the repair.

The commit that holds its own ledger line bit dEasedEffort at its closing diff review, round 1, as
items L1 and L2. `TOOL-dEasedEffort-1` AC3 graded a diff on `HEAD`, its rollout added the line and
then committed, and the line said the command printed four paths on a commit it landed inside, when
`HEAD` was still the commit before and that form printed nothing. AC1 named the same form, the
ledger recorded a `--cached` spelling, and the reason lived only in a commit trailer, as
`TOOL-aOrientedCast-21` AC2's deviation had. A close compares each criterion's command with the form
its ledger line records, and a difference owes a spec amendment or an observation of the named form.

The quoted error text bit dFairHearing at its round-5 spec audit, as item H1, review ids 1 and 11.
`TOOL-dFairHearing-37` AC4 expected the bug-class tool, called on a range with a flag it does not
ship, to exit 2 with argparse's "unrecognized arguments". That tool has no argparse: at `3708a705`
the `--for-diff` branch of its `main`, lines 1335 to 1339, reads one argument and never looks past
it, so the call exits 0 and nothing prints the text. `TOOL-dFairHearing-38` repaired the criterion
to observe what the parser does.

The two HEADs bit aDeferredReader at its closing diff review, round 1, as item M2.
`TOOL-aDeferredReader-1` AC1 ran the base checker in a worktree of the base commit and the built
checker in the built one, and wanted only the `reader coverage` lines to differ. Each run graded its
own checkout's HEAD, so the `arm_summaries` line differed as well and the criterion could not pass as
written. Its spec closed frozen, so `TOOL-aDeferredReader-2` re-observed it with both checkers
reading one repository. That re-observation's `arm_summaries` red-when tripped: `arm_summaries`
resolves its compare base from the kit root, so the base checker still read its own checkout's HEAD
and printed `(origin/main tip)` where the built run printed `(merge-base of HEAD and origin/main)`.
Rev-3 of its spec excluded the `arm_summaries` line by name, left to the `kit-root-threaded`
follow-up.

The wrapped phrase bit aDeferredReader at its closing diff review, round 3, as item 5.
`TOOL-aDeferredReader-3` AC7 at rev-1 wanted `grep -c "one of three shapes"` over `help/policy.md`
and `grep -c "a key passed through any other variable reads as unread"` over the kit README to print
0. Both phrases wrapped across a line, so both greps printed 0 at `915b31f13` too, and the
acceptance ledger counted the phrases over joined lines instead. Rev-2 of its spec restated both
greps over whitespace-collapsed text with a base reading.

## The fix

Make the criterion DERIVE rather than ASSERT. Name the invocation that enumerates the set and have
the criterion PRINT it, instead of typing a count beside the source that owns it. Assert on the
field the command actually moves — check that by running it and changing the thing, not by reading.
And apply the skip test before the criterion lands: if every clause still holds with the scope item
deleted, it is not an acceptance criterion.

Where one criterion covers two failure modes, split it and say which clause catches which. One
number covering both covers neither.

A "prints nothing" search carries a pathspec that leaves out the records quoting its pattern, and a
liveness twin, the same search for the current value, that must list the carriers: a pathspec that
excluded everything would print nothing for both. And a criterion found wrong at build time is
amended where its spec allows, never only in a commit trailer.

A literal is never shortened to satisfy a join. A criterion's argument the paths join of
`tools/check-spec-tokens.py` cannot resolve — a fixture path, a path that does not exist yet, a
Python literal — is spelled whole in a fenced block of the acceptance section of the spec under
`memory/builds/`, outside every criterion bullet, and the criterion names that block. The house rule
of citing a kit file by its basename covers prose only, never a command's argument.

Then run it. Every literal a spec's acceptance section spells that only reads is run
verbatim from the repository root before the spec's commit, and its output is compared with what
the criterion expects. A literal restated from another spec is re-run the same way and
never copied on trust, because a copy carries its source's corruption.

A criterion that names a scope item runs the shipped check on a staged break, whether the checker on
a fixture, a suite function run alone or a `--selftest` flag, and names the suite on a `New arm:`
line. A side read of the check's input never runs the check, so it may sit beside that observation
and never stands in for it.

A criterion that quotes a tool's error text or exit status cites the line of that tool that emits it
at the spec's base, or the scope item that adds it.

A criterion comparing a base run with a built run names what each run resolves HEAD to. Pointing
the base checker at the built repository fixes only the lines derived from the repository. A line
derived from the kit root, such as `arm_summaries`' compare base
(`tools/policy/check_policy.py@24351f3a:510`), still resolves the checker's own checkout. So the
criterion excludes such a line by name, or runs both checkers from one checkout. It compares only
the lines the unit moves, and says which lines it does not compare.

A phrase-absence grep runs over whitespace-collapsed joined lines, as
`tr -s ' \n' ' ' < <file> | grep -c "<phrase>"`, and names its base reading, the same command over
the file at the base, which prints 1.

## Related

[[fixture-passes-by-finding-nothing]] is the same defect one level down, in a test rather than in
the criterion that specifies it. [[two-answers-to-one-question]] is what the wrong-field form
becomes once a sibling criterion contradicts it.

## Its gate

No machine gate, and it is a documented check by construction: deciding whether a criterion can fail
needs the criterion's intent. `tools/check-spec-tokens.py` already walks the spec population and is
where a partial join would go — a backticked leg name or path in a criterion that resolves nowhere
is the mechanical half — but the forms above are not reachable that way.

No lint ships for the respelled input either, and the reason is measured. A missing-prefix
predicate over the live specs — a scope-item path ending in `/` plus a criterion token that path
would end in, with the path itself absent from the criterion — gave 136 hits across 30 specs on
2026-10-23, nearly all the house basename style, so it cannot tell a respelled literal from a kit
file named by basename.
