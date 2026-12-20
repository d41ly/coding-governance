# TOOL-dWellOiledMachine-1011 — the gate sweep's suite reds: expectations left stale, one real defect in the spec-audit pack, two merged texts in the region, and one merge arm

**Status:** CLOSED · rev-1 · 2026-12-20 · node a · Tier-2 · base 0fa8c8abffedf9fbe8ac6a5a88c5bcc81630cbc6 · streams tooling · order 104 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1011-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1011-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1011-deviation-1648.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1011-deviation-1648.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1011-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1011-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Eight legs red over this branch at `ce47cf6a0`. In six of them a fixture or a pinned literal still expects
what an earlier unit changed. In one, the spec-audit opt-in pack, the product is wrong. The last, the
leg-factory selftest, is unit 1010's. This unit repairs the seven that are its own. It also moves two texts
main merged into the rendered prompt region, and gives hygiene check 12's merge read the arm it owes. When
it closes, the bar at the close meets none of these reds.

## 2. Scope (IN)

- **S1** — `tools/settings-merge.py#check_render_arms` expects the matcher `resume|compact|fork` for the
  orientation replay. Arm 13's fragment literal, arm 13's union and arm 15's event set each gain `fork`.
  Observed by AC1.
- **S2** — The same stale matcher goes from every other file that spells it: two needles in
  `tools/check-wiring.test.sh`, and the prose of `tools/check-wiring.sh`, `WIRE-INTO-PROJECT.md`,
  `tools/hooks/README.md` and `tools/govkit/entries/kickoff-manifest.kit.toml`. Observed by AC1.
- **S3** — `tools/runtime/session_binding.py#check_plant_resume_tick_env` reads the launcher block from this
  kit's own `resume-tick.sh`, and its skip for an absent unattended kit is deleted. Observed by AC2.
  **Readers:** by name: `tools/runtime/session_binding.py`, whose plant runner calls this function and prints
  its answer · by value: NO VALUE READERS, because the skip is one printed line and no caller parses it.
- **S4** — In `tools/runtime/selftest.py`, `test_cadence`, `test_facts` and `test_lease_store` each bind the
  sessions they act as, and `test_lease_store` copies the memory-tree kit into its fixture. Both
  `marker.unlink()` calls in `test_cadence` pass `missing_ok=True`. Observed by AC3.
- **S5** — `tools/loop/budget.py#run_request_draw_plant` binds its session with owner `machine` and a node,
  and starts the second clone of `two-nodes` so that its git shim is first on the PATH whatever the bash
  launcher does. Observed by AC4.
- **S6** — The `loop budget fixtures` leg's ceiling and budget are raised from a reading, by the bar's own
  verb and rule. §4 "The loop budget ceiling" gives the steps. Observed by AC5.
- **S7** — `tools/workflows/spec-audit-optin.js` hands its message renderer a value at each slot that can be
  undefined, so a denial names its field again. Observed by AC6.
- **S8** — `tools/roles/render_agents.py#FRAME_ORDER` holds `### task:reuse` directly after
  `### input:spec`, and the comment above it names the block's unit. Observed by AC7.
- **S9** — The `exclude-instance` plant of `tools/playbook/fixtures/row_kind.py` gives its harness a model,
  so the policy file is valid and the row check is what refuses. Observed by AC8.
- **S10** — The two `proceed-recorded` texts inline in `tools/workflows/unattended-unit.js` become two
  sections of the rendered region, over units in `tools/workflows/instructions.toml`. Observed by AC9.
- **S11** — The orientation harness's probe line names the house index, as main's text does, through its
  unit and the render. Observed by AC10.
- **S12** — The FF2 AC3 arm of `tools/workflows/unattended-build.test.sh` compares the hand-back prompt with
  the blob unit 972 left, not the one before it. Observed by AC11.
