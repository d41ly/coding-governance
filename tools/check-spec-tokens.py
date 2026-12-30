#!/usr/bin/env python3
"""check-spec-tokens.py — a spec's machine-facing tokens resolve against the tree that owns them.

TOOL-dRetiredFork-20. Three spec-audit rounds over one build found the same class by hand every
time: a section 7 gate name that is not a leg (18 of 36 in one set), a section 6 criterion whose
witness path is not tracked, and a `path:line` citation four lines short. Each is a JOIN over two
tracked files, and hand-verifying them is what this replaces.

WHAT IT DOES NOT CHECK, stated here because a structural check reads as a semantic one to everybody
who did not write it. It resolves EXISTENCE and RANGE. It does not read the cited line and does not
know whether it says what the spec claims; a citation naming a real line that argues the opposite
passes. It does not grade scope, acceptance or tier, and grades prose only where the claims join
grades a dossier-claim sentence's SHAPE. The bar join reads an INVOCATION as a
spec spells it inside backticks, and nothing else: it cannot see a path built at runtime,
a runner spelled inside a sh -c string,
a suite run written as the body of a fenced block,
or a suite named in prose.
Each of those is the ACT, and the act is refused by the hook of TOOL-aDeferredBar-3, not here.
The claims join (TOOL-dGatedProse-2) grades the SHAPE of a claimed object and resolves nothing, and
six things are invisible to it by construction: (1) an unbackticked dossier subject, because the
look-back window that would read one scored precision 0.00 over this corpus; (2) an unbackticked
claimed object, because every arm grades a run of backticked objects; (3) a claim inside a fenced
block, backtick or tilde, blanked so a spec may exhibit the refused sentence as a worked example; (4) a key-shaped
object that is not a key, a typo included, which the map's own both-directions ratchet fails once a
dossier claims it; (5) a claim in the wrong dossier, because no dossier's claims table is read; and
(6) a filler run longer than the closed arm admits, such as four words between the subject and the
noun arm's verb where that arm admits three. A zero from it is the corpus's normal state, and
CLAIM_CANARY is what separates that zero from a dead arm.

THE JOINS KEEP THEIR POPULATIONS APART, the correction rev-2 folded from round 3. The fourth join,
`bar`, reads two of the three rather than minting a fourth; the fifth, `guards`, reads the legs
population plus one of its own, the declared write set; the sixth, `claims`, reads none of them,
being a grammar over the spec's own prose outside its fenced blocks; and the seventh, `handoff`,
reads none of them either and mints a fifth population of its own, the backticked payloads of a
spec's hands-off bullets, joined to the text of the sibling each one names. The eighth, `size`,
reads the live specs' own bytes and the two size sidecars, and no token at all. The ninth,
`carries`, reads none of the live populations: its own is every tracked chain-build spec, at any
status but WONTDO, with its history. The tenth, `packet`, reads no spec: its own is the chain
builds whose run is live in the tree, each graded by the packet instrument it already ships. The
eleventh, `supersede`, reads no token: its own is the prose of the live specs dated at or after its
key, read across their line wraps.

  legs   backticked tokens on a `## 7. Gates` LINE THAT IS THE LIST -> a `name` in the manifest.
         A section 7 line carrying prose is not graded: measured, that predicate produced 270
         hits of which 271 came from prose in one spec. The arm reports its graded count so a
         green row cannot be read as covering the prose it skipped.
         A leg that ENDED keeps a row in `memory/project/ended-legs.txt`: `<leg>`, `<ended-on>`, `<successor>`
         or `none`, and `<retiring unit>`, tab-separated (DEPL-dShippedRelease-66). A token on a row is held,
         and is no hit, in a spec whose filename date is on or before `<ended-on>`; a later or undated spec
         naming it is a hit. The ended-leg join's line prints on every run, --list names each held token as
         NEAR, and a file nobody wrote reads as no row. A row is owed by a DEFERRED spec too, whose own names
         are not graded: it keeps the row from being stale, so the build that opens that spec again owes no edit
         for the retirement (DEPL-dShippedRelease-106 S1). What it does NOT check: that the leg ran on
         `<ended-on>`, that `<successor>` covers what the leg covered, or that a DEFERRED spec naming an ended
         leg has a row, which a run over it once it is OPEN says.
  paths  every backticked PATH-SHAPED token inside an acceptance-criteria bullet -> `git ls-files`.
         The bullet loop finds the acceptance section by heading text (`AC_HEAD`), never by its
         ordinal, so a light-profile spec is graded where its criteria sit (TOOL-aDeferredBar-2).
         Path-shaped is a slash AND an extension, or an exact tracked path
         (TOOL-dRetiredFork-20 F2). A bare word is prose and is not a path, EXCEPT at a repo-root
         install (TOOL-aRepatriatedFork-54), where a root-level file has no slash to carry: there
         a bare token whose extension some tracked file carries is graded, and resolves as a
         tracked path or the basename of one, since the house style cites a kit file by basename.
         What that does NOT grade: a bare name at any other tool root (that spec's F2 measured
         live citations naming no tracked file, which would red specs nobody changed), a bare
         name whose extension nothing tracked carries, and WHICH file a shared basename means.
         A path a unit DELETED keeps a row in the same `memory/project/ended-legs.txt`
         (DEPL-dShippedRelease-100): a row whose first cell `check_path_shaped` reads as a path, its
         `<successor>` a tracked path or `none`. The date rule is the legs join's, the ended-path join's
         line prints on every run, and --list names each held word as NEAR. What it does NOT reach: a
         bare file name at a repo-root install, which carries no slash and so reads as a leg row.
  cites  every backticked `<path>:<line>` -> that file's line count, SCOPED to citations whose path
         is TRACKED. Measured at b0108f13: 453 specs carry 1721 citations and 854 of them name an
         untracked path, because the house style cites a kit file by basename (`run-gates.sh:407`).
         Redding those is 854 dispositions and this lint never lands; passing them silently is a
         could-not-fail arm over half the corpus. So they are SKIPPED AND COUNTED, and the count is
         printed on every run — a skip that does not announce itself is indistinguishable from
         coverage.
  bar    every backticked token of the legs and paths populations that spells a merge-bar or
         self-test-suite INVOCATION, in a LIVE spec dated at or after SPEC_DIRECT_CUTOFF
         (`.memory-tree.conf`, blank = off) -> a hit (TOOL-aDeferredBar-2). A bar or a suite is
         not an acceptance observation: the pass observes the checker on a staged break, a
         --selftest flag or a fixture, and the bar runs once after the build is complete. A
         `--selftest`, `--fixture` or `fixture` form of a `chunk = selftests` leg whose manifest
         ceiling is above DIRECT_CHECK_BOUND is a suite too, and its hit names the leg and the
         ceiling (TOOL-aClearedLedger-5); a manifest with no `ceiling` denies no such form. The
         test runs FIRST in each loop, on the raw token, because NOT_A_TOKEN and NOT_A_LEG would
         drop the motivating `GATE_SELFTESTS=1 bash ...` token unread. Pre-cutoff carriers are
         COUNTED on the report line and listed by --list as NEAR, so the OFF state and the
         day-one zero cannot hide what they skip. A set key that is not strictly past the day it
         was committed is REFUSED before grading: the register's rule is a relation to the fleet
         working day, and a value carried across a day boundary is stale by construction.
  guards every backticked PATH-SHAPED token under a spec's `### Files touched` sub-head — spelled
         with or without ` (estimate)`, the declared write set — joined to every `guard` list in
         the manifest with git-pathspec semantics (`p == g` or `p` under `g/`, never a bare prefix,
         so an exact-file guard does not trip on `x.sh.bak`): a leg whose guard the write set
         trips must be a name on the section 7 leg line, in a LIVE spec dated at or after
         SPEC_GUARD_LEGS_CUTOFF (blank = off) -> a hit whose token is the composite
         `<leg> <- <path>` (TOOL-aBlindedTrial-8). A DIRECTORY token under the sub-head — one
         ending in `/` and of TWO OR MORE segments, `<prefix>/run-gates/` — is a declared PREFIX and
         trips SYMMETRICALLY: a guard it equals or sits under, and a guard that sits under it
         (closing review round 1, R3; writing the folder instead of the files was a clean pass
         before). A ONE-segment token, `tools/`, is a ROOT and declares nothing: it is how prose
         names a tree ("No file under `tools/` is touched"), and --list names it as NEAR (round
         2, R1). The residual, stated in BOTH directions (round 3, R4): a two-segment directory
         named in prose is still read as declared, and a one-segment directory that is itself a
         joined guard, `.githooks/`, declared wholesale declares nothing - name its files or a
         two-segment child. The join grades only a spec that CARRIES a Gates heading, the legline arm's own
         precondition: a Tier-1 spec under the light profile may omit the section, and one that
         does is COUNTED on the guards line rather than joined or examined, its tripping paths
         listed as NEAR (R4, round 2 R8). BROAD guards are EXCLUDED from the join and listed by
         --list as NEAR, and broad is BREADTH, not depth (R1): a guard carried by MORE than
         BROAD_LEG_FLOOR LEGS (a guard listed twice in one row is one leg), whatever its depth,
         because a guard many legs share adds no information when named and buries the specific
         one. The excluded set is printed WITH its per-guard leg counts on the guards line of every
         run, so the exclusion announces itself and no count of it lives in prose. A leg without a
         `guard` key is not joined; a spec without the sub-head declares nothing and is counted
         apart. The join reads the ESTIMATE as written, not the write set the build actually made;
         it reads no path named in prose outside the sub-head; and it reads a guard as a directory
         or an exact file, never as git pathspec magic. The motivating case: a unit that edited
         `<prefix>/hooks/scratch-guard.js` and omitted `scratch-guard self-test`, found by a closing
         review and not by a gate.
  handoff a `**hands-off**` bullet's backticked PAYLOAD, in the `### Edges` block of a LIVE spec
         dated at or after SPEC_HANDOFF_CUTOFF (`.memory-tree.conf`, blank = off) -> the text of
         the sibling spec the bullet names, joined by the uid each spec's own H1 carries, inside
         the one build (TOOL-dDerivedDocket-37). The bullet promises a named sibling a flag, a key,
         a file or a placeholder, and nothing checked that the sibling names it: three spec-audit
         rounds over one build found the class by hand every time, and a probe run after the fold
         found three more. TWO LIMITS, stated here because neither is guessable from a green row.
         It proves the sibling NAMES the token, never that it DOES the work the bullet describes —
         a sibling mentioning it in passing passes. And `**consumes-from**` bullets are NOT graded:
         measured over that build, grading them produced twelve misses and no true one, each an
         argument variant of a command the producer does name or a consumer naming its own file.
         ABSENCE IS NOT DISAGREEMENT, check 12's own rule: a bullet whose target names no live spec
         in its build is handing to a terminal or Tier-1 sibling, both legitimate, so it is SKIPPED
         AND COUNTED like the citation arm's untracked half, and the count rides every run.
  carries every binding line — `**Carries:**`, `**Derived:**`, `**Moved:**`, `**Retired:**`,
         `**Deferred:**` — of the carries population: every TRACKED spec of a chain build, at any
         status but WONTDO, and its text at every commit that touched it, dated at or after the
         carries key SPEC_CARRIES_CUTOFF (`.memory-tree.conf`, blank = off) -> the design clauses of
         the view the DESIGN_* keys name (TOOL-dTrueNorth-2). The chain builds are the view's Build column, and the
         parser, the view, the withdrawn ids and the owned nodes are the memory-tree kit's
         `design_lib.py`, loaded by path from the kit beside this file, so this join parses nothing
         itself. ITS POPULATION IS NOT THE LIVE SPECS: every status carries but WONTDO, which is set
         apart and counted, because each unit's spec closes in the records commit after its pass
         and a live-only join would lose each carrier as its unit closed.
         The carries join reads each status through the generator's header grammar, a header it
         cannot parse set apart and counted as unparsed, and each history through
         `read_carried_tallies`, how many revisions a spec has and how many carried each clause, read
         from the history store's tally and extended by the revisions since (TOOL-dLightToll-1). A hit names
         its arm: malformed, unbound, withdrawn, ghost, crossbuild, stale and stopped per spec,
         ambiguous, parts and token per clause; its token is `carries <- <arm>:<ref>`, so a `[path]`
         waiver row on a bare spec path never takes one. The exit arms, uncarried and node, are
         computed, COUNTED on the report line and listed by --list as NEAR, and never red the bar:
         they are a Design exit's. Armed with no chain spec measured, it REFUSES. TWO LIMITS, stated
         here because neither is guessable from a green row. THE SEMANTIC BLIND SIDE: a spec that carries
         a clause is proven to PIN it and NAME its backticked tokens, never to MEAN it; the semantic
         lens reads that at a Design exit, and a carrier keeping every token while contradicting its
         clause passes. THE RENAME: what a spec carries is read per path, without following a rename,
         so a clause carried before its spec file was renamed is not read as carried.
  claims every backticked OBJECT a dossier-claim SENTENCE names, in a LIVE spec, outside fenced
         blocks, with no cutoff key (owner, 2026-09-21) -> a hit when the object is a PATH (a
         `/`), a GLOB (a `*` or `?`) or a CODE SYMBOL (an underscore between two letters or
         digits, either case, or a parenthesis), none of which the map can hold as a key
         (TOOL-dGatedProse-2). A sentence is one of four arms anchored on a backticked dossier
         subject — a features dossier, the foundation dossier or a bare `.md` basename — built
         from CLOSED word lists and named active, passive, noun and fronted. Each yields the
         MAXIMAL run of objects a comma, `and`, `or`, `plus` or the middle dot joins, so a
         conjunction cannot hide its second object. A token carrying a space is never refused:
         every live key carrying punctuation also carries a space, and that clause is what keeps
         the refusal set disjoint from the key set. Every cleared object is listed by --list as
         NEAR, and the join's line prints on every run, because it has no key to branch on.
         LIVE here is the status header's token, the first `**Status:**` line outside a fenced
         block, read by `check_live_header`, so a fenced example line is never read; the token
         is `LIVE` below, OPEN, SPECCED, INPROGRESS or BLOCKED, so a DEFERRED spec is
         counted terminal and not graded, where hygiene check 25 grades every spec that is not
         CLOSED or WONTDO. A hit's token is `claims <- <object>`, the guards join's composite
         spelling, so a `[path]` waiver row keyed on the same bare string neither swallows a
         claims refusal nor is kept from reading stale by one; waive a claim by that token.
  size   every LIVE spec's bytes, carriage returns stripped as check-template-size.sh strips them
         -> the CLASS cap `memory/builds/*/spec/`, answered by the policy kit's budgets.py
         (TOOL-dGroundRules-9): the class row of the template-size limits file, its ONE reader's
         read at the landed revision, or the policy file's `budgets."memory/builds/*/spec/"`
         (TOOL-aMendedFleet-25). The eighth population is the live specs themselves. A
         spec over the ceiling is a hit whose token is `size <- <path>`, unless a row keyed by its
         exact path in `template-size-highwater.txt` HOLDS it: held, it may shrink and may not grow,
         and past its row it is a hit naming both figures. BOTH HITS OBEY THE SWITCH: under
         `budgets.enforce = "warn"` with the cap unpinned, each is printed as a `BUDGET WARN` line
         and not counted. A high-water row under `memory/builds/` naming anything but a live spec
         over the ceiling is STALE and reds, untracked, terminal or back under. No class value, or
         no policy kit beside this checker, turns the arm off, announced; a class row that is not a
         number, any other refusal of the policy reader, and a non-number high-water row refuse,
         under `warn` too. What it does NOT check: a line count, a terminal spec, and growth below
         the ceiling.
  source the source join: every shell source command, a `.` or `source` word at a command position,
         a code span's opening word included, in a LIVE spec's acceptance section read WHOLE, fenced
         blocks included -> a hit when its operand, ending in `.sh`, carries no `/`
         (TOOL-dGroundRules-46). A bare name resolves against the working directory, not the kit, so
         such a criterion run from the root cannot define the function it calls. Its line prints on
         every run, so a join that examined nothing reads as zero examined and not as clean. What it
         does NOT see: an operand built at runtime or held in a variable, a sourced file whose name
         does not end in `.sh`, and a source command outside the acceptance section. A prose
         sentence spelling a dot, a space and a bare `.sh` name at a command position reads as a
         source; waive it by its operand.
  packet the packet join: every chain build whose run is LIVE in this tree, one a `slug` row of the
         chain registry `memory/project/chain.toml` names and whose `RUN.md` holds a last `phase:`
         line that is not LANDED, ABORTED or LANDING -> the packet instrument's own `--check <slug>`,
         run from the root, which renders the packet afresh, since no commit holds one; any exit but 0
         is a hit on that `RUN.md`, whose token is the slug and whose reason carries the instrument's
         summary line, its first line of output (TOOL-dGroundRules-63, TOOL-aUntrackedPacket-1). The
         instrument is the one tracked `*-build-<id>-packet.py` under the dClosedLoop build's `build/`
         folder. None tracked, the join prints that it is off and grades nothing; more than one
         refuses, and so does a registry that is absent, does not parse or names no build. When
         `chain-packet.py` sits beside this file the check runs through that front door, which hands
         the same arguments to the instrument's own `main`, and the reason keeps its words (TOOL-aBatchedPacket-1). The checks run side by side, at most four at once,
         and their hits keep the packets' order. SPEC_TOKENS_PACKETS_OF below names the one build whose
         packet is checked. Its line prints on every run. What it does NOT see: a LANDING record's packet,
         because deriving LANDED asks the remote and a join on an unguarded leg reads no network; a
         run whose `RUN.md` this tree does not hold, or whose `RUN.md` carries no phase line; and
         anything the instrument itself does not check, which its own docstring lists.
  supersede the supersede join: every instance of this repo's idiom for overriding a sibling's text
         from outside, `SUPERSEDE_PHRASE`, in the prose of a LIVE spec dated at or after
         SPEC_SUPERSEDE_CUTOFF (`.memory-tree.conf`, blank = off) -> a hit whose token is
         `supersede <- line <n>`, n the line the instance opens on (TOOL-dFoldedAudit-4). A repair
         rewrites its unbuilt sibling instead, with a rev bump and a section 9 line. The search folds
         case and reads any whitespace between the words, so a wrapped instance is one hit. Fenced
         blocks are blanked first and code spans and double-quoted spans after them, so a spec may
         name the class it forbids. NO WAIVER REACHES A HIT: this class exempts by cutoff and never
         by list, and a waiver is a list, so the filter skips this join's hits and a row naming one
         reads as used and silences nothing. Live specs before the key that carry it are COUNTED and
         not graded, and the join's line prints on every run, off included, because the join grades
         no tracked spec on its landing day. What it does NOT see: a synonym, since it reads one
         phrase; a DEFERRED or terminal spec, since a spec is graded while it is authored and frozen
         once it lands; an instance in a code span or double quotes, which is the point of the
         blanking; and whether a sibling was actually edited, which the deviation join reads. A
         double-quoted span ends on its own line, so an instance quoted across a wrap is a hit, a
         loud miss where a span reaching the next stray quote would hide a real one silently.
  ac-order the criterion-order join: every LIVE spec dated at or after SPEC_AC_ORDER_CUTOFF
         (`.memory-tree.conf`, blank = off) -> a hit when its section 6 labels, read with `AC_LABEL`
         inside `AC_HEAD`'s section, descend; it names the first label listed before a lower one
         (TOOL-dSafePassage-41). Its line prints the graded count on every run. What it does NOT
         see: a spec dated before the key, which keeps an out-of-order list ungraded, and a repeated
         label, which is no descent.
  arm-labels the arm-labels join: each backticked `<PREFIX><n> AC<m>` label a bullet opening `The suite
         arm labels` declares, outside fenced blocks, in every tracked spec at any status but WONTDO
         -> a hit unless a suite a `New arm:` line of that spec names under a `covers` field holding
         its `AC<m>` spells the label, `FH1 AC1` not met by `FH1 AC10` (TOOL-dFairHearing-48 S9). Its
         population is not the live specs, because each carrier closes in the records commit after its
         pass; a hit on a frozen spec is repaired in the suite or takes a waiver row. TWO LIMITS: it proves a label
         is spelled in a suite, never that the arm under it runs, and it reads no label outside the
         bullet. Its line prints on every run, and a zero carrier count is an adopter's normal state,
         printed and not refused.

REFUSALS, not passes. An empty spec population refuses: a lint that graded nothing reports the same
zero as a clean tree. An unreadable manifest refuses. A waiver row naming a path no spec cites, or
one the tree now tracks, refuses — a stale exception cannot hide a live hit. So does an ended-leg row
that is malformed, names a leg the manifest still holds or a successor it does not, or holds no token of
a live or a DEFERRED spec, each printed as `ENDED`, and a path row on the same terms, read against git's tracked
files. A cutoff the tree's own
history dates at or after itself refuses, and so does EVERY cutoff key this file reads whose value
is not a real ISO date, SPEC_LEGLINE_CUTOFF and SPEC_GUARD_LEGS_CUTOFF included, because all of
them pass through `read_cutoff_key`: the comparisons are string comparisons, and a malformed value
would report the join as set while it graded nothing.

  python <prefix>/check-spec-tokens.py            # assert; exit 1 on an unwaived hit
  python <prefix>/check-spec-tokens.py --list     # every hit and near-miss, authoring aid, exit 0
  python <prefix>/check-spec-tokens.py --legs-for <path>...   # the legs each path's guards trip
  git diff --name-only A..B | python <prefix>/check-spec-tokens.py --legs-for -   # paths on stdin
  python <prefix>/check-spec-tokens.py --spec <path>...       # grade the named specs as if live
  python <prefix>/check-spec-tokens.py --pass-spec [<range>]  # grade the spec of the range's newest unit
  python <prefix>/check-spec-tokens.py --run-checks <path>... # a spec writer's four checks over the named specs
  python <prefix>/check-spec-tokens.py --help                 # these command lines, exit 0; -h as well

--spec (TOOL-dPavedRoad-1) is a spec writer's self-check: it grades exactly the named specs, each as
if it were LIVE, whatever its status and whether or not git tracks it, because a writer's spec is
uncommitted when it returns. An operand must name a file under a build's `spec/` folder inside the
root, or the run refuses with exit 2. Every per-spec join runs as the full run runs it; the hands-off
join reads its sibling map from the LIVE specs on disk in each named spec's own `spec/` folder. FOUR
arms that read the corpus rather than a spec do not run: the carries join and the packet join, whose
report lines say `skipped under --spec`, and the stale-waiver and stale high-water arms, whose rows a
one-spec population would call stale; an ended-leg row that holds nothing is one of those rows. So a
`--spec` green is not the bar's green.

--pass-spec [<range>] (TOOL-aNimbleMend-4) is the pass form of --spec: it grades the spec of the
newest unit the range's commits name, by subject or `Pass:` trailer, and its exit is --spec's. The
range is the operand, else `$GATE_BASE..HEAD`, else `HEAD~1..HEAD`. A range naming no specced unit
prints a `0 spec(s) graded` line and exits 0; one that does not resolve, or the flag beside --spec
or --legs-for, refuses with exit 2. It grades ONE spec, so a sibling's token a pass broke is seen
at the bar and not here.

--run-checks (TOOL-aScopedCheck-3), as the first word, runs memory hygiene's check 12 once for each
named spec, this checker's --spec, the whole lexicon and the writing practice's pinned-facts arm, at
most four at once. It prints each one's output under its name, then one verdict line for each, and
exits with the highest status. A checker this install lacks is `not run` on its line and moves no
status. Operands are --spec's, judged before any check starts. It adds no rule of its own, and the
lexicon reads tracked files, so its `exit 0` says nothing of a named spec.

--legs-for (TOOL-aMendedFleet-87) is a QUERY, not a join: it runs before the spec walk, grades no
spec and exits 0. It reads the guards through `check_guard_trips`, the guards join's own trip rule,
keeps the broad guards that join drops and marks them, and prints the chunk and subject the runner's
hold rule reads without applying that rule. A guard carrying `*`, `?` or `[` is printed UNEVALUATED
under every path, because the runner's `git diff` would expand it and this rule compares literals.
A query in which EVERY path is untracked exits 2.

  SPEC_TOKENS_INPUTS=<file> python <prefix>/check-spec-tokens.py   # also record what the run read
  python <prefix>/check-spec-tokens.py --input-key <file>         # one digest over that record, now

SPEC_TOKENS_INPUTS (TOOL-aLightenedLoop-3 S4) set and not empty makes the run RECORD its inputs to
that file at exit: every file it opens to read outside the interpreter's own prefixes, every
directory it lists, and every subprocess it runs through `subprocess.run`, with its cwd, input and
environment delta. It only records: stdout and the exit status are the same with it and without it.
A variable and not a flag, so a declared checker that does not know it ignores it. --input-key
(S5) hashes the record's bytes and the replay of each line against the tree as it is NOW, prints
the 40-hex digest and exits 0; a record that does not parse, or holds a subprocess the wrapper did
not see, prints nothing and exits 1. So does the record of a run that checked a packet: it holds one
`packet` line per packet, refused before any line is replayed, because a replay would render the
packet again (TOOL-dLightToll-5). The unattended driver keys its spec-token cache on it.

  SPEC_TOKENS_PACKETS_OF=<slug> python <prefix>/check-spec-tokens.py   # check that build's packet alone

SPEC_TOKENS_PACKETS_OF (TOOL-dLightToll-5) set and not empty makes the packet join check the packet of
the build <slug> and no other. Every live run is still counted, the join's line names the slug and the
variable, and a waiver row naming a live packet this run left unchecked is not called stale. A slug
with no live packet checks none. Every other join runs whole, and --spec does not read it. Unset or
empty, every live packet is checked, as the bar's leg runs it. A variable and not a flag, for
SPEC_TOKENS_INPUTS's reason. The unattended driver sets it to the dispatched build, because it refuses
a dispatch only on hits under that build's own folder. What it does NOT check: a bar run from a shell
that exports it checks one packet, which the join's line says and no leg refuses.

  SPEC_TOKENS_CACHE=<dir> SPEC_TOKENS_CACHE_NEXT=<new> python <prefix>/check-spec-tokens.py    # reuse each live spec's grading

SPEC_TOKENS_CACHE (TOOL-aPiecewiseGrade-1) and SPEC_TOKENS_CACHE_NEXT (TOOL-aPiecewiseGrade-4) set
and not empty and naming two directories, with neither --spec nor --pass-spec, makes the whole-tree
run look each live spec up in <dir>: a hit reuses that spec's raw findings and
counters, a miss grades it, and every join, the live sort, the waiver filter and the report run
whole as the plain run runs them, so stdout and the exit status are the plain run's. An entry's key
is the SHA-1 over the context digest -- the launcher, this checker's bytes and every memory-tree kit
module's, and the loop's context as sorted JSON: the leg names, guards, manifest path, flag suites,
ended-leg rows and the four loop cutoffs -- and the replay of the spec's own inputs: each file its grading read and
each tracked-set membership it asked. A segment that ran a subprocess or listed a directory writes
no entry, and a key that does not replay is a miss. The run never writes <dir>: it writes the whole
next generation, reused and fresh entries and `graded.list` naming the specs it re-graded, into the
directory SPEC_TOKENS_CACHE_NEXT names, which the caller made empty with an unpredictable name and
which the run never creates or removes. The checker cannot see a file move between its read and the
key's replay, so the caller promotes SPEC_TOKENS_CACHE_NEXT only under its own bracket, by passing
it as a later run's SPEC_TOKENS_CACHE. With either variable empty, or the two naming one directory,
the run is the plain run. The cache's two directories never enter the SPEC_TOKENS_INPUTS record. The bar's leg runs the plain
check, so a forged entry can hide a finding from a cached run and never from the bar.
"""
import atexit
import base64
import concurrent.futures
import datetime
import functools
import hashlib
import importlib.util
import json
import locale
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tomllib

