[memory/guides/SESSION-KICKOFF.md · Level 3 · This repository's kickoff manifest, read at a session's kickoff; yields to levels 0 to 2]
# Session kickoff manifest — coding-governance

<!-- kickoff-manifest: v1.5 · instantiated from skills/session-kickoff/MANIFEST-TEMPLATE.md -->
<!-- manifest-audit
last-audit: 2026-12-30T17:50:48+02:00 @ dea8de9a4e371c0b1eaf6b23974676d0b1ebdc3c
watch: tools/memory-tree/check-memory-hygiene.sh; tools/check-template-size.sh; tools/run-gates/run-gates.sh; tools/run-gates/run-selftests.sh; tools/gate-legs.json; skills/session-kickoff/manifest-check.sh; .memory-tree.conf; coding-governance-agents.template.md; skills/session-kickoff/SKILL.md; .unattended.conf; memory/guides/BUILD-METHOD.md
verify-paths: AGENTS.md; coding-governance-agents.template.md; README.md; memory/guides/BUILD-METHOD.md
last-body-change: e807a1f1c9ea55d6c9b5711156395cff650d8573
check-script: skills/session-kickoff/manifest-check.sh
registry: AGENTS.md
-->

The project layer read by the generic `/session-kickoff` skill. Precedence on conflicts:
**`AGENTS.md`/`CLAUDE.md` > this file > the skill**. This repo dogfoods its own kits, so the manifest
here is short — `AGENTS.md` (the charter) holds the substance.

## The ratchet — how this file stays true

- Every kickoff audits this file (`manifest-check.sh`, at `check-script:`) and repairs drift on the spot.
- Every unit that changed what this file front-loads (a gate command, entrypoint, governing doc, a
  trap hit, a doc/memory claim found stale, or a fact re-derived it should have front-loaded) re-stamps
  `last-audit` with a delta line in the commit message; no delta → no touch.
- Stamp rule: sha = `HEAD` on any branch; datetime always advances.
- Dated entries carry a prune-when condition and are deleted once it holds.

## §A — Task (the agent DERIVES this per kickoff — the user does NOT fill it)

Derived per kickoff from the `/session-kickoff` message, `memory/` and the code. The region below is
SEALED: check 10 byte-compares it with `bash skills/session-kickoff/manifest-check.sh --task-skeleton`,
which restores it. The tier is §B's.

