# Spec brief — dEarlyRed: the shared design every unit's spec is written against

**Serves:** research TOOL-dEarlyRed-1 TOOL-dEarlyRed-2 TOOL-dEarlyRed-3 TOOL-dEarlyRed-4 TOOL-dEarlyRed-5 TOOL-dEarlyRed-6 TOOL-dEarlyRed-7
**Caused-by:** TOOL-dEarlyRed-1

Read first: the build README, whose build-level rules bound every unit's write set, and the prompt
record `2026-12-14-prompt-TOOL-dEarlyRed-1-brief.md`, whose Acceptance is the definition of done and
whose Non-goals are the cut-line. Each spec carries the acceptance lines it owns and no line twice.
Write ONLY the unit your handoff names. Every fact below was read at BASE `0ce348c9`; verify it
against source before building on it, and say in §10 where the two disagree.

## The flaw, one paragraph each

**Shell growth reaches the bar.** `tools/run-gates/pass-legs.sh` runs the manifest rows whose
`pass_leg` is true, a field `pass_legs.py` derives by reds per evidenced second within
`PASS_BUDGET_SECONDS`. The shell-role leg (`sh_hygiene.py --shell-role memory/project/shell-role.txt`)
and the spawn-idiom leg (`sh_hygiene.py --spawn-idioms memory/project/spawn-idiom-sites.txt`) are not
pass legs, so dFreeFlow's arms grew six shell files past their rows and three files past their
spawn-idiom counts unseen until the full bar, and the landing waited on owner widens (dFreeFlow's
`widen-7`, `widen-8`). Both scanners take pathspecs, so a run over the pass's own `.sh` files costs
seconds.

**The roles suite is red on main.** `bash tools/roles/adopt-roles.test.sh` arm 8 refuses a roster line
past 200 characters, and gov-tester's and gov-prompt-writer's lines exceed it (ask
`TOOL-dFreeFlow-20`); arm 31's `ac6b` asserts the literal `4 unit tag(s) resolved` where the catalogue
now resolves 5, and `ac4b` and `ac6a` red beside it, cause unconfirmed. A literal count of a tree fact
in a suite reds whenever the tree grows: other kit suites may hold the same class.

**Suites wait for an opt-in nobody types.** `tools/unattended/gate-guard.js` already admits suites at
VERIFYING (`PHASES_ALLOW`). The block is the suite's own `check_suite_grant`, inlined from
`tools/lib/suite-grant.sh`, which admits a suite under an agent only on a grant line in
`<common dir>/suite-grants/<session id>.tsv`, written by `scratch-guard.js` from the owner's typed
`slow suites:` prompt line. `scratch-guard.js` and the suite copies are not this build's files; the
seam this build owns is gate-guard, a PreToolUse hook that sees the suite command before it runs.

**Attribution is re-derived by hand.** `run-gates.sh` under `GATE_ATTRIBUTE=<rev>` re-runs each red leg
at R; a diff touching a leg's comparator reads OWN without a re-run (KF3, `TOOL-aPrimedIndex-16`), so a
kit build reads every red OWN, and dFreeFlow also met a false "not an ancestor" ratchet red. No verdict
of a bar already run at origin/main's sha is reused.

**A deviation record writes into another build's folder.** The as-built view
`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-as-built.md`, rendered by
`tools/memory-tree/asbuilt_view.py` through `gen_build_index.py --write`, states the deviation-record
count in its header line, so every new deviation record anywhere rewrites that file.

**A replay is a scratch program.** dFreeFlow's `build/2026-12-14-build-TOOL-dFreeFlow-1-replay.py` and
dWitnessedBar's `build/2026-11-22-build-TOOL-dWitnessedBar-1-replay.py` each rewrite history preserving
trees, edit one commit's trailer and remap the old hashes in records, skipping frozen records by hand.

## The units, and what may run at once

| Unit | Writes (estimate; the spec owns the final list) |
|---|---|
| TOOL-dEarlyRed-1 | `tools/run-gates/pass-legs.sh` and its test, `tools/run-gates/README.md`, its kit version, `help/` |
| TOOL-dEarlyRed-2 | `tools/roles/agents/gov-tester.agent.md`, `gov-prompt-writer.agent.md`, `tools/roles/adopt-roles.test.sh`, the generated `.claude/agents/` and `AGENTS.md` renders |
| TOOL-dEarlyRed-3 | kit suites the sweep finds, none a sibling owns; asks for the rest |
| TOOL-dEarlyRed-4 | `tools/unattended/gate-guard.js` and its test, `tools/unattended/README.md`, its kit version, `help/` |
| TOOL-dEarlyRed-5 | `tools/run-gates/run-gates.sh`, `lib-attribute.sh` or a new module beside them, their tests, `tools/run-gates/README.md`, its kit version, `help/` |
| TOOL-dEarlyRed-6 | `tools/memory-tree/asbuilt_view.py`, its test, the re-rendered as-built file once |
| TOOL-dEarlyRed-7 | `tools/push-main.sh` and a module under `tools/unattended/` or `tools/run-gates/`, its test, `help/` |