- **S13** — `tools/memory-tree/check-memory-hygiene.test.sh` gains one arm for check 12 during a merge that
  brings in the lookup's deletion. Observed by AC12.
- **S14** — `tools/gate-legs.json` is re-rendered by its generator, and `memory/guides/SESSION-KICKOFF.md`,
  which watches it, has its `last-audit` line re-stamped in the same commit. Observed by AC13.

## 3. Non-goals (OUT)

- No fix for the leg-factory selftest. Its one red arm runs `--conform` over the live tree, and the rows that
  fail there belong to unit 1010.
- No change to what a leg counts as a finding. Every check edited here keeps its predicate.
- No edit to a CLOSED spec, unit 57's, 58's and 972's included.
- No move of other inline text. `readDivergence` in `tools/workflows/unattended-build.template.js` writes for
  the main loop and not for an agent, and `tools/workflows/reuse-bench.js` is main's own new harness.
- No audit of the `JSON.stringify` slots in other hook packs. None was seen fed an undefined value, and none
  was read in full.

### Edges

- **consumes-from** external — `tools/roles/render_agents.py#FRAME_ORDER` as TOOL-dWellOiledMachine-1001
  leaves it, with its script and allow heads after `### allowance`. S8 adds one head elsewhere in the tuple.
- **consumes-from** external — `tools/loop/budget.py` as TOOL-dWellOiledMachine-1003 leaves it, and
  `tools/runtime/selftest.py` as units 1000, 1003, 1007 and 1012 leave it.
- **hands-off** external — the leg-factory selftest's live-tree arm, to TOOL-dWellOiledMachine-1010.

## 4. Design

### Evidence

Each row was probed on 2026-12-19 on node a, at the base's `tools/` tree, under the Python 3.15.2 the bar
resolves. No suite was run whole. Each probe ran one arm, one plant or one call.

| leg | cause | what the probe showed |
|---|---|---|
| settings-merge selftest | unit 12 added `fork` to `skills/session-kickoff/orientation-replay.fragment.json`, and three literals in `tools/settings-merge.py#check_render_arms` did not follow | merging the four shipped fragments prints one group, `startup\|clear\|resume\|compact\|fork` |
| leg-factory selftest | the live tree's `--conform` reds | read only, not run; unit 1010's |
| runtime session-binding fixtures | unit 28 made `tools/unattended/resume-tick.sh` a forwarder, so it holds no launcher block | `resume-tick-env` MISSED; held when the block is read from `tools/runtime/resume-tick.sh` |
| runtime selftest | the record door refuses a write by a session with no binding, `no-binding` | unbound, `test_cadence` fails and then raises; bound, all its arms pass, and so do `test_facts` and `test_lease_store` |
| loop budget fixtures | three causes, below | all seven plants held with the three repaired |
| spec-audit opt-in pack self-test | `JSON.stringify(undefined)` is no string, and `tools/hooks/render-message.js#renderSlots` refuses a slot with no value | three payloads each denied with only `slot <x> has no value`; with the guard, each names its field |
| roles render selftest | TOOL-dLinkedLibrary-2 added the `### task:reuse` block to every work order with a unit | arm 25's `frame-order` alone is red; with no reuse block, arms 25 and 27 are green |
| playbook render selftest | unit 54's `tools/policy/presets.py#check_role_models` refuses a harness with no model before the row check reads the file | with a model row, the refusal is the row check's own, word for word what the arm expects |

Three of these hide more than the sweep could see:

- `test_cadence` ends in an uncaught `FileNotFoundError`, so nothing after it ran: neither the later arms nor
  any module fixture. That is the class `memory/gotchas/one-raising-case-ends-the-whole-run.md`. Of the later
  arms, the two that write a lease unbound were probed, and both were red.
- The 'check-wiring self-test' is a slow opt-in suite the sweep does not list. Two of its needles carry the
  same stale matcher, so it reds for the same cause.
