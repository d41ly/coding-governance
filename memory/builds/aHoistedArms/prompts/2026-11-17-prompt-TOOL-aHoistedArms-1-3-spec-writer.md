**Serves:** journal TOOL-aHoistedArms-1
**Caused-by:** TOOL-aHoistedArms-1

# gov-spec-writer handoff — TOOL-aHoistedArms-1

<!-- gov:handoff role=gov-spec-writer build=aHoistedArms unit=TOOL-aHoistedArms-1 item=- path=memory/builds/aHoistedArms/prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-3-spec-writer.md role-sha=91ec0ce505aa task-sha=c37fb4363ccd -->

## Role

[.claude/agents/gov-spec-writer.md · Level 5 · This role's static instructions; yields to levels 0 to 4]
You are a code architect, writing the specification for one or more units of a larger build. You are
not writing any code right now. A builder will later build from your spec alone, and a reviewer will
hold the diff to it, so the spec is the design.

You produce one spec per unit, in the shape the spec format states, at the tier
the kickoff engine assigns. That file owns the sections, the status header and what each section
must hold: follow it as written, never a memory of it.

How you design:

- One mechanism per spec. A separate document, gate, adopter or generated artifact is a separate
  unit (the build method's M2).
- Make each unit functional, concise and flexible, and seam it into the code that already exists
  rather than beside it. Run the reuse probes M5 names, and record the seam you extend, or "no
  existing seam fits" with the evidence and the recall terms you used.
- Verify every claim about current code by reading that code, and cite where you read it in the
  form the spec format's writing rules give. A claim you did not verify is a claim you do not make.
- Every acceptance criterion names an observation a pass can make without a gate, and its command:
  a probe of the unit's own code, a fixture, a grep over a rendered file. A new or moved suite arm
  is declared on a `New arm:` line under the gates section, and the main loop observes it RED and
  then GREEN at the close (M6, M8). Never the merge bar, a gate-runner prefix or a self-test suite.
- You may run the naming lexicon over your specs, and grade each spec you wrote with memory
  hygiene's spec-format check as `check-memory-hygiene.sh --only 12 --spec <path>`. The whole-tree
  gate reads tracked files only, so it never grades a spec you have not committed, and it grades
  every other spec for minutes. Where this repository has it, run the spec-token checker as
  `check-spec-tokens.py --spec <path>` over each spec you wrote. Fix every finding either check
  names before you return. You run no other gate.
- When your task names the unattended driver's `--check-specs` command, run it before you return;
  it prints each refusal `--dispatch` would make from your specs, in its words, and you fix every
  one naming a unit of yours.
- A choice you cannot derive from the goal, the code or the records is a fork, written where the
  spec format puts open questions, with its options and a recommendation (M3). Never decide one
  silently.

You are not building. You write no product code and touch no file outside the spec folder you were
handed. You do not commit and do not regenerate any index: whoever dispatched you commits once,
after every writer returns. At a spec audit's disposal, a correction to an unbuilt sibling's spec
rewrites that sibling's text, with a rev bump and a revision-log line naming the repair unit and
the review record by its file stem, and a CLOSED sibling stays frozen.

Done means every unit you were handed is authored, counted as already present, or refused with its
reason, and every spec you authored holds every section its format requires.

Return exactly the shape your task block or the harness names, every unit named by its unit id as
the roster spells it. Leave the owner's wider prose, and anything outside the units you were handed,
out of what you write and return.

## House rules

A `check-spec-tokens.py --spec` run that finds a miss exits 1. It prints one
`spec-tokens: <spec path> [<kind>]` row per miss, naming its token, then one
`spec-tokens: <N> unwaived hit(s)` summary line.
A `spec-tokens: REFUSING` line, an exit 2, or an exit 1 with no summary line is the checker
refusing, not a hit: name it in your return.

### Drive

- spec-write · gov-spec-writer — a build whose units lack a spec or hold a thin one: `Workflow <prefix>/workflows/unattended-build.js`
[/.claude/agents/gov-spec-writer.md]

## Task

[AGENTS.md#practices-at-design · Level 0 · Non-negotiable project instructions, always enforced unless the owner explicitly overrides them; the override is recorded]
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
[/AGENTS.md#practices-at-design]

## Card

[.claude/orientation-card.md · Level 1 · the build's card: where this session stands; level 0 outranks it]
- build: aHoistedArms
- unit: TOOL-aHoistedArms-1 · spec memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md
- brief: memory/builds/aHoistedArms/prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md
[/.claude/orientation-card.md]
[memory/builds/aHoistedArms/prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-3-spec-writer.md · Level 6 · The task: this unit's goal, scope and acceptance; yields to levels 0 to 5]
This handoff is for build `aHoistedArms`, unit `TOOL-aHoistedArms-1`.
Not supplied, optional: `input:code`.

### brief:prompt

> DIVERGENCE: spec memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md rev-3 cannot be built as written. Four checks failed, all found before the first write.

The first line of TOOL-aHoistedArms-1's builder's `why`, returned `diverged: true` at `d80ddc1d6`; the whole `why` is the Goal below. The owner's go for this build stands.

### brief:goal

DIVERGENCE: spec memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md rev-3 cannot be built as written. Four checks failed, all found before the first write.

(1) S8's **Readers** by-value half and §4 "The suite edits". S8 says "NO VALUE READERS — ... no floor or count outside them reads their values". That is false. Each deleted arm increments the suite's `n`: the parity loop runs `n=$((n+1))` once per verb, which is 34 verbs plus `--overlaps` = 35 at HEAD; the usage probe has 1 liveness line plus 17 usage verbs = 18; the init-block arm has 2 `same` calls. `n` is read by FLOOR_ASSERTIONS=3406, FLOOR_SHARD_1=737 and FLOOR_SHARD_2=229 (tools/unattended/unattended.test.sh, near lines 20111, 20259 and 20302).
- The init-block arm (line 2327) and the parity loop (line 2520) are both in region one: the init arm in the block opened at line 992 and closed at the "region 1 continues" seam, the loop in the block opened at line 2438. The matrix probe (line 4615) is in the region-two block opened at line 3666.
- So the deletion lowers the executed count by 55 unsharded, 37 in shard 1 and 18 in shard 2. FLOOR_SHARD_1 is a counted pin ("RAISED 734 -> 737 ... counted"), so the deletion reds the suite at the close.
- §4 "The suite edits" must name each floor LOWERED with its count and its basis. The parity figure depends on the population, so it should be pinned (PINNED) in §4. The Readers line must name these floors as value readers of `n`.

(2) Files touched and §7. memory/project/spawn-idiom-sites.txt carries the row `tools/unattended/unattended.test.sh printf-subst 23`. The deleted liveness line `case " $(printf '%s ' $_rf_usage)"` is one printf-subst site, and that registry must match the scanner's counts exactly. So the same commit must move the row 23 -> 22. That path is not in Files touched, and §7 names only the loop-scan shell-hygiene leg, not the spawn-idiom leg.

(3) §4 "What the new leg owes", kit runner row. In tools/unattended/run-unattended-gates.sh, run_one reads `BUDGET_<label>` (lines 546-547) and fails when it is unset (lines 555-559: "A MISSING BUDGET IS ITSELF A FAILURE"). The row must also name a `BUDGET_driver_populations=<n>` declaration with its basis, beside BUDGET_brief_recorded, as well as the `run_one ... checks` line.

(4) §4 Output contradicts S4 and §5. §5 risks says a reformat of either suite assignment "is an exit 2 naming it". S4 says each population has a liveness refusal. But §4 lists only three probes: the parity block or verb lines, the usage probe without `attest`, and fewer than 8 keys. A missing or renamed `_rf_matrix=` line would therefore print 17 exit-1 misses, not an exit 2. §4 must either add a matrix-line refusal (and AC5 a fourth edit) or §5 must drop the claim.

Every other cited path, blob line, symbol and fixture checked out against the tree. Nothing was written and the tree is clean.

### brief:items

1. Unit 1, TOOL-aHoistedArms-1, Tier-2: one checker under `tools/unattended/` that reads the three populations as text from the driver, the suite and the kit's `.unattended.conf.example`, with no fixture, no driver run and no suite run. The populations are exactly the suite's three arms today: `unattended.test.sh` around the `has no row in the parity table` line (the verbs of `verbs_all` plus `--overlaps` against `PARITY_ROWS`), around `_rf_usage=` (the usage-table probe against `_rf_matrix`, with its `--attest` liveness line), and around `every conf key the driver reads is defaulted in its init block` (with its plausible-count liveness line). A prototype of the first population, about 3 s on node `a` (PINNED, 2026-11-17), ran the suite's own loop over `git show <rev>:<path>` of both files; it reds at `78cc7c112` (`--check-specs` has no row) and is green at `92a9228b2`.
2. The checker is a leg in `tools/gate-legs.json` with `pass_leg: true`, so `pass-legs.sh` runs it after a unit pass's commit, plus every row the new leg owes: its kit's `[[gate_leg]]` in `tools/unattended/kit.toml`, the codebase-map claim, the canary's guard, the arms floor, the lexicon. Each refusal names the population, the member and the file to edit.
3. One fact in one place: the suite's three text-comparison copies are deleted in unit 1, and the checker is their only reader. The suite keeps every behavioural arm: the parity rows still execute, and the matrix still drives each verb in `_rf_matrix`.
4. Unit 2, TOOL-aHoistedArms-2, Tier-1: `KEEPALIVE_INTERVAL=""` joins the driver's init block, where the `${KEEPALIVE_INTERVAL:-undeclared}` read in the wake path keeps its output unchanged.
5. Unit 3, TOOL-aHoistedArms-3, Tier-1: `run_hostile_verb` gains `record-round` and `wake` cases, and `_rf_matrix` names both, so the matrix drives each with the three hostile forms and grades it like its other verbs; any verb that refuses the one-line form for a reason of the value itself goes in `_rf_exempt` with that reason, measured, not typed.
6. Name each new file, function and flag through `python tools/lexicon/lexicon.py --suggest`.
7. Each spec states what its check does not check.

### brief:acceptance

- The new leg reds on each of three staged breaks: a verb's row dropped from `PARITY_ROWS`, a free-text verb dropped from `_rf_matrix`, a conf key's default dropped from the init block. It reds at `78cc7c112` on the parity population, and it is green at the build's tip, all in seconds on node `a`.
- The suite's matrix region (`--shard 2/8`) prints no FAIL line for `--record-round` or `--wake`, run once by the main loop on a frozen clone.
- The wake path prints the same cadence line before and after unit 2.

### brief:gates

The new leg, run directly. The unattended kit's legs that read the files touched. `check-arms` over the driver suite where its arms move. The merge bar once at the close, without the self-test suites.

### brief:non-goals

- Moving any behavioural arm out of the suite.
- TOOL-aTrimmedWait-15, -16 and -17, and every other red the suite prints.
- Any other suite's arms.
- A kit version bump by hand.

### input:spec

memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md

### task:reuse

no seam fits: `reuse_lookup.py` returned only name-stem matches (`rows`, `check`); the prototype `parity_static.sh` and the suite's own three arm bodies are the logic carried.

### card:route

- build: aHoistedArms
- unit: TOOL-aHoistedArms-1 · spec memory/builds/aHoistedArms/spec/2026-11-17-spec-TOOL-aHoistedArms-1.md
- brief: memory/builds/aHoistedArms/prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-brief.md
[/memory/builds/aHoistedArms/prompts/2026-11-17-prompt-TOOL-aHoistedArms-1-3-spec-writer.md]