# The read filter (TOOL-aLightenedLoop-3 S3), INLINED byte-identically from the canonical copy named
# on its marker line and gated by the resolve-python self-test; the policy kit carries it too.
# >>> read_open_py -- canonical copy: read_open.py in the gov lib dir (byte-identical; gated)
def derive_read_path(path, mode, flags):
    """-> (path, refused) for an `open` audit event that reads, or None for one that does not.

    A descriptor is None. With mode None the intent is in the flags, and any of `O_WRONLY`, `O_RDWR`
    or `O_CREAT` is None (TOOL-dGroundRules-43 S9); a mode that is not a string, or holds any of `w`,
    `a`, `x` or `+`, is None. A `.pyc` under a `__pycache__` directory is the source file it was
    compiled from (TOOL-dGroundRules-35 S1); a cache name `source_from_cache` refuses is kept as
    spelled, with `refused` true (TOOL-dGroundRules-52 S25). The path is returned through realpath.
    """
    if isinstance(path, int):
        return None
    if mode is None:
        if flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT):
            return None
    elif not isinstance(mode, str) or any(c in mode for c in "wax+"):
        return None
    p = os.fsdecode(path)
    refused = False
    # TOOL-dGroundRules-52 S20: no `.pyc.<digits>` cut, since the flag filter above drops importlib's temporary write
    if os.path.basename(os.path.dirname(p)) == "__pycache__" and p.endswith(".pyc"):
        try:
            p = importlib.util.source_from_cache(p)
        except ValueError:
            refused = True
    return os.path.realpath(p), refused
# <<< read_open_py


# TOOL-aLightenedLoop-3 S4 - THE INPUT RECORD, armed below at module level and so ahead of the kit's
# loads: a kit module the checker loads is then one of its reads, and an edit to it moves the key.
# INPUT_LINES holds each input as one compact JSON line, so the record is sorted and de-duplicated.
# `depth` is how many `run_traced` calls are open: a `subprocess.Popen` event fired inside one is
# that call's own, and one fired outside every one is a call no replay can repeat.
# `segment` (TOOL-aPiecewiseGrade-1 S3) is the open per-spec segment, a set of lines, None outside one.
INPUT_LINES = set()
INPUT_TRACE = {"path": "", "skip": (), "cache": (), "depth": 0, "run": subprocess.run, "segment": None}


def add_input_line(kind, **keys):
    line = json.dumps({"kind": kind, **keys}, sort_keys=True, separators=(",", ":"))
    INPUT_LINES.add(line)
    if INPUT_TRACE["segment"] is not None:
        INPUT_TRACE["segment"].add(line)


def arm_input_trace(path, cache="", nxt=""):
    """Record this run's inputs: the checker's own file first, because the interpreter opened it
    before any hook could exist, then the audit hook and the `subprocess.run` wrapper, and the exit
    handler writing them to <path> only when <path> is set. The prefixes skipped are the
    interpreter's, which the launcher in the driver's key stands for, and the per-spec cache's
    <cache> and the next generation's directory <nxt>, skipped for listings too, so the cache's own
    reads never move the whole record (TOOL-aPiecewiseGrade-1 S5, TOOL-aPiecewiseGrade-4 S3)."""
    INPUT_TRACE["path"] = path
    INPUT_TRACE["cache"] = tuple(sorted({os.path.normcase(os.path.realpath(p)) + os.sep
                                         for p in ((cache, nxt) if cache else ()) if p}))
    INPUT_TRACE["skip"] = tuple(sorted({os.path.normcase(os.path.realpath(p)) + os.sep
                                        for p in (sys.prefix, sys.base_prefix, sys.exec_prefix)}
                                       | set(INPUT_TRACE["cache"])))
    add_input_line("read", path=os.path.realpath(__file__))
    subprocess.run = run_traced
    if path:
        atexit.register(write_input_record)
    sys.addaudithook(add_input_event)


def add_input_event(event, args):
    """The audit hook: a kept `open` is a read, `os.listdir` and `os.scandir` a listing, and a
    `subprocess.Popen` outside `run_traced` a `popen` line that makes the record unreplayable. A path
    is skipped when it, or the directory it names, sits under a skipped prefix. A hook that raised
    would fail the very call it audits, so any error records nothing."""
    try:
        if event == "open":
            kept = derive_read_path(args[0], args[1], args[2])
            if kept is not None and not (os.path.normcase(kept[0]) + os.sep).startswith(INPUT_TRACE["skip"]):
                add_input_line("read", path=kept[0])
        elif event in ("os.listdir", "os.scandir"):
            if not isinstance(args[0], int):
                p = os.path.realpath(os.fsdecode(args[0] if args[0] is not None else "."))
                if not (os.path.normcase(p) + os.sep).startswith(INPUT_TRACE["cache"]):
                    add_input_line("list", path=p)
        elif event == "subprocess.Popen" and not INPUT_TRACE["depth"]:
            argv = args[1]
            add_input_line("popen", argv=[os.fsdecode(argv)] if isinstance(argv, (str, bytes))
                           else [os.fsdecode(os.fspath(a)) for a in argv])
    except Exception:  # noqa: BLE001 - the hook must never fail what it audits
        return


def run_traced(*popenargs, **kwargs):
    """`subprocess.run` while the trace is armed: it records the call, then makes it and returns its
    result untouched. A call a replay could not repeat -- a shell string, a stdin that is neither the
    call's input nor nothing -- is recorded as `popen`, so its record is a miss and never a wrong hit."""
    try:
        argv = popenargs[0] if popenargs else kwargs.get("args")
        if (isinstance(argv, (str, bytes)) or kwargs.get("shell")
                or kwargs.get("stdin") not in (None, subprocess.DEVNULL)):
            add_input_line("popen", argv=[os.fsdecode(argv)] if isinstance(argv, (str, bytes))
                           else [os.fsdecode(os.fspath(a)) for a in argv])
        else:
            data = kwargs.get("input") or b""
            if isinstance(data, str):
                data = data.encode(kwargs.get("encoding") or locale.getpreferredencoding(False),
                                   kwargs.get("errors") or "strict")
            env = kwargs.get("env")
            add_input_line(
                "run", argv=[os.fsdecode(os.fspath(a)) for a in argv],
                cwd=os.path.realpath(os.fsdecode(os.fspath(kwargs["cwd"]))) if kwargs.get("cwd") is not None
                else os.getcwd(),
                drop=sorted(k for k in os.environ if env is not None and k not in env),
                set={os.fsdecode(k): os.fsdecode(v) for k, v in (env or {}).items() if os.environ.get(k) != v},
                input=base64.b64encode(data).decode("ascii"))
    except Exception:  # noqa: BLE001 - a call the record cannot spell is still made, as `popen`
        add_input_line("popen", argv=[repr(popenargs[:1])])
    INPUT_TRACE["depth"] += 1
    try:
        return INPUT_TRACE["run"](*popenargs, **kwargs)
    finally:
        INPUT_TRACE["depth"] -= 1


def write_input_record():
    """The exit handler: the record, one line per input, sorted. A failed write leaves no record,
    which the driver reads as a run that cannot be keyed, never as a refusal."""
    try:
        with open(INPUT_TRACE["path"], "w", encoding="utf-8", newline="\n") as fh:
            fh.write("".join(line + "\n" for line in sorted(INPUT_LINES)))
    except OSError:
        return