<!-- kickoff:task -->
> - **Title:** …
> - **Goal (1–2 sentences):** …
> - **IN scope:** …
> - **OUT / non-goals** (explicit cut-line): …
> - **To-do:** (the steps in order, each naming what it changes) …
> - **Reuse:** (each seam this extends, by path, or "no seam fits" with the probe's evidence) …
> - **Acceptance check** (the observation that proves THIS change — a test it adds, a gate it
>   moves, an observed behavior; *not* an unrelated green check): …
> - **Gates it must pass:** …
<!-- /kickoff:task -->

## §B — Orientation (derived at instantiation; re-audited every kickoff; accretes)

One line per bullet (KICK-aDistilledCharter-1): a pointer or a trap, never a procedure. The detail
lives where each bullet points.

- The orientation facts are level-2 units the card prints under ## pockets; change one with tools/playbook/instructions_edit.py.

### Pointer map (load the row(s) the task touches)

| Area / stream | Governing memory | First code entrypoints |
|---|---|---|
| playbook (`PLAY-`) | `memory/DECISIONS.md` §PLAY · view `memory/backlog/PLAY.md` | `coding-governance-agents.template.md`, ONE file since v3.0, rendered into `AGENTS.md` by `tools/playbook/` · `check-playbook-parity.sh` (read its refusal before editing prose it owns) · `check-template-size.sh` · `check-placeholders.sh` |
| kickoff (`KICK-`) | `memory/DECISIONS.md` §KICK · view `memory/backlog/KICK.md` | `skills/session-kickoff/` (SKILL.md · MANIFEST-TEMPLATE.md · manifest-check.sh) |
| tooling (`TOOL-`) | `memory/DECISIONS.md` §TOOL · view `memory/backlog/TOOL.md` | the `tools/<kit>/` dirs THIS unit touches, not `tools/` — that is what the probes above take; kits self-describe in their own `README.md` |
| deployer (`DEPL-`) | `memory/DECISIONS.md` §DEPL · view `memory/backlog/DEPL.md` | `WIRE-INTO-PROJECT.md` · `memory/builds/aDeployScout/` (research) |

### Gate commands (the merge bar)

```bash
bash tools/run-gates/run-gates.sh    # runs all legs CONCURRENTLY at the gate-profiles.txt width or a lower `--calibrate-width` pick; the leg list is single-sourced from tools/gate-legs.json, which `tools/run-gates/leg_factory.py --write` renders from the kit descriptors and govkit's registry — read THAT for it, not this line
# Legs report in CHUNKS, each closing with a verdict line, so a red is readable before the run ends. A chunk whose every leg skipped reports skipped, never green.
# A leg the manifest marks `exclusive` waits for the pool to drain and runs alone, its retry too, so one leg that needs quiet no longer forces the whole bar serial. TOOL-dLeanLanding-3
bash tools/run-gates/run-gates.sh --regen   # regenerate every declared generated output; a bar refuses while one is stale. TOOL-aPrimedIndex-2, -3
GATE_JOBS=1 bash tools/run-gates/run-gates.sh   # the serial bar, same code path — the rollback for a suspected concurrency problem, and the rerun for a push red only on a CONTENDED leg, which blocks
GATE_FULL=1 bash tools/run-gates/run-gates.sh   # ignore every leg GUARD and the docs mode (GATE_DOCS_BASE). .githooks/pre-push decides, and prints which it chose and why
GATE_SELFTESTS=1 bash tools/run-gates/run-gates.sh   # also run EVERY self-test — `subject = kit` OR `chunk = selftests`, both held by default (owner ruling 2026-08-26). GATE_FULL does NOT unlock them. Only on the owner's typed opt-in, `slow suites:` in chat (help/slow-suites.md); the §B correction dated 2026-11-17 says so. A leg the selection record GATE_SELECTION names (`verdict_flow.py select`, by `quarantine` or `level`) stays held under it; `verdict.held` says when held legs run. TOOL-dWitnessedBar-5
# Per profile row: a whole-RUN wall (GATE_WALL; a breach kills the legs, TOOL-aQuenchedHarness-1), and mempause holding dispatch while used memory is above it (TOOL-aGraftedHelix-7)
GATE_ATTRIBUTE=<rev> bash tools/run-gates/run-gates.sh   # grade each RED leg against <rev>, from a clean bar's cached verdict for that sha (TOOL-dEarlyRed-5) or a re-run there, and print whose red it is: OWN, INHERITED, ENVIRONMENT (green in a clean checkout of HEAD, TOOL-cFencedWalk-1), MIXED, CONTENDED or DEAD PROBE. The exit never moves; each red carries `blocks` under GATE_VERDICT_BLOCKS (verdict.blocks at R), and a red bar lands only when every red passes. A leg green at <rev> runs once more at its own commit, so the pass can take up to twice the bound it prints. TOOL-dDerivedDocket-23, TOOL-dWitnessedBar-3, TOOL-cFencedWalk-8
bash tools/run-gates/pass-legs.sh --base <rev> [--at <rev>]   # the declared FAST legs over one pass's diff, at the main loop after a unit pass's commit; `--at` checks a finished commit in a copy of its own; `pass.fast-legs` off runs nothing; a role agent's hook refuses it. Its record is `gate-pass-legs.txt` in the git dir. TOOL-aNimbleMend-5, -7
bash tools/run-gates/run-selftests.sh --serial  # the HELD population, only on the owner's typed opt-in, budget-timed; --pooled withholds cost verdicts and REFUSES an uncalibrated row until --pooled --calibrate; bare REFUSES; GOV_NODE must be a registry tag; a pooled red keeps each row's output under <git-dir>/gate-logs/selftests/. TOOL-aBatchedArm-4, -5
bash tools/unattended/run-unattended-gates.sh --pooled   # the verdict tools/unattended/ work owes, run only on the owner's typed opt-in and else named OWED: pooled PARITY against tools/run-gates/selftest-pooled-evidence.txt, or `--selftests --serial --attribute <BASE>` reading `verdict clean`. TOOL-dDerivedDocket-1
python tools/memory-tree/gotchas.py --for-diff <base>..<head>   # bug-class checklist + by-design block for THIS diff; the review harness acquires it on the diff kind
python tools/drift-audit/drift_report.py   # ~seconds, no agents: do this repo's own RECORDS still match reality?
python tools/govkit/govkit.py version --base <base>   # a kit whose shipped or dated bytes moved since <base> and whose version did not, and a marker behind its constant: run after a commit that touches a kit. TOOL-aRepatriatedFork-15
python3 tools/gate-lint/encoding_posture.py memory/project/encoding-posture-sites.txt . tools skills ":!memory"   # text IO that names no encoding; the registry may fall and never rise. TOOL-aRepatriatedFork-3
```

The repo HAS a codebase map (`memory/map/`), so the kickoff skill's map steps are live. No
environment is needed — the engine resolves this repo's `tools/` install prefix itself:

```bash
python tools/codebase-map/map_diff.py <old>..<new>          # Step 1: what a fast-forward brought in
python tools/codebase-map/house_index.py                    # Step 4 / §10: the index the reuse scout reads; its record cites the seam
python tools/memory-recall/query.py "<question>" --terms "<8-14 words>"  # Step 4: the records that bind it — REFUSES without --terms
python tools/memory-tree/gotchas.py --for-paths <the tooling row's entrypoints>  # Step 4: the bug classes for this area
```

### Tier rule

Tier 2 (a spec before building; the spec audit only where the build or its project declares it, M4) for: a change to the governance template's
rules, the manifest-check gate semantics, or a new/changed kit's contract; a cross-kit change. Otherwise
Tier 1 (a micro-spec, graded by heading title in check 12 from `SPEC_TIER1_CUTOFF` and written by
`gen_build_index.py --new-spec <ID> --tier 1`, then gates + one focused self-review;
`TOOL-aRoutedQuill-1`).

### ID + work-state protocol

`FAMILY-<slug>-<seq>`, families `PLAY`/`KICK`/`TOOL`/`DEPL` (per `.memory-tree.conf`). Slug = YOUR node tag
(identify the node by machine/user against the AGENTS.md registry, never by path: all four rows pin
one primary tree) + CamelCase adjective-noun, minted once per session; collision-grep `memory/`. The slug grammar is the `builds.slug-*` policy keys,
derived once by `tools/memory-tree/id_grammar.py#derive_slug_grammar` (TOOL-dTotalRecall-5). Work state is
READ from the GENERATED `memory/LIVE.md` + `memory/ledger/<month>.md` (`gen_build_index.py --write`
re-renders them from build front matter, whose keys `gen_build_index.py` declares and whose `node`, `roster`
and `streams` it derives; TOOL-dTotalRecall-4); there is no authored ledger to update. Build folders are
`memory/builds/<slug>/`; the discipline is the spec header's `streams` value (`STREAMS_CUTOFF` in
`.memory-tree.conf` arms it). A unit id is DEFINED by its spec's H1 under `builds/<slug>/spec/`: the
index generator and recall read that line through one predicate, `tree_lib.parse_spec_h1`, and
check 14 counts only present-tense citations against it. `TOOL-aRepatriatedFork-39`, `-40`.

