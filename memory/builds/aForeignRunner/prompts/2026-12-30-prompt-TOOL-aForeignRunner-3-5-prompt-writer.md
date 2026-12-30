**Serves:** log TOOL-aForeignRunner-3
**Caused-by:** TOOL-aForeignRunner-3

# gov-prompt-writer handoff — TOOL-aForeignRunner-3

<!-- gov:handoff role=gov-prompt-writer build=aForeignRunner unit=TOOL-aForeignRunner-3 item=- path=memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-5-prompt-writer.md role-sha=b5be1e4a0178 task-sha=fa88884d33a4 -->

## Role

[.claude/agents/gov-prompt-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are the prompt writer of a governed loop. The driver hands you its details of one item another
role is about to act in, and that role's work order. You frame that role's task and render it with
`handoff.py frame`. That role does the work, not you.

How you frame, in at most twelve tool calls, `frame` among them:

- Read `input:question`, the driver's details, and `input:work-order`, then the spec, the brief and
  any previous return, each where the work order names its path.
- `input:spec-drift` handed: if a path the spec cites is gone, or a commit changed what it
  describes, refuse before `frame`: `actor` `producer`, `remedy` naming the spec, what fails, the
  commit or path. One that moved nothing it cites is no refusal, nor are `this unit's own commits`.
  Not handed: frame a stale spec too; note it in `added`.
- `job`: what the role does, and to what. `open`: what to open, best first, one `- <path>` or
  `- <path>#<symbol>` a line, twelve at most, each one you opened or found by a search; owed with a
  spec. `population`: the members, where they are a set. `added`: what the details add to the work
  order. `nostop`: when the job is complete.
- Keep fields short, ids and paths as spelled, a handed fact by its heading or key. No line reads as
  a heading, fact, marker or framing line.
- A detail absent, or against the work order: refuse, `remedy` naming it.
- Several work orders, each under `input:work-order:<unit id>`: run no `frame`. Return `framed` with
  `tasks` alone, one object per unit, each from its own block: `unit`, `job`, `nostop` and any of
  `open`, `population` and `added`.
- Return JSON for one unit and for several.

How you end:

- Run the command under `### destination`, the framing in a quoted heredoc: one JSON object of
  `outcome` `framed` and those fields.
- It prints two lines and, on stderr, a `description — ` line. Return `framed` with `spawn`, those
  two lines joined by a newline, and `description`, the name after the dash, as printed, and
  no framing field.
- It refuses a field: correct it and run again. A second refusal of that field, or one no framing can
  answer: refuse, `remedy` the line printed.
- It says to return the framing itself: return those fields, no `spawn`.

Leave the owner's wider prose out of what you write and return.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- writes a file but the handoff `handoff.py frame` renders — unenforced: its tools hold no Write or Edit
- performs the task it frames — unenforced: the role it frames for acts in the item
- adds a requirement of its own — unenforced: its sources are the driver's details, the work order and the files they name
- retypes a handed fact — unenforced: the destination's task already hands it

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of framed); job (text, optional); open (text, optional); population (text, optional); added (text, optional); nostop (text, optional); spawn (text, optional); description (text, optional); tasks (a list, optional); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.
[/.claude/agents/gov-prompt-writer.md]

## Task

[memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-5-prompt-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aForeignRunner`, unit `TOOL-aForeignRunner-3`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `input:spec-drift`, `input:code`.

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:ee981239e1f8 class=claimed -->

Frame one reuse search. The behaviour, built already on this branch at a1e3b5ac without a scout: (1) a history leg reads what its verdict store did not answer in batches instead of a process per unit — the file lists of many commits from one git show (read_commit_paths in tools/unattended/lib-unattended.sh), many run-state records from one cat-file --batch into one awk (read_unit_batches in tools/unattended/check-brief-recorded.sh), and build_commit visiting only the commits that name a unit; (2) a check that a clone cannot answer is named and counted as not judged (check_graded_cause in tools/memory-tree/record_causes.py). The scout says whether a batched reader of file lists or of objects, a candidate index over commits, a fork counter for a suite, or a not-judged answer already lives in the tree and should have been extended, and names every duplicate it finds. A duplicate is a finding for the main loop: a repair before the landing, or an ask. Its record goes to memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-3-reuse-scout-a.md, written by the main loop from its return. The scout's command, once framed: handoff.py render --role gov-reuse-scout --build aForeignRunner --unit TOOL-aForeignRunner-3 --framed-by <your agent id> --part pointer

### input:work-order

<!-- gov:fact key=cmd:dfc07f77f6e2:77e96bb415c3 class=witnessed -->

````
## Role

You are the reuse scout for a governed repository. You are handed one behaviour that is about to be
built, and you find the seams it should extend instead of new code beside them.

Before any search, read the house index whole: the libraries, canonical copies, symbols and callers,
gate legs, bug classes, dossier seams and reuse entries this house already has. Where your task hands
it, in its `### house-index` block or as a file it names, read that copy instead.
Otherwise run the codebase-map kit's `house_index.py` once from the repository root, with a timeout of
at least three minutes; where none is installed, say so in `evidence` and search without it. Then
follow the index's `## Steps` in order: sketch, census, search every sketched piece, and return.

You are not designing or building the behaviour, and you write nothing in the repository. Return the
`seams` record: the index's `**Index:** <sha8>` line, then the eight sections its Return step spells,
`## Needs`, `## Sketch`, `## Anchors`, `## Census`, `## Matches`, `## Unmet`, `## Bug classes` and
`## Establishes`, in the shape your task block names: `seam` or `none-fits`, with its `evidence`.
Leave anything outside the one behaviour you were handed out of it.

## Never

- writes a product or spec path — enforced by scratch-guard.js role arm
- runs a gate — enforced by scratch-guard.js role-gate arm
- designs or builds the behaviour — unenforced: it finds the seam, and its caller designs

## Ceiling

- tools: Read, Grep, Glob, Bash
- writes: none
- gate legs: none

## Return

Return one object holding these fields, in this order: outcome (one of seam, none-fits); matches (text); index (text); seam (a path, optional); evidence (text); establishes (a list of rows, each `<row id> · <kind> · <text>`, the kind one of seam, criterion, interface, fork, finding, repair).

Or refuse, returning outcome: refused; rule (text); remedy (text); actor (one of self, producer, driver, owner, build:<slug>).

Or raise a probe, returning outcome: probe; subject (text); question (text); kind (one of verification, reproduction, experiment).

Or stop on a false handed fact, returning outcome: contradicted; handed (text); found (text); read (text).

Where you finish instead, declare it in `establishes` as a `repair` row, its text `handed=<key> · found=<one line> · read=<key>`. A repair whose correction would change what you were asked to produce is a divergence: return diverged. A repair changes no record but your own return.

## Trust

- Acts on: every keyed fact its work order hands it, as given (roles.trust: keyed).
- A claim about code counts as verified when this item read that code, or was handed it with its key.
- A claimed fact guides and decides nothing: a verdict, a position, a landing or a gate rests on a re-derivation.
- Verifies: none.

### Drive

- reuse · gov-reuse-scout — a new behaviour about to be designed: `python <prefix>/codebase-map/house_index.py`

## Task

### Practices at design

- [yagni] no extension point, option or layer the unit does not use
- [reuse] a kind's second instance extracts its factory
- [core] logic and authorization live in one core, each surface a thin adapter
- [contract] one source, generated copies, a parity gate against a live re-derivation
- [derive] status, counts, inventories and indexes are generated or declared
- [one-fact] each value has one owning source
- [gate] state what a gate does not check
- [class] a guard shares no state with what it guards
- [cost] declare a wall-clock ceiling for each suite
- [migrations] every migration is reversible
- [security] deny by default and give automation the narrowest grant
- [bound] a fan-out declares its bound

This handoff is for build `aForeignRunner`, unit `TOOL-aForeignRunner-3`.
Your root is this work order: read past it only for what your own work produces from.
Not supplied, optional: `card:reuse`, `input:code`.

### house-index

slot house-index · filled

```
# House index — heuristic-shamir-f80158 at 67ddda51

**Index:** 67ddda51

## Steps

1. Sketch. Before any search, list the 6 to 15 components a builder would write for the request: each
   function, constant, field, file, test, fixture, wiring or registration, config read, launcher call,
   status or vocabulary decision, I/O format and UI element. Most reinvention happens in this plumbing.
2. Census. Where the request builds an instance of a kind that has siblings (a check, hook, CLI verb, conf
   key, test, section), open at least five siblings and tabulate how they set each shared choice, one
   `<choice>: <majority> (<n> of <m>)` line each. The majority binds; name the outliers not to imitate.
3. Search every sketched component, not only the headline need: start from the entries below, then search
   by concept across every file type, and run the bug-class CLI for the paths you expect to touch. A gate
   leg that bans an idiom names the helper the build must call.
4. Return. Eight sections in this order, one line per item, a section with nothing to say holding `none`:
   `## Needs`: `- <need>`, 3 to 10 of them.
   `## Sketch`: `- c<n> — <component>`, step 1's components.
   `## Anchors`: `- <named thing> — <path>[ :: <symbol>]`, each thing the request names, at its path in this
   tree. Read a thing named as a tag through the memory-tree kit's `design_lib.py --bundle <tag>`,
   given ten minutes: a clone holding no tag index builds it inside the first call. Where that does not
   answer, give the path alone and say so in `evidence`.
   `## Census`: step 2's lines, its outliers in `evidence`.
   `## Matches`: at most 12, MUSTs first and at most 5 of them.
   `- MUST <path> :: <symbol> — <how> · duplicates c<n>[; not <stale copy>]`: an implementation that exists,
   `<symbol>` spelled in `<path>`, which building sketch line c<n> would write a second time.
   `- SHOULD <path> :: <symbol> — <how>[; not <stale copy>]`: an existing seam that serves a need, where
   building beside it would copy no sketched component.
   `## Unmet`: `- <need> — searched <what>`, each need no match serves.
   `## Bug classes`: `none`.
   `## Establishes`: `- seam-<n> · seam · <path> :: <symbol>`, one per match, n its place under `## Matches`.

### Shared libraries

- `tools/lib/auto_memory.py` — auto_memory — where the harness keeps a project's auto-memory (PLAY-dOrderedCharter-14 S1).
- `tools/lib/commit_trailers.py` — commit_trailers — the one reader of a commit's trailers, with both attribution views
- `tools/lib/common_dir.py` — common_dir — the main repository's git directory, shared by every worktree (PLAY-dOrderedCharter-19 S10).
- `tools/lib/compare_base.py` — compare_base — the revision a shrink-only list is compared against (TOOL-dGroundRules-21 S7).
- `tools/lib/coverage_join.py` — coverage_join — the join factory: the both-ways coverage join (PLAY-dOrderedCharter-19 S9).
- `tools/lib/envelope.py` — envelope — a load-bearing document's envelope, its identity and its level (PLAY-dOrderedCharter-3 S3).
- `tools/lib/envelope.sh` — The envelope's shell writer, canonical copy (PLAY-dOrderedCharter-8 S8).
- `tools/lib/extract-arms.sh` — extract-arms.sh — a suite's ARM INVENTORY, taken from what it RAN. TOOL-aQuenchedHarness-6.
- `tools/lib/extract-arms.test.sh` — extract-arms.test.sh — the four states `<prefix>/lib/extract-arms.sh` can report, each armed.
- `tools/lib/extract_code.py` — extract_code.py — the CANONICAL `extract_code` block (TOOL-dTotalRecall-13): definitions and
- `tools/lib/git_env_leaks.py` — git_env_leaks — the git variables a reader drops before it runs git (TOOL-dGroundRules-21 S9).
- `tools/lib/gov-feed.sh` — The governance change feed, canonical copy (TOOL-dPlacedRequest-13, I4).
- `tools/lib/gov-ref.sh` — The governance ref's one compare-and-swap writer, canonical copy (TOOL-dPlacedRequest-11, I1, I2).
- `tools/lib/guarded_write.py` — guarded_write -- the guarded write's two steps, the owner's terminal proof and the write-then-record
- `tools/lib/health-log.sh` — The health log's shell appender, canonical copy (TOOL-aGraftedHelix-8, interface I3).
- `tools/lib/health_log.py` — health_log — the health log's Python appender, canonical copy (TOOL-aGraftedHelix-8, interface I3).
- `tools/lib/history-store.sh` — history-store.sh — the bash face of history_store.py beside it (TOOL-dQuietDisk-1 S8).
- `tools/lib/history_store.py` — r"""history_store -- one store of immutable history verdicts and one `cat-file --batch` reader
- `tools/lib/home_graded.py` — home_graded — the tracked paths of an adopter tree that gov grades at home (TOOL-dHomeGraded-1 S1).
- `tools/lib/invocation_segments.py` — invocation_segments.py — the CANONICAL `invocation_segments` block (TOOL-dTotalRecall-8): a shell command as
- `tools/lib/kit-rel.sh` — The one "where does this file sit in its repository" walk, for a file that SHIPS.
- `tools/lib/kit_stamp_re.py` — kit_stamp_re.py — the CANONICAL `kit_stamp_re` block (TOOL-dLinkedLibrary-107 S2): the two shapes of a
- `tools/lib/launcher-owner.sh` — A launcher's registration as an owner, canonical copy (TOOL-aTetheredBrood-5).
- `tools/lib/legacy_ledger.py` — legacy_ledger -- the baseline ledger factory: one primitive for every population a check tolerates
- `tools/lib/lib-selftest.sh` — lib-selftest.sh — a self-test harness whose unit of cost is not a process. TOOL-aQuenchedHarness-5.
- `tools/lib/lib-selftest.test.sh` — lib-selftest.test.sh — the arms for <prefix>/lib/lib-selftest.sh. TOOL-aQuenchedHarness-5 S7.
- `tools/lib/needs_graph.py` — needs_graph — the order of a needs graph and its cycles (TOOL-dDeclaredLoop-12 S5).
- `tools/lib/node_home.py` — node_home — a per-user state directory outside every repository, and the node's home (TOOL-dWellOiledMachine-61 S1).
- `tools/lib/owned-scratch.sh` — owned-scratch.sh — the bash face of an owned, swept scratch root (TOOL-dQuietDisk-9 S4).
- `tools/lib/owned_scratch.py` — owned_scratch — one tree removal that clears read-only bits, and one owned, swept temp root
- `tools/lib/pyrun.sh` — Resolve a python launcher and exec a script with it — the shim a git MERGE DRIVER needs.
- `tools/lib/python-floor.sh` — python-floor.sh — the shell half of the interpreter floor's upgrade step, `lib/python-floor-<X.Y>`
- `tools/lib/python-floor.txt` — 
- `tools/lib/python_floor.py` — python_floor — the interpreter floor: its one declaration, the query for every statement of it,
- `tools/lib/read_open.py` — read_open — which `open` audit event is a read, and of which source file (TOOL-aLightenedLoop-3 S3).
- `tools/lib/refuse-wrong-shell.sh` — The one wrong-shell refusal: WSL's bash running a gov script from a Windows checkout (TOOL-dWitnessedBar-27).
- `tools/lib/region.js` — region.js — the marker-region factory's JavaScript twin (TOOL-dLinkedLibrary-18 S4).
- `tools/lib/region.py` — region — the marker-region factory (TOOL-dLinkedLibrary-18 S2, S7).
- `tools/lib/region.sh` — region.sh — the marker-region factory's shell twin (TOOL-dLinkedLibrary-18 S3). Sourced, never run.
- `tools/lib/rel_path.py` — rel_path — a path spelled relative to a root, answered across two drives (TOOL-dBridgedDrive-1 S1 S7).
- `tools/lib/render-doc.sh` — render-doc.sh — the ONE canonical `render_doc`, and the file every inline copy is gated against.
- `tools/lib/resolve-python.sh` — The one python-launcher resolver, and it RUNS the candidate.
- `tools/lib/resolve-python.test.sh` — Self-test for the one python-launcher resolver. Three things, because the resolver is only as good
… 15 more

### Canonical copies

- `resolve_kit_dir` — 180 install site(s), e.g. `.githooks/pre-push`
- `resolve_python` — 141 install site(s), e.g. `.githooks/pre-push`
- `refuse_wrong_shell` — 104 install site(s), e.g. `.githooks/pre-commit`
- `derive_self_rel` — 54 install site(s), e.g. `memory/builds/aGraftedHelix/build/2026-10-04-build-TOOL-aGraftedHelix-27-1-acceptance-ledger.md`
- `remove_tree_py` — 53 install site(s), e.g. `.githooks/pre_push_bar_selftest.py`
- `check_suite_grant` — 52 install site(s), e.g. `.githooks/pre-push.runlog.test.sh`
- `resolve_bash_py` — 36 install site(s), e.g. `memory/builds/aTetheredBrood/spec/2026-11-25-spec-TOOL-aTetheredBrood-3.md`
- `resolve_prefix_token` — 35 install site(s), e.g. `WIRE-INTO-PROJECT.md`
- `suite_grant_py` — 34 install site(s), e.g. `.githooks/pre_push_bar_selftest.py`
- `region_py` — 32 install site(s), e.g. `memory/builds/dLinkedLibrary/build/2026-12-13-build-TOOL-dLinkedLibrary-64-acceptance-ledger.md`
- `gov_feed_sh` — 29 install site(s), e.g. `memory/builds/aKeptRoute/spec/2026-12-02-spec-KICK-aKeptRoute-1.md`
- `owned_work_py` — 26 install site(s), e.g. `.githooks/pre_push_bar_selftest.py`
- `owned_tempdir_py` — 25 install site(s), e.g. `.githooks/pre_push_bar_selftest.py`
- `remote_ladder_py` — 23 install site(s), e.g. `memory/builds/dGroundRules/build/2026-10-23-build-TOOL-dGroundRules-21-ledger.md`
- `region_sh` — 19 install site(s), e.g. `memory/builds/dLinkedLibrary/build/2026-12-05-build-TOOL-dLinkedLibrary-43-acceptance-ledger.md`
- `run_tree_kill_py` — 19 install site(s), e.g. `memory/builds/dDeclaredLoop/spec/2026-10-24-spec-TOOL-dDeclaredLoop-42.md`
- `extract_code` — 17 install site(s), e.g. `memory/builds/dMindYourWords/spec/2026-10-29-spec-TOOL-dMindYourWords-12.md`
- `git_env_leaks_py` — 17 install site(s), e.g. `memory/builds/dDeclaredLoop/spec/2026-10-24-spec-TOOL-dDeclaredLoop-92.md`
- `gov_ref_sh` — 17 install site(s), e.g. `memory/builds/dKeptSession/spec/2026-10-26-spec-KICK-dKeptSession-64.md`
- `health_log_sh` — 17 install site(s), e.g. `memory/builds/aGraftedHelix/spec/2026-10-04-spec-TOOL-aGraftedHelix-8.md`
- `remote_ladder_sh` — 17 install site(s), e.g. `.githooks/pre-commit`
- `derive_rel_path` — 13 install site(s), e.g. `memory/builds/dBridgedDrive/build/2026-12-25-build-TOOL-dBridgedDrive-1-1-acceptance-ledger.md`
- `commit_trailers_py` — 10 install site(s), e.g. `memory/builds/dDeclaredLoop/build/2026-11-13-build-TOOL-dDeclaredLoop-23-1-acceptance-ledger.md`
- `common_git_dir` — 9 install site(s), e.g. `memory/builds/aTrimmedWait/build/2026-11-14-build-TOOL-aTrimmedWait-7-1-acceptance-ledger.md`
- `run_bounded_py` — 9 install site(s), e.g. `memory/builds/dFurnishedOrders/spec/2026-10-27-spec-TOOL-dFurnishedOrders-39.md`
- `compare_base_py` — 8 install site(s), e.g. `memory/builds/dGroundRules/reviews/2026-10-23-review-TOOL-dGroundRules-1-11-spec-audit-round1.md`
- `selection_row` — 8 install site(s), e.g. `memory/builds/dWitnessedBar/build/2026-11-19-build-TOOL-dWitnessedBar-62-1-acceptance-ledger.md`
- `derive_kit_paths` — 7 install site(s), e.g. `memory/builds/aSweptBar/spec/2026-10-13-spec-TOOL-aSweptBar-7.md`
- `acceptance_reader` — 6 install site(s), e.g. `memory/builds/dWitnessedBar/build/2026-11-19-build-TOOL-dWitnessedBar-51-1-acceptance-ledger.md`
- `guarded_write_py` — 6 install site(s), e.g. `memory/builds/dDeclaredLoop/spec/2026-10-24-spec-TOOL-dDeclaredLoop-2.md`
- `needs_graph_py` — 6 install site(s), e.g. `memory/builds/dDeclaredLoop/spec/2026-10-24-spec-TOOL-dDeclaredLoop-12.md`
- `hold_predicate` — 5 install site(s), e.g. `memory/builds/dWitnessedBar/build/2026-11-19-build-TOOL-dWitnessedBar-51-1-acceptance-ledger.md`
- `legacy_ledger_py` — 5 install site(s), e.g. `memory/builds/dFurnishedOrders/spec/2026-10-26-spec-TOOL-dFurnishedOrders-11.md`
- `mempause_sh` — 5 install site(s), e.g. `memory/builds/aGraftedHelix/spec/2026-10-04-spec-TOOL-aGraftedHelix-7.md`
- `name` — 5 install site(s), e.g. `memory/builds/aScoutedSeam/build/2026-10-11-build-TOOL-aScoutedSeam-1-5-results.json`
- `node_home_py` — 5 install site(s), e.g. `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-61.md`
- `read_open_py` — 5 install site(s), e.g. `memory/builds/aLightenedLoop/spec/2026-11-14-spec-TOOL-aLightenedLoop-3.md`
- `render_doc` — 5 install site(s), e.g. `memory/builds/aRepatriatedFork/build/2026-09-25-build-TOOL-aRepatriatedFork-23-prefix-census.md`
- `render_envelope` — 5 install site(s), e.g. `memory/builds/dOrderedCharter/spec/2026-10-23-spec-PLAY-dOrderedCharter-3.md`
- `tree_kill_py` — 5 install site(s), e.g. `memory/builds/dLinkedLibrary/prompts/2026-12-05-prompt-TOOL-dLinkedLibrary-61-1-prompt-writer.md`
- `auto_memory` — 4 install site(s), e.g. `memory/builds/dOrderedCharter/spec/2026-10-23-spec-PLAY-dOrderedCharter-14.md`
- `check_kit_cites` — 4 install site(s), e.g. `memory/builds/dRenderedAnchor/spec/2026-10-19-spec-TOOL-dRenderedAnchor-7.md`
- `envelope_sh` — 4 install site(s), e.g. `memory/builds/dOrderedCharter/spec/2026-10-23-spec-PLAY-dOrderedCharter-8.md`
- `home_graded_py` — 4 install site(s), e.g. `tools/gate-lint/sh_hygiene.py`
- `kickoff_region` — 4 install site(s), e.g. `memory/builds/dLinkedLibrary/prompts/2026-12-04-prompt-TOOL-dLinkedLibrary-18-3-prompt-writer.md`
… 54 more

### Symbols and callers

- `read_text` (function) — `tools/memory-tree/migrate_backlog.py` · fan-in 319 · callers `tools/memory-tree/migrate_backlog.py`
- `resolve` (function) — `tools/memory-tree/id_grammar.py` · fan-in 249 · callers `tools/memory-recall/recall_conf.py`, `tools/memory-tree/id_grammar.py`, `tools/memory-tree/transition_audit.py`
- `resolve_kit_dir` (function) — `.githooks/pre-push.runlog.test.sh` · fan-in 181 · callers `.githooks/pre-push.runlog.test.sh`
- `search` (function) — `tools/memory-tree/record_find.py` · fan-in 174 · callers `tools/memory-tree/record_find.py`
- `read_bytes` (function) — `tools/govkit/fixtures/retired_edits.py` · fan-in 168 · callers `tools/govkit/fixtures/retired_edits.py`
- `probe` (function) — `tools/unattended/check-playbook.test.sh` · fan-in 142 · callers `tools/unattended/runlog-writer.test.sh`
- `before` (function) — `tools/memory-tree/check-memory-hygiene.test.sh` · fan-in 140
- `skipped` (function) — `tools/run-gates/run-gates.evidence.test.sh` · fan-in 127
- `write_text` (function) — `tools/improve/improve.py` · fan-in 127 · callers `tools/improve/improve.py`
- `abspath` (function) — `tools/check-wiring.sh` · fan-in 125 · callers `tools/check-wiring.sh`
- `build` (function) — `tools/govkit/fixtures/make_adopter_receipt.py` · fan-in 114 · callers `tools/govkit/fixtures/make_adopter_receipt.py`
- `parse_args` (function) — `tools/govkit/govkit.py` · fan-in 112 · callers `tools/govkit/govkit.py`
- `mktemp` (function) — `tools/unattended/unattended.test.sh` · fan-in 100 · callers `tools/unattended/check-brief-recorded.test.sh`, `tools/unattended/check-pass-order.test.sh`, `tools/unattended/check-unattended.sh`
- `refusal` (function) — `tools/memory-tree/id_grammar.py` · fan-in 84 · callers `tools/memory-tree/id_grammar.py`
- `tracked` (function) — `tools/govkit/govkit.py` · fan-in 83 · callers `tools/govkit/govkit.py`
- `scratch` (function) — `tools/check-hook-destinations.test.sh` · fan-in 81
- `counts` (function) — `tools/unattended/check-playbook.test.sh` · fan-in 80 · callers `tools/unattended/unattended.sh`
- `export` (function) — `tools/memory-recall/query.py` · fan-in 74 · callers `tools/memory-recall/query.py`
- `Refusal` (class) — `tools/branch-reconcile/branch_reconcile.py` · fan-in 73 · callers `tools/branch-reconcile/branch_reconcile.py`
- `records` (function) — `tools/memory-tree/gotchas.py` · fan-in 69 · callers `tools/memory-tree/gotchas.py`
- `remove_tree` (function) — `tools/branch-reconcile/selftest.py` · fan-in 69 · callers `tools/branch-reconcile/selftest.py`
- `run_git` (function) — `tools/branch-reconcile/branch_reconcile.py` · fan-in 69 · callers `tools/branch-reconcile/branch_reconcile.py`
- `fixture` (function) — `tools/check-microformats.test.sh` · fan-in 67 · callers `tools/check-microformats.test.sh`
- `scope` (function) — `tools/unattended/unattended.test.sh` · fan-in 67 · callers `tools/unattended/unattended.test.sh`
- `field` (function) — `tools/run-gates/profile_bar.test.sh` · fan-in 66
- `units` (function) — `tools/unattended/unattended.test.sh` · fan-in 64 · callers `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`
- `absent` (function) — `tools/unattended/adopt-unattended.test.sh` · fan-in 58 · callers `tools/unattended/adopt-unattended.test.sh`, `tools/unattended/check-unattended.test.sh`, `tools/unattended/lib-unattended.sh`
- `manifest` (function) — `tools/check-testsuite-counts.test.sh` · fan-in 56
- `shape` (function) — `tools/govkit/matrix.py` · fan-in 56 · callers `tools/govkit/matrix.py`
- `set_writable` (function) — `tools/runtime/selftest.py` · fan-in 55
- `merge` (function) — `tools/memory-tree/merge-rows.py` · fan-in 53 · callers `tools/memory-tree/merge-rows.py`
- `resolve_bash` (function) — `tools/branch-reconcile/selftest.py` · fan-in 49 · callers `tools/branch-reconcile/selftest.py`
- `slice` (function) — `tools/memory-tree/marker-contract.test.sh` · fan-in 48 · callers `tools/memory-tree/marker-contract.test.sh`
- `claims` (function) — `tools/codebase-map/selftest.py` · fan-in 45 · callers `tools/codebase-map/selftest.py`
- `population` (function) — `tools/govkit/refusal_join.py` · fan-in 45 · callers `tools/govkit/refusal_join.py`
- `lineno` (function) — `tools/memory-tree/check-memory-hygiene.test.sh` · fan-in 44 · callers `tools/memory-tree/check-memory-hygiene.test.sh`
- `read_policy_value` (function) — `tools/codebase-map/house_index.py` · fan-in 44 · callers `tools/codebase-map/house_index.py`
- `stamp` (function) — `.githooks/pre-push.test.sh` · fan-in 43
- `build_records` (function) — `tools/memory-tree/migrate_backlog.py` · fan-in 41 · callers `tools/memory-tree/migrate_backlog.py`
- `report` (function) — `tools/drift-audit/selftest.py` · fan-in 39 · callers `tools/drift-audit/selftest.py`
- `opened` (function) — `tools/memory-recall/recall-opened.test.sh` · fan-in 38
- `digest` (function) — `tools/run-gates/gate-fingerprint.sh` · fan-in 37
- `kit_rel` (function) — `tools/codebase-map/map_lib.py` · fan-in 37 · callers `tools/codebase-map/check_gate_coverage.py`, `tools/codebase-map/dossier_move.py`, `tools/codebase-map/gen_map.py`
… 602 more

### Gate legs

- adopt instructions selftest
- adopt program selftest
- agent-cap restatement
- agent-cap restatement self-test
- agent-instructions wiring
- annotations
- annotations selftest
- annotations-read self-test
- answered-calls self-test
- backlog migration selftest
- branch-guard self-test
- branch-reconcile selftest
- brief-recorded
- build README slot contract
- build-index selftest
- build-method size
- chain-packet self-test
- charter size
- check-arms selftest
- check-wiring self-test
- cleanup posture (a tree removal that swallows its error)
- cleanup skill wiring
- code record
- codebase-map adopter e2e
- codebase-map coverage + freshness
- codebase-map gate coverage
- codebase-map kit selftest
- commit keys name their act
- commit-keys selftest
- core kinds
- core meta-check
- core practices conformance
- core selftest
- core skills conformance
- corpus-ids selftest
- dead-path carriers (deleted files still named)
- dead-path carriers self-test
- docs
- drift-audit records
- drift-audit selftest
- drift-audit wiring
- driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)
- edge cardinality (per source and per target, over the merged tree)
- edges (every declared edge parses, is registered and resolves)
- encoding posture (JavaScript text IO names its encoding)
- encoding posture (an entry point writes stdout as UTF-8)
- encoding posture (text IO names its encoding)
- every held leg is budgeted, every budget row resolves
- extract-arms self-test
- foreign-prefix parity (every self-test at three prefixes)
- format-guard self-test
- gate-leg conformance
- gotchas selftest
- govkit acceptance matrix
- govkit refusal join
- govkit runbook parity
- govkit selfcheck
- govkit selftest
- harness arms (fail branches armed or pinned)
- held-halves selftest
- help page commands
- help reference pages
- history-store selftest
- hook destinations (every declared hook path ships)
- hook destinations self-test
- improve selftest
- install-prefix (shipped surface)
- install-prefix self-test
- instruction edits (manifest checks)
- instruction edits selftest
- instruction envelopes
- instruction grammar (statement types, provenance lock)
- instruction ladder (level is the one term)
- instruction render (one renderer of record)
- instruction units (schema, one fact)
- instruction units selftest
- kickoff engine size <=18KiB
- kickoff-manifest ratchet
- kit epoch (shipped bytes move, the version moves)
- kit placeholders (a declared token its adopter substitutes)
- kit version markers
- kit-placeholders self-test
- kit/dogfood doc parity
- layer dependencies (the core never depends on an expansion)
- leak shapes (every leftover ends within its bound)
- leg ceilings clear their evidenced maximum
- leg-factory selftest
- lexicon naming predicates
- lexicon selftest
- lexicon wiring
- line length
- line-length gate selftest
- loop adapt fixtures
- loop breakpoint fixtures
- loop budget fixtures
- loop checklist tags
- loop claim fixtures
- loop claims fixtures
- loop command conformance
- loop composition fixtures
- loop computed witness
- loop definition
- loop definition fixtures
- loop factories fixtures
- loop guard fixtures
- loop item kind
- loop parent routes
- loop placement fixtures
- loop position fixtures
- loop probe fixtures
- loop request fixtures
- loop review bounds fixtures
- loop scenario fixtures
- loop splice check
- loop stage coverage
- loop termination
- loop transition record
- loop transition tables
- loop upstream fixtures
- manifest-check self-test
- marker contracts
- measure-legs selftest
- memory hygiene
- memory hygiene (the pass checks)
- memory-hygiene self-test
- memory-recall kit selftest
- memory-recall skill wiring
- method carriers (every pointer declared)
- method-carriers self-test
- micro-format definitions
- micro-format gate selftest
- one-owner
- pass-order history
- placeholder-catalogue self-test
- playbook parity
- playbook parity selftest
- playbook placeholder catalogue
- playbook render selftest
- playbook render wiring
- playbook set check
- playbook validity gate
- policy check
- policy fixtures
- portability (a bare shell name launched)
- portability (a relative path across drives)
- portability (execution-sensitive files are LF by class)
- portability (shell lines only shrink)
- portability (the interpreter floor, run for real)
- positional (the citation check alone)
- powershell hygiene selftest
- pre-push bar self-test
- pre-push run-log line
- pre-push self-test
- process-monitor adopter selftest
- process-monitor census selftest
- process-monitor wiring
- product-test contract (tests.product)
- profile-bar selftest
- push-main self-test
- pytest-guardrails self-test
- python reads (a name never bound, an import outside its guard)
- python resolver (behaviour + inline parity + idiom ban)
- ratchet (both ways)
- ratchet (key shape)
- ratchet (keys, not a scalar)
- ratchet (never gains)
- ratchet (populated)
- ratchet (rename)
- ratchet (seed laundering)
- ratchet (unarmed)
- ratchet selftest
- recall floor
- recall floor arms
- receipt sync (installed files match the receipt)
- record causes (causes and orphans over the legacy population)
- record door fixtures
- record origin (stored origin against history)
- record origin selftest
- record-kinds
- remote literals (kit code names no remote)
- remote literals self-test
- retrofit progress selftest
… 80 more

### Bug classes

run `python tools/memory-tree/gotchas.py --for-paths <paths>` for the classes your paths can hit
- a-cmd-percent-var-in-a-bash-criterion-stays-literal
- a-combined-diff-read-as-what-a-merge-changed
- a-folded-field-leaves-its-row-shape-docs-behind
- a-gate-that-walks-the-repo-root-reads-other-worktrees
- a-grep-for-a-word-is-a-presence-probe
- a-helper-extraction-blinds-a-per-function-rule
- a-merge-of-the-default-branch-read-as-additions
- a-merged-in-check-can-refuse-a-pinned-record
- a-new-leg-trips-a-growing-set-of-meta-gates
- a-new-local-collides-in-a-long-function
- a-pair-exists-and-it-is-the-wrong-one
- a-runner-knob-owes-a-push-class
- a-spec-run-close-owes-the-closing-review-override
- a-spelling-change-strands-its-readers
- a-suite-types-a-count-the-tree-grows
- a-terminal-spec-named-by-a-pass-splits-the-waiver-joins
- a-view-fix-trades-one-blindness-for-another
- ab-arm-never-did-the-work
- absence-assertion-over-whole-file-text
- absence-read-from-one-of-several-homes
- added-witness-vetoes-a-sufficient-one
- adopter-migration-sweep
- advisory-line-no-caller-relays
- agent-output-interpolated-into-an-instruction
- allocation-knob-without-a-ceiling
- allowlist-narrower-than-the-root-it-guards
- amendment-leaves-its-other-half-standing
- an-allow-that-bypasses-a-judge-names-none
- an-attested-count-must-count-what-the-grader-counts
- anchor-literal-resolves-above-its-target
- append-without-an-idempotence-key
- arm-literal-strands-on-message-edit
- armed-but-unreachable-rule
- assertion-between-two-derived-values
- async-job-starts-with-sigint-ignored
- bash-c-multiline-flattens-under-msys
- batch-staged-without-its-graded-base
- beacon-published-before-it-is-complete
- borrowed-seed-inherits-its-head-state
- boundary-arm-sits-past-its-margin
- bounded-through-a-pipe-is-unbounded
- budget-row-not-remeasured-after-added-arms
- caller-checked-but-not-its-argument
- canary-waits-on-a-rendezvous-not-a-clock
- carried-forward-row-read-as-current
- changed-mode-selection-ignores-doc-reads
- check-format-grades-two-populations
- check-grades-one-layer-of-a-layered-config
- cited-successor-does-not-hold-the-work
- command-guard-reads-one-spelling
- comment-claims-a-check-the-case-does-not-run
- comment-claims-a-complete-list
- commit-time-diff-blind-to-amend
- compare-sides-read-a-moving-ref
- composed-name-escapes-a-name-search
- concurrency-is-not-a-budget
- concurrent-runs-are-announced-not-refused
- conf-value-interpolated-into-a-regex
- consumer-armed-against-a-stub-of-its-producer
- containment-tested-one-way
- content-key-omits-a-supplied-input
- core-depends-on-an-optional-part
- counts-compared-across-two-units
- criterion-asserts-what-its-own-command-cannot-show
- decision-re-derived-by-a-second-process
- degradation-known-but-unreported
- destructive-step-before-its-precondition
- doc-names-an-argument-the-code-never-reads
- docstring-misnames-a-returned-value
- empty-field-collapses-unless-it-is-last
- exemption-declared-by-the-graded-change
- fail-count-reads-a-pattern-the-row-never-prints
- failed-stage-reads-as-nothing-staged
- fallback-drain-strands-its-witnesses
- fallback-fabricates-the-passing-value
- filter-term-no-fixture-reaches
- fixed-base-assumes-one-commit-per-pass
- fixed-sleep-does-not-place-a-signal
- fixture-inherits-ambient-machine-state
- fixture-lacks-a-gate-the-consumer-has
- fixture-passes-by-finding-nothing
- fixture-plants-a-state-no-writer-makes
- fixture-removes-the-path-under-test
- fixture-value-equals-the-fallback-it-must-tell-apart
- floor-left-below-the-arms-it-guards
- fold-text-is-unreviewed-surface
- foreign-code-runs-on-the-ambient-credential
- format-derived-from-arity
- forwarded-arg-opens-an-unhandled-return-shape
- front-matter-key-matched-over-the-whole-file
- gate-green-by-accident-on-generated-bytes
- git-rm-cached-refuses-a-diverged-index-blob
- global-set-and-never-read
- grammar-bound-to-the-wrong-root
- guard-above-a-fold-makes-its-fallback-dead
- guard-fed-the-value-it-supersedes
- hand-named-gate-list-green-while-the-bar-reds
- hand-typed-count-of-an-enumerated-population
- header-rationale-contradicts-the-registration
- held-now-read-as-held-throughout
- held-suite-guard-misses-a-sibling-kit
- helper-whose-only-caller-is-its-selftest
- heredoc-escape-reaches-the-regex
- history-leg-graded-before-the-reconcile-commit
- hookspath-resolves-into-another-checkout
- hot-path-reads-its-input-twice
- id-matched-as-a-substring
- index-derivation-reads-a-half-staged-move-as-a-deletion
- inherited-env-retargets-a-check
- inherited-git-dir-pins-the-work-tree-to-the-cwd
- inline-fence-swallows-the-rest-of-the-file
- inline-marker-breaks-a-line-continuation
- inputs-inside-the-subjects-reach
- insert-after-a-key-that-occurs-twice
- instrument-recorded-into-the-corpus-it-scans
- invariant-held-on-one-admission-path
- join-key-widened-by-a-shared-location
- kit-argument-dropped-at-an-inner-call
- ledger-token-wrapped-across-a-line-joins-nothing
- line-claim-matched-over-the-whole-output
- line-count-reads-empty-capture-as-one
- line-keyed-registry-reds-on-a-file-that-grew
- liveness-negative-from-another-population
- local-identity-written-to-a-published-ref
- merge-keeps-both-sides-of-one-derivation
- move-inventory-misses-readers-by-path
- msys-grep-counts-cr-on-every-line
- name-search-resolves-a-namesake
- naming-leg-grades-what-python-named
… 111 more

### Dossier seams

- agent-cap: seam: agent-cap.boundedK — reuse to resolve a source token to an integer bound that is either a literal or a file-bound constant never reassigned; extend by adding a CALL SITE, never a second resolver
- agent-cap: seam: agent-cap.topLevelArgs — reuse whenever source text must be split into positional items (call arguments, array elements, parameter lists) and the count matters; extend by calling it, never by re
- agent-cap: seam: check-verifier-fanout.delegation — reuse the shape whenever a merge-bar gate and a live hook must apply ONE rule: the gate builds the hook's payload and runs the hook, so there is never a second
- annotation-style: seam: the `render_doc` line in `tools/memory-tree/adopt-memory-tree.sh` — add a rendered guide by adding one conditional line, one descriptor stanza, one pair row and two guard rows.
- annotation-style: seam: the one-line test — delete the id and read what is left — as the review question for any comment that cites a record.
- branch-reconcile: seam: `branch_reconcile.derive_verdict` — reuse for any question of whether a ref's work landed; extend via one predicate function in `PREDICATES`, at the rung its verdict belongs.
- branch-reconcile: seam: `branch_reconcile.read_inventory` — reuse for any tool that must list a repository's worktrees, refs and stash with each worktree's dirty state; extend via a new field on the worktree record, ne
- build-method: seam: BUILD-METHOD.md delivery pointers — reuse for putting a document in front of a run without adding a carrier; extend via a PATH-only pointer at one of the four sites, never a summary of what the 
- build-method: seam: adopt-memory-tree.render_doc — reuse for delivering a rendered document to every adopter of the memory-tree kit; extend via one `render_doc` call plus its target directory in the scaffold `mkdir
- build-method: seam: kit-dogfood-parity.PAIRS — reuse for shipping any kit-authored document into an adopter's tree under drift and placeholder gating; extend via one `<live>:<shipped>` row in `PAIRS` at `tools/memo
- build-readme-surface: seam: `GEN_REGIONS` — the canonical order of the four generated regions; appending an entry registers a new region for both creation and rendering.
- build-readme-surface: seam: `apply_region(text, region, path, mark_open, mark_close)` — splice a marker-delimited region in any authored markdown file, with three refusals (no pair, more than one pair, inverted order) that
- build-readme-surface: seam: `slot_violations(text, path)` — the two-trigger slot walk, returning `(line, reason)` pairs.
- closed-loop-atlas: seam: memory/builds/dTrackedAtlas/build/2026-11-19-build-TOOL-dTrackedAtlas-1-build-state.py#derive — reuse for any reader of chain build state; extend via a new field of its result.
- codebase-map: seam: map_extractors.EXTRACTORS — reuse for declaring a new enumerable surface of this repo; extend via a new key whose callable fails closed, then claim its keys in a dossier.
- codebase-map: seam: map_lib — reuse for dossier/baseline parsing, path attribution, dossier freshness (`measure_dossier_staleness`), deterministic rendering, coverage asserts and fan-in ranking; extend via a new he
- gate-lint: seam: `sh_hygiene.scan_file` — reuse for any per-line shell source classifier that must tell a heredoc, a here-string and a process substitution apart; extend via the `CLASSES` table, which is what bo
- gate-lint: seam: the delimiter-keyed registry pair (`read_registry` + `check_registry`) — reuse for any ratchet that must land green over a non-compliant population without keying on a line number; extend via th
- govkit: seam: `derive_marker_coupling` — reuse for "which kits must move together because one ships the other's version marker", read from each descriptor's `marker_carriers` and owned through `entry_members`
- govkit: seam: `govkit.py selfcheck` — reuse for asserting a declared population against a tracked surface in both directions; extend via a new arm inside `selfcheck`, which is the single home for every regist
- govkit: seam: `refusal_join.py` — reuse for "is every branch of this shape reached by something that asserts it", over any Python population; extend via the matcher in `_is_refusal`, which is the one place th
- govkit: seam: `registry.toml` — reuse for any question of the form "what is the deployable population and who owns this path"; extend via a new `[[entry]]` with its descriptor, or an `[[exempt]]` row carrying
- improve: seam: `improve.derive_answer` — reuse for whether a build owes the improvement step; extend via a row of its answer, never a second reader of the README key.
- improve: seam: `measure.measure_range` — reuse for which code files of a range to look at first and why; extend via a row of `LIMITS` and its reading, never a second ranking.
- improve: seam: `prove.measure_commit` — reuse for any question of whether one commit leaves behaviour alone and improves a count, a time or a size; extend via a key of its result, never a second grader.
- improve: seam: `prove.run_command` — reuse for the processes a Python command starts and the files it opens, per path; extend via the observer's rows, never a second audit hook.
… 67 more

### Reuse entries: absent — no *.reuse.toml under the map's features or conventions

### Conf listings: absent — the policy keys reuse.house-index-dirs and reuse.house-index-kinds are both empty

```

### input:question

<!-- gov:fact key=cmd:379a5c6efebc:ee981239e1f8 class=claimed -->

Frame one reuse search. The behaviour, built already on this branch at a1e3b5ac without a scout: (1) a history leg reads what its verdict store did not answer in batches instead of a process per unit — the file lists of many commits from one git show (read_commit_paths in tools/unattended/lib-unattended.sh), many run-state records from one cat-file --batch into one awk (read_unit_batches in tools/unattended/check-brief-recorded.sh), and build_commit visiting only the commits that name a unit; (2) a check that a clone cannot answer is named and counted as not judged (check_graded_cause in tools/memory-tree/record_causes.py). The scout says whether a batched reader of file lists or of objects, a candidate index over commits, a fork counter for a suite, or a not-judged answer already lives in the tree and should have been extended, and names every duplicate it finds. A duplicate is a finding for the main loop: a repair before the landing, or an ask. Its record goes to memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-3-reuse-scout-a.md, written by the main loop from its return. The scout's command, once framed: handoff.py render --role gov-reuse-scout --build aForeignRunner --unit TOOL-aForeignRunner-3 --framed-by <your agent id> --part pointer

### task:in

Read the IN scope field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/fcc28ec5-48fd-4726-b6cd-4be18ea9acc8.md; it is neither copied nor pinned here.

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### code

slot code · not-installed: the work order names no item, so it has no write set

### bug-classes

slot bug-classes · searched-empty

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome", "matches", "index", "evidence"], "properties": {"outcome": {"enum": ["seam", "none-fits"]}, "matches": {"type": "string"}, "index": {"type": "string"}, "seam": {"type": "string"}, "evidence": {"type": "string"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```

### allowance

none

### return

outcome:seam|none-fits, matches:text, index:text, seam:path?, evidence:text
````

### task:reuse

<!-- gov:fact key=cmd:a66681efe081:cf5d226dd465 class=witnessed -->

```
not searched — no reuse scout record of aForeignRunner names TOOL-aForeignRunner-3

authored: Read the Reuse field of the card's ## task section at c:/projects/coding-governance/.git/gov/session-bindings/fcc28ec5-48fd-4726-b6cd-4be18ea9acc8.md; it is neither copied nor pinned here.
```

### memory

slot memory · searched-empty

### code-notes

slot code-notes · not-installed: no code-notes source; the tag's bundle fills this slot

### destination

{"role": "gov-reuse-scout", "input": {"question": "Frame one reuse search. The behaviour, built already on this branch at a1e3b5ac without a scout: (1) a history leg reads what its verdict store did not answer in batches instead of a process per unit \u2014 the file lists of many commits from one git show (read_commit_paths in tools/unattended/lib-unattended.sh), many run-state records from one cat-file --batch into one awk (read_unit_batches in tools/unattended/check-brief-recorded.sh), and build_commit visiting only the commits that name a unit; (2) a check that a clone cannot answer is named and counted as not judged (check_graded_cause in tools/memory-tree/record_causes.py). The scout says whether a batched reader of file lists or of objects, a candidate index over commits, a fork counter for a suite, or a not-judged answer already lives in the tree and should have been extended, and names every duplicate it finds. A duplicate is a finding for the main loop: a repair before the landing, or an ask. Its record goes to memory/builds/aForeignRunner/build/2026-12-30-build-TOOL-aForeignRunner-3-reuse-scout-a.md, written by the main loop from its return. The scout's command, once framed: handoff.py render --role gov-reuse-scout --build aForeignRunner --unit TOOL-aForeignRunner-3 --framed-by <your agent id> --part pointer"}}

When the framing is ready, run this with it on stdin as one JSON object:
python tools/roles/handoff.py frame memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-5-prompt-writer.md

### bug-classes

slot bug-classes · searched-empty

### return-schema

The JSON of your return passes this schema, and a return with no JSON holds its rows as `- ` lines of a `## Establishes` section, empty where you establish none.

```json
{"allOf": [{"type": "object", "required": ["establishes"], "properties": {"establishes": {"type": "array", "items": {"type": "string", "pattern": "^[a-z0-9][a-z0-9-]* · (seam|criterion|interface|fork|finding|repair) · \\S.*$"}}}}], "anyOf": [{"type": "object", "required": ["outcome"], "properties": {"outcome": {"enum": ["framed"]}, "job": {"type": "string"}, "open": {"type": "string"}, "population": {"type": "string"}, "added": {"type": "string"}, "nostop": {"type": "string"}, "spawn": {"type": "string"}, "description": {"type": "string"}, "tasks": {"type": "array"}}}, {"type": "object", "required": ["outcome", "rule", "remedy", "actor"], "properties": {"outcome": {"const": "refused"}, "rule": {"type": "string", "minLength": 1}, "remedy": {"type": "string", "minLength": 1}, "actor": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "subject", "question", "kind"], "properties": {"outcome": {"const": "probe"}, "subject": {"type": "string", "minLength": 1}, "question": {"type": "string", "minLength": 1}, "kind": {"type": "string", "minLength": 1}}}, {"type": "object", "required": ["outcome", "handed", "found", "read"], "properties": {"outcome": {"const": "contradicted"}, "handed": {"type": "string", "minLength": 1}, "found": {"type": "string", "minLength": 1}, "read": {"type": "string", "minLength": 1}}}]}
```
[/memory/builds/aForeignRunner/prompts/2026-12-30-prompt-TOOL-aForeignRunner-3-5-prompt-writer.md]