- The 'unattended-build self-test' compares the hand-back prompt byte for byte with blob `231cd419`, which
  unit 972 re-laid. That comparison cannot hold at the base.

### Binding a fixture's session

The brief asks whether the fixtures bind a session. The session-binding fixtures do. The cadence and loop
fixtures do not, and they must. The door's rule (`tools/memory-tree/gov_record.py#check_writer_binding`) is
right, and the fixtures predate it.

Each fixture runs the runtime kit's own verb inside its scratch repository, before its first governed write:
`session_binding.py set <session> node <tag>`. `tools/runtime/selftest.py#test_queue_fence` already does this
and is the pattern to copy.

- `test_cadence` binds `sa` in clone `a` and `sb` in clone `b`.
- `test_facts` binds `sfacts`, and `test_lease_store` binds `slease`.
- `test_lease_store` also adds the memory-tree kit to the kits it copies. Without it the driver finds no
  door and refuses `door — not wired`.

### The seven request plants

1. The session `s-fx` is unbound, so each write is refused `no-binding`.
2. Bound by `set … node` alone, the binding's owner defaults to `yes`. Since unit 57 the driver's `--request`
   then publishes the owner's redacted text as one more commit on the request ref. That moves every commit
   count the plants pin, and puts a line of the text on the remote, which `rows-on-ref` forbids. The plant's
   session is a program, so the fixture also runs `set s-fx owner machine`. The driver then prints
   `not published: not the owner's session`, and every check holds as written.
3. `two-nodes` puts a `git` shim first on the PATH to hold the second clone's push. Where the resolved bash is
   `Git/bin/bash.exe`, that launcher puts its own git folder ahead of the caller's PATH, so the shim is never
   run. The plant starts that clone as
   `[bash, "-c", 'PATH="$(cd "$0" && pwd):$PATH" exec bash "$@"', <shim>, <driver>, …]`, with the plain
   environment. The inner `bash` is the real one, and the shim stays first.

The two `set` calls go directly after `write_placement_fixture(...)`, with the kit found by
`resolve_kit_dir("runtime", "session_binding.py", KIT)`. A `LookupError` there already exits 2 as a kit that
does not resolve. `two-nodes` copies the repository after that, so the binding travels with it.

### The loop budget ceiling

The sweep read this leg at 669 s alone on node a on 2026-12-19, against a ceiling of 300 s. So it would red
on its ceiling with every plant held. The steps, in order:

1. After S5, the main loop runs the leg once, quiet, and takes its seconds, `r`.
2. `GOV_NODE=a python tools/run-gates/derive-ceilings.py --write --observed 'loop budget fixtures=<r>' --how '<how>'`
   writes the evidence row.
3. The `ceiling` of the leg's row in `tools/govkit/registry.toml` becomes three times `r`, the bar's rule
   (`tools/run-gates/README.md@6a0083881ca7:1338`).
4. The leg's row in `tools/run-gates/selftest-budgets.txt` becomes 1.5 times `r`, rounded up, and its reason
   names the reading and its date.

The pass runs no suite, so it lands with the sweep's `r` of 669: a ceiling of 2007 and a budget of 1004. The
main loop replaces both where its own reading at the close is higher.

### The spec-audit pack

Three slots can be undefined: `dir` where `reviewDir` is absent, `slug` where a harness call names none, and
`subject` where the stray subject has no path. Each passes `x === undefined ? null : x` to `JSON.stringify`,
the idiom `tools/roles/spawn-guard.js` already uses, so the denial prints `null`. The denial was never lost:
each call still exits 2. What was lost is the sentence that says which field to fix.

### The two merged texts

Two new sections join `tools/playbook/templates/harness-prompt.template.md`, each with its units in
`tools/workflows/instructions.toml`, by the rules of unit 968's spec:

- `harness.unattended-unit.steps-own-recorded`, slots `pass-base`, `writes`, `record-prefix` and `unit-id`.
  It replaces the `proceed-recorded` branch of `DRIVER_STEPS`.