def derive_input_digest(record, names=None):
    """--input-key (TOOL-aLightenedLoop-3 S5): the SHA-1 over the record's own bytes and, line by line
    in record order, its replay against the tree now -- a read's file hash or `absent`, a listing's
    sorted names or `absent`, a run's exit status and stdout hash, re-run with its recorded cwd, input
    and environment delta. None when the record does not parse or holds a line no replay can repeat.
    Given `names`, a per-spec key's sets by name (TOOL-aPiecewiseGrade-1 S3), it admits only `read`
    and `member` lines, a member replaying as `1` or `0` from `names[of]`; any other line is None."""
    try:
        raw = pathlib.Path(record).read_bytes()
        lines = [json.loads(x) for x in raw.decode("utf-8").splitlines() if x.strip()]
    except (OSError, ValueError):
        return None
    kinds = ("read", "list", "run") if names is None else ("read", "member")
    if not all(isinstance(x, dict) and x.get("kind") in kinds for x in lines):
        return None
    h = hashlib.sha1(raw)
    for x in lines:
        try:
            if x["kind"] == "member":
                if x["of"] not in names:
                    return None
                ans = "1" if x["key"] in names[x["of"]] else "0"
            elif x["kind"] == "read":
                try:
                    ans = hashlib.sha1(pathlib.Path(x["path"]).read_bytes()).hexdigest()
                except OSError:
                    ans = "absent"
            elif x["kind"] == "list":
                try:
                    ans = json.dumps(sorted(os.listdir(x["path"])))
                except OSError:
                    ans = "absent"
            else:
                env = {k: v for k, v in os.environ.items() if k not in x["drop"]}
                env.update(x["set"])
                try:
                    p = subprocess.run(x["argv"], cwd=x["cwd"], env=env, input=base64.b64decode(x["input"]),
                                       stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
                    ans = f"{p.returncode} {hashlib.sha1(p.stdout).hexdigest()}"
                except OSError as exc:
                    ans = f"oserror {type(exc).__name__}"
        except (KeyError, TypeError, ValueError):
            return None
        h.update(f"{x['kind']}\0{ans}\n".encode("utf-8"))
    return h.hexdigest()


if os.environ.get("SPEC_TOKENS_INPUTS") or os.environ.get("SPEC_TOKENS_CACHE"):
    arm_input_trace(os.environ.get("SPEC_TOKENS_INPUTS", ""),
                    os.environ.get("SPEC_TOKENS_CACHE", "").rstrip("/" + os.sep),
                    os.environ.get("SPEC_TOKENS_CACHE_NEXT", "").rstrip("/" + os.sep))

# The `{prefix}` resolution (TOOL-aRepatriatedFork-47), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test.
# >>> resolve_prefix_token -- canonical copy: resolve_prefix_token.py in the gov lib dir (byte-identical; gated)
def resolve_prefix_token(spelled, troot):
    """<spelled> with its {prefix} token resolved against the tool root <troot>.

    An empty or "." root is a root install: the token drops with its slash, and a bare token
    becomes ".". Any other root replaces the token. Text with no token passes unchanged.
    """
    spelled = str(spelled)
    if not troot or troot == ".":
        return spelled.replace("{prefix}/", "").replace("{prefix}", ".")
    return spelled.replace("{prefix}", troot)
# <<< resolve_prefix_token

# The sibling-kit resolution (TOOL-aRepatriatedFork-2 S3), INLINED byte-identically from the
# canonical copy named on its marker line and gated by the resolve-python self-test.
# >>> resolve_kit_dir — canonical copy: resolve_kit_dir.py in gov's lib dir (byte-identical; gated)
def resolve_kit_dir(home, anchor, here):
    """The directory holding <anchor> of the kit gov homes at <tool root>/<home>, in THIS install.

    1. receipt — a `.governance/install.json` row whose `path` exists inside this tree and whose
       `source` ends in <home>/<anchor>, or a `rendered` row whose `source`, its template, sits
       directly under <home>/ and whose `path` names a file <anchor>. The only record of a RENAMED
       kit dir: no probe finds a memory-recall kit an adopter homed at `scripts/recall/`.
    2. probe — <here>/<home>/<anchor>, then <here>/../<home>/<anchor>.
    3. refuse — LookupError naming the three places looked; never a guessed prefix.
    A receipt row whose path escapes the tree or does not exist is skipped, never followed.
    """
    import json
    import pathlib
    here = pathlib.Path(here).absolute()  # never resolve(): a junction must not move it
    root = next((d for d in (here, *here.parents) if (d / ".git").exists()), here)
    receipt = root / ".governance" / "install.json"
    try:
        rows = json.loads(receipt.read_text(encoding="utf-8")).get("files") or []
    except (OSError, ValueError, AttributeError):
        rows = []
    for row in rows:
        if not isinstance(row, dict) or not row.get("path"):
            continue
        src = str(row.get("source") or "").split("/")
        made = row.get("role") == "rendered" and str(row["path"]).split("/")[-1] == anchor
        if src[-2:] != [home, anchor] and not (made and src[-2:-1] == [home]):
            continue
        hit = (root / str(row["path"])).absolute()
        if hit.is_file() and root in hit.parents and ".." not in hit.parts:
            return hit.parent
    probes = (here / home, here.parent / home)
    for cand in probes:
        if (cand / anchor).is_file():
            return cand
    raise LookupError("no %s kit holding %s in this install: looked in %s, %s and %s" % (
        home, anchor, receipt.as_posix(), probes[0].as_posix(), probes[1].as_posix()))
# <<< resolve_kit_dir


KIT_SPEC_TOKENS_VERSION = "1.1"  # gov:kit spec-tokens@1.1 — the deployer's read

WAIVERS = "memory/project/spec-token-waivers.txt"
# DEPL-dShippedRelease-66, -100: the retired legs, and the deleted paths, a live spec older than the
# retirement may still name.
ENDED_LEGS = "memory/project/ended-legs.txt"
SPEC_GLOB = "memory/builds/*/spec/*.md"
# The spec walk's path pattern, one compiled copy for the walk, the size join's stale arm and --spec.
SPEC_PATH = re.compile(r"memory/builds/[^/]+/spec/.*\.md$")
LEGS_NAME = "gate-legs.json"
#: TOOL-aRepatriatedFork-29 S3 — the manifest sits in the tool root, which is this file's own
#: directory; `LEGS` is the repo-relative spelling `main` derives, for its messages.
LEGS = LEGS_NAME
HERE = pathlib.Path(__file__).resolve().parent
# TOOL-aMendedFleet-25: the size join's high-water sidecar, read from the directory holding the leg
# manifest, and the CLASS key its ceiling row carries. The key is a label no measured file's key
# equals, so check-template-size.sh never reads it; class membership is this checker's LIVE test.
# The ceiling itself is the policy kit's to read (TOOL-dGroundRules-9): budgets.py is the limits
# file's one reader, so this checker never names that file.
SIZE_HIGHWATER_NAME = "template-size-highwater.txt"
SIZE_CLASS_KEY = "memory/builds/*/spec/"


def derive_legs_path(root):
    """The leg manifest for `root`: beside this file when this file sits in `root`, else the ONE
    `gate-legs.json` at depth 0 to 2 under it (a fixture tree the self-test builds). Returns the
    repo-relative tool root with it, since the manifest's `{prefix}` token resolves to that."""
    root = pathlib.Path(root).resolve()
    if HERE == root or root in HERE.parents:
        cands = [HERE / LEGS_NAME]
    else:
        cands = sorted({c for pat in ("", "*/", "*/*/") for c in root.glob(pat + LEGS_NAME)})
    if len(cands) != 1:
        return None, None
    rel = cands[0].parent.relative_to(root).as_posix()
    return cands[0], ("" if rel == "." else rel)

SEC = r"^## %s\.[^\n]*\n(.*?)(?=\n## |\Z)"
# `TICK`, a backticked token, sits in the `acceptance_reader` block beside `extract_acceptance`.
CITE = re.compile(r"`([^`\s]+\.[A-Za-z0-9]+):(\d+)(?:-\d+)?`")
# A shell source command, `.` or `source` at a command position — a line or code-span start, after a
# separator or quote, or after a space — and its operand ending in `.sh`, stopped before a backtick.
SOURCE_CMD = re.compile(r"(?:^|[;&|('\"`]|\s)(?:\.|source)\s+([^\s;&|'\"()`]+\.sh)\b")
SOURCE_WHY = ("sources a shell file by bare name, which resolves against the working directory and "
              "not the kit")
# A section 7 list carries more than leg names: commands to run, conf keys, and the files a leg
# grades. The pre-wiring run over 453 specs surfaced all three and they are not defects, so the leg
# join excludes them by SHAPE rather than by waiver. A leg name is prose: no slash, no leading dot,
# not a bare SHOUTED_KEY, and not a command line.
NOT_A_LEG = re.compile(r"^(bash |sh |python3? |node |git )|/|^\.|^[A-Z][A-Z0-9_]+$")
# Terminal specs are FROZEN records. This repo cites a landed decision verbatim and never rewrites
# it, so grading a CLOSED spec would demand editing one to clear a hit. The population is the specs
# a build can still change. Liveness is the status header's token: the first `**Status:**` line
# outside a fenced block, read by `check_live_header`, so a fenced example line is never read.
LIVE = re.compile(r"^\*\*Status:\*\*\s*(OPEN|SPECCED|INPROGRESS|BLOCKED)", re.M)
CARRIED = re.compile(r"^\*\*Status:\*\*\s*DEFERRED", re.M)   # carried to a later run, which opens the spec again
# Section 7 is a LIST in the house style — backticked leg names joined by the middle dot — but many
# specs carry prose there too. Measured over the live corpus: treating every backticked token in
# section 7 as a leg name produced 270 hits, 271 of them from prose in a single spec. So the join
# reads only lines that ARE the list: nothing outside the backticks but separators and punctuation.
# A prose line naming a leg is therefore NOT graded, which is the honest limit of this arm and is
# reported as such rather than implied away.
LEG_LINE = re.compile(r"^[\s]*(`[^`\n]+`[\s]*[·,]?[\s]*)+\.?[\s]*$")
# TOOL-aJoinedCanon-7: the Gates section is located by HEADING TEXT and never by ordinal.
# EVERY READ BELOW FOLDS CRLF TO LF (TOOL-aMeteredSweep-1). The heading patterns anchor at `$`, so a
# spec checked out with CRLF, which core.autocrlf=true does on a Windows node, matched no section
# heading and every join over it read as an empty spec rather than failing.
# The Gates slice is `design_lib.extract_gates`, bound below `load_design_lib` (TOOL-dWellOiledMachine-97 S15).
# The dated demand, the owner's ruling on this unit's fork. From this date a LIVE spec that CARRIES a
# Gates heading must contribute at least one graded leg name from it. The heading precondition is the
# whole of the Tier-1 accommodation: under the light profile a spec may legally omit the section, and
# one that omits it stays silent rather than red. Blank or absent turns the arm off.
LEGLINE_KEY = "SPEC_LEGLINE_CUTOFF"
# `SPEC_DATE`, a spec's filename date, is bound below `load_design_lib` to the kit's one compiled
# pattern, `design_lib.SPEC_FILE_DATE` (TOOL-dTrueNorth-16 S32), so this file spells no second copy.
# TOOL-aDeferredBar-2: the bar join's key, heading pattern and predicate. Blank or absent is OFF.
DIRECT_KEY = "SPEC_DIRECT_CUTOFF"
# TOOL-aBlindedTrial-8: the guards join's key. The sub-head it reads, spelled both ways in the corpus
# (437 with the parenthetical, 21 without at 987c5bec), is read by `design_lib.read_spec_writes`
# (TOOL-dGroundRules-25 S37), its body ending at the NEXT heading of any depth.
GUARDS_KEY = "SPEC_GUARD_LEGS_CUTOFF"
# A guard carried by MORE than this many legs is BROAD and leaves the guards join (closing review
# round 1, R1). Measured on the manifest at 144cd1fb: 5 keeps `<prefix>/hooks/` (5 legs, the motivating
# case) and `.githooks/` (5) joined and drops `<prefix>/lib/` (30), `<prefix>/` (11), `<prefix>/memory-tree/`
# (9) and `<prefix>/run-gates/` (6). The figures live here as the reason for the floor, dated; the set
# the floor excludes TODAY is derived and printed on every run, never typed.
BROAD_LEG_FLOOR = 5
# The acceptance section by HEADING TEXT, the shape `design_lib.extract_gates` already has and for the same reason:
# a light-profile spec drops `## 5.` and the ordinal read grades whatever sits sixth. `AC_HEAD` sits in the
# `acceptance_reader` block beside `extract_acceptance`.
# A criterion LABEL in any of the three forms the spec template admits (`- **AC1** — `, `- AC1. `,
# `**AC1** `): the label regex of the hygiene gate's acceptance-witness check, ported, so the covers
# join and that check agree on which criteria a spec defines (TOOL-aMendedFleet-75).
AC_LABEL = re.compile(r"^(?:[ \t]*[-*][ \t]*)?(?:\*\*)?(AC[0-9]+[a-z]?)(?:\*\*)?(?:[^A-Za-z0-9]|$)", re.M)
# TOOL-dSafePassage-34: the criterion-order join's key — a LIVE spec dated at or after it has its
# section 6 labels ascend. Blank or absent is OFF; a set value that is not an ISO date refuses the run.
# Read in `main` beside the other date keys; the join itself is TOOL-dSafePassage-41's, in the spec loop.
AC_ORDER_KEY = "SPEC_AC_ORDER_CUTOFF"
# A merge-bar or suite INVOCATION: the runner or a suite at command position — the token's start
# or a chain separator, past optional VAR=value prefixes, `timeout` with its options and duration,
# and a bash/sh/python/py launcher with one option — a short one, `py`'s version selector
# (`-3`, `-3.12`) or `-X` with its value glued or as the next word (closing round 3 T6) — never
# `-n`, the no-exec syntax check the hook of TOOL-aDeferredBar-3 admits, nor `-c`/`-m`, whose
# argument is code; closing round 2 R12 gave this reader the slots that hook grew, so
# `python -u <suite>`, `py <suite>` and `timeout -k 5 120 bash <suite>` read alike in both, and
# the duration slot already took any word, so `timeout "$GATE_BOUND" bash <suite>` was a hit here
# before round 3 T5 made it one in the hook — or a
# GATE_FULL= / GATE_SELFTESTS= assignment with a NON-EMPTY value anywhere in the
# token. A suite is a `.test.sh` file OR a file whose name ENDS `selftest.py`, the word gate-guard's
# D4 reads (`.githooks/pre_push_bar_selftest.py`, TOOL-aRepatriatedFork-5) (closing review F2: six
# manifest legs are the latter and both readers had spelled "suite" as the shell convention); a
# `--selftest` FLAG on some other file is the seconds-long direct check and is not a run. A
# `path:line` citation fails the trailing lookahead and stays the cites join's; a grep over a suite
# FILE has grep at command position and is not a run; the empty assignment is the OFF spelling, and
# so is the QUOTED empty one, `GATE_FULL=""` — the quote is not a value (closing review F9, where
# `\S` read it as one while the hook of TOOL-aDeferredBar-3 unquoted it to OFF). The policy kit's
# `check_policy.py --fixture` with no case is a suite, because it runs every case, while naming one
# case makes it the direct check a criterion may name.
# The pattern is the TEXTUAL half and reads no ceiling (TOOL-aClearedLedger-5): a `--selftest`,
# `--fixture` or `fixture` form the manifest declares ABOVE DIRECT_CHECK_BOUND is a suite by cost,
# and `check_bar` denies it by joining the token to the set `derive_flag_suites` reads from the
# manifest. A form at or under the bound, and a longer or case-scoped spelling of a leg above it,
# stay the direct check.
BAR = re.compile(
    r"(?:^|&&|[;|(])\s*(?:\w+=\S*\s+)*(?:timeout\s+(?:(?:-[ks]|--kill-after|--signal)\s+\S+\s+|-\S+\s+)*\S+\s+)?"
    r"(?:(?:bash|sh|python3?(?:\.\d+)?|py)\s+(?:(?!-[ncm]\s)(?:-X\S*(?:\s+\S+)?|-[A-Za-z]+|-\d+(?:\.\d+)?)\s+)?)?(?:\S*/)?"
    r"(?:(?:run-gates|run-selftests|run-unattended-gates|[^\s/*?]+\.test)\.sh|[^\s/*?]*selftest\.py"
    r"|check_policy\.py\s+--fixture(?:\s+--strict-from\s+\S+)?(?=\s*$|\s*[|;&)]|\s+\d*>))(?=\s|$)"
    r"|(?:^|\s)GATE_(?:FULL|SELFTESTS)=[\"']?[^\s\"']")
BAR_WHY = ("a bar or suite is not an acceptance observation: observe the checker on a staged break, "
           "a --selftest flag or a fixture; name the suite under New arm:; the bar runs once, after "
           "the build is complete, and a slow suite only on the owner's typed opt-in, its new arm "
           "observed RED by a direct check")
# TOOL-aClearedLedger-5: the manifest half of the bar join. The bound is the manifest's default
# ceiling in seconds, and the words are the three direct-check spellings; the unattended kit's
# gate guard carries both under the same names and values, and neither file reads the other.
DIRECT_CHECK_BOUND = 300
DIRECT_CHECK_WORDS = ("--selftest", "--fixture", "fixture")
# TOOL-aClearedLedger-11: the separator characters are the gate guard's own. The split differs from
# the hook's where TOOL-aClearedLedger-13 names it: an `&` beside a `>` is part of a redirection
# (`2>&1`, `&>`) and does not split here, and does there; and the braces of `${ }` split here and
# not there, since this pattern holds no brace state. In both the lint reads more. Every other `&`
# splits, so `&&` splits twice and a bare `&` never survives as a word.
# A quote character is NOT a separator: a quoted script path and its flag stay one command.
SIMPLE_COMMAND_SPLIT = re.compile(r"[;|(){}`\n]|(?<!>)&(?!>)")
# TOOL-aClearedLedger-13: read with `fullmatch` over a word. Group 1 stands before the operator and
# group 2 is the target glued behind it.
REDIRECTION = re.compile(r"(.*?)&?[<>]+&?(.*)", re.S)   # used with fullmatch


def derive_flag_suites(rows, bound=DIRECT_CHECK_BOUND):
    """The manifest's suites in a direct-check form, as `(name, ceiling, words)` in manifest order:
    each `chunk = selftests` row whose `ceiling` is a number above `bound` and whose `words` hold a
    member of DIRECT_CHECK_WORDS after the first. `words` is the argv from its first word carrying
    a slash on, with a leading `{prefix}/` taken off that word."""
    suites = []
    for r in rows:
        ceiling = r.get("ceiling")
        if (r.get("chunk") != "selftests" or isinstance(ceiling, bool)
                or not isinstance(ceiling, (int, float)) or ceiling <= bound):
            continue
        argv = r.get("argv") or []
        at = next((i for i, a in enumerate(argv) if "/" in a), None)
        if at is None:
            continue
        words = list(argv[at:])
        if words[0].startswith("{prefix}/"):
            words[0] = words[0][len("{prefix}/"):]
        if any(w in DIRECT_CHECK_WORDS for w in words[1:]):
            suites.append((r["name"], ceiling, tuple(words)))
    return suites


def check_bar(tok, flag_suites=()):
    """The reason `tok` is a bar or suite invocation, or None: BAR_WHY when `BAR` matches it, and
    BAR_WHY with a clause naming the leg and its ceiling when a simple command of it spells a
    member of `flag_suites`.

    The spelling rule is the gate guard's row D6 rule, held here in this file's own words
    (TOOL-aClearedLedger-11). Each simple command is read twice (TOOL-aClearedLedger-13): flat, its
    words split on whitespace, so a quoted body reads as words; and quoted, a quoted run kept one
    word, so a value holding a space stays one. A leg spelled by either read is a hit. A word is
    read with every quote character taken out. Everything from its first `>` or `<` on, with an
    `&` glued ahead of that operator, is a redirection: what stands before it is kept as the word
    unless it is empty or all digits, a file descriptor, and when nothing stands behind the
    operator its target is the next word, which is dropped. Any word may be the script word: folded (`\\`
    to `/`, lower case, leading `./` off) it equals the leg's script, ends with `/` and that
    script, or is a trailing path of it. The words from it on are no more than the leg's, reach the
    leg's direct-check word and equal the leg's up to it; after it each equals the leg's, except
    that an option's VALUE (a leg word not opening with `-` behind one that does) may be any word.
    Two files that share a file name read alike, and an unquoted mention at an argument position
    reads as a run, as in the hook. This reader has no quote state over a command, no depth and no
    brace state, and it keeps an `&` beside a `>` inside the command, so it OVER-reads the hook.
    These are hits here and not there: a redirection carrying `&` ahead of the direct-check word
    (`<script> 2>&1 --selftest`, where the hook cuts the command at the `&`);
    a glued variable prefix (`${DIR}<script>`, which splits here at the braces); a quoted mention;
    a quoted operator character before a redirection, which the hook keeps as an argument: a
    quoted `&` splits the command here because the split pattern has no quote state, and a quoted
    `>` is read with its quotes out and dropped as a redirection; and a `bash -c` body inside
    another."""
    if BAR.search(tok):
        return BAR_WHY
    for command in SIMPLE_COMMAND_SPLIT.split(tok):
        # The flat read, then the quoted one; neither processes an escape, so a backslash
        # survives for the fold below.
        for raw in (command.split(),
                    re.findall(r"(?:[^\s\"']|\"[^\"]*\"|'[^']*'|[\"'])+", command)):
            words, drop_next = [], False
            for w in raw:
                w = w.replace("'", "").replace('"', "")
                if not w:
                    continue
                if drop_next:
                    drop_next = False
                    continue
                m = REDIRECTION.fullmatch(w)
                if m:
                    drop_next = not m.group(2)   # the operator ended the word: its target is next
                    w = m.group(1)
                    if not w or w.isdigit():     # nothing, or a file descriptor
                        continue
                words.append(w)
            for name, ceiling, leg in flag_suites:
                first = leg[0].lower()
                reach = next(i for i, w in enumerate(leg) if i and w in DIRECT_CHECK_WORDS)
                for i, w in enumerate(words):
                    w = re.sub(r"^(?:\./+)+", "", w.replace("\\", "/").lower())
                    if not w or (w != first and not w.endswith("/" + first)
                                 and not first.endswith("/" + w)):
                        continue
                    candidate = words[i:]
                    if not reach < len(candidate) <= len(leg):
                        continue
                    # Up to the direct-check word each word is the leg's; after it an option's
                    # value may be any word, and any other difference names a case or another
                    # option.
                    if all(candidate[j] == leg[j]
                           or (j > reach and not leg[j].startswith("-")
                               and leg[j - 1].startswith("-"))
                           for j in range(1, len(candidate))):
                        return (f"{BAR_WHY}; this spells the manifest leg `{name}`, a suite by its "
                                f"declared ceiling of {ceiling} s")
    return None


# TOOL-dDerivedDocket-37: the hands-off join's key and refusal. Its GRAMMAR IS CHECK 12'S, read through
# the memory-tree kit's `design_lib.read_spec_edges` (TOOL-dGroundRules-32 S17), which also reads a
# bullet's two-space continuation lines: a payload wrapped past the house width is still the
# bullet's promise, and reading only line one would leave every wrapped token ungraded and silent.
HANDOFF_KEY = "SPEC_HANDOFF_CUTOFF"
# The uid a spec's H1 carries. BOTH halves of a handoff key are read from this and never from a
# filename: a spec may legally be family-less, carry a record tail or sit in a sub-folder of
# `spec/`, and its filename then says nothing about the unit it specs.
SPEC_UID = re.compile(r"^# ([A-Z][A-Za-z0-9-]*) ", re.M)
# A unit id is this join's SUBJECT, not its payload. The target is dropped by identity; every other
# id in the bullet is context — a sibling unit, a prior decision — and grading one would demand that
# every spec a bullet mentions names the unit mentioning it.
# Its slug is the slug grammar's class (TOOL-dTotalRecall-5 S7), bound below once the kit resolves.
HANDOFF_WHY = ("this bullet hands the token to that sibling and the sibling's own spec never names "
               "it: name it there, or correct the bullet — the join proves the sibling NAMES the "
               "token, never that it does the work")
# TOOL-dFoldedAudit-4: the supersede join's key, phrase and refusal. The phrase is this repo's own idiom,
# measured over every tracked spec at dccdeaa8. The `\s+` is what reads one the house width wrapped, and
# the case fold what reads one opening a sentence; each caught a real instance there.
SUPERSEDE_KEY = "SPEC_SUPERSEDE_CUTOFF"
SUPERSEDE_PHRASE = re.compile(r"superseded\s+by\s+name", re.I)
SUPERSEDE_WHY = ("this overrides a sibling's text from outside and leaves the sibling wrong: rewrite the "
                 "sibling itself, with a rev bump and a section 9 line naming the repair unit, or where "
                 "it is terminal build a new unit on top; no waiver row reaches this hit")
# TOOL-dTrueNorth-2: the carries join's key, the two arms only a Design exit grades, and the parser.
# The parser is the memory-tree kit's `design_lib.py`, loaded by path from the kit beside this file.
# Since TOOL-dTrueNorth-16 S32 it is loaded on every run, its date pattern being `SPEC_DATE`, so a
# checker copied without that kit beside it refuses by name; the status header is the generator's
# `parse_spec_text` from the same kit, loaded only while the key is set (S11).
CARRIES_KEY = "SPEC_CARRIES_CUTOFF"
CARRIES_EXIT_ARMS = ("uncarried", "node")
# The kit is RESOLVED, never guessed (TOOL-dTrueNorth-27 S5): a `LookupError` leaves it unresolved,
# `KIT_MISS` holding the resolver's text, and the refusal in `main` prints it.
try:
    KIT_DIR, KIT_MISS = resolve_kit_dir("memory-tree", "design_lib.py", HERE), ""
except LookupError as exc:
    KIT_DIR, KIT_MISS = None, str(exc)
DESIGN_LIB = KIT_DIR / "design_lib.py" if KIT_DIR else None


def load_unit_id():
    """`UNIT_ID`, bound from the memory-tree kit's slug grammar at first use; None where the kit does not
    resolve, a tree `main` refuses by name before any join reads it."""
    if KIT_DIR is None:
        return None
    if str(KIT_DIR) not in sys.path:
        sys.path.append(str(KIT_DIR))
    import id_grammar  # noqa: PLC0415 — the kit beside this file, reached through its resolver
    return id_grammar.SlugPattern(lambda g: r"^[A-Z][A-Za-z0-9]*-(?:" + g.slug_class + r")-[0-9]+$")


UNIT_ID = load_unit_id()
# The kit's own loads while a namesake from another file holds their `sys.modules` slot, keyed by the
# resolved path, so one process loads each kit file once (TOOL-dTrueNorth-31 S11).
KIT_LOADS = {}
CARRIES_RELEASES = ("moved", "retired", "deferred")

# TOOL-dGatedProse-2: THE CLAIMS JOIN. A codebase-map dossier claims EXACT inventory keys and nothing
# else, so a spec sentence saying a dossier claims a path, a glob or a code symbol books a grader that
# does not exist. It is a GRAMMAR over the spec's prose plus a closed refusal set over the object it
# names; nothing resolves, so nothing goes stale and nothing resolves by coincidence. Every filler is a
# CLOSED word list: an open `\w+` filler is what walked the dry run's broad predicate out of one clause
# and into the next. The fragments are named once here and composed into the four arms below.
CLAIM_PARTS = {
    # A backticked dossier SUBJECT: a features dossier, the foundation dossier, or a bare basename.
    "subj": r"`(?:memory/map/features/[A-Za-z0-9._-]+|memory/map/FOUNDATION|[A-Za-z0-9._-]+)\.md`",
    # A backticked OBJECT. A full dossier path is never one: it is the next clause's subject, and
    # reading it as claimed would red it as a PATH.
    "obj": r"`(?!(?:memory/map/features/[A-Za-z0-9._-]+|memory/map/FOUNDATION)\.md`)[^`\n]+`",
    # The one dash or colon a subject may carry before its verb, the way a list row writes it.
    "gap": r"(?:\s*[\u2014\u2013:-])?",
    # No negation is a modal, so "does not claim" is no claim; `to` is one, so "to claim" is.
    "modal": r"(?:will|would|shall|should|must|may|might|can|could|does|do|did|to|now|also|still"
             r"|then|thus|already|only|newly|explicitly|deliberately|therefore)",
    "verb": r"claim(?:s|ed|ing)?",
    # `that` is no determiner, so a that-clause after the verb reaches nothing.
    "det": r"(?:the|a|an|its|their|this|these|those|both|each|every|all|one|two|three|new|same"
           r"|exact|existing)",
    "copula": r"(?:is|are|was|were|be|been|being|gets?|got|stays?|remains?)",
    "rel": r"(?:which|that)",
    "word": r"[A-Za-z][\w'\u2019-]*",
}
# The run: a MAXIMAL chain of objects joined by nothing but a comma, `and`, `or`, `plus` or the middle
# dot, so a conjunction cannot hide its second object.
CLAIM_PARTS["run"] = (r"(?P<run>{obj}(?:(?:\s*[,\u00b7]\s*(?:(?:and|or|plus)\s+)?|\s+(?:and|or|plus)\s+)"
                      r"{obj})*)").format(**CLAIM_PARTS)
# The four arms, in the order the report names them, each MATCHED at a token start and never searched.
CLAIM_ARMS = [(name, re.compile(shape.format(**CLAIM_PARTS), re.I)) for name, shape in (
    ("active", r"{subj}{gap}(?:\s+{modal}){{0,2}}\s+{verb}(?:\s+{det}){{0,3}}\s+{run}"),
    ("passive", r"{run}(?:\s+{modal}){{0,2}}\s+{copula}(?:\s+{modal})?\s+claimed\s+by(?:\s+{det})?\s+{subj}"),
    ("noun", r"{subj}(?:['\u2019]s)?{gap}(?:\s+{word}){{0,3}}?\s+claims?\s+(?:on|over|to|under|as)"
             r"(?:\s+{det}){{0,3}}\s+{run}"),
    ("fronted", r"{run}(?:\s*,\s*{rel}|\s+{rel})?\s+{subj}(?:\s+dossier)?(?:\s+{modal}){{0,2}}\s+{verb}\b"),
)]
# The refusal set, one row per class, and the FIRST ROW TO MATCH DECIDES. The first row is the shared
# SPACE CLAUSE, which clears: every live key carrying punctuation also carries a space, so this row is
# what keeps the three classes disjoint from the key set, and the self-test re-derives that on every
# run. A FILENAME key is the one exception, and CODE SYMBOL clears it by shape: a key such as
# `pre_push_bar_selftest.py`, a git-hooks key until TOOL-aMendedFleet-39 kept only names git runs,
# carries an underscore and no space (TOOL-aRepatriatedFork-5, gate repair
# at VERIFYING). GLOB is tested before PATH so `tools/*/kit.toml` reports its real shape; both rest on the same
# sentence of the map's contract, so the order moves a label and never a verdict.
CLAIM_REFUSALS = (
    ("", re.compile(r"\s"), "cleared by the space clause: a token carrying a space is never refused"),
    ("GLOB", re.compile(r"[*?]"), "the map README rules that path globs are digest-only, never gated "
     "(memory/map/README.md, rendered by <prefix>/codebase-map/gen_map.py)"),
    ("PATH", re.compile(r"/"), "the map README rules that path globs are digest-only, never gated "
     "(memory/map/README.md, rendered by <prefix>/codebase-map/gen_map.py)"),
    ("CODE SYMBOL", re.compile(r"^(?![\w.-]+\.(?:py|sh|js|json|toml|md|txt)$).*?(?:[A-Za-z0-9]_[A-Za-z0-9]|[()])"),
     "the symbol tier feeds "
     "generated/symbols.json only and never the ratchet (<prefix>/codebase-map/map_extractors.py)"),
)
CLAIMS_WHY = ("a codebase-map dossier claims EXACT inventory keys and no key is a {cls}: {cite}; name "
              "the key the dossier will claim, or describe the thing in prose")
# THE LIVENESS ASSERTION (charter [gate]). A zero from this join is the corpus's measured normal state, so a
# dead arm would report exactly what a clean corpus reports. One refused claim per arm, each verb in
# UPPERCASE so the case fold is load-bearing on every arm, between them covering all three classes,
# plus one claim on a real parenthesised leg name that must CLEAR, which is what pins the space clause.
# `check_claim_canary` tests the entries STRUCTURALLY and never against a typed total.
CLAIM_CANARY = [
    ("`memory/map/features/runlog.md` CLAIMS `derive_window_closer`.", "active", "CODE SYMBOL"),
    ("`src/runner/*.py` is CLAIMED BY `runlog.md`.", "passive", "GLOB"),
    ("`runlog.md`'s CLAIM on `src/runner/run.py` stands.", "noun", "PATH"),
    ("`read_window()`, which `memory/map/features/runlog.md` CLAIMS, stays.", "fronted", "CODE SYMBOL"),
    ("`memory/map/features/spec-tokens.md` CLAIMS `spec tokens (a spec's own names resolve)`.",
     "active", ""),
]


def run(*args):
    return subprocess.run(args, capture_output=True, text=True).stdout


def read_tracked(root):
    return set(run("git", "-C", str(root), "ls-files").split())


def extract_section(text, num):
    m = re.search(SEC % num, text, re.S | re.M)
    return m.group(1) if m else ""


# >>> acceptance_reader -- canonical copy: check-spec-tokens.py in the gov tools dir (byte-identical; gated)
# The acceptance section by its heading text and its backticked tokens: `fix_keeps.py` in the
# unattended kit carries this block inline, and the parity table reds a copy that drifts.
TICK = re.compile(r"`([^`\n]+)`")
# `head` is empty where the match is a fenced block stepped over: a heading inside a fence is none.
AC_HEAD = re.compile(r"^[ \t]*(```|~~~).*?(?:^[ \t]*\1|\Z)"
                     r"|^## (?P<head>[0-9]+[.]|\[section[.]acceptance\]) Acceptance criteria[ \t]*\r?$", re.M | re.S)


def extract_acceptance(text):
    """The acceptance section by its HEADING TEXT — `extract_gates` with `AC_HEAD` in its place.

    TOOL-aDeferredBar-2. Both bullet-loop joins read it: the ordinal read graded whatever sat sixth,
    which under the light profile is the Gates section. None when the spec carries no such heading,
    which the bullet loop reads as an empty population.
    """
    m = next((m for m in AC_HEAD.finditer(text) if m["head"]), None)
    if not m:
        return None
    rest = text[m.end():]
    nxt = re.search(r"^## ", rest, re.M)
    return rest[:nxt.start()] if nxt else rest
# <<< acceptance_reader


def scan_bare_sources(text):
    """Every operand a shell source command in the acceptance section names with no `/`.

    TOOL-dGroundRules-46. The section is read WHOLE, fenced blocks included, unlike the bullet loop:
    a criterion literal that sources the kit's library by its bare name cannot define what it calls
    when run from the root, and that literal sits in a fence as often as in a bullet.
    """
    return [op for op in SOURCE_CMD.findall(extract_acceptance(text) or "") if "/" not in op]


def extract_files_touched(text, files):
    """The declared write set and the roots it mentions, as `(paths, roots)`. `paths` is every
    path-shaped word inside backticks under the `### Files touched` sub-head, in order and without
    repeats, PLUS every directory-shaped one kept with its trailing `/` so the join can read it as a
    prefix (closing review round 1, R3 — the trailing-slash rule of `check_path_shaped` is right for
    the paths and cites joins and wrong here, where `tools/x/` declares everything under it). `roots`
    is every ONE-segment directory token — `tools/`, `memory/` — which declares NOTHING (round 2,
    R1, measured at 315201b0: a one-segment `tools/` token appeared 14 times over every spec, every
    one prose such as "No file under `tools/` is touched", and reading it as declared owed 34 legs);
    they are returned so `--list` can name the skip. None when the spec carries no such sub-head, which the report counts apart from a
    sub-head declaring nothing (TOOL-aBlindedTrial-8). The body closes at the next heading of ANY
    depth, unlike the section readers above, because the sub-head has siblings inside section 4.
    """
    words = load_design_lib().read_spec_writes(text)  # the one token read (TOOL-dGroundRules-25 S37)
    if words is None:
        return None
    paths, roots = [], []
    for word in words:
        if len(load_design_lib().derive_dir_segments(word)) == 1:
            roots.append(word)
        elif load_design_lib().check_meet_path(word, files):
            paths.append(word)
    return paths, roots


def derive_guarded_legs(rows):
    """The manifest's guarded legs, split by guard BREADTH. Returns `(joined, broad)`: `broad` is
    `{guard: legs}` for every guard carried by MORE than BROAD_LEG_FLOOR legs over the whole
    manifest, whatever its depth, which the join excludes, prints with its counts and --list reports
    as NEAR; `joined` is `(name, [guards])` for every leg carrying at least one guard that is not
    broad, with the broad ones dropped from its list. A leg with no `guard` key is absent from both
    (fixture manifests omit it). rev-1 split on DEPTH — one segment or more — and on the real
    manifest that joined `<prefix>/lib/` (30 legs) and excluded `.githooks/` (5); the count is the
    property the exclusion was written for (closing review round 1, R1)."""
    count = {}
    for r in rows:
        for g in set(r.get("guard") or []):   # LEGS, not entries: a guard listed twice in one row is one leg (round 2, R7)
            count[g] = count.get(g, 0) + 1
    broad = {g: n for g, n in count.items() if n > BROAD_LEG_FLOOR}
    joined = []
    for r in rows:
        keep = [g for g in (r.get("guard") or []) if g not in broad]
        if keep:
            joined.append((r["name"], keep))
    return joined, broad


def render_broad(broad):
    """The excluded set as the report prints it, count-descending then by name; `none` when empty."""
    return " ".join(f"{g} ({n})" for g, n in sorted(broad.items(), key=lambda kv: (-kv[1], kv[0]))) or "none"


# A guard spelled with git pathspec glob magic. `check_guard_trips` compares literals, so such a
# guard is reported UNEVALUATED by --legs-for rather than joined (TOOL-aMendedFleet-87 S4).
GLOB_MAGIC = re.compile(r"[*?\[]")


def derive_tripped_legs(path, rows):
    """`(name, guard, chunk, subject)` for every leg of `rows` that `path` trips through a LITERAL
    guard, one per leg, its first tripping guard in manifest order. A glob guard is never joined."""
    out = []
    for r in rows:
        hit = next((g for g in r.get("guard") or []
                    if not GLOB_MAGIC.search(g) and load_design_lib().check_guard_trips(path, g)), None)
        if hit:
            out.append((r["name"], hit, r.get("chunk", "-"), r.get("subject", "-")))
    return out


def print_legs_for(root, files, paths):
    """The --legs-for query (TOOL-aMendedFleet-87): print, per path, the legs whose guard it trips;
    return the exit status. A lone `-` reads the paths from stdin, one per line."""
    if paths == ["-"]:
        paths = sys.stdin.buffer.read().decode("utf-8").splitlines()
    paths = [p.strip().replace("\\", "/") for p in paths if p.strip()]
    if not paths:
        print("legs-for: REFUSING — no path given, so there is nothing to join")
        return 2
    legs_path, troot = derive_legs_path(root)
    if legs_path is None or not legs_path.exists():
        print(f"legs-for: REFUSING — no single {LEGS_NAME} is derivable under {root.as_posix()}")
        return 1
    try:
        rows = json.loads(legs_path.read_bytes().decode("utf-8"))
        for r in rows:
            if r.get("guard"):
                r["guard"] = [resolve_prefix_token(g, troot) for g in r["guard"]]
        broad = derive_guarded_legs(rows)[1]
    except Exception as exc:  # noqa: BLE001 - a malformed manifest is a refusal, not a pass
        print(f"legs-for: REFUSING — {LEGS_NAME} did not parse: {exc}")
        return 1
    untracked = [p for p in paths
                 if p.rstrip("/") not in files and not any(f.startswith(p.rstrip("/") + "/") for f in files)]
    if len(untracked) == len(paths):
        print(f"legs-for: REFUSING — no path given is tracked at HEAD: {' '.join(paths)}; "
              "a query over nothing but typos answers nothing")
        return 2
    globs = [(r["name"], g) for r in rows for g in r.get("guard") or [] if GLOB_MAGIC.search(g)]
    for p in paths:
        print(p + (" (not tracked at HEAD)" if p in untracked else ""))
        tripped = derive_tripped_legs(p, rows)
        for name, g, chunk, subject in tripped:
            print(f"  {name} <- {g} [{chunk}/{subject}]" + (" broad" if g in broad else ""))
        for name, g in globs:
            print(f"  UNEVALUATED {name} <- {g}")
        if not tripped:
            print("  no guarded leg")
    free = sum(1 for r in rows if not r.get("guard"))
    print(f"legs-for: {free} of {len(rows)} legs carry no guard and run whatever changed")
    return 0


def check_cutoff_relation(root, key, value):
    """THE RELATION, ASSERTED (TOOL-aDeferredBar-2, Date gate; one helper for every cutoff key that
    carries it since TOOL-aBlindedTrial-8). The register's rule puts a new cutoff strictly past the
    day it is set, so a value the tree's own history dates at or after itself was carried across a
    day boundary instead of re-derived. It is compared to the SETTING COMMIT's date and not to the
    newest spec date on the tree: from the day after landing, that comparison refuses exactly the
    population the join exists to grade. A value not yet in history cannot be checked and is
    announced, never refused or passed. Returns the report-line suffix, or None after printing the
    refusal.

    PICKAXE `-S`, NOT `-G` (closing review F4): `-G` matches any hunk that adds OR removes the line,
    so a block move, a requote or a whitespace cleanup re-dated the "setting commit" to that later
    day and the gate refused a value nobody re-set. `-S` matches a change in the line's OCCURRENCE
    COUNT, which a move or a requote leaves at one.
    """
    q = subprocess.run(["git", "-C", str(root), "log", "-1", "--format=%cs", "--pickaxe-regex",
                        f'-S^{key}="?{value}"?$', "--", ".memory-tree.conf"],
                       capture_output=True, text=True)
    if q.returncode:
        # A delegate whose status is discarded reads a query that never ran as "not yet committed"
        # — the announced skip with the wrong reason, which the next reader trusts.
        print(f"spec-tokens: REFUSING — the history query for {key} {value} failed, so the "
              f"relation cannot be asserted: {q.stderr.strip() or 'git exited ' + str(q.returncode)}")
        return None
    set_on = q.stdout.strip()
    if not set_on:
        return " · relation unchecked: value not yet committed"
    if value <= set_on:
        print(f"spec-tokens: REFUSING — {key} {value} is not strictly past {set_on}, the day the "
              "value was committed; the register's rule is the day AFTER the later of the newest "
              "spec filename date on any ref and the setting commit's own date")
        return None
    return ""


def read_conf_key(root, key):
    """One key out of `.memory-tree.conf`. Absent or blank means OFF.

    ONE CONF GRAMMAR (TOOL-dTrueNorth-20 S19): every line goes through `tree_lib.parse_conf_line`, the
    memory-tree kit's parser, loaded by path from the kit beside this file as the generator is, so the
    LAST declaration of a key wins and an `export ` prefix is read as bash reads it, the way the
    carries keys' `design_lib.read_design_conf` reads them. A quoted value ends at its matching quote
    and an unquoted one at a `#` beginning a word; whitespace right after `=` ends the assignment.
    """
    p = root / ".memory-tree.conf"
    if not p.exists():
        return ""
    parse_conf_line = load_kit_module("tree_lib").parse_conf_line
    value = ""
    for line in p.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n").split("\n"):
        kv = parse_conf_line(line)
        if kv is not None and kv[0] == key:
            value = kv[1].strip()
    return value


def read_cutoff_key(root, key):
    """`read_conf_key` for a DATE key, its value tested by `check_cutoff_value`. ONE helper for EVERY
    cutoff key but the carries key, whose value comes from `design_lib.read_design_conf` (S14)."""
    return check_cutoff_value(key, read_conf_key(root, key))


def check_iso_date(value):
    """Whether `value` is `YYYY-MM-DD` and a day the calendar holds: the shape alone admits a month 13,
    and `fromisoformat` alone admits other spellings a string comparison misreads."""
    try:
        return bool(re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value) and datetime.date.fromisoformat(value))
    except ValueError:
        return False