### Current posture — dated corrections

*Correction OVERRIDES a stale doc/memory claim until fixed; entry: `<date> · <stale where> · <the
correction> · prune when <condition>`. Starts empty; prune per-entry, never delete the section.*

- 2026-11-08 · a build that edits `tools/run-gates/run-gates.sh` · the red attribution reads every red OWN
  (its KF3: the run edited its own grader), so such a build cannot land itself and hands its landing to the
  owner; run its red legs on an `origin/main` worktree early to tell its own reds apart · prune when the
  attribution can grade a run that edits the runner.
- 2026-11-22 · `GATE_ATTRIBUTE=<rev>` over `pass-legs.sh` · it attributes no red there: every red reads `DEAD PROBE`, its
  bound 0s (DERIVED: run-gates' `attributing red legs` line, the sum of the red legs' R ceilings), so a pass's red is told inherited only by running that leg at the pass base
  by hand and comparing its findings (dKeptSession) · prune when a pass leg's red reads OWN or INHERITED under it.
- 2026-12-27 · `unattended.sh --audit` and `--wake` over a harnessed unit · both read the run tree's writes, so a builder
  working in its pass worktree reads STALLED and the wake `FULL · tree idle`; look at that worktree and at its agent's
  transcript before stopping it (`DEPL-dShippedRelease-154`) · prune when they read the pass branch.
- 2026-12-04 · `GATE_FULL=1` in the gate commands above · a full bar ignores every guard yet still skips a
  `scope_of` child that `tools/run-gates/scope-proof.txt` proves a subset of its parent while the parent
  executes, printing `GATE skip  <child>  (scoped: <parent> runs in this bar)`; a reused, held or sampled
  parent leaves its child to run (TOOL-aLoweredFloor-6, `tools/run-gates/README.md`) · prune when the
  gate-commands line says so itself.