- `harness.unattended-unit.craft-recorded`, slots `slug`, `unit-id` and `role`. It replaces the
  `proceed-recorded` branch of the `head` slot, and opens with the blank line `craft-typed` opens with.

Each text is longer than a unit's 598-byte cap, so it is cut at a sentence end into more than one unit, as
968's R4 says. A cut puts a line break where a space stood and changes no word. The sentence that opens
`Write no path outside it but this unit's own deviation records` stays whole in one unit, because the
FF14 AC15 arm reads it whole.

In `unit.harness.orient-counterfactual.kickoff-probes.p1`, `the reuse-lookup probe is` becomes
`the reuse probe, the house index house_index.py writes, is`, main's words. The lookup it named is deleted.

Both regions are then rendered by
`python tools/playbook/render_playbook.py --render-scope messages`, never by hand.

### The merge arm

The fixture sits beside the TOOL-dLinkedLibrary-3 arm and reuses its `lc_spec`:

1. A base commit holds `kits/map/reuse_lookup.py`. The run branch adds one unrelated commit.
2. On main, one commit deletes the lookup. The next adds a spec dated past it that cites only a reuse scout
   record.
3. On the run branch, `git merge --no-ff --no-commit main`, and then a second spec of that date, citing only
   the lookup, is staged.

Check 12 must stay silent on the first spec and name the second. Probed on 2026-12-19, it does. A copy of the
script with its `MERGE_HEAD` line deleted reads HEAD alone, and gives the reverse on both.

### Inventory

| what | size |
|---|---|
| legs repaired here | 7 of the 8 the brief names, and 2 it does not |
| request plants repaired | 7 |
| prompt sections added | 2 |
| suite arms added | 2 denials in the opt-in pack's suite, and 1 arm of two rows in the hygiene suite |

### Files touched (estimate)

- S1, S2: `tools/settings-merge.py`, `tools/check-wiring.test.sh`, `tools/check-wiring.sh`,
  `tools/hooks/README.md`, `tools/govkit/entries/kickoff-manifest.kit.toml`, `WIRE-INTO-PROJECT.md`
- S3, S4: `tools/runtime/session_binding.py`, `tools/runtime/selftest.py`
- S5, S6: `tools/loop/budget.py`, `tools/govkit/registry.toml`, `tools/run-gates/ceiling-evidence.txt`,
  `tools/run-gates/selftest-budgets.txt`
- S7: `tools/workflows/spec-audit-optin.js`, `tools/workflows/spec-audit-optin.test.sh`
- S8, S9: `tools/roles/render_agents.py`, `tools/playbook/fixtures/row_kind.py`
- S10, S11, S12: `tools/workflows/instructions.toml`,
  `tools/playbook/templates/harness-prompt.template.md`, `tools/workflows/unattended-unit.js`,
  `tools/workflows/orient-counterfactual.js`, `tools/workflows/unattended-build.test.sh`
- S13: `tools/memory-tree/check-memory-hygiene.test.sh`
- S14: `tools/gate-legs.json`, `memory/guides/SESSION-KICKOFF.md`
- the two new sections may move the map's symbols: `memory/map/generated/symbols.json`, by the codebase
  map's generator with `--write`

`tools/hooks/README.md` is the one kit README that moves. Units 1000 to 1008 and 1012 build first and write
some of these files, so every edit here is made against what they leave.

### Alternatives rejected

- Let a scratch repository skip the door's binding check. That opens the door for any writer that can look
  like a fixture, to save two lines in each fixture.
- Re-count the commits in the request plants instead of binding a machine session. §8 F1.
- Hold the second clone's push with a `pre-push` hook in place of the shim. Git runs that hook after it has
  read the remote's refs, so the lost race would read as a refusal and not as a stale lease.
- A helper in the opt-in pack that stringifies any value. Three sites need it, and the idiom is already in
  the tree.