def check_cutoff_value(key, value):
    """A DATE key's value, the body of `read_cutoff_key` factored out (TOOL-dTrueNorth-16 S14). A set
    value that is not a real ISO date is a REFUSAL, never OFF and never armed (closing review F10;
    round 2 R7 and R11): every cutoff this file reads is armed by a string comparison, so `2026-9-8`
    reports the join as set while grading nothing, and `2026-13-45` has the shape and no day. ONE test
    for EVERY cutoff key, because F10 gated the instance and left SPEC_LEGLINE_CUTOFF standing.
    Returns the value, "" when blank, and None on the refusal, after printing it.
    """
    if value and not check_iso_date(value):
        print(f"spec-tokens: REFUSING — {key} {value} is not an ISO date (YYYY-MM-DD), so "
              "neither the relation nor the arming comparison can read it and the join would report "
              "as set while grading nothing")
        return None
    return value


def read_spec_uids(root, specs):
    """`(build, uid)` -> the live spec files whose H1 line carries that uid.

    TOOL-dDerivedDocket-37. Both halves of a handoff key are read HERE and never from a filename: a
    spec may legally be family-less, carry a record tail or sit in a sub-folder of `spec/`, so its
    filename says nothing about the unit it specs. Keyed per BUILD, because a uid is unique inside
    its build and nowhere else. One uid may map to several files; measured over 649 tracked specs no
    build had two, and keeping the list is what makes that a measurement rather than an assumption.
    """
    uids = {}
    for f in specs:
        m = SPEC_UID.search((root / f).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n"))
        if m:
            uids.setdefault((f.split("/")[2], m.group(1)), []).append(f)
    return uids


def scan_handoffs(root, specs, uids, cutoff):
    """Every `**hands-off**` bullet's backticked payload -> the text of the sibling it names.

    TOOL-dDerivedDocket-37. Returns `(hits, bullets graded, payload tokens, silent bullets)`. A
    blank cutoff is the OFF spelling and grades nothing, which the report line says out loud.

    THE SILENT COUNT IS THE HONEST HALF. A bullet whose target names no live spec in its own build
    is handing to a terminal or a Tier-1 sibling, and a bullet in a source whose H1 carries no uid
    has no key to report a hit under; both are legitimate, both are skipped, and a skip that does
    not announce its size is indistinguishable from coverage. A bullet naming `external` has no
    sibling to join at all and is not read.
    """
    hits, bullets, tokens, silent = [], 0, 0, 0
    if not cutoff:
        return hits, bullets, tokens, silent
    # One read per file, kept flat rather than behind a nested helper: a nested `def` is a function
    # the naming gate grades and §4 Inventory of TOOL-dDerivedDocket-37 declares exactly two.
    cache = {}
    for f in specs:
        m = SPEC_DATE.search("/" + f)
        if not m or m.group(1) < cutoff:
            continue
        if f not in cache:
            cache[f] = (root / f).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        text = cache[f]
        uid = SPEC_UID.search(text)
        source = uid.group(1) if uid else ""
        build = f.split("/")[2]
        # The bullets, their continuation lines and check 12's target rule are design_lib's one edge
        # read (TOOL-dGroundRules-32 S17), the build-order render's consumes read too.
        for target, bullet in load_design_lib().read_spec_edges(text, "hands-off"):
            if target == "external":
                continue
            if not source or (build, target) not in uids:
                silent += 1
                continue
            bullets += 1
            parts = []
            for g in uids[(build, target)]:
                if g not in cache:
                    cache[g] = (root / g).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
                parts.append(cache[g])
            sibling = "\n".join(parts)
            for tok in TICK.findall(bullet):
                if tok == target or UNIT_ID.match(tok) or NOT_A_TOKEN.match(tok):
                    continue
                tokens += 1
                if tok not in sibling:
                    hits.append((f, "handoff", f"{source}>{target}:{tok}", HANDOFF_WHY))
    return hits, bullets, tokens, silent


def scan_design_overlaps(root, files, specs):
    """THE OVERLAP ARM (TOOL-dIndexedDesign-2 S3): `(hits, lines, None)`, or `(None, None, refusal)` where
    `design.overlap` was not read. It joins the write sets of `specs` to every live design of another build by the
    memory-tree kit's `derive_design_overlaps`. Under `warn` each spec with an unacknowledged pair is one
    `spec-tokens: overlap ·` line; under `refuse` it is one hit and no line; under `index-only` nothing is joined. The
    last of `lines` prints on every run. With no policy kit beside this checker the arm is off and says so, as the
    size join's is. A spec whose status is terminal, named under --spec, joins nothing."""
    dl = load_design_lib()
    says = f"spec-tokens: the overlap arm · {len(specs)} live spec(s) · "
    try:
        resolve_kit_dir("policy", "policy.py", HERE)
    except LookupError as exc:
        return [], [f"{says}off, no policy kit beside this checker to read design.overlap through: {exc}"], None
    try:
        value = dl.read_design_policy("design.overlap", root)
    except dl.DesignRefusal as exc:
        return None, None, exc
    if value == "index-only":
        return [], [f"{says}design.overlap index-only, so it reads nothing at spec-write"], None
    memory_root = SPEC_GLOB.split("/", 1)[0]
    designs = dl.read_live_designs(root, set(files) | set(specs), memory_root)
    rows = dl.derive_design_overlaps(root, (), set(specs), memory_root, designs)
    found, graded, hits, lines = dl.derive_open_overlaps(rows, designs), set(specs), [], []
    for d in designs:
        if d.path not in graded or d.unit not in found:
            continue
        pairs, others, paths = found[d.unit]
        what = (f"{d.unit} · {pairs} unacknowledged pair(s) with {dl.render_overlap_names(others)} · paths: "
                f"{dl.render_overlap_names(paths)}")
        if value == "refuse":
            hits.append((d.path, "overlap", f"overlap <- {d.path}", f"{what}; acknowledge each with an `**overlaps**` "
                         "bullet in the Edges block, naming the other unit or the path"))
        else:
            lines.append(f"spec-tokens: overlap · {what} · {d.path}")
    lines.append(f"{says}design.overlap {value} · joined to {len(designs)} live design(s), "
                 f"{sum(1 for d in designs if d.writes is None)} with no Files touched · {len(hits) or len(lines)} "
                 "with an unacknowledged pair")
    return hits, lines, None


def load_kit_module(name):
    """The memory-tree kit's module `name`, loaded by path from `KIT_DIR` (TOOL-dTrueNorth-2, its second
    instance TOOL-dTrueNorth-16 S11).

    A module already loaded under `name` FROM THAT FILE is reused, so a caller that imported it itself
    catches the one refusal class it raises. Otherwise the kit's file is loaded and RETURNED, registered
    under `name` only when that slot is free (TOOL-dTrueNorth-26 S11): a namesake from another file
    already in `sys.modules` stays where it is. While it holds the slot, the kit's load is kept in
    `KIT_LOADS` by its resolved path and every later call reuses that one cached load
    (TOOL-dTrueNorth-31 S11), so one process sees one module and one `DesignRefusal` class, and a refusal
    raised through one load is caught through another. It loads with no bytecode cache written beside
    it, since no join here has a write path. An absent file is an ImportError naming it.
    """
    if KIT_DIR is None:
        raise ImportError(f"the memory-tree kit does not resolve, so the design, the binding lines, the spec "
                          f"filename date and the status header cannot be read: {KIT_MISS}")
    path = KIT_DIR / f"{name}.py"
    mod = sys.modules.get(name)
    if mod is not None and pathlib.Path(getattr(mod, "__file__", None) or ".").resolve() == path.resolve():
        return mod
    if path.resolve() in KIT_LOADS:
        return KIT_LOADS[path.resolve()]
    if not path.is_file():
        raise ImportError(f"{path.as_posix()} is not there, so the design, the binding lines, the spec "
                          "filename date and the status header cannot be read")
    spec = importlib.util.spec_from_file_location(name, path)
    kit = importlib.util.module_from_spec(spec)
    cache, sys.dont_write_bytecode = sys.dont_write_bytecode, True
    try:
        spec.loader.exec_module(kit)
    finally:
        sys.dont_write_bytecode = cache
    if sys.modules.setdefault(name, kit) is not kit:
        KIT_LOADS[path.resolve()] = kit
    return kit


@functools.lru_cache(maxsize=None)
def load_design_lib():
    """The memory-tree kit's `design_lib.py`, `load_kit_module`'s first caller (TOOL-dTrueNorth-2).

    The first load that returns is kept for the process, and a load that raises is not kept
    (TOOL-aPiecewiseGrade-3)."""
    return load_kit_module("design_lib")


# THE ONE SPEC FILENAME DATE (TOOL-dTrueNorth-16 S32), bound to the kit's compiled pattern, so the
# dated joins here and the carries population read one date. A checker copied without the kit binds
# none, and `main` refuses by name before any join that reads a date.
SPEC_DATE = load_design_lib().SPEC_FILE_DATE if DESIGN_LIB else None
# A deploy-time token or an env assignment is never a path or a leg: design_lib's one pattern,
# which its `derive_dir_segments` reads too (TOOL-dGroundRules-32 S9). Bound like SPEC_DATE, so a
# checker copied without the kit binds none and `main` refuses before any join reads it.
NOT_A_TOKEN = load_design_lib().NOT_A_TOKEN if DESIGN_LIB else None
# A citation's trailing line, which the kit's `check_path_shaped` reads too (TOOL-dIndexedDesign-53 S10).
CITE_TAIL = load_design_lib().CITE_TAIL if DESIGN_LIB else None
# The Gates section by its heading text: the kit's one slice, which `read_spec_arm_lines` reads too
# (TOOL-dWellOiledMachine-97 S15). Bound like NOT_A_TOKEN, so `main` refuses before any join reads it.
extract_gates = load_design_lib().extract_gates if DESIGN_LIB else None


def read_carries_specs(root, design, cutoff, files=None, conf=None, pre=None):
    """THE CARRIES JOIN'S POPULATION (TOOL-dTrueNorth-2): `(specs, statuses, skipped)`.

    `specs` is `{build: [(path, text, tally)]}`, the shape `scan_carries` reads: every TRACKED spec
    `design_lib.scan_chain_specs` selects for the view's chain builds at or after `cutoff`, its
    working-tree text, and its row of `design_lib.read_carried_tallies`, `{"n", "ids"}` over every
    non-merge commit that changed it and left it a text, `{}` where none did (TOOL-dLightToll-1 S6).
    `statuses` maps each kept path to its status.

    THE CARRIES JOIN'S WONTDO FILTER (TOOL-dTrueNorth-16 S9), one of two: `main` sets a WONTDO spec apart
    for the arm-labels join with `WONTDO_STATUS`, a header regex, so a header the grammar below refuses
    is graded there and set apart here. Each status is the generator's
    `parse_spec_text`, loaded by path from the kit beside this file, with the conf's family
    alternation, so the join and the units table read one header grammar (S11). A `WONTDO` spec is set
    apart before its history is read and counted under `wontdo`, and a spec whose header does not
    parse, or carries a verb the grammar refuses, under `unparsed`, beside the selector's own reasons.
    Read per path without following a rename, so a rename starts a new history.

    `pre` (TOOL-aLightenedLoop-6 S8) is a `read_carries_texts` answer the caller already read over the
    same arguments, taken as read so the status pass runs once; None reads it here.
    """
    texts, statuses, skipped = pre or read_carries_texts(root, design, cutoff, files, conf)
    tallies = load_design_lib().read_carried_tallies(pathlib.Path(root), list(texts))
    specs = {}
    for p, (build, text) in texts.items():
        specs.setdefault(build, []).append((p, text, tallies[p]))
    return specs, statuses, skipped


def read_carries_texts(root, design, cutoff, files=None, conf=None):
    """`read_carries_specs` up to its history read (TOOL-aLightenedLoop-1 S4): `(texts, statuses,
    skipped)`, `texts` mapping each kept path to `(build, text)`, so a caller that needs only the
    statuses reads no spec history."""
    dl = load_design_lib()
    gbi = load_kit_module("gen_build_index")
    root = pathlib.Path(root)
    if files is None:
        files = read_tracked(root)
    alt = gbi._id_alternation(conf or {})
    kept, skipped = dl.scan_chain_specs(files, design["builds"], cutoff)
    skipped = dict(skipped, wontdo=0, unparsed=0)
    statuses, texts = {}, {}
    for build, path in kept:
        try:
            text = (root / path).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        except OSError as e:
            raise dl.DesignRefusal(f"{path} is a tracked chain spec that cannot be read: {e}") from None
        try:
            unit = gbi.parse_spec_text(text, path, alt)
        except gbi.Problem:
            unit = None
        if unit is None:
            skipped["unparsed"] += 1
            continue
        if unit["status"] == "WONTDO":
            skipped["wontdo"] += 1
            continue
        statuses[path] = unit["status"]
        texts[path] = (build, text)
    return texts, statuses, skipped


def scan_carries(design, specs, exit_mode=False):
    """THE CARRIES JOIN (TOOL-dTrueNorth-2), a pure function over the design `read_design` returns and
    `specs`, `{build: [(path, text, tally)]}`, the shape `read_carries_specs` reads. Its arms are the
    instrument's join (`carries.py:225-290`) arm for arm, each finding `(where, arm, ref, why)`: `where`
    is the spec path for a per-spec arm and the build for a per-clause or exit arm, `ref` the clause id,
    the node or the spec path.

      per spec    malformed, a binding or edge line its parser refuses, after which the spec contributes
                  no binding and so is not also unbound · unbound · withdrawn · ghost · crossbuild ·
                  stale · stopped, a clause the spec's tally counts an earlier revision carrying
                  that this text neither carries nor releases; an empty tally stops nothing
      per clause  ambiguous, two whole carriers or two pinned hashes · parts, not 1 to n · token, a
                  backticked name of the clause in none of its carriers, read from whichever build's
                  folder holds each carrier
      exit only   uncarried · node, and only with `exit_mode=True`

    Two changes from the instrument, each named: the withdrawn ids are the design's, read at its
    baseline, and the clause population is the view's. It parses NO status (TOOL-dTrueNorth-16 S9):
    `read_carries_specs` is this join's WONTDO filter, so a superseded unit's binding lines never
    reach this function to carry or collide with its successor's, and `specs` is measured whole. The
    third, TOOL-dIndexedDesign-16 S4: a pinned `implements=` edge is a whole carrier beside the binding
    lines, both read by `design_lib.read_clause_bindings`.
    Returns `{"findings", "carriers", "measured", "bindings"}`: `carriers` maps `("clause", id)` and
    `("node", key)` to `[(path, "whole" or "part k/n", hash)]`, `measured` is `{build: [path]}` over
    the specs the arms read, and `bindings` each one's parsed lines, None where it was malformed.
    """
    dl = load_design_lib()
    clauses, retired, nodes = design["builds"], design["retired"], design["nodes"]
    owner = {cid: b for b, cl in clauses.items() for cid in cl}
    findings, carriers, measured, bindings, texts = [], {}, {}, {}, {}
    for b, items in specs.items():
        for path, text, _ in items:
            measured.setdefault(b, []).append(path)
            texts[path] = text
            try:
                bindings[path] = dl.read_clause_bindings(text, path)
            except dl.DesignRefusal as e:
                bindings[path] = None
                findings.append((path, "malformed", path, str(e).replace("\n", " ")))
    moved_to = {(x["clause"], x["to"]) for bs in bindings.values() if bs for x in bs if x["kind"] == "moved"}
    for b, items in specs.items():
        for path, text, tally in items:
            bs = bindings.get(path)
            if bs is None:
                continue
            carried = [x for x in bs if x["kind"] == "carries"]
            if not carried and not any(x["kind"] == "derived" for x in bs):
                findings.append((path, "unbound", path, "carries nothing and is derived from nothing: a chain "
                                 "spec names the clause or node it carries, or the decision it derives from"))
            for x in carried:
                if x["node"]:
                    carriers.setdefault(("node", x["node"]), []).append((path, "whole", None))
                    continue
                cid, h = x["clause"], x["hash"]
                kind = "whole" if x["part"] is None else "part %d/%d" % x["part"]
                if cid in retired:
                    findings.append((path, "withdrawn", cid, f"carries {cid}, an id the design's [clause-ids] "
                                     "section withdraws"))
                    continue
                if cid not in owner:
                    findings.append((path, "ghost", cid, f"carries {cid}, which no clause of the design has "
                                     "(a ghost id)"))
                    continue
                if owner[cid] != b and (cid, b) not in moved_to:
                    findings.append((path, "crossbuild", cid, f"carries {cid}, a clause of {owner[cid]}, and no "
                                     f"**Moved:** line names it to {b}"))
                    continue
                cur = clauses[owner[cid]][cid][1]
                if h != cur:
                    findings.append((path, "stale", cid, f"pins {cid}@{h}, and the clause's text in the view "
                                     f"hashes {cur} (a stale pin)"))
                carriers.setdefault(("clause", cid), []).append((path, kind, h))
            if tally:
                now = {x["clause"] for x in carried if x["clause"]}
                released = {x["clause"] for x in bs if x["kind"] in CARRIES_RELEASES}
                for cid in sorted(set(tally["ids"]) - now - released):
                    findings.append((path, "stopped", cid, f"stopped carrying {cid}, which "
                                     f"{tally['ids'][cid]} of the {tally['n']} revision(s) read carried, "
                                     "with no move, retirement or deferral recorded"))
    for (kind, ref), cs in sorted(carriers.items()):
        if kind != "clause":
            continue
        whole = [c for c in cs if c[1] == "whole"]
        pins = sorted({c[2] for c in cs})
        if len(whole) > 1 or len(pins) > 1:
            findings.append((owner[ref], "ambiguous", ref, f"carried whole by {len(whole)} spec(s)"
                             + (f", pinned to {len(pins)} hashes ({', '.join(pins)})" if len(pins) > 1 else "")
                             + f": {', '.join(c[0] for c in cs)}"))
        if not whole:
            # TOOL-dTrueNorth-26 S2: n is every part carrier's, so carriers stating two totals are a
            # finding naming each, and only one n is compared with the sorted k values.
            parts = sorted(c[1] for c in cs)
            totals = sorted({int(p.split("/")[1]) for p in parts})
            if len(totals) > 1:
                named = ", ".join(str(t) for t in totals[:-1]) + f" and {totals[-1]}"
                findings.append((owner[ref], "parts", ref, f"carried in parts {', '.join(parts)}, whose carriers "
                                 f"state the totals {named}, not one n"))
            elif sorted(int(p.split()[1].split("/")[0]) for p in parts) != list(range(1, totals[0] + 1)):
                findings.append((owner[ref], "parts", ref, f"carried in parts {', '.join(parts)}, not 1 to {totals[0]}"))
    for b in sorted(measured):
        released = {x["clause"] for p in measured[b] for x in bindings[p] or [] if x["kind"] in CARRIES_RELEASES}
        for cid, (text, _, _) in clauses.get(b, {}).items():
            cs = carriers.get(("clause", cid))
            if not cs:
                if exit_mode and cid not in released:
                    findings.append((b, "uncarried", cid, f"{cid} is carried by no spec and released by none"))
                continue
            joined = " ".join(texts[c[0]] for c in cs)
            for tok in dl.extract_clause_tokens(text):
                if tok not in joined:
                    findings.append((b, "token", cid, f"{cid}'s token `{tok}` appears in none of its carriers "
                                     f"({', '.join(sorted({c[0] for c in cs}))})"))
        for node in sorted(nodes.get(b, ())):
            if exit_mode and ("node", node) not in carriers:
                findings.append((b, "node", node, f"owned node {node} is named by no spec"))
    return {"findings": findings, "carriers": carriers, "measured": measured, "bindings": bindings}


def derive_carries_coverage(root, files=None, conf=None, building=False):
    """The carries join's coverage, read once (TOOL-dTrueNorth-2): the one value the leg and the
    coverage region read. The keys come from `conf`, the caller's parse of `.memory-tree.conf`, or
    from `design_lib.read_design_conf`'s when it passes none, so the leg and the generator read one
    value of each (TOOL-dTrueNorth-16 S14). THE KEY RULE AND THE CUTOFF (S7), stated in
    `design_lib.py`'s docstring: blank `SPEC_CARRIES_CUTOFF` is `{"state": "off", "why": ...}` whatever
    the design keys hold; set with every `DESIGN_*` key blank, a refusal naming the cutoff and the
    keys; set over a partial set, `read_design_keys`' refusal naming each blank key. Armed, it reads
    the design through `read_design`, the population through `read_carries_specs`, and runs
    `scan_carries` once with `exit_mode=True`; it returns `{"state": "armed", "cutoff", "measured",
    "skipped", "withdrawn", "builds"}`, `builds` carrying an entry for EVERY chain build of the view, a
    build with no spec included: its clauses, owned nodes, specs with their statuses, the fields
    `carries.py:293-312` computes, computed the same way, and its findings with their arm labels.
    TOOL-dIndexedDesign-16 S2 adds `policy`, the values of `design.coverage` and
    `design.coverage.semantic`, and to each build `by_spec`, `{spec path: [(arm, ref)]}` over its own
    specs: each per-spec finding, and each per-clause one on every carrier of its clause; the exit-only
    arms stay the build's. Under `design.coverage off` no join is read: `findings` and `by_spec` None. A
    cutoff `check_cutoff_value` refused, a blank or unreadable design key and an unreadable history
    each raise `DesignRefusal`; a measured count of zero is returned, and refusing it is the leg's.

    `building=True` (TOOL-aLightenedLoop-1 S4, check 29's staged read) returns early, after the
    statuses, when no chain spec is INPROGRESS: `{"state": "armed", "cutoff", "building": False,
    "policy", "builds"}`, each build carrying its `specs` and a `findings` and `by_spec` of None. WHAT IT DOES NOT CHECK: on
    that path a history read that would have failed is never reached.
    """
    root = pathlib.Path(root)
    dl = load_design_lib()
    if conf is None:
        conf = dl.read_design_conf(root)
    cutoff = check_cutoff_value(CARRIES_KEY, str(conf.get(CARRIES_KEY) or "").strip())
    if cutoff == "":
        return {"state": "off", "why": f"{CARRIES_KEY} blank"}
    if cutoff is None:
        raise dl.DesignRefusal(f"{CARRIES_KEY} is not an ISO date, as the refusal above says")
    if dl.read_design_keys(root, conf) is None:
        raise dl.DesignRefusal(f"{CARRIES_KEY} {cutoff} is set and every DESIGN_* key ({', '.join(dl.DESIGN_KEYS)}) "
                               "is blank, so the carries join has no design to read", blank=dl.DESIGN_KEYS)
    policy = {"design.coverage": dl.read_design_policy("design.coverage", root),
              "design.coverage.semantic": dl.read_design_policy("design.coverage.semantic", root)}
    design = dl.read_design(root, conf)
    off = policy["design.coverage"] == "off"
    pre = None
    if building or off:
        pre = texts, statuses, skipped = read_carries_texts(root, design, cutoff, files, conf)
        if off or "INPROGRESS" not in statuses.values():
            # TOOL-aLightenedLoop-1 S4 — no chain spec is building, so check 29 grades nothing: no
            # history read and no join. `findings` is None, never [], so no reader takes this value
            # for a clean coverage.
            return {"state": "armed", "cutoff": cutoff, "policy": policy, "measured": len(texts),
                    **({} if off else {"building": False}),
                    "builds": {b: {"specs": [(p, statuses[p]) for p, (at, _t) in texts.items() if at == b],
                                   "findings": None, "by_spec": None} for b in design["builds"]}}
    specs, statuses, skipped = read_carries_specs(root, design, cutoff, files, conf, pre=pre)
    scan = scan_carries(design, specs, exit_mode=True)
    carriers, bindings, measured = scan["carriers"], scan["bindings"], scan["measured"]
    home = {p: b for b, ps in measured.items() for p in ps}
    by_spec = {}
    for where, arm, ref, _why in scan["findings"]:
        if arm in CARRIES_EXIT_ARMS:
            continue
        for p in [where] if where in home else [c[0] for c in carriers.get(("clause", ref), ())]:
            by_spec.setdefault(p, {})[(arm, ref)] = None    # each pair once, in the join's order
    builds = {}
    for b, cl in design["builds"].items():
        own = [(p, x) for p in measured.get(b, []) for x in bindings[p] or []]
        whole = [i for i in cl if any(c[1] == "whole" for c in carriers.get(("clause", i), []))]
        released = [(x["clause"], x["kind"], x["decision"]) for _, x in own if x["kind"] in CARRIES_RELEASES]
        builds[b] = {
            "clauses": list(cl), "nodes": sorted(design["nodes"].get(b, ())),
            "specs": [(p, statuses[p]) for p in measured.get(b, [])],
            "whole": whole,
            "split": [i for i in cl if carriers.get(("clause", i)) and i not in whole],
            "released": released,
            "uncarried": [i for i in cl if not carriers.get(("clause", i)) and i not in {r[0] for r in released}],
            "stale": [i for i in cl if any(c[2] and c[2] != cl[i][1] for c in carriers.get(("clause", i), []))],
            "ambiguous": [i for i in cl if len([c for c in carriers.get(("clause", i), []) if c[1] == "whole"]) > 1],
            "unnamed": sorted(n for n in design["nodes"].get(b, ()) if ("node", n) not in carriers),
            "derived": [(p, x["decision"]) for p, x in own if x["kind"] == "derived"],
            "blind": [i for i in cl if not dl.extract_clause_tokens(cl[i][0])],
            "findings": [f for f in scan["findings"] if home.get(f[0], f[0]) == b],
            "by_spec": {p: list(by_spec[p]) for p in measured.get(b, []) if p in by_spec}}
    return {"state": "armed", "cutoff": cutoff, "policy": policy, "measured": len(home), "skipped": skipped,
            "withdrawn": sorted(design["retired"]), "builds": builds}


def check_bare_shaped(tok, exts):
    """A bare file name the paths join grades at a ROOT install only (TOOL-aRepatriatedFork-54 S2):
    no `/`, none of `check_path_shaped`'s exclusions, and an extension some tracked file carries, so
    `kit.toml` is graded and `json.loads` is prose. It resolves as the basename of a tracked file."""
    if "/" in tok or NOT_A_TOKEN.match(tok) or " " in tok or "*" in tok or "?" in tok:
        return False
    if CITE_TAIL.search(tok) or tok.rstrip("/.") != tok:
        return False
    return pathlib.PurePosixPath(tok).suffix in exts


def render_unfenced(text):
    """`text` with its fenced blocks blanked line for line, so every line number still holds, by the
    machine the hygiene engine's `_unfenced` reads a spec with: a backtick or a tilde marker opens a
    fence, only the marker that opened it closes it, and the other marker inside is content. A private
    boolean toggle was the first spelling, and it answered the fence question differently from the
    engine in both directions (closing review of dGatedProse, round 1, R3).
    """
    lines, fence = [], ""
    for ln in text.split("\n"):
        head = ln.rstrip("\r").lstrip()
        mark = "```" if head.startswith("```") else "~~~" if head.startswith("~~~") else ""
        if mark and (not fence or mark == fence):
            fence = "" if fence else mark
            lines.append("")
            continue
        lines.append("" if fence else ln)
    return "\n".join(lines)


STATUS_HEAD = re.compile(r"^\*\*Status:\*\*.*$", re.M)


def check_live_header(text, state=LIVE):
    """True when the spec's status header, its first `**Status:**` line outside a fenced block,
    carries a LIVE token, or one of `state` where that is given. A fenced example's status line is
    never read (PLAY-dOrderedCharter-63)."""
    head = STATUS_HEAD.search(render_unfenced(text))
    return bool(head) and bool(state.match(head.group(0)))


def scan_supersede(root, specs, cutoff):
    """The supersede join over `specs` (TOOL-dFoldedAudit-4). Returns `(hits, examined, carriers)`:
    `examined` counts the specs dated at or after `cutoff`, each instance of the phrase in one of them
    is a hit on the line it opens, and `carriers` counts every other spec holding the phrase, which a
    blank cutoff leaves as all of them. The blanking is section 8's rule for a mark, read over the
    whole text: fences by `render_unfenced`, then code spans and double-quoted spans, none of which
    moves a newline. A span leaves a `_` and not nothing, so removing one forges no phrase out of the
    words either side of it.
    """
    hits, examined, carriers = [], 0, 0
    for f in specs:
        m = SPEC_DATE.search("/" + f)
        graded = bool(cutoff) and bool(m) and m.group(1) >= cutoff
        examined += 1 if graded else 0
        text = (root / f).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
        body = re.sub(r'"[^"\n]*"', "_", TICK.sub("_", render_unfenced(text)))
        lines = [body.count("\n", 0, p.start()) + 1 for p in SUPERSEDE_PHRASE.finditer(body)]
        if graded:
            hits += [(f, "supersede", f"supersede <- line {n}", SUPERSEDE_WHY) for n in lines]
        elif lines:
            carriers += 1
    return hits, examined, carriers


def scan_claims(text):
    """The claims join over one spec's text (TOOL-dGatedProse-2). Returns `(runs, hits, clears)`:
    `runs` counts the distinct matched runs, each hit is `(line, object, class, arms, cite)` and each
    clear is `(line, object, arms, why)`, where `arms` names every arm that reached the object's run,
    so a run two arms reach is ONE run carrying both. Fenced blocks are blanked first, by
    `render_unfenced`, so a spec may exhibit the refused sentence as a worked example, in either
    fence, and every line number still holds.
    """
    body = render_unfenced(text)
    starts = [m.start() for m in TICK.finditer(body)]
    found = {}
    for name, arm in CLAIM_ARMS:
        for s in starts:
            m = arm.match(body, s)
            if m:
                found.setdefault(m.span("run"), set()).add(name)
    # A passive or fronted arm matched at a token INSIDE a chain yields a tail of the run it already
    # matched from the chain's head; the tail's arms fold into the run that contains it.
    runs = {}
    for span in sorted(found, key=lambda sp: (sp[0], -sp[1])):
        outer = next((o for o in runs if o[0] <= span[0] and span[1] <= o[1]), None)
        runs.setdefault(outer or span, set()).update(found[span])
    hits, clears = [], []
    for (a, b), names in sorted(runs.items()):
        arms = tuple(n for n, _ in CLAIM_ARMS if n in names)
        for om in TICK.finditer(body, a, b):
            obj, line = om.group(1), body.count("\n", 0, om.start()) + 1
            row = next((r for r in CLAIM_REFUSALS if r[1].search(obj)), None)
            if row and row[0]:
                hits.append((line, obj, row[0], arms, row[2]))
            else:
                clears.append((line, obj, arms, row[2] if row else "cleared: no path, glob or "
                               "code-symbol shape"))
    return len(runs), hits, clears


def check_claim_canary():
    """Assert `CLAIM_CANARY` STRUCTURALLY (TOOL-dGatedProse-2, S3). Returns None when it holds, else
    the first failure as a sentence: every arm is the designated arm of a refused entry, every class
    appears, a clearing entry exists, no entry spells its verb in lowercase, and each entry's scan
    carries its designated arm and its expected verdict. An arm added without an entry refuses here,
    at startup, and so does a dead arm, a lost case fold or a lost space clause.
    """
    arms = [n for n, _ in CLAIM_ARMS]
    refused = [e for e in CLAIM_CANARY if e[2]]
    for n in arms:
        if not any(e[1] == n for e in refused):
            return f"arm {n!r} is the designated arm of no refused entry"
    for cls in (r[0] for r in CLAIM_REFUSALS if r[0]):
        if not any(e[2] == cls for e in refused):
            return f"class {cls!r} appears in no refused entry"
    if len(refused) == len(CLAIM_CANARY):
        return "no entry must clear, so nothing pins the space clause"
    for sentence, arm, cls in CLAIM_CANARY:
        if arm not in arms:
            return f"entry {sentence!r} names {arm!r}, which is not an arm"
        if re.search(r"claim", sentence):
            return f"entry {sentence!r} spells its verb in lowercase, so the case fold is not load-bearing"
        _, hits, clears = scan_claims(sentence)
        if cls:
            if len(hits) != 1 or hits[0][2] != cls or arm not in hits[0][3]:
                return (f"entry {sentence!r} expected one {cls} hit through arm {arm!r}, got "
                        f"{[(h[1], h[2], h[3]) for h in hits]}")
        elif hits or not any(arm in c[2] for c in clears):
            return (f"entry {sentence!r} expected to clear through arm {arm!r}, got hits "
                    f"{[(h[1], h[2]) for h in hits]} and clears {[(c[1], c[2]) for c in clears]}")
    return None


def read_waivers(root):
    """-> (the waived tokens, each refused row's malformed line), or None for an absent registry. A
    LEDGER POPULATION keyed by `token` (TOOL-dWitnessedBar-16 S4), read through the memory-tree kit's
    ledger factory, its token verbatim; a row's reason is the conversion record's or its widen
    record's, never the row's. A row the factory refuses waives nothing and reds as a stale waiver."""
    p = root / WAIVERS
    if not p.exists():
        return None
    try:
        kit = str(resolve_kit_dir("memory-tree", "legacy_ledger.py", HERE))
    except LookupError as exc:
        print(f"spec-tokens: REFUSING — {WAIVERS} is read through the ledger factory and {exc}")
        raise SystemExit(2) from None
    if kit not in sys.path:
        sys.path.insert(0, kit)
    import legacy_ledger as LL  # noqa: PLC0415  the factory, found where this install put it
    rows, bad = LL.read_rows(p, 1, verbatim=(0,))
    return {key[0] for key in rows}, [LL.render_malformed(entry) for entry in bad]


def read_ended_legs(root):
    """-> ({leg or path: (ended-on, successor, retiring unit)}, [(row, why)] for each malformed row) of
    `ENDED_LEGS` (DEPL-dShippedRelease-66 S2, S4). Both kinds of row are in the one dict, and
    `check_path_shaped` over the key tells a path from a leg (DEPL-dShippedRelease-100 S1). It parses its
    own TAB cells and is no ledger population, since a retirement adds rows. A malformed row holds
    nothing. An absent file is no row, and it is opened and never probed for, so the input record holds
    the attempt."""
    rows, bad = {}, []
    try:
        text = (root / ENDED_LEGS).read_bytes().decode("utf-8", "replace")
    except FileNotFoundError:
        return rows, bad
    for line in text.splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        cells = line.split("\t")
        if len(cells) != 4 or not all(c and c == c.strip() for c in cells):
            bad.append((line, "is not four tab-separated cells, `<leg or path>`, `<ended-on>`, "
                              "`<successor or none>` and `<retiring unit>`"))
        elif not check_iso_date(cells[1]):
            bad.append((cells[0], f"its ended-on {cells[1]} is not an ISO date (YYYY-MM-DD)"))
        elif cells[0] in rows:
            bad.append((cells[0], "an earlier row already names this leg or path"))
        else:
            rows[cells[0]] = tuple(cells[1:])
    return rows, bad


def read_carried_tokens(root, carried, unheld, files, bare, ctx):
    """The names of `unheld`, rows of `ENDED_LEGS` no live spec leans on, that a spec of `carried`, the DEFERRED ones, leans on
    (DEPL-dShippedRelease-106 S1): each read as `scan_live_spec` reads a live one, its hits left aside. Only a spec whose text holds
    such a name is read, and none where every row is held already."""
    found = set()
    for f in carried if unheld else ():
        text = (root / f).read_bytes().decode("utf-8", "replace")
        if any(tok in text for tok in unheld - found):
            found |= {tok for _f, kind, tok, _why in scan_live_spec(root, f, files, bare, ctx)[1] if kind in ("ended", "ended-path")}
    return found


def read_ended_row(ended, tok, dated):
    """-> (held, said) for `tok` against the rows `read_ended_legs` returned, the one date rule of the
    legs and paths joins (DEPL-dShippedRelease-100 S2). `held` is true when a row names `tok` and
    `dated`, the spec's filename date match or None, is on or before its ended-on; `said` tells the
    retirement, and is empty with no row."""
    row = ended.get(tok)
    if not row:
        return False, ""
    return bool(dated) and dated.group(1) <= row[0], f"ended {row[0]} by {row[2]}, successor: {row[1]}"


def read_size_ceilings(tooldir, root):
    """The size join's inputs (TOOL-aMendedFleet-25, TOOL-dGroundRules-9): `(answer, highwater, judge,
    off)`. `answer` is the policy kit's CapAnswer for the CLASS cap, read through `resolve_caps` in
    `root` at its landed revision, or None when the arm is off, `off` then saying why: no class
    value, or no policy kit beside this checker, found by `resolve_kit_dir`. `judge` is that kit's
    `check_cap`. `highwater` maps each path the high-water sidecar beside the leg manifest records to
    its bytes, parsed tab-separated with comment and blank lines skipped and the value stripped of
    whitespace. A high-water row that is not a number, and every refusal the policy reader makes, a
    class row that is not a number among them, REFUSE: None after printing the refusal, never zero
    and never off."""
    rows = {}
    p = tooldir / SIZE_HIGHWATER_NAME
    if p.exists():
        for line in p.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n").splitlines():
            if not line.strip() or line.lstrip().startswith("#"):
                continue
            key, _, val = line.partition("\t")
            rows[key] = "".join(val.split())
    bad = [(k, v) for k, v in rows.items() if not v.isdigit()]
    if bad:
        print(f"spec-tokens: REFUSING — the size join's row for {bad[0][0]} in {SIZE_HIGHWATER_NAME} is not a "
              f"number: '{bad[0][1]}'; it would read as zero or as off")
        return None
    highwater = {k: int(v) for k, v in rows.items()}
    try:
        kit = str(resolve_kit_dir("policy", "budgets.py", HERE))
    except LookupError as exc:
        return None, highwater, None, f"no policy kit beside this checker to read the ceiling through: {exc}"
    if kit not in sys.path:
        sys.path.insert(0, kit)
    import budgets  # the policy kit's caps module, found above; never at import time, which gen_build_index shares
    try:
        answer = budgets.resolve_caps([SIZE_CLASS_KEY], str(root))[SIZE_CLASS_KEY]
    except budgets.policy.Refusal as exc:
        print(f"spec-tokens: REFUSING — the size join's ceiling for {SIZE_CLASS_KEY} did not read: {exc}")
        return None
    if not answer.value:
        return None, highwater, None, f"no class value for {SIZE_CLASS_KEY}: {answer.reason}"
    return answer, highwater, budgets.check_cap, ""


def scan_spec_sizes(root, specs, files, answer, highwater, hw_rel, judge):
    """The size join (TOOL-aMendedFleet-25) over the LIVE specs: each measured in bytes with carriage
    returns stripped, as check-template-size.sh measures. Returns `(hits, stale, held, largest,
    warned)`.

    A spec over the ceiling, `answer.value`, with no high-water row is a hit; one with a row is HELD
    while it does not exceed the row, and a hit naming both figures once it does. Each hit carries
    the verdict `judge(answer, bytes, path)` returns (TOOL-dGroundRules-9): one that does not refuse
    is printed as its `BUDGET WARN` line, counted in `warned` and never a hit. A row keyed under
    `memory/builds/` that names anything but a live spec over the ceiling is STALE — untracked,
    terminal or back under it — the rule a waiver row nothing produces already meets. `largest` is
    the largest unheld spec as `(bytes, path)`, or None. It does not price growth under the ceiling,
    and it reads no line count: the template gate prices bytes only, and so does this."""
    ceiling = answer.value
    hits, stale, held, largest, size, warned = [], [], 0, None, {}, 0
    # The policy kit's module, on the path since `read_size_ceilings` found it: a warned verdict carries
    # its `gate-warn` marker line after it (TOOL-dWitnessedBar-29 S2), built by the kit's one factory.
    import budgets
    for f in specs:
        n = len((root / f).read_bytes().replace(b"\r", b""))
        size[f] = n
        rec = highwater.get(f)
        if n > ceiling and rec is not None:
            if n <= rec:
                held += 1
                continue
            verdict = judge(answer, n, f)
            if verdict.refuse:
                hits.append((f, "size", f"size <- {f}",
                             f"held at its recorded high-water {rec} in {hw_rel} and now {n} bytes "
                             f"(+{n - rec}); a held spec may shrink and may not grow · {verdict.line}"))
            else:
                warned += 1
                print(f"{verdict.line} · held at its recorded high-water {rec} in {hw_rel}, grown +{n - rec}")
                print(budgets.render_warn_marker(f, f"{answer.cap} · {n} {answer.unit} over {answer.value}"))
            continue
        if largest is None or n > largest[0]:
            largest = (n, f)
        if n > ceiling:
            verdict = judge(answer, n, f)
            if verdict.refuse:
                hits.append((f, "size", f"size <- {f}",
                             f"{n} bytes, {n - ceiling} over the spec ceiling {ceiling}; split the spec "
                             f"or move history out of it · {verdict.line}"))
            else:
                warned += 1
                print(verdict.line)
                print(budgets.render_warn_marker(f, f"{answer.cap} · {n} {answer.unit} over {answer.value}"))
    for key in sorted(highwater):
        if not key.startswith("memory/builds/"):
            continue
        if key not in files:
            stale.append(("HIGH-WATER", key, f"in {hw_rel} — untracked"))
        elif key not in size:
            what = "terminal" if SPEC_PATH.match(key) else "not a spec"
            stale.append(("HIGH-WATER", key, f"in {hw_rel} — {what}"))
        elif size[key] <= ceiling:
            stale.append(("HIGH-WATER", key, f"in {hw_rel} — back under the ceiling "
                                             f"({size[key]} <= {ceiling})"))
    return hits, stale, held, largest, warned


def read_arm_lines(text):
    """`text`'s `New arm:` lines, the walk `scan_arm_covers` states, as `[(suite path, [covers tokens
    per field])]`: the suite is the line's first field, its backticks dropped (TOOL-dFairHearing-48 S9).
    The lines are the memory-tree kit's `design_lib.read_spec_arm_lines`, the one arm-line read the
    build-order write set shares (TOOL-dWellOiledMachine-93 S2), each split into its fields by the kit's
    `design_lib.read_arm_fields`, the one field split the write set reads too (TOOL-dWellOiledMachine-96 S1)."""
    dl, read = load_design_lib(), []
    for arm in dl.read_spec_arm_lines(text):
        parts = dl.read_arm_fields(arm)
        read.append((parts[0].strip("`"), [fl.split()[1:] for fl in parts if fl.startswith("covers ")]))
    return read


def scan_arm_labels(root, specs, files):
    """THE ARM-LABELS JOIN (TOOL-dFairHearing-48 S9). -> (hits, carriers, graded)."""
    hits, carriers, graded = [], 0, 0
    for f in specs:
        text = render_unfenced((root / f).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n"))
        bullets = ARM_LABEL_BULLET.findall(text)
        if not bullets:
            continue
        carriers += 1
        arms = read_arm_lines(text)
        for label, ac in ARM_LABEL.findall(" ".join(bullets)):
            graded += 1
            suites = [p for p, fields in arms if any(ac in toks for toks in fields) and p in files]
            said = re.compile(re.escape(label) + r"(?![0-9])")
            if not any(said.search((root / p).read_bytes().decode("utf-8", "replace")) for p in suites):
                hits.append((f, "arm-labels", f"arm-labels <- {f} {label}",
                             f"no suite a New arm line covers {ac} with carries this label"))
    return hits, carriers, graded


def scan_arm_covers(f, text):
    """THE COVERS JOIN (TOOL-aMendedFleet-75): every id a `New arm:` line's `covers` field names must
    be a criterion label this spec's acceptance section defines.

    An arm line opens `New arm:` at column 0 inside the Gates section and runs on through every
    following indented non-blank line. Its fields split on ` · `; a field opening `covers ` yields its
    whitespace-separated tokens. `none` passes standing alone in its field and is a hit beside an id.
    A line with no such field is legal and ungraded, and an id in the line's other fields is prose,
    never read: a line citing another record's criterion in prose is innocent (§8 F2 measured one).
    Returns `(hits, arm_lines, carriers, tokens_graded)`; the counts feed the join's liveness line.
    The hit token carries the spec path, so a waiver row reaches this spec's id and no other's.
    """
    arms = read_arm_lines(text)
    labels = set(AC_LABEL.findall(extract_acceptance(text) or ""))
    hits, carriers, graded = [], 0, 0
    for _suite, fields in arms:
        carriers += 1 if fields else 0
        for toks in fields:
            for tok in toks:
                graded += 1
                if tok == "none" and len(toks) == 1:
                    continue
                if tok == "none":
                    why = "`none` stands alone in a covers field, never beside an id"
                elif tok in labels:
                    continue
                else:
                    why = "not a criterion label this spec's Acceptance section defines"
                hits.append((f, "covers", f"covers <- {f} {tok}", why))
    return hits, len(arms), carriers, graded


# THE FIELDS JOIN (TOOL-dIndexedDesign-7 S5, S6): the three sub-heads a structured spec carries, each with the
# section holding it. The key is TOOL-dIndexedDesign-9's, so one date asks for the tags and the fields together.
TAGS_KEY = "SPEC_TAGS_CUTOFF"
FIELD_SECTIONS = {"Definitions": "section.design", "Interfaces": "section.design", "Invariants": "section.non-goals"}
FIELD_HEAD = re.compile(r"^###[ \t]+(\S.*?)[ \t]*$", re.M)
FIELD_BULLET = re.compile(r"([ \t]*)(?:[-*+]|[0-9]+[.)])[ \t]")
FIELD_TERM = re.compile(r"- \*\*(.+?)\*\* — \S.*")
FIELD_INVARIANT = re.compile(r"- \*\*(V[0-9]+)\*\* — \S.*?\s(?:Held by (AC[0-9]+[a-z]?(?:(?:, and |, | and )AC[0-9]+[a-z]?)*)\.?"
                             r"|NOT OBSERVED\W*\w.*)")
FIELD_TABLE = ["Interface", "Direction", "Spelling", "Counterpart"]
FIELD_VERBS = {"takes": "consumes-from", "produces": "hands-off"}


def read_field_entries(body):
    """`(first, bullets, rows)` of one sub-head's body (TOOL-dIndexedDesign-7 S5): `first` its first non-blank
    line, `bullets` each list item's lines, its indented lines with it, and `rows` every table line, a table running
    from a line opening `|` to the next blank line, so a row that lost its opening bar is still a row. A bullet
    indented two spaces or more under another is that item's own prose; one with none above it is an item."""
    first, bullets, rows, table, item = "", [], [], False, None
    for line in body.split("\n"):
        first = first or line.strip()
        bullet = FIELD_BULLET.match(line)
        top = bool(bullet) and (len(bullet[1]) < 2 or not bullets)
        table = bool(line.strip()) and not top and (table or line.lstrip().startswith("|"))
        if table:
            rows.append(line.strip())
        elif top:
            item = [line]
            bullets.append(item)
        elif item is not None and line[:1] in (" ", "\t"):
            item.append(line)
        elif line.strip():
            item = None
    return first, bullets, rows


def check_field_definitions(items, text):
    """`[(term, finding)]` over the `### Definitions` items: one off its grammar, a term defined twice, and a
    term the spec spells nowhere but in its own items. A use is the term as a whole word, any case, across a wrap
    and with a plural `s` or `es`; whether the use means what the definition says is not asked."""
    out, own = [], {}
    for n, lines in enumerate(items, 1):
        joined = " ".join(x.strip() for x in lines)
        m = FIELD_TERM.fullmatch(joined)
        if not m:
            out.append((f"item {n}", f"`{joined[:60]}` is not `- **<term>** — <definition>`"))
            continue
        own.setdefault(" ".join(m[1].replace("`", "").split()).lower(), []).append(joined)
    whole = " ".join(text.split())
    for term, defs in own.items():
        said = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(term) + r"(?:e?s)?(?![A-Za-z0-9_])", re.I)
        if len(defs) > 1:
            out.append((term, f"`{term}` is defined {len(defs)} times"))
        if len(said.findall(whole)) <= sum(len(said.findall(d)) for d in defs):
            out.append((f"{term} unused", f"`{term}` is defined and used nowhere else in the spec"))
    return out


def check_field_invariants(items, labels):
    """`[(label, finding)]` over the `### Invariants` items: one off its grammar, and one held by an `AC<n>` that
    is no label of `labels`, the acceptance section's. Whether that criterion observes the invariant is not asked."""
    out = []
    for n, lines in enumerate(items, 1):
        joined = " ".join(x.strip() for x in lines)
        m = FIELD_INVARIANT.fullmatch(joined)
        if not m:
            out.append((f"item {n}", f"`{joined[:60]}` is not `- **V<n>** — <invariant>. Held by AC<n>.` or "
                                     "`NOT OBSERVED` and the reason"))
            continue
        out += [(f"{m[1]} {ac}", f"{m[1]} is held by {ac}, which the Acceptance section does not define")
                for ac in re.findall(r"AC[0-9]+[a-z]?", m[2] or "") if ac not in labels]
    return out


def check_field_interfaces(rows, text, build):
    """`[(row, finding)]` over the `### Interfaces` table: a header or a row off its grammar, and a row
    whose counterpart is a unit of `build` with no `### Edges` bullet of the matching verb naming that unit and
    carrying the row's spelling. A counterpart of another build is not joined, and neither is `external`."""
    cells = [[c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", r.removeprefix("|").removesuffix("|"))]
             for r in rows]
    if cells[0] != FIELD_TABLE or not all(re.fullmatch(r":?-+:?", c) for c in (cells[1:2] or [[""]])[0]):
        return [("table", f"its table does not open `| {' | '.join(FIELD_TABLE)} |` and a rule line")]
    out = []
    for n, (raw, row) in enumerate(zip(rows[2:], cells[2:]), 1):
        name, way, spelled, other = row if len(row) == 4 else ("", "", "", "")
        other, tok = other.strip("`"), re.fullmatch(r"`([^`]+)`", spelled)
        if not name or way not in FIELD_VERBS or not tok or not (other == "external" or UNIT_ID.match(other)):
            out.append((f"row {n}", f"row `{raw[:80]}` is not an interface, `takes` or `produces`, one spelling in "
                                    "backticks, and a unit id or `external`"))
            continue
        if other == "external" or not re.fullmatch(r"[^-]+-" + re.escape(build) + r"-[0-9]+", other):
            continue
        said = re.compile(r"(?<![A-Za-z0-9_])" + re.escape(" ".join(tok[1].split())) + r"(?![A-Za-z0-9_])")
        if not any(t == other and said.search(" ".join(b.split()))
                   for t, b in load_design_lib().read_spec_edges(text, FIELD_VERBS[way])):
            out.append((f"{tok[1]} {other}", f"the row that {way} `{tok[1]}` with {other} has no `### Edges` bullet "
                                             f"**{FIELD_VERBS[way]}** naming that unit and carrying that spelling"))
    return out if len(rows) > 2 else [("empty", "its table holds no row; write `none` for a unit that takes and "
                                                "produces nothing")]


def scan_spec_fields(f, text, cutoff):
    """THE FIELDS JOIN over spec `f` (TOOL-dIndexedDesign-7 S5): `(hits, graded, entries read)`. A spec carrying
    one of the three sub-heads anywhere is graded on all three, and so is a Tier-2 spec dated at or after a set
    `cutoff`; any other is not graded. A field that is absent, outside its section, there twice or empty is a
    finding, never a skip. Fenced blocks are blanked first. A sub-head spelled another way opts nothing in."""
    dl, body = load_design_lib(), render_unfenced(text)
    dated, head = SPEC_DATE.search("/" + f), STATUS_HEAD.search(body)
    owed = bool(cutoff and dated and dated[1] >= cutoff and head and re.search(r"\bTier-2\b", head[0]))
    if not owed and not any(h in FIELD_SECTIONS for h in FIELD_HEAD.findall(body)):
        return [], False, 0
    labels = set(AC_LABEL.findall(dl.read_spec_section(body, "section.acceptance") or ""))
    found, entries = [], 0
    for field, tag in FIELD_SECTIONS.items():
        parts = FIELD_HEAD.split(dl.read_spec_section(body, tag) or "")
        held = [b for h, b in zip(parts[1::2], parts[2::2]) if h == field]
        if len(held) != 1:
            why = f"`### {field}` stands {len(held)} times in" if held else f"no `### {field}` sub-head in"
            found.append((field, field, f"{why} the [{tag}] section"))
            continue
        first, bullets, rows = read_field_entries(held[0])
        own, stray = (rows, bullets) if field == "Interfaces" else (bullets, rows)
        entries += max(len(rows) - 2, 0) if field == "Interfaces" else len(own)
        if first == "none" and not own and not stray:
            continue
        if not own:
            got = []
        elif field == "Interfaces":
            got = check_field_interfaces(rows, body, f.split("/")[2])
        elif field == "Definitions":
            got = check_field_definitions(bullets, text)
        else:
            got = check_field_invariants(bullets, labels)
        if stray:
            got.append(("form", f"{len(stray)} line(s) or item(s) are not in this field's form, "
                                + ("a table" if field == "Interfaces" else "a bullet list")))
        if first == "none":
            got.append(("none", "`none` stands beside an entry"))
        elif not own and not stray:
            got.append(("empty", "it holds neither an entry nor the single word `none`"))
        found += [(field, f"{field}:{key}", why) for key, why in got]
    return [(f, "fields", f"fields <- {f} {key}", f"{field} · {why}") for field, key, why in found], True, entries


# THE ARM-LABELS JOIN (TOOL-dFairHearing-48 S9): the bullet, read across its indented wrap, and a label in it.
ARM_LABEL_BULLET = re.compile(r"^- The suite arm labels\b(.*(?:\n[ \t]+.*)*)", re.M)
ARM_LABEL = re.compile(r"`([A-Z]+[0-9]+ (AC[0-9]+))`")
WONTDO_STATUS = re.compile(r"^\*\*Status:\*\*\s*WONTDO", re.M)


# THE PACKET JOIN (TOOL-dGroundRules-63). The instrument is DERIVED from the one tracked file this
# shape matches: spelling its id would cite a live spec from product source. Its builds are the
# registry's `slug` rows (TOOL-aUntrackedPacket-1).
PACKET_INSTRUMENT = re.compile(r"memory/builds/dClosedLoop/build/[^/]*-build-[^/]+-packet\.py")
CHAIN_REGISTRY = "memory/project/chain.toml"
# TOOL-aBatchedPacket-1: the instrument's front door, run in its place when it sits beside this file.
PACKET_DOOR = "chain-packet.py"
PACKET_WORKERS = 4   # packets, or --run-checks children, run at once (TOOL-dLightToll-5)
LIVE_EXCLUDED = ("LANDED", "ABORTED", "LANDING")
RUN_PHASE = re.compile(r"^phase: (\S+)", re.M)


def scan_live_packets(root, files, only=""):
    """(hits, live, checked, unchecked) over every chain build whose run is live, or None with no
    instrument tracked. The builds are the chain registry's, since no packet is tracked. More than one
    instrument tracked, or a registry naming no build, is a ValueError: picking one would grade by
    accident, and an empty chain would read as no live run. With `only` set, that build's packet alone
    is checked and `unchecked` is the set of the other live slugs (TOOL-dLightToll-5 S1). The checks run
    side by side and the hits keep the slugs' order. Each adds a `packet` line to the input record before the pool starts, so `--input-key`
    refuses that record: a replay would render the packet again, and the threads share the trace's
    unlocked `depth`, which must never decide a key."""
    inst = sorted(f for f in files if PACKET_INSTRUMENT.fullmatch(f))
    if not inst:
        return None
    if len(inst) > 1:
        raise ValueError(f"{len(inst)} tracked files match the packet instrument's shape: {', '.join(inst)}")
    registry = root / CHAIN_REGISTRY
    rows = tomllib.loads(registry.read_text(encoding="utf-8")).get("build") if registry.is_file() else None
    slugs = sorted({r["slug"] for r in rows or () if isinstance(r, dict) and isinstance(r.get("slug"), str)})
    if not slugs:
        raise ValueError("the registry " + ("names no chain build" if registry.is_file() else "does not exist"))
    todo, live, unchecked = [], 0, set()
    for slug in slugs:
        run_md = root / "memory" / "builds" / slug / "RUN.md"
        if not run_md.is_file():
            continue
        phases = RUN_PHASE.findall(run_md.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n"))
        if not phases or phases[-1] in LIVE_EXCLUDED:
            continue
        live += 1
        if only and slug != only:
            unchecked.add(slug)
            continue
        door = HERE / PACKET_DOOR
        todo.append((slug, f"memory/builds/{slug}/RUN.md",
                     [sys.executable, str(door) if door.is_file() else inst[0], "--check", slug]))
        add_input_line("packet", slug=slug)
    with concurrent.futures.ThreadPoolExecutor(max_workers=PACKET_WORKERS) as pool:
        done = list(pool.map(lambda t: subprocess.run(t[2], cwd=root, capture_output=True), todo))
    hits = []
    for (slug, where, _argv), p in zip(todo, done):
        if p.returncode:
            out = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n").splitlines()
            summary = out[0] if out else "(no output)"
            hits.append((where, "packet", slug, f"packet.py --check exited {p.returncode}: {summary}"))
    return hits, live, len(todo), unchecked


def read_named_specs(root, args):
    """The --spec population (TOOL-dPavedRoad-1): each operand made root-relative as a POSIX path,
    sorted and de-duplicated, or None after printing the REFUSING line for the first bad one. Every
    later argument not opening with `-` is an operand, as --legs-for reads its own."""
    ops = [a for a in args if not a.startswith("-")]
    if not ops:
        print("spec-tokens: REFUSING — --spec names no spec")
        return None
    out = set()
    for op in ops:
        p = pathlib.Path.cwd() / op
        if not p.is_file():
            print(f"spec-tokens: REFUSING — --spec {op} is not a file")
            return None
        try:
            rel = p.resolve().relative_to(root.resolve()).as_posix()
        except ValueError:
            rel = ""
        if not SPEC_PATH.match(rel):
            print(f"spec-tokens: REFUSING — --spec {op} is not a spec under memory/builds/<slug>/spec/")
            return None
        out.add(rel)
    return sorted(out)


def run_spec_checks(root, args):
    """--run-checks (TOOL-aScopedCheck-3): a spec writer's four checks over the named specs, as children
    run side by side from <root>. Prints each child's output under its name in the plan's order, then one
    verdict line for each, and returns the highest exit status. A checker this install lacks is a `not
    run` line that moves no status; where no bash runs, the hygiene rows carry status 2."""
    specs = read_named_specs(root, args)
    if specs is None:
        return 2
    plan = [(f"memory hygiene · {s}", "memory-tree", "check-memory-hygiene.sh", ["--only", "12", "--spec", s])
            for s in specs]
    plan += [("spec tokens", "", pathlib.Path(__file__).name, ["--spec", *specs]),
             ("lexicon", "lexicon", "lexicon.py", []),
             ("writing practice", "playbook", "writing_practice.py", ["check", "pinned-facts", *specs])]
    rows, shell = [], None   # rows: (name, the child's argv or None, the status without one, its words)
    for name, home, anchor, words in plan:
        try:
            script = ((resolve_kit_dir(home, anchor, HERE) if home else HERE) / anchor).as_posix()
        except LookupError as exc:
            rows.append((name, None, None, str(exc)))
            continue
        launcher = sys.executable
        if anchor.endswith(".sh"):
            shell = shell or load_kit_module("tree_lib").scan_bash(script)
            launcher = shell[0]
        rows.append((name, [launcher, script, *words], None, "") if launcher else (name, None, 2, shell[2]))
    env = dict(os.environ, PYTHONIOENCODING="utf-8")   # a piped Python on Windows writes the ANSI code page
    with concurrent.futures.ThreadPoolExecutor(max_workers=PACKET_WORKERS) as pool:
        done = list(pool.map(lambda r: r[1] and subprocess.run(
            r[1], cwd=root, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT), rows))
    verdicts, worst = [], 0
    for (name, _argv, status, said), p in zip(rows, done):
        if p:
            said = p.stdout.decode("utf-8", "replace").replace("\r\n", "\n")
            # A child a signal killed reads negative on POSIX, which the highest status would drop.
            status = p.returncode if p.returncode >= 0 else 128 - p.returncode
        if status is None:
            verdicts.append(f"spec-tokens: run-checks · {name} · not run · {said}")
            continue
        print(f"== {name}")
        print(said, end="" if not said or said.endswith("\n") else "\n")
        verdicts.append(f"spec-tokens: run-checks · {name} · exit {status}")
        worst = max(worst, status)
    print("\n".join(verdicts))
    return worst


def print_usage():
    """--help: the docstring's own command lines, so the usage is never a second list."""
    print("usage:")
    for line in __doc__.splitlines():
        if re.match(r"  \S", line) and "<prefix>/check-spec-tokens.py" in line:
            print(line)


def read_pass_spec(root, files, args):
    """The --pass-spec population (TOOL-aNimbleMend-4): the spec of the newest unit the range's commits
    name, as a one-path list `--spec`'s path grades; [] after the zero line when they name no specced
    unit; None after a REFUSING line. The range is the first operand, else `$GATE_BASE..HEAD` when
    GATE_BASE is set and not empty, else `HEAD~1..HEAD`. It reaches git as ONE argument, and a range
    with no `..`, or either end naming no revision, refuses: nothing falls back to another range.
    The unit and its spec are the memory-tree kit's `read_newest_unit` and `load_spec_paths`."""
    ops = [a for a in args if not a.startswith("-")]
    base = os.environ.get("GATE_BASE") or ""
    rng = ops[0] if ops else f"{base}..HEAD" if base else "HEAD~1..HEAD"
    try:
        rc = load_kit_module("routed_commits")
        if ".." not in rng or rng.startswith("-") or rc.run_git(root, "rev-parse", "--quiet", rng, may_fail=True) is None:
            print(f"spec-tokens: REFUSING — --pass-spec {rng} is not a range whose two ends resolve")
            return None
        uid = rc.read_newest_unit(root, rng)
        if not uid:
            print(f"spec-tokens: --pass-spec · {rng} · names no specced unit · 0 spec(s) graded")
            return []
        conf = rc.load_conf(root)
        memory_root = (conf.get("MEMORY_ROOT") or "memory").strip().strip("/")
        paths = rc.load_spec_paths(root, sorted(files), memory_root, rc.extract_families(conf))[0][uid]
    except ImportError as exc:
        print(f"spec-tokens: REFUSING — --pass-spec cannot load its unit lookup: {exc}")
        return None
    except Exception as exc:  # noqa: BLE001 - the kit's Refusal, re-raised unless it is that class
        if not isinstance(exc, load_kit_module("routed_commits").Refusal):
            raise
        print(f"spec-tokens: REFUSING — --pass-spec {rng}: {exc}")
        return None
    # A terminal spec is no pass in progress, and the whole-tree run grades live specs only, so grading
    # it here would make the two legs disagree over one waiver row (TOOL-dLinkedLibrary-11's, at bb692598).
    text = (pathlib.Path(root) / paths[0]).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
    if not check_live_header(text):
        print(f"spec-tokens: --pass-spec · {rng} · {uid} · {paths[0]} is terminal · 0 spec(s) graded")
        return []
    print(f"spec-tokens: --pass-spec · {rng} · {uid} · {paths[0]}")
    return paths[:1]


class MemberProbe:
    """A set `scan_live_spec` may only ask `in` of (TOOL-aPiecewiseGrade-1 S3): each answer comes from
    the real set, and the question is added to the open trace segment as a `member` line, named by
    `of`, and to nothing else. Any other use raises TypeError, so a grading that iterates or sizes
    the set fails loudly rather than caching an answer its key never saw."""
    __slots__ = ("of", "real")

    def __init__(self, of, real):
        self.of, self.real = of, real

    def check_member(self, key):
        if INPUT_TRACE["segment"] is not None:
            INPUT_TRACE["segment"].add(json.dumps({"kind": "member", "of": self.of, "key": key},
                                                  sort_keys=True, separators=(",", ":")))
        return key in self.real

    __contains__ = check_member   # `in` reads the class attribute; the lexicon grades the def's verb


def derive_spec_context(ctx):
    """The context digest every per-spec key carries (TOOL-aPiecewiseGrade-1 S3): the SHA-1 over the
    launcher, the bytes of this checker and of every module loaded from the memory-tree kit dir by
    now, each named by its realpath, and `ctx` as sorted JSON, so a moved conf key moves it."""
    kit = os.path.normcase(os.path.realpath(KIT_DIR)) if KIT_DIR else None
    mods = {os.path.realpath(__file__)}
    for mod in list(sys.modules.values()) + list(KIT_LOADS.values()):
        p = getattr(mod, "__file__", None)
        if p and kit and os.path.normcase(os.path.dirname(os.path.realpath(p))) == kit:
            mods.add(os.path.realpath(p))
    h = hashlib.sha1(f"{sys.executable}\0{sys.version}\0".encode("utf-8"))
    for p in sorted(mods):
        try:
            ans = hashlib.sha1(pathlib.Path(p).read_bytes()).hexdigest()
        except OSError:
            ans = "absent"
        h.update(f"{p}\0{ans}\n".encode("utf-8"))
    h.update(json.dumps(ctx, sort_keys=True, default=sorted).encode("utf-8"))
    return h.hexdigest()


# The per-spec counter names, spelled once (TOOL-aPiecewiseGrade-5 S1): `scan_live_spec` returns
# these and `main` reads them back by name; the order is the cache entry's `counts` key order.
SPEC_COUNTERS = ("skipped", "graded", "ungraded", "noheading", "bar_examined", "bar_specs",
                 "bar_carriers", "g_examined", "g_specs", "g_carriers", "g_nosubhead", "g_nogates",
                 "c_runs", "c_specs", "c_cleared", "cv_lines", "cv_specs", "cv_carriers", "cv_graded",
                 "so_examined", "so_specs", "so_bare", "ao_graded", "ao_bad", "fl_graded", "fl_entries", "fl_bad")


def read_spec_cache(cache, nxt, f, context, names):
    """The lookup of live spec `f` in `<cache>` (TOOL-aPiecewiseGrade-1 S3): its `(hits, near,
    counts)` when the entry parses, names `f`, its key equals the SHA-1 of `context` and the
    replay of its `.inputs`, and its `counts` key set is `SPEC_COUNTERS` (TOOL-aPiecewiseGrade-5 S4);
    the entry's two files are then copied into the caller's next-generation directory `<nxt>`
    (TOOL-aPiecewiseGrade-4 S2). Any other answer, an OSError or a parse failure included, is None:
    a miss."""
    eid = hashlib.sha1(f.encode("utf-8")).hexdigest()
    src, dst = pathlib.Path(cache), pathlib.Path(nxt)
    try:
        entry = json.loads((src / f"{eid}.json").read_bytes().decode("utf-8"))
        if entry["path"] != f:
            return None
        digest = derive_input_digest(src / f"{eid}.inputs", names)
        if digest is None or hashlib.sha1(f"{context}\0{digest}".encode("utf-8")).hexdigest() != entry["key"]:
            return None
        got = ([tuple(str(x) for x in h) for h in entry["hits"]], [tuple(str(x) for x in n) for n in entry["near"]],
               {str(k): int(v) for k, v in entry["counts"].items()})
        if got[2].keys() != set(SPEC_COUNTERS):
            return None
        for name in (f"{eid}.json", f"{eid}.inputs"):
            shutil.copyfile(src / name, dst / name)
        return got
    except (OSError, ValueError, KeyError, TypeError, AttributeError):
        return None


def write_spec_cache(nxt, f, segment, got, context, names):
    """One entry of the next generation (TOOL-aPiecewiseGrade-1 S3, S4): `f` is appended to
    `<nxt>/graded.list`, `<nxt>` the directory the caller named (TOOL-aPiecewiseGrade-4 S2), and,
    when `segment` holds only `read` and `member` lines, its `.inputs` and then its `.json`, keyed on
    the replay of the `.inputs` just written, are written beside it. A write that fails leaves that
    entry out and prints nothing."""
    nxt = pathlib.Path(nxt)
    eid = hashlib.sha1(f.encode("utf-8")).hexdigest()
    try:
        with open(nxt / "graded.list", "a", encoding="utf-8", newline="\n") as fh:
            fh.write(f + "\n")
    except OSError:
        pass
    if not all(json.loads(x).get("kind") in ("read", "member") for x in segment):
        return
    try:
        with open(nxt / f"{eid}.inputs", "w", encoding="utf-8", newline="\n") as fh:
            fh.write("".join(x + "\n" for x in sorted(segment)))
        digest = derive_input_digest(nxt / f"{eid}.inputs", names)
        if digest is None:
            raise OSError("unreplayable")
        with open(nxt / f"{eid}.json", "w", encoding="utf-8", newline="\n") as fh:
            json.dump({"path": f, "key": hashlib.sha1(f"{context}\0{digest}".encode("utf-8")).hexdigest(),
                       "hits": got[0], "near": got[1], "counts": got[2]}, fh)
    except OSError:
        for name in (f"{eid}.inputs", f"{eid}.json"):
            try:
                (nxt / name).unlink()
            except OSError:
                pass


def scan_live_spec(root, f, files, bare, ctx):
    """One live spec's grading, `main`'s per-spec loop body (TOOL-aPiecewiseGrade-1 S1): the leg,
    legline, paths, bar, guards, cite, claims, covers, source, ac-order and fields joins over spec `f`.
    Returns `(hits, near, counts)`, the spec's raw findings before any waiver or join and its
    counters, a dict keyed by the names `SPEC_COUNTERS` holds (TOOL-aPiecewiseGrade-5 S2). It reads the spec's bytes itself, each file a citation names, `files` and the
    root-install sets `bare` by membership only, and `ctx`, which holds every other value it reads."""
    legs, guarded, broad, legs_path = ctx["legs"], ctx["guarded"], ctx["broad"], ctx["legs_path"]
    flag_suites, legline_cut, direct_cut = ctx["flag_suites"], ctx["legline_cut"], ctx["direct_cut"]
    guards_cut, ac_order_cut, ended = ctx["guards_cut"], ctx["ac_order_cut"], ctx["ended"]
    hits, near = [], []
    counts = dict.fromkeys(SPEC_COUNTERS, 0)
    text = (root / f).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
    m = SPEC_DATE.search("/" + f)
    armed = bool(direct_cut) and bool(m) and m.group(1) >= direct_cut
    g_armed = bool(guards_cut) and bool(m) and m.group(1) >= guards_cut
    named = set()                 # the manifest names the leg line contributes
    pop_toks, bar_toks = [], []   # every graded-population token · the (token, reason) bar hits
    gates = extract_gates(text)
    if gates is None:
        # No Gates heading at all. Silent by design, and counted apart from the section that
        # exists and contributes nothing: the two silences have different remedies, so a single
        # "ungraded" number would tell a reader to fix the wrong half.
        counts["noheading"] += 1
        gates = ""
    contributed = 0
    for line in gates.splitlines():
        if not LEG_LINE.match(line):
            continue
        for tok in TICK.findall(line):
            pop_toks.append(tok)
            # The bar test runs FIRST, on the raw token. NOT_A_TOKEN drops a `GATE_` prefix and
            # NOT_A_LEG a `bash ` opener or a slash, and the motivating instruction carries all
            # three; a bar token was never a leg, so it contributes nothing and continues.
            why = check_bar(tok, flag_suites)
            if why:
                bar_toks.append((tok, why))
                continue
            if NOT_A_TOKEN.match(tok):
                continue
            # A token that IS a manifest name resolves BEFORE the shape exclusions. Those
            # exclusions exist to drop commands, conf keys and graded files out of the join, and
            # they were written against tokens that are none of them — but a real leg name
            # carrying a `/`, or opening with a command verb, was being discarded UNREAD, so a
            # correct §7 contributed nothing and the spec looked like prose.
            if tok not in legs and NOT_A_LEG.search(tok):
                continue
            counts["graded"] += 1
            contributed += 1
            held, said = read_ended_row(ended, tok, m)
            if tok in legs:
                named.add(tok)
            elif held:
                # Held by its retirement row (DEPL-dShippedRelease-66 S2): `main` counts these for the
                # join's line and finds the rows nothing leans on by them.
                near.append((f, "ended", tok, said))
            else:
                hits.append((f, "leg", tok, f"not a name in {legs_path}" + (f", {said}" if said else "")))
    if not contributed and extract_gates(text) is not None:
        counts["ungraded"] += 1
        if legline_cut:
            m = SPEC_DATE.search("/" + f)
            if m and m.group(1) >= legline_cut:
                hits.append((f, "legline", f,
                             "section 7 carries a Gates heading and contributes no leg name, "
                             f"required at/after {LEGLINE_KEY} {legline_cut}"))
    for bullet in re.findall(r"^- .*(?:\n  .*)*", extract_acceptance(text) or "", re.M):
        for tok in TICK.findall(bullet):
            pop_toks.append(tok)
            # First here too, and the paths join still runs over the token's words: a tracked
            # runner path resolves either way, and the two joins answer different questions.
            why = check_bar(tok, flag_suites)
            if why:
                bar_toks.append((tok, why))
            for word in tok.split():
                if load_design_lib().check_path_shaped(word, files):
                    counts["graded"] += 1
                    if word not in files:
                        held, said = read_ended_row(ended, word, m)
                        if held:   # a deleted path's row (DEPL-dShippedRelease-100 S2), counted in `main`
                            near.append((f, "ended-path", word, said))
                        else:
                            hits.append((f, "path", word, "not tracked by git ls-files"
                                         + (f", {said}" if said else "")))
                elif bare is not None and check_bare_shaped(word, bare[0]):
                    counts["graded"] += 1
                    if word not in bare[1]:
                        hits.append((f, "path", word, "not tracked by git ls-files"))
    if armed:
        counts["bar_specs"] += 1
        counts["bar_examined"] += len(pop_toks)
        hits += [(f, "bar", tok, why) for tok, why in bar_toks]
    elif bar_toks:
        # Not graded, but COUNTED and listed: a skip that does not announce its size is
        # indistinguishable from coverage, and the OFF state hides the most.
        counts["bar_carriers"] += 1
        where = f"predates {DIRECT_KEY} {direct_cut}" if direct_cut else f"{DIRECT_KEY} blank (arm off)"
        near += [(f, "bar", tok, where) for tok, _why in bar_toks]
    graded_set = set(pop_toks)
    near += [(f, "bar", tok, "outside the graded population")
             for tok in TICK.findall(text) if check_bar(tok, flag_suites) and tok not in graded_set]
    # THE GUARDS JOIN (TOOL-aBlindedTrial-8): the declared write set against every guarded leg.
    # One hit per MISSING leg, its token naming the first declared path that trips it — the
    # composite keeps a `[leg]` waiver row keyed on the bare leg name from swallowing it.
    touched = extract_files_touched(text, files)
    if touched is None:
        counts["g_nosubhead"] += 1
        touched = ([], [])
    declared, roots = touched
    # A one-segment ROOT under the sub-head declares nothing (round 2, R1), and says so.
    near += [(f, "guards", p, "a one-segment root declares nothing, not joined - name the files or "
                              "a directory of two or more segments") for p in roots]
    missing = []
    # The legline arm's precondition, mirrored (R4): a spec with NO Gates heading is the light
    # profile's legal shape and is not joined — counted, NOT examined, and every path it declares
    # that would have tripped a joined guard is named as NEAR, so the skip has a size and a name
    # (round 2, R8).
    if declared and extract_gates(text) is None:
        counts["g_nogates"] += 1
        near += [(f, "guards", p, "no Gates heading, not joined") for p in declared
                 if any(load_design_lib().check_guard_trips(p, g) for _, gs in guarded for g in gs)]
    elif extract_gates(text) is not None:
        if g_armed:
            counts["g_specs"] += 1
            counts["g_examined"] += len(declared)
        for leg, gs in guarded:
            if leg in named:
                continue
            path = next((p for p in declared if any(load_design_lib().check_guard_trips(p, g) for g in gs)), None)
            if path is not None:
                missing.append((leg, path))
    if g_armed:
        hits += [(f, "guards", f"{leg} <- {path}",
                  f"§4 files-touched names {path}, which trips the guard of leg {leg!r}, "
                  "absent from the §7 leg line") for leg, path in missing]
    elif missing:
        counts["g_carriers"] += 1
        where = f"predates {GUARDS_KEY} {guards_cut}" if guards_cut else f"{GUARDS_KEY} blank (arm off)"
        near += [(f, "guards", f"{leg} <- {path}", where) for leg, path in missing]
    # A path whose only guard matches are BROAD is EXCLUDED, and says so under --list, count and all.
    for p in declared:
        if any(load_design_lib().check_guard_trips(p, g) for _, gs in guarded for g in gs):
            continue
        hit = [g for g in broad if load_design_lib().check_guard_trips(p, g)]
        if hit:
            near.append((f, "guards", p, "matches only the broad guard(s) "
                         + " ".join(f"{g} ({broad[g]} legs)" for g in hit)
                         + ", excluded from the join"))
    for path, line in CITE.findall(text):
        if path not in files:
            counts["skipped"] += 1
            continue
        counts["graded"] += 1
        n = len((root / path).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n").splitlines())
        if int(line) > n:
            hits.append((f, "cite", f"{path}:{line}", f"file has {n} lines"))
    # THE CLAIMS JOIN (TOOL-dGatedProse-2): every live spec, and no cutoff (owner, 2026-09-21).
    runs, c_hits, c_clears = scan_claims(text)
    counts["c_runs"] += runs
    counts["c_specs"] += 1 if runs else 0
    counts["c_cleared"] += len(c_clears)
    # The composite token keeps a `[path]` waiver on the bare string out of this join's key space
    # in both directions, as the guards join's does (closing review, round 1, R1).
    hits += [(f, "claims", f"claims <- {obj}", f"{cls} at line {line}, arm(s) {'+'.join(arms)} — "
              + CLAIMS_WHY.format(cls=cls, cite=cite)) for line, obj, cls, arms, cite in c_hits]
    near += [(f, "claims", f"claims <- {obj}", f"line {line}, arm(s) {'+'.join(arms)} — {why}")
             for line, obj, arms, why in c_clears]
    cv_hits, n, c, k = scan_arm_covers(f, text)
    hits += cv_hits
    counts["cv_lines"] += n
    counts["cv_specs"] += 1 if n else 0
    counts["cv_carriers"] += c
    counts["cv_graded"] += k
    # THE SOURCE JOIN (TOOL-dGroundRules-46): the acceptance section whole, fences included.
    n = len(SOURCE_CMD.findall(extract_acceptance(text) or ""))
    counts["so_examined"] += n
    counts["so_specs"] += 1 if n else 0
    so_hits = scan_bare_sources(text)
    counts["so_bare"] += len(so_hits)
    hits += [(f, "source", op, SOURCE_WHY) for op in so_hits]
    # THE AC-ORDER JOIN (TOOL-dSafePassage-41, the predicate of TOOL-dSafePassage-26 S45): a live
    # spec dated at or after AC_ORDER_KEY lists its section 6 labels ascending, and the first label
    # listed before a lower one is the finding (AC2 of `AC2, AC1`). A repeated label is no descent.
    m = SPEC_DATE.search("/" + f)
    if ac_order_cut and m and m.group(1) >= ac_order_cut:
        counts["ao_graded"] += 1
        labs = [(int(x[2:].rstrip("abcdefghijklmnopqrstuvwxyz")), x[2:].lstrip("0123456789"), x)
                for x in AC_LABEL.findall(extract_acceptance(text) or "")]
        bad = next((a for a, b in zip(labs, labs[1:]) if b < a), None)
        if bad:
            counts["ao_bad"] += 1
            hits.append((f, "ac-order", f"ac-order <- {bad[2]}",
                         f"section 6 lists {bad[2]} before a lower label; its criteria must ascend at/after "
                         f"{AC_ORDER_KEY} {ac_order_cut}"))
    fl_hits, fl_graded, n = scan_spec_fields(f, text, ctx["tags_cut"])
    hits += fl_hits
    counts["fl_graded"] += 1 if fl_graded else 0
    counts["fl_entries"] += n
    counts["fl_bad"] += len(fl_hits)
    return hits, near, counts


def main(argv):
    if "--help" in argv or "-h" in argv:   # ahead of the root, so it answers outside a repository
        print_usage()
        return 0
    if "--input-key" in argv:   # TOOL-aLightenedLoop-3 S5: a query over a record, ahead of the spec walk
        ops = argv[argv.index("--input-key") + 1:]
        key = derive_input_digest(ops[0]) if ops else None
        if key is None:
            return 1
        print(key)
        return 0
    listing = "--list" in argv
    root = pathlib.Path(run("git", "rev-parse", "--show-toplevel").strip())
    if not root.name:
        print("spec-tokens: not a git repo")
        return 2
    if argv[:1] == ["--run-checks"]:
        return run_spec_checks(root, argv[1:])

    files = read_tracked(root)
    if "--pass-spec" in argv and ("--spec" in argv or "--legs-for" in argv):
        print("spec-tokens: REFUSING — --pass-spec takes its one spec from the range, so it runs "
              "beside neither --spec nor --legs-for")
        return 2
    if "--legs-for" in argv:   # a query, branched ahead of the spec walk: it grades no spec
        return print_legs_for(root, files, argv[argv.index("--legs-for") + 1:])
    if SPEC_DATE is None:
        print(f"spec-tokens: REFUSING — the memory-tree kit's design_lib.py does not resolve ({KIT_MISS}), and "
              "its SPEC_FILE_DATE is the one spec filename date every dated join reads (TOOL-dTrueNorth-16 "
              "S32), so no spec could be dated")
        return 1
    named_specs = None
    if "--spec" in argv:
        named_specs = read_named_specs(root, argv[argv.index("--spec") + 1:])
        if named_specs is None:
            return 2
    elif "--pass-spec" in argv:   # the pass's own spec, handed to the --spec path below
        named_specs = read_pass_spec(root, files, argv[argv.index("--pass-spec") + 1:])
        if not named_specs:
            return 2 if named_specs is None else 0
    if named_specs is not None:   # the writer's self-check: LIVE and git ls-files are not consulted
        specs, frozen, unretired, carried = named_specs, 0, list(named_specs), []
    else:
        allspecs = sorted(f for f in files
                          if SPEC_PATH.match(f))
        specs, frozen, unretired, carried = [], 0, [], []
        for f in allspecs:
            text = (root / f).read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")
            if check_live_header(text):
                specs.append(f)
            else:
                frozen += 1
                carried += [f] if check_live_header(text, CARRIED) else []
            if not WONTDO_STATUS.search(text):
                unretired.append(f)
    if not specs:
        print("spec-tokens: REFUSING — no tracked spec matched "
              f"{SPEC_GLOB}; a lint that graded nothing reports the same zero as a clean tree")
        return 1

    global LEGS
    legs_path, troot = derive_legs_path(root)
    if legs_path is None:
        print(f"spec-tokens: REFUSING — no single {LEGS_NAME} is derivable under {root.as_posix()}, "
              "so the leg join cannot run")
        return 1
    LEGS = legs_path.relative_to(root.resolve()).as_posix()
    if not legs_path.exists():
        print(f"spec-tokens: REFUSING — {LEGS} is missing, so the leg join cannot run")
        return 1
    try:
        rows = json.loads(legs_path.read_bytes().decode("utf-8"))
        # The manifest's `{prefix}` token (§8 F1 of TOOL-aRepatriatedFork-29) resolves to the tool
        # root it sits in, so a guard joins a spec's repo-relative write set as it always has.
        for r in rows:
            if r.get("guard"):
                r["guard"] = [resolve_prefix_token(g, troot) for g in r["guard"]]
        legs = {r["name"] for r in rows}
        guarded, broad = derive_guarded_legs(rows)
        flag_suites = derive_flag_suites(rows)
    except Exception as exc:  # noqa: BLE001 - a malformed manifest is a refusal, not a pass
        print(f"spec-tokens: REFUSING — {LEGS} did not parse: {exc}")
        return 1
    if not legs:
        print(f"spec-tokens: REFUSING — {LEGS} declares no leg")
        return 1

    sizes = read_size_ceilings(legs_path.parent, root)
    if sizes is None:
        return 1
    tool_rel = legs_path.parent.relative_to(root.resolve()).as_posix()
    hw_rel = (f"{tool_rel}/" if tool_rel != "." else "") + SIZE_HIGHWATER_NAME

    waivers = read_waivers(root)
    if waivers is not None:
        waivers, waiver_bad = waivers
    if waivers is None:
        print(f"spec-tokens: REFUSING — {WAIVERS} is absent; a registry nobody created is a "
              "decision nobody made")
        return 1

    ended, ended_bad = read_ended_legs(root)

    legline_cut = read_cutoff_key(root, LEGLINE_KEY)
    direct_cut = read_cutoff_key(root, DIRECT_KEY)
    handoff_cut = read_cutoff_key(root, HANDOFF_KEY)
    guards_cut = read_cutoff_key(root, GUARDS_KEY)
    supersede_cut = read_cutoff_key(root, SUPERSEDE_KEY)
    ac_order_cut = read_cutoff_key(root, AC_ORDER_KEY)
    tags_cut = read_cutoff_key(root, TAGS_KEY)
    if None in (legline_cut, direct_cut, handoff_cut, guards_cut, supersede_cut, ac_order_cut, tags_cut):
        return 1
    relation = check_cutoff_relation(root, DIRECT_KEY, direct_cut) if direct_cut else ""
    grelation = check_cutoff_relation(root, GUARDS_KEY, guards_cut) if guards_cut else ""
    srelation = check_cutoff_relation(root, SUPERSEDE_KEY, supersede_cut) if supersede_cut else ""
    if relation is None or grelation is None or srelation is None:
        return 1
    # The claims join's LIVENESS ASSERTION, before the population loop: an entry that does not hold
    # means an arm, the case fold or the space clause is broken, and the loop's zero would then be
    # indistinguishable from a clean corpus.
    canary = check_claim_canary()
    if canary:
        print(f"spec-tokens: REFUSING — CLAIM_CANARY does not hold: {canary}; the claims join would "
              "report a broken arm as a clean corpus")
        return 1
    # A ROOT INSTALL's bare file names (TOOL-aRepatriatedFork-54 S2): the tracked extensions and
    # basenames, built once. At any other tool root this stays None and the base rule holds.
    bare = None
    if not troot:
        names = {f.rsplit("/", 1)[-1] for f in files}
        bare = ({pathlib.PurePosixPath(n).suffix for n in names} - {""}, names)
    ctx = {"legs": legs, "guarded": guarded, "broad": broad, "legs_path": LEGS, "flag_suites": flag_suites,
           "legline_cut": legline_cut, "direct_cut": direct_cut, "guards_cut": guards_cut,
           "ac_order_cut": ac_order_cut, "ended": ended,
           "tags_cut": tags_cut}
    # THE INCREMENTAL MODE (TOOL-aPiecewiseGrade-1 S2): off under --spec and --pass-spec, and it prints
    # nothing. It reads <cache> and writes the whole next generation only into <nxt>, the directory
    # the caller made and named (TOOL-aPiecewiseGrade-4 S1, S2), which it never creates or removes.
    # Two names for one directory would write the directory the run reads, so that pair is the plain run.
    cache = os.environ.get("SPEC_TOKENS_CACHE", "").rstrip("/" + os.sep) if named_specs is None else ""
    nxt = os.environ.get("SPEC_TOKENS_CACHE_NEXT", "").rstrip("/" + os.sep)
    if not nxt or (cache and os.path.normcase(os.path.realpath(cache)) == os.path.normcase(os.path.realpath(nxt))):
        cache = ""
    if cache:
        try:
            open(os.path.join(nxt, "graded.list"), "w", encoding="utf-8").close()
        except OSError:
            pass
        context = derive_spec_context(ctx)
        names = {"files": files} if bare is None else {"files": files, "exts": bare[0], "names": bare[1]}
        probe = {k: MemberProbe(k, v) for k, v in names.items()}
        probe_bare = None if bare is None else (probe["exts"], probe["names"])
    hits, near, seen_waived, totals = [], [], set(), dict.fromkeys(SPEC_COUNTERS, 0)
    for f in specs:
        got = read_spec_cache(cache, nxt, f, context, names) if cache else None
        if got is None and cache:
            INPUT_TRACE["segment"] = set()
            try:
                got = scan_live_spec(root, f, probe["files"], probe_bare, ctx)
            finally:
                segment, INPUT_TRACE["segment"] = INPUT_TRACE["segment"], None
            write_spec_cache(nxt, f, segment, got, context, names)
        elif got is None:
            got = scan_live_spec(root, f, files, bare, ctx)
        # TOOL-aPiecewiseGrade-5 S3: an invariant of this checker's own code, reached only by an edit
        # to it, such as `counts["x"] = 0` in `scan_live_spec`, since S2 seeds every fresh set and
        # `read_spec_cache` misses on every other cached one; so it raises, never a refusal line.
        if got[2].keys() != totals.keys():
            raise KeyError(f"{f}: counter names {sorted(got[2].keys() ^ totals.keys())} are not SPEC_COUNTERS")
        hits += got[0]
        near += got[1]
        for k, v in got[2].items():
            totals[k] += v
    skipped, graded, ungraded, noheading = (totals[k] for k in ("skipped", "graded", "ungraded", "noheading"))
    bar_examined, bar_specs, bar_carriers = (totals[k] for k in ("bar_examined", "bar_specs", "bar_carriers"))
    g_examined, g_specs, g_carriers, g_nosubhead, g_nogates = (
        totals[k] for k in ("g_examined", "g_specs", "g_carriers", "g_nosubhead", "g_nogates"))
    c_runs, c_specs, c_cleared = (totals[k] for k in ("c_runs", "c_specs", "c_cleared"))
    cv_lines, cv_specs, cv_carriers, cv_graded = (totals[k] for k in ("cv_lines", "cv_specs", "cv_carriers", "cv_graded"))
    so_examined, so_specs, so_bare = (totals[k] for k in ("so_examined", "so_specs", "so_bare"))
    ao_graded, ao_bad = totals["ao_graded"], totals["ao_bad"]

    # The seventh join, over a population the six above never build: one uid map over the live specs,
    # then one read per graded target. It is folded into `hits` before the waiver pass, so a handoff
    # hit takes a row of the same registry and a stale row naming one reds like any other.
    # Under --spec the siblings are read from DISK, because a writer's group siblings are uncommitted,
    # and kept LIVE, because the full run treats a hand-off to a terminal sibling as silent.
    ho_pop = specs
    if named_specs is not None and handoff_cut:
        ho_pop = set(named_specs)
        for slug in {f.split("/")[2] for f in named_specs}:
            for p in (root / "memory" / "builds" / slug / "spec").rglob("*.md"):
                if check_live_header(p.read_bytes().decode("utf-8", "replace").replace("\r\n", "\n")):
                    ho_pop.add(p.relative_to(root).as_posix())
        ho_pop = sorted(ho_pop)
    ho_uids = read_spec_uids(root, ho_pop) if handoff_cut else {}
    ho_hits, ho_bullets, ho_tokens, ho_silent = scan_handoffs(root, specs, ho_uids, handoff_cut)
    hits += ho_hits

    # The overlap arm (TOOL-dIndexedDesign-2 S3), a join over the whole corpus, so outside `scan_live_spec`.
    ov_hits, ov_lines, ov_refused = scan_design_overlaps(root, files, specs)
    if ov_refused is not None:
        print(f"spec-tokens: REFUSING — the overlap arm did not read its policy: {ov_refused}")
        return 1
    hits += ov_hits

    # The eighth join (TOOL-aMendedFleet-25): its hits take the waiver pass below like any other, and
    # its stale high-water rows join the stale list, so one exit decision covers both.
    sz_answer, highwater, sz_judge, sz_off = sizes
    sz_stale, sz_held, sz_largest, sz_warned = [], 0, None, 0
    if sz_answer is not None:
        sz_hits, sz_stale, sz_held, sz_largest, sz_warned = scan_spec_sizes(
            root, specs, files, sz_answer, highwater, hw_rel, sz_judge)
        hits += sz_hits
        if named_specs is not None:   # a one-spec population reads every other row as terminal
            sz_stale = []

    # The ninth join (TOOL-dTrueNorth-2), over a population of its own: the tracked chain-build specs
    # at/after its cutoff, every status but WONTDO, with their history. Its hits are folded into
    # `hits` before the waiver pass under a composite token; the two exit arms are counted and listed
    # as NEAR, never graded, because they are a Design exit's. Armed over nothing, it refuses. Under
    # `design.coverage warn` every finding is NEAR and none is a hit; under `off` no join is read and its
    # line says so (TOOL-dIndexedDesign-16 S3).
    # Under --spec neither the carries nor the packet join runs: both read the corpus and its history,
    # which an uncommitted spec does not have. The full run at the close grades both.
    try:
        cov = derive_carries_coverage(root, files) if named_specs is None else {"state": "skipped"}
    except (ImportError, SyntaxError) as exc:
        print(f"spec-tokens: REFUSING — the carries join cannot load its parser: {exc}")
        return 1
    except ValueError as exc:
        if not isinstance(exc, load_design_lib().DesignRefusal):
            raise
        print(f"spec-tokens: REFUSING — the carries join cannot read the design: {exc}")
        return 1
    ca_policy = cov.get("policy", {}).get("design.coverage")
    ca_found = [f for e in cov.get("builds", {}).values() for f in e["findings"] or ()]
    if cov["state"] == "armed" and ca_policy != "off" and not cov["measured"]:
        print(f"spec-tokens: REFUSING — the carries join measured no chain spec at/after {CARRIES_KEY} "
              f"{cov['cutoff']}, so it read nothing and is never green")
        return 1
    for where, arm, ref, why in ca_found:
        if arm in CARRIES_EXIT_ARMS:
            near.append((where, "carries", f"carries <- {arm}:{ref}", f"at the Design exit only, not graded — {why}"))
        elif ca_policy == "warn":
            near.append((where, "carries", f"carries <- {arm}:{ref}", f"design.coverage warn, not graded — {why}"))
        else:
            hits.append((where, "carries", f"carries <- {arm}:{ref}", why))

    # The tenth join (TOOL-dGroundRules-63): each live chain run's packet, by its own instrument.
    only = os.environ.get("SPEC_TOKENS_PACKETS_OF", "") if named_specs is None else ""
    try:
        pk = scan_live_packets(root, files, only) if named_specs is None else None
    except ValueError as exc:
        print(f"spec-tokens: REFUSING — the packet join cannot name its instrument, or its builds from "
              f"{CHAIN_REGISTRY}: {exc}")
        return 1
    if pk is not None:
        hits += pk[0]

    # The eleventh join (TOOL-dFoldedAudit-4), the prose of the live specs at/after its key. Its hits join
    # `hits` for --list, and the filter below passes every one, because this class exempts by cutoff and
    # never by list and a waiver is a list.
    su_hits, su_examined, su_carriers = scan_supersede(root, specs, supersede_cut)
    hits += su_hits

    # The arm-labels join (TOOL-dFairHearing-48 S9): every status but WONTDO, so a closed carrier stays graded.
    al_hits, al_carriers, al_graded = scan_arm_labels(root, unretired, files)
    hits += al_hits

    live = [h for h in hits if h[1] == "supersede" or h[2] not in waivers]
    for h in hits:
        if h[2] in waivers:
            seen_waived.add(h[2])
    # A live packet SPEC_TOKENS_PACKETS_OF left unchecked may still red, so its row is not called stale.
    if pk is not None:
        seen_waived |= pk[3]

    stale = []
    # Under --spec a row no NAMED spec produces is not stale: some other spec may produce it.
    stale += [("WAIVER", line, "is not a ledger row, so it waives nothing") for line in waiver_bad]
    for tok in (sorted(waivers) if named_specs is None else ()):
        if tok not in seen_waived:
            stale.append(("WAIVER", tok, "no spec produces this hit any more"))
    # The ended rows (DEPL-dShippedRelease-66 S4, DEPL-dShippedRelease-100 S4), one finding a row, its
    # first fault: a leg row is read against the manifest, a path row against git's tracked files.
    held = {"leg": [(f, tok) for f, kind, tok, _why in near if kind == "ended"],
            "path": [(f, tok) for f, kind, tok, _why in near if kind == "ended-path"]}
    ended_rows = dict.fromkeys(held, 0)
    leaned = {tok for pairs in held.values() for _f, tok in pairs}
    leaned |= read_carried_tokens(root, carried, set(ended) - leaned, files, bare, ctx)
    stale += [("ENDED", tok, f"{why}; repair the row in {ENDED_LEGS}") for tok, why in ended_bad]
    for tok, (_on, successor, _unit) in sorted(ended.items()):
        kind, still, absent = (("path", files, "tracked by git ls-files") if load_design_lib().check_path_shaped(tok, files)
                               else ("leg", legs, f"a name in {LEGS}"))
        ended_rows[kind] += 1
        if tok in still:
            stale.append(("ENDED", tok, f"{'git ls-files' if kind == 'path' else LEGS} still holds this {kind}; "
                                        f"delete its row from {ENDED_LEGS}"))
        elif successor != "none" and successor not in still:
            stale.append(("ENDED", tok, f"its successor {successor!r} is not {absent}; "
                                        f"name one, or `none`, in {ENDED_LEGS}"))
        elif named_specs is None and tok not in leaned:
            stale.append(("ENDED", tok, f"no live spec, and no DEFERRED one, dated on or before its ended-on names this {kind}; "
                                        f"delete its row from {ENDED_LEGS}"))
    stale += sz_stale

    if listing:
        for f, kind, tok, why in hits:
            waived = tok in waivers and kind != "supersede"
            print(f"spec-tokens: {'WAIVED' if waived else 'HIT   '} [{kind}] {f} :: {tok} — {why}")
        for f, kind, tok, where in near:
            print(f"spec-tokens: NEAR   [{kind}] {f} :: {tok} — {where}")

    mode = "" if named_specs is None else f"--spec · {len(named_specs)} named spec(s) graded whatever their status · "
    print(f"spec-tokens: {mode}{len(specs)} live spec(s) · {frozen} terminal spec(s) not graded · "
          f"{graded} token(s) graded · {skipped} citation(s) skipped (untracked path) · "
          f"{len(waivers)} waiver(s)")
    # The ended-leg and ended-path joins' lines, on every run, so the exception is never silent
    # (DEPL-dShippedRelease-66 S3, DEPL-dShippedRelease-100 S3). Their `live spec(s) ·` is the hands-off
    # line's reason: `--dispatch` filters on it.
    for kind, pairs in held.items():
        print(f"spec-tokens: ended-{kind} join · {len(pairs)} token(s) · {len({f for f, _tok in pairs})} live spec(s) · "
              f"{ended_rows[kind]} row(s)")
    # The bar join's own line, on every run: what it examined, and what it did NOT — the pre-cutoff
    # carriers it counted and skipped. On the landing day the examined figures read zero by the
    # register's own relation, and this line is what keeps that zero from reading as coverage.
    if direct_cut:
        print(f"spec-tokens: bar join · {bar_examined} token(s) examined in {bar_specs} live spec(s) "
              f"at/after {DIRECT_KEY} {direct_cut} · {bar_carriers} pre-cutoff live spec(s) carry one "
              f"and are not graded{relation}")
    else:
        print(f"spec-tokens: bar join · {DIRECT_KEY} blank (arm off) · {bar_carriers} live spec(s) "
              "carry a bar token")
    # The guards join's line, the same shape for the same reason: what it examined, what it counted
    # and skipped, how many specs declared nothing it could read or carried no Gates heading to join
    # against, and the guards the breadth floor excluded WITH their leg counts — the derived figure
    # that no prose restates (R1, R11).
    g_tail = (f" · {g_nosubhead} carry no Files touched sub-head · {g_nogates} declare a path and carry "
              f"no Gates heading, not joined · excluded as broad (carried by more than {BROAD_LEG_FLOOR} "
              f"legs): {render_broad(broad)}")
    if guards_cut:
        print(f"spec-tokens: guards join · {g_examined} declared path(s) examined in {g_specs} live "
              f"spec(s) at/after {GUARDS_KEY} {guards_cut} · {g_carriers} pre-cutoff live spec(s) carry "
              f"a missing guarded leg and are not graded{g_tail}{grelation}")
    else:
        print(f"spec-tokens: guards join · {GUARDS_KEY} blank (arm off) · {g_carriers} live spec(s) "
              f"carry a missing guarded leg{g_tail}")
    # The claims join's line, on EVERY run and on no branch: it has no key, and a zero is its normal
    # state, so this line is what keeps that zero from reading as coverage.
    print(f"spec-tokens: claims join · {c_runs} dossier-claim sentence(s) examined · {c_specs} live "
          f"spec(s) carry one · {c_cleared} object(s) cleared · canary held over {len(CLAIM_ARMS)} arm(s)")
    # The covers join's line, on every run: the field is optional, so a zero carrier count is its
    # normal state and only the arm-line count tells a join that read nothing from a clean one.
    print(f"spec-tokens: covers join · {cv_lines} New arm line(s) in {cv_specs} live spec(s) · "
          f"{cv_carriers} carry a covers field · {cv_graded} token(s) graded")
    # The source join's line, on every run: a join that examined nothing reads as zero examined, not
    # as clean. Its `live spec(s) ·` is the hands-off line's reason: `--dispatch` filters on it.
    print(f"spec-tokens: source join · {so_examined} sourced file(s) examined in {so_specs} live spec(s) · "
          f"{so_bare} by bare name")
    # The ac-order join's line, on every run and carrying `live spec(s) ·` for the hands-off line's
    # reason: the graded count is what keeps a join that graded nothing from reading as clean.
    print(f"spec-tokens: ac-order join · {ao_graded} of {len(specs)} live spec(s) · "
          + (f"graded at/after {AC_ORDER_KEY} {ac_order_cut} · {ao_bad} out of order" if ac_order_cut
             else f"{AC_ORDER_KEY} blank (arm off)"))
    # The fields join's line, on every run, then one line for each finding (TOOL-dIndexedDesign-7 S5), whose hit
    # line in the report below is the one `--dispatch` counts and a waiver row reaches.
    fl_graded = totals["fl_graded"]
    print(f"spec-tokens: fields · {fl_graded} of {len(specs)} live spec(s) · {len(specs) - fl_graded} not graded · "
          f"{totals['fl_entries']} entr(ies) read · {totals['fl_bad']} finding(s) · "
          + (f"asked of a Tier-2 spec at/after {TAGS_KEY} {tags_cut}" if tags_cut
             else f"{TAGS_KEY} blank, so only a spec carrying a field sub-head is graded"))
    if not fl_graded:
        print("spec-tokens: fields · 0 live spec(s) · nothing graded, since none carries a field sub-head"
              + (f" or is a Tier-2 spec at/after {TAGS_KEY} {tags_cut}" if tags_cut else ""))
    for f, kind, _tok, why in live:
        if kind == "fields":
            print(f"spec-tokens: fields · {f} · {why}")
    # THE UNGRADED POPULATION, which the report used to leave out entirely. A leg join that reads N
    # specs and grades a leg name in far fewer of them looks identical to one that graded them all
    # and found nothing wrong. These two numbers are what separate the cases, and they are kept
    # apart because they have different remedies: a section that exists and names no leg is an
    # author writing prose where the list goes, and no section at all is a Tier-1 spec exercising
    # the light profile, which is legal.
    print(f"spec-tokens: {ungraded} live spec(s) carry a Gates heading contributing NO leg name · "
          f"{noheading} carry no Gates heading to grade · "
          + (f"{LEGLINE_KEY} {legline_cut}" if legline_cut else f"{LEGLINE_KEY} blank (arm off)"))
    # The hands-off join's line, ONE shape whether the arm is on or off, because "every run prints
    # it" is what stops a green run over zero bullets passing for a graded one — and the OFF state
    # is exactly when a reader most needs the zero spelled out. Its `live spec(s) ·` is deliberate:
    # `--dispatch` drops the report lines from its refusal diagnosis by that text, so this line
    # cannot crowd a real hit out of the three lines it prints.
    print(f"spec-tokens: hands-off join · {ho_bullets} bullet(s) graded in live spec(s) · "
          f"{ho_tokens} payload token(s) · {ho_silent} silent (no live target in the build, or no "
          f"source uid) · {HANDOFF_KEY} "
          + (handoff_cut if handoff_cut else "blank (arm off)"))
    print("\n".join(ov_lines))
    # The size join's line, on every run and carrying `live spec(s) ·` for the hands-off line's
    # reason: `--dispatch` filters its refusal diagnosis on that text.
    if sz_answer is None:
        print(f"spec-tokens: size join · {len(specs)} live spec(s) · {sz_off} (arm off)")
    else:
        big = f"{sz_largest[0]} B {sz_largest[1]}" if sz_largest else "none"
        print(f"spec-tokens: size join · {len(specs)} live spec(s) · ceiling {sz_answer.value} "
              f"({sz_answer.source}: {sz_answer.reason}) · mode {sz_answer.mode}, {sz_answer.rule} · "
              f"largest unheld {big} · {sz_held} held at a recorded high-water · {sz_warned} warned")
    # The carries join's line, ONE shape on every run, off and armed alike, carrying `live spec(s) ·`
    # for the hands-off line's reason: `--dispatch` filters its refusal diagnosis on that text.
    ca_builds = cov.get("builds", {}).values()
    if named_specs is not None:
        print("spec-tokens: carries join · skipped under --spec")
    elif ca_policy == "off":
        print(f"spec-tokens: carries join · design.coverage off, so no join was read · {cov['measured']} chain "
              f"spec(s), not only live spec(s) · {CARRIES_KEY} {cov['cutoff']}")
    else:
        print(f"spec-tokens: carries join · {cov.get('measured', 0)} chain spec(s) measured in "
              f"{sum(1 for e in ca_builds if e['specs'])} build(s), every status but WONTDO, not only live spec(s) · "
              f"{sum(len(e['clauses']) for e in ca_builds)} clause(s) · {len(cov.get('withdrawn', []))} withdrawn · "
              f"{sum(len(e['nodes']) for e in ca_builds)} owned node(s) · {len(ca_found)} finding(s), "
              f"{sum(1 for f in ca_found if f[1] in CARRIES_EXIT_ARMS)} at the Design exit only · {CARRIES_KEY} "
              + (cov["cutoff"] if cov["state"] == "armed" else "blank (arm off)")
              + (" · design.coverage warn, no finding is a hit" if ca_policy == "warn" else ""))
    # The packet join's line, on every run, so zero live runs reads as zero and not as clean.
    if named_specs is not None:
        print("spec-tokens: packet join · skipped under --spec")
    elif pk is None:
        print("spec-tokens: packet join · off · no packet instrument")
    else:
        print(f"spec-tokens: packet join · {pk[1]} live chain run(s) · {pk[2]} packet(s) checked"
              + (f" · only {only}'s, by SPEC_TOKENS_PACKETS_OF" if only else ""))
    # The supersede join's line, on every run, off included: it grades no tracked spec on its landing day,
    # so this line is what keeps that zero from reading as coverage. Its tail carries `live spec(s) ·` for
    # the hands-off line's reason: `--dispatch` filters its refusal diagnosis on that text.
    su_tail = f" · of {len(specs)} live spec(s) · no waiver reaches a hit{srelation}"
    if supersede_cut:
        print(f"spec-tokens: supersede join · {su_examined} live spec(s) at/after {SUPERSEDE_KEY} {supersede_cut} · "
              f"{len(su_hits)} hit(s) · {su_carriers} pre-cutoff live spec(s) carry it and are not graded{su_tail}")
    else:
        print(f"spec-tokens: supersede join · {SUPERSEDE_KEY} blank (arm off) · {su_carriers} live spec(s) "
              f"carry it and are not graded{su_tail}")
    # The arm-labels join's line, on every run, carrying `live spec(s) ·` for the hands-off line's reason.
    print(f"spec-tokens: arm-labels join · {al_graded} label(s) in {al_carriers} spec(s), every status but "
          f"WONTDO, not only live spec(s) · {len(al_hits)} hit(s)")

    if listing:
        return 0
    for f, kind, tok, why in live:
        print(f"spec-tokens: {f} [{kind}] `{tok}` — {why}")
    for label, tok, why in stale:
        print(f"spec-tokens: STALE {label} `{tok}` — {why}")
    if live or stale:
        print(f"spec-tokens: {len(live)} unwaived hit(s), {len(stale)} stale row(s)")
        return 1
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.exit(main(sys.argv[1:]))