- 2026-11-17 · the owner's standing instruction on the kit self-test suites · a slow suite, the flagged bar
  and `--checks` included, runs only on the owner's typed opt-in, `slow suites:` in chat
  (`help/slow-suites.md`); without it an agent warns that the run is owed (TOOL-aWarnedSuite-3). The
  cost is process creation, not logic: `memory/gotchas/process-creation-is-the-suite-cost.md` · prune
  when the owner rescinds that ruling.
- 2026-12-07 · a spec whose unit declares a new leg · the spec-token checker reds a §7 leg line naming a leg
  not yet in `tools/gate-legs.json`, and reds the spec for leaving it off once the pass renders it; so the
  leg sits in a sentence under the line until the pass commits, then moves onto the line, and the builder
  never re-runs `--dispatch` mid-pass (dWellOiledMachine units 11, 33) · prune when the checker reads a
  leg the spec itself declares.
- 2026-12-24 · a green bar over a build that adds a policy key · `policy check`'s reader coverage grades a key only
  once its owner build has landed, so a reader spelled in a form the scan does not know reds main after the landing
  and never the build; pass the key as a literal, or as a constant of the same file, in the call that reads it
  (TOOL-dFurnishedOrders-73) · prune when the arm grades an unlanded owner's keys.
- 2026-12-26 · a green check 12 over a new spec · four of its rules wait behind blank keys of `.memory-tree.conf`:
  `SPEC_TAGS_CUTOFF` (sections named by tag), `SPEC10_PROBE_CUTOFF` (the reuse outcome joined to its scout record),
  `SPEC_AGREEMENT_CUTOFF` (one build's specs cross-read) and `SPEC_FORK_RECORD_CUTOFF` (each resolved fork joined to its
  `fork` record file); until a key holds a date the green says nothing about its rule, which `design_lib.py --reuse`,
  `--agreement` and `--decompose` read on demand (dIndexedDesign units 4, 6, 8, 9) · prune when all four hold dates.


### Environment traps worth front-loading

*One line each; link out for detail — check 11 enforces it at 400 bytes per bullet. A recurring BUG
CLASS does not belong here at all: it belongs in `memory/gotchas/`, where `gotchas.py --for-paths`
puts it on the checklist for the areas a unit actually touches.*