## 5. Production-readiness checklist

- security — no check is weakened. The door's rule stays as it is, and the fixtures meet it. The pack's denial
  exits 2 before and after.
- perf / scale — the loop budget leg is priced at what it costs. No other leg moves by more than a few
  seconds.
- error / empty / loading states — a denial over an absent field prints `null` and names the field. A cadence
  fixture whose run never happened fails its arm and lets the suite go on.
- observability — the opt-in pack's operator reads which field to fix again.
- risks — arms after `test_cadence` that no probe ran may hold reds of their own. The main loop's first whole
  run of that leg shows them, and a red there is this unit's to carry or to record.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no stored shape changes. An adopter re-renders nothing.
- user docs — `WIRE-INTO-PROJECT.md` and `tools/hooks/README.md` (S2). No `help/` page spells the matcher.

## 6. Acceptance criteria

- **AC1** — When `git grep -nE 'resume\|compact([^|]|$)' -- tools skills WIRE-INTO-PROJECT.md .claude help`
  runs, it prints nothing. `grep -cF "resume|compact|fork" tools/settings-merge.py` prints `2`, and
  `grep -cF "clear|compact|fork" tools/hooks/README.md` prints `1` or more.
  Red when: a file still spells the replay's matcher without `fork`.
  figure: PINNED 2026-12-19 at 0fa8c8abf, the first command prints 7 lines.
- **AC2** — When `python3 tools/runtime/session_binding.py --fixture --plant resume-tick-env` runs, it exits 0
  and prints `held`.
  Red when: the plant reads the forwarder, which exports nothing. It prints `MISSED` at the base.
- **AC3** — When `python3 -c "import selftest as s; s.test_cadence(); s.test_facts(); s.test_lease_store(); print(s.results.count(False))"`
  runs in `tools/runtime`, its last line is `0`.
  Red when: a session writes unbound, or an arm raises in place of failing.
  cost: several minutes.
- **AC4** — When `python3 tools/loop/budget.py --fixture --plant <case>` runs for each of `placement-loop`,
  `no-intake`, `rows-on-ref`, `two-nodes`, `unreachable`, `slug-retry` and `owner-after-exhausted`, each exits 0
  and prints `<case> · held`. The `rows-on-ref` run prints `not published: not the owner's session`.
  Red when: a plant is refused `no-binding`, counts a published text, or never holds the second push.
  cost: about five minutes for the seven.
- **AC5** — When `grep -A 20 -F '"name": "loop budget fixtures"' tools/gate-legs.json` runs, the first
  `"ceiling"` line it prints reads `2007` or more. `grep -c "^loop budget fixtures" tools/run-gates/ceiling-evidence.txt`
  prints `1`, and the leg's row in `tools/run-gates/selftest-budgets.txt` reads `1004` or more.
  Red when: the ceiling moved and no reading stands behind it.
  figure: 2007 is DERIVED, three times the 669 s read on node a on 2026-12-19, and 1004 is 1.5 times it.
- **AC6** — When `tools/workflows/spec-audit-optin.js` is run by `node` over three `Workflow` payloads on
  stdin, one of kind `spec-audit` with no `reviewDir`, one whose one subject has no path, and one that carries
  `specAudit` with no `slug`, each exits 2. Their stderr names `reviewDir`, `subjects` and `slug` in turn, and
  none holds `has no value`.
  Red when: a denial tells its reader only that a message did not render. All three do at the base.
- **AC7** — When `python3 -c "import render_agents as r; f = r.FRAME_ORDER; print(f.index('### task:reuse') - f.index('### input:spec'))"`
  runs in `tools/roles`, it prints `1`.
  Red when: the tuple lacks the head, a `ValueError` at the base, or holds it in another place.
- **AC8** — When `python3 tools/playbook/fixtures/row_kind.py --plant exclude-instance` runs, it exits 1 and
  prints `the policy key roles.harness.builder names`.
  Red when: the policy file is refused first, so the row check never reads it.