Units 1 and 5 share the run-gates kit's README and version, so they sequence; units 4 and 7 sequence
where 7 writes under `tools/unattended/`. Unit 3 runs last, after the suites the others edit are
settled. Units 2, 4 and 6 are disjoint and run at once. Each spec declares its `order` and `### Edges`.

## Unit 1 — shell-role and spawn idioms at the pass

The pass-leg runner also runs the shell-role and spawn-idiom scans over the `.sh` files the pass's
diff touches (the runner's `--base` range), never the whole tree, and their legs and ceilings on the
bar are unchanged. A pass whose file grows past its row reds at the pass, naming the file, the row and
the measured figure. Growth the pass needs is recorded as a deviation record of risk additive, in the
grammar `memory/HYGIENE.md` "Deviation records" states, beside the row raise; the spec says which
verb writes it, from what exists, since `build_records.py` and `deviation_join.py` belong to a sibling.
Acceptance: a planted pass growing a shell file past its row reds at the pass and records a deviation
instead of reaching the bar, seen red on main first.

## Unit 2 — the roles suite green

Shorten gov-tester's and gov-prompt-writer's roster lines to within 200 characters under the default
policy, re-render what the roles kit renders from them, make arm 31 read its unit-tag count from the
catalogue it grades, and diagnose `ac4b` and `ac6a` from a run on main, recording the cause found.
Acceptance: `bash tools/roles/adopt-roles.test.sh` passes arms 8 and 31, red on main first. This
unit's suite run is the main loop's, at VERIFYING, never inside the pass.

## Unit 3 — literal counts of tree facts in kit suites

Sweep every kit suite for an assertion that types a count of something the tree holds (roles, tags,
legs, files, rows), derive each from its source instead, and fix the ones in files no sibling session
owns; each one in a sibling-owned file becomes an ask in this build's `BACKLOG.md` naming the file.
Where a predicate can find the class, the spec decides whether it becomes a gate or a
`memory/gotchas/` class (the charter's `[left-shift]`). Acceptance: the sweep's list, each entry fixed
or filed, and a planted literal caught where a gate is built.

## Unit 4 — a touched kit's suite at VERIFYING

At VERIFYING or later, a self-test suite whose kit the run's diff from its pinned BASE touches runs
with no typed grant; every other suite still needs the owner's grant, and before VERIFYING gate-guard
still refuses. The seam is gate-guard; `scratch-guard.js` and `tools/lib/suite-grant.sh` are not this
build's files, so the spec states how the grant is admitted without editing them, or files the ask.
Acceptance: a touched kit's suite runs at VERIFYING with no opt-in, and an untouched kit's suite is
still refused, both seen against main's behaviour first.

## Unit 5 — a cached verdict per origin/main sha, and INHERITED

The attributed bar reads, for each red leg, a cached verdict of that leg at the current origin/main
sha, keyed so a changed leg row or entry script misses the cache, and labels a red that is red with the
same signature there INHERITED, without a re-run. The cache is written by a bar that ran at that sha.
The spec settles how this meets the comparator rule (KF3) and the false "not an ancestor" ratchet red
dFreeFlow met, from `run-gates.sh`'s `derive_attribution` and `TOOL-dWitnessedBar-3`.
Acceptance: an attributed bar over a planted inherited red labels it INHERITED from the cache, seen
OWN on main first.

## Unit 6 — the as-built view's header

The deviation count leaves the header line of the as-built view, or is derived at read time, so a new
deviation record changes no byte of that file. Check 9's byte grade and check 30's verdicts keep
holding. Acceptance: adding a deviation record leaves the as-built file unchanged, seen changing on
main first.

## Unit 7 — the replay verb

One shipped verb rewrites a branch's history preserving every tree, edits the named commit's trailer
block, and remaps old hashes to new in records, skipping frozen records (specs, spawned handoffs,
acceptance ledgers, any class the spec derives) by a declared rule. dFreeFlow's and dWitnessedBar's
replay programs are the evidence. Acceptance: the verb reproduces dFreeFlow's replay byte for byte,
in a scratch clone, and refuses a dirty tree.

## Shared rules

- No suite, no merge bar and no held self-test inside a pass; a unit's own check is a fixture or a
  direct probe it names, and RED-first arms are the main loop's at the close.
- A kit whose shipped bytes move bumps its version (the kit-epoch leg).
- A user-facing change updates its page under `help/` (the charter's `[docs]`).
- A new leg or gate trips the meta-gates `memory/gotchas/a-new-leg-trips-a-growing-set-of-meta-gates.md` lists.
- Every spec runs `python tools/check-spec-tokens.py --list` for its legs line and pins its
  red-when figures with the pinned-facts check before it is dated.