Evicted to the catalogue, and reachable from it: `gate-green-by-accident-on-generated-bytes.md`
(an eol pin without a normalising comparison, and the worktree checkout that lands CRLF on a pinned
path) · `absence-assertion-over-whole-file-text.md` (a new gate predicate run for the first time
against the real tree) · `subprocess-resolves-a-different-shell.md` · `heredoc-escape-reaches-the-regex.md`
· `assertion-between-two-derived-values.md` (a core-subset-of-effective assertion the checker itself
composes) · `inputs-inside-the-subjects-reach.md` (what SUPPLIES each of a check's inputs) ·
`arm-literal-strands-on-message-edit.md` (editing a `fail` message strands its arm; the signature
runs to the first interpolation, so lengthening a message always strands it and shortening never
does) · `process-creation-is-the-suite-cost.md` ·
`trace-profile-measures-itself.md` · `fallback-fabricates-the-passing-value.md` ·
`two-readers-of-one-config-one-re-derived.md` · `line-keyed-registry-reds-on-a-file-that-grew.md` (a waiver keyed `<path>:<line>`, and the sibling arm that is a BAN rather than a ratchet) · `naming-leg-grades-what-python-named.md` (nested helpers and dunders count, and arming follows `symbols.json`, so it only reds at the lander)
· `row-driver-emits-a-plausible-file-with-rows-missing.md` · `worktree-crlf-outside-the-gated-population.md` · `settings-edit-takes-effect-mid-session.md` · `node-check-is-not-a-syntax-gate.md`
· `check-format-grades-two-populations.md` · `waiver-row-that-hides-nothing-reds.md` · `a-new-leg-trips-a-growing-set-of-meta-gates.md` · `conf-value-interpolated-into-a-regex.md`
· `pin-gated-checks-arm-nothing-without-a-pin.md` · `record-without-serves-or-with-a-round-counter.md` · `sourced-conf-blank-overrides-the-default.md`
· `shipped-checker-edit-is-an-adopter-contract-change.md` · `concurrency-is-not-a-budget.md` (also the file-constant bound) · `allowlist-narrower-than-the-root-it-guards.md` (also what a
`scratch-guard` denial means) · `inherited-git-dir-pins-the-work-tree-to-the-cwd.md` (a `-C`
probe under a hook's `GIT_DIR`; a leg bans it now). The 2026-09-14 eviction is `TOOL-aReplayedCard-4`; its acceptance ledger maps every bullet to the record it landed in.

- A gate FIXTURE a node may not host: an IGNORED path is never staged, and a name differing only in
  CASE is the same file. Both give an arm that passes because its fixture was never there. `*.bak`
  is ignored on node `d`, on node `a` at NO scope (2026-09-04): run `git check-ignore -v` on YOURS.
- Every size cap `tools/policy/caps.toml` classes `switch`, the template's and check 6's among
  them, warns or refuses as `budgets.enforce` in `.governance/policy.toml` says
  (`help/size-caps.md`). A run raises the template's row only on the terms in the header of
  `tools/template-size-limits.txt`. Read the margin FROM `bash tools/check-template-size.sh`.
- A `git checkout -- <conf>` run for an unrelated reason silently reverts an UNCOMMITTED floor bump,
  and a floor goes SLACK rather than red when it does. Commit a floor in the pass that earns it.
  `TOOL-aPromptedMandate-4`.
- The turnstile serializes bars WITHIN one repository only; sessions on this node still contend
  across repos. `both expired ... unproven either way` means contention, and now SKIPS that arm
  loudly rather than redding — re-run quiet before believing a latency claim.
  `TOOL-aPacedTurnstile-2`.
- Landings take turns: `push-main.sh` asks the landing queue first and exits 5 where another build is ahead
  (`help/landing.md`), then holds one ticket on the remote (`--release --slug <slug>` drops yours).
  Never wait for it inside `run-gates.sh --hold`: that holds the machine's one bar slot, which the
  ticket's holder needs, so neither finishes (seen 2026-12-25). `TOOL-aQueuedLanding-1`.
- From the date `RUN_RECORD_CUTOFF` holds in `.unattended.conf`, a commit that does a build's work is refused while
  that build has no live run, and the push asks again: open the build with `unattended.sh --open-build` first
  (`help/open-build.md`). `TOOL-aProppedDoor-5`.
- A merge of main that git calls clean can still break a call: main moved one helper and gave another a second return
  value, and only running the callers told (seen 2026-12-28). After one, grade a live spec, run the cases over what both
  sides changed, and stamp this file AFTER the merge commit: a stamp inside it is older than what it watches.
  Both sides may also have built one feature under two names (seen the same day, an upgrade step's kit key): the
  landed name wins, and the other side's rule joins it.
- Every worktree of a clone shares one tag index under one write lock. Two builds on different kit versions take
  turns re-reading the tree into it, so a render gives up and `pass-legs.sh` ends with `no leg started`: wait until
  `python tools/playbook/gov_tag.py show <tag>` answers in seconds, then run it again (seen 2026-12-27).
- The pre-commit hook renders a stale codebase map or build index, in every commit form, only where
  `memory.staged-render` reads `on` at the landed revision, so a branch never arms its own switch:
  there, run the generator's `--write` and stage it by hand (`help/commit-render.md`).
- `pass-legs.sh` runs only the declared fast legs of those that grade this repository, so a build of many units collects reds nobody
  sees until its bar, as `dShippedRelease` did (seen 2026-12-29). Every few units, run each other cheap leg whose
  `subject` is `repo` by the argv in `tools/gate-legs.json`, and give its red to the next unit.
- Two generated files read the COMMITTED tree, so a pass commit always leaves them stale and a bar over it refuses:
  `memory/project/code-purpose-pending.txt` and, after a decision row, `memory/views/holds-now.md`. Render both in the
  next records commit, `code_enrich.py --write` and `gen_build_index.py --write`. `TOOL-aNamedLanding-2`.
- The memory-hygiene gate grades TRACKED files only, so running it on a new build folder BEFORE
  `git add` returns a clean exit that proves nothing. Stage first, then run it: checks
  5, 9 and 21 all fired only once the folder was staged.
- `gate-guard` is a `Bash|PowerShell` hook pack of the runtime kit: while this branch's
  run-state record is before `VERIFYING` it DENIES a `GATE_FULL=`/`GATE_SELFTESTS=` bar and any
  `*.test.sh` or self-test runner, naming the record. Not a glitch: feed the hook the payload, or
  wait for the main loop's `VERIFYING`.
- `scratch-guard` (aProbedUnit, 2026-09-14) also DENIES a write rooted at an EMPTY `$TMPDIR`/`$TMP`/`$TEMP`
  — and `TMPDIR` IS empty on this node, so `$TMPDIR/x` is `/x` — any `/tmp` target, and root litter.
  Rules: `tools/hooks/README.md`. Write to the session scratchpad; a git clone goes under
  `%TEMP%/<short>` (MAX_PATH).
- A resumed or compacted desktop session's card names the primary tree again, so `scratch-guard` refuses the
  worktree's next commit. In the worktree, run `bash skills/session-kickoff/manifest-check.sh --card --rebind
  --session <sid>`, the id on the card's `orientation —` line. `KICK-dReboundCard-2`.
- Node `a`: a `mktemp -d` fixture is `/tmp/x`, an MSYS mount git spells `C:/…/Temp/x`; compare through git, never as strings. A leaked `%TEMP%/.memory-tree.conf` reds every walk-up (`fixture-inherits-ambient-machine-state.md`).
- A kit path a tool WRITES, RENDERS or PRINTS is DERIVED from that tool's own location, never spelled.
  A hardcoded prefix in a RENDERED artifact is the worst case: it lands a dead path in the adopter's
  committed tree and the byte-compare guarding that file agrees with it.
- An ADOPTER-declared path renders from deploy.toml via the playbook engine's `--answers` (1.11+,
  else a phrase), a protocol from its receipt row; never gov's layout. `TOOL-aRepatriatedFork-42`.
- A gate that returns a VALUE on stdout cannot also report on stdout — `fail` echoes, so `x=$(check …)`
  captures the diagnostics and the operator sees only the downstream symptom. Use a separate channel.
- A NEW record under `memory/gotchas/` needs `gotchas.py --write` AND a dossier claim, and the
  coverage inventory reads TRACKED files — so `git add` first, then measure, or the gap surfaces on
  the full bar instead.
- Template parity and PLACEHOLDER COMPLETENESS are two different questions. A render whose conf
  declares nothing for a key is byte-identical to a fresh render and still tells the agent to invoke a
  placeholder's name as a tool. Grep the render for a surviving brace-shape as its own arm.
- Under MSYS one directory has two spellings and mount points are NOT symlinks — never compare path
  strings across flavors. Decide repo membership via git identity, both sides normalized through the
  same `cd … && pwd` chain.
- The bar owns its scratch (TOOL-dDerivedDocket-25): every leg's temp dirs are the runner's own
  `gate-work.*/tmp`, gone on exit; a dead bar's is swept by the next, even if its repo is gone.
  `TMPDIR entries <n>` prints the ambient count, which now grows only from older bars or another
  repository's. The measured cost is in the run-gates kit README.
- A spent budget blocks RECORDING work, not doing it. The read-path ceiling that did that is
  RETIRED (`TOOL-dSpentCeiling-1`). Lesson: measure with the checker before and after, never
  estimate, and record every movement beside the number.
- A leg's guard widened over a kit makes every live spec that writes there owe the leg's name, and the next `--dispatch` refuses
  until each has it. Run `python tools/check-spec-tokens.py` over the whole tree with the change. `DEPL-dShippedRelease-78`.
- A clone of a run's worktree takes the run branch as `origin/HEAD`, so a render made there names that branch as the
  default one; the charter of `ce47cf6a0` did. Run `git remote set-head origin main` in the clone, and commit no render
  made in one. `TOOL-dWellOiledMachine-1010`.
- A pass built beside another builds in its own worktree, reset to the group's `passBase`, and is brought back by
  `bash tools/unattended/pass-tree.sh --merge`, which needs a clean run tree. Run its fast legs in that worktree first. An
  agent spawned with no worktree of its own cannot edit a sibling's: give it a clone under `%TEMP%/<short>` and take a patch.
- Every gate, hook and the lander resolve python through `tools/lib/resolve-python.sh`, which refuses a launcher below the floor `tools/lib/python-floor.txt` declares; `bash tools/lib/python-floor.sh preflight` names each candidate and the install command (`help/python-floor.md`, `TOOL-dSafePassage-11`).
[/memory/guides/SESSION-KICKOFF.md]