- **AC9** — When `sed '/\/\* gov:harness-prompts \*\//,/\/\* \/gov:harness-prompts \*\//d' tools/workflows/unattended-unit.js | grep -cF -e "The main loop declared this pass" -e "The spec is the design and you edit it only"`
  runs, it prints `0`. When the build harness suite's `run_wf` function is sourced alone and
  run with a typed builder under `proceed-recorded`, over this file at the base and after the pass, with and
  without `passBase`, the two prompts are equal once every run of whitespace is one space.
  Red when: the text is still composed in code, or the move loses, adds or reorders a word.
  figure: PINNED 2026-12-19 at 0fa8c8abf, the first command prints `2`.
- **AC10** — When `grep -cF "the reuse probe, the house index house_index.py writes, is" tools/workflows/orient-counterfactual.js`
  runs, it prints `1`, and the same command over `the reuse-lookup probe is` prints `0`.
  `python3 tools/playbook/render_playbook.py --check-render --scope messages` exits 0.
  Red when: the unit moved and no render followed, or the prompt names a deleted probe.
- **AC11** — When that `run_wf` runs a typed builder under `hand-back` over
  `tools/workflows/unattended-unit.js` and over blob `763faf6e4244cd3295c724076fc75358601a125e`, with and without
  `passBase`, the `promptjson:`, `type:` and `isolation:` lines are equal, and
  `grep -c 231cd419 tools/workflows/unattended-build.test.sh` prints `0`.
  Red when: S10 moves the hand-back prompt, or the arm still reads the older blob.
- **AC12** — When §4 "The merge arm"'s fixture is built in a scratch repository and
  `bash tools/memory-tree/check-memory-hygiene.sh --only 12` runs there with the merge uncommitted, its output
  names the second spec and not the first. The same run by a copy of the script with its `MERGE_HEAD` line
  deleted names the first and not the second.
  Red when: the check reads HEAD alone while a merge is being committed.
- **AC13** — When `python3 tools/run-gates/leg_factory.py --check` runs, it exits 0 and prints a `fresh` line,
  and `git log -1 --format=%H -- memory/guides/SESSION-KICKOFF.md` names the commit that moved
  `tools/gate-legs.json`.
  Red when: the leg table is edited by hand, or the manifest's stamp is left behind.

## 7. Gates

`settings-merge selftest` · `check-wiring self-test` · `runtime session-binding fixtures` · `runtime selftest` · `loop budget fixtures` · `spec-audit opt-in pack self-test` · `roles render selftest` · `playbook render selftest` · `unattended-build self-test` · `memory-hygiene self-test` · `runtime workspace fixtures` · `commit-keys selftest` · `manifest-check self-test` · `adopt instructions selftest` · `hook destinations self-test` · `scratch-guard self-test` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test` · `straggler-guard arms` · `transition-audit arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `recall floor` · `recall floor arms` · `codebase-map coverage + freshness` · `instruction render (one renderer of record)` · `workflow script syntax` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/settings-merge.py · covers AC1 · arms 13 and 15 with `fork` in their literals, red at the base over the shipped fragment · none
New arm: tools/check-wiring.test.sh · covers AC1 · the two AC14 needles with `fork`, red at the base · none
New arm: tools/runtime/session_binding.py · covers AC2 · the `resume-tick-env` case, red while it reads the forwarder · none
New arm: tools/runtime/selftest.py · covers AC3 · the cadence, facts and lease-store arms bound, red with any one `set` line deleted · none
New arm: tools/loop/budget.py · covers AC4 · the seven request plants, red with the `node` line, the `owner machine` line or the shell prefix deleted · none
New arm: tools/workflows/spec-audit-optin.test.sh · covers AC6 · two denials, `slug` absent and a subject with no path, red with their guard deleted, beside the `reviewDir` arm already red · FLOOR_ASSERTIONS by the assertions the two run
New arm: tools/roles/render_agents.py · covers AC7 · arm 25's `frame-order`, red while the tuple lacks the head · none
New arm: tools/playbook/render_playbook.py · covers AC8 · the `exclude-instance` row as it stands, red while the plant's harness has no model · none
New arm: tools/workflows/unattended-build.test.sh · covers AC9 AC11 · FF2 AC2, FF2 AC3 at the new blob and FF14 AC15, red with a word taken from either new section · none
New arm: tools/memory-tree/check-memory-hygiene.test.sh · covers AC12 · the merge fixture's one miss and one hit, red with the script's `MERGE_HEAD` line deleted · FLOOR_ASSERTIONS by two

What these gates do not check:

- Nothing compares a fragment's matcher with the prose that names it, so the next event added to a fragment can
  leave S2's files stale again. AC1's grep is run once.
- The prompt arms read five phrases of `craft-recorded` and one sentence of `steps-own-recorded`. Only AC9's
  comparison reads every word, and it runs once.

## 8. Open questions

- **F1 — FACT-QUESTION · Which owner does the request plants' session carry?** Bound as the owner's, the
  session publishes its text, and the plants' counts move.
  (a) `machine`. Every count and the no-text check stay as written, and the session is what it says it is.
  (b) `yes`, with each count raised by one and the no-text check narrowed to the row commits. That edits six
  checks and gives up the one that sees text reach the remote by a draw.
  RESOLVED (agent, 2026-12-19, delegated): (a). All seven plants held under it. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — How does the loop budget leg fit its ceiling?**
  (a) Raise it from a quiet reading, by the verb and the rule the bar's README states. (b) Split the plants
  over two legs. That adds a leg, a selector and a budget row, and the total time does not move. (c) Shorten
  the plants. Most of their time is the driver's own start, which is not this unit's.
  RESOLVED (agent, 2026-12-19, delegated): (a). `memory/guides/BUILD-METHOD.md` lets a run raise a ceiling on
  terms the declaring file states, and the bar's README states them. widens: the leg's ceiling, 300 to 2007 ·
  relaxes: none
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F3 — FACT-QUESTION · How does the `exclude-instance` plant pass the policy check?**
  (a) Add `[roles.model.builder]` with the quoted key `"fixture.beta"`. The arm's expected text does not move.
  (b) Name the excluded tag from another key, such as `roles.effort.builder`. The arm's expected text and the
  plant's own description then move too. (c) Expect the policy file's refusal, which stops testing the row
  check at all.
  RESOLVED (agent, 2026-12-19, delegated): (a). Probed, it prints the row check's refusal. The unquoted key
  nests a table and is refused. widens: none · relaxes: none
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1011-adopt-brief.
  Beyond the brief: two more causes behind the loop budget plants, two more unbound arms in the runtime
  selftest, and two suites stale for causes named here, 'check-wiring self-test' and
  'unattended-build self-test'.

## 10. Reuse audit

No existing seam fits as a new home, because nothing new is built: each repair extends the code that reds.
The seams are the binding verb `tools/runtime/session_binding.py#run_set`, used as
`tools/runtime/selftest.py#test_queue_fence` uses it; the `undefined` guard of `tools/roles/spawn-guard.js`;
the prompt region and its renderer, by unit 968's rules; `tools/run-gates/derive-ceilings.py` for the reading;
and the hygiene suite's `lc_spec`. The house index was run on 2026-12-19, and its conf listings are empty in
this repository. Specs 995, 996 and 998 of this build are the precedents for clearing a gate red by its leg's own verb.

Recall terms used: `python tools/memory-recall/query.py "suites red because a fixture's expectation went stale when a session binding, a hook matcher or a merged text changed" --terms "stale expectation fixture no-binding session-binding door lease cadence budget plant SessionStart matcher fork resume-tick forwarder PROMPTS region ceiling"`
