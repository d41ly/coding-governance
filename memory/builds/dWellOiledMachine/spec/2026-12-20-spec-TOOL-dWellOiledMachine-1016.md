# TOOL-dWellOiledMachine-1016 — the reds two suites showed when the run reached VERIFYING

**Status:** CLOSED · rev-3 · 2026-12-20 · node a · Tier-2 · base f78c61c82 · streams tooling · order 107 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1016-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1016-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1016-deviation-1652.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1016-deviation-1652.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1016-red-fix-54.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1016-red-fix-54.md) | red-fix | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1016-widen-101.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1016-widen-101.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1016-widen-102.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1016-widen-102.md) | widen | — |
| [2026-12-20-prompt-TOOL-dWellOiledMachine-1016-adopt-brief.md](../prompts/2026-12-20-prompt-TOOL-dWellOiledMachine-1016-adopt-brief.md) | journal | — |
| [2026-12-20-prompt-TOOL-dWellOiledMachine-1016-parity-brief.md](../prompts/2026-12-20-prompt-TOOL-dWellOiledMachine-1016-parity-brief.md) | journal | — |
| [2026-12-20-prompt-TOOL-dWellOiledMachine-1016-toolchain-brief.md](../prompts/2026-12-20-prompt-TOOL-dWellOiledMachine-1016-toolchain-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The gate-guard suite and the roles adopter suite ran at VERIFYING, and each check named here fails on this
build and passes on main at `4ee3c0113`. This unit closes one gap in the shipped guard, cuts one charter line
that pushed roles over their ceilings, and repairs the tests that could never have passed as written. It also
ends a false refusal of the runtime kit by the toolchain check, a check main does not hold, which reds the runtime
suite. Last, it mends the parity arm of the spec lint's suite, which the same manifest legs red and main's do not.

## 2. Scope (IN)

- **S1** — Row D6 of `tools/runtime/gate-guard.js` reads a leg over the bound whose argv holds no
  `DIRECT_CHECK_WORDS` member. Such a leg is a hit when its script is the word the command runs and the words
  from there on are the leg's whole argv. A longer spelling, and a command that only names the script, stay
  misses. The header (rows D6 and THE KEY), the comments of `scanDenyHits` and `checkSuiteLeg`, and the row D6
  paragraph of `tools/unattended/README.md` say so. Observed by AC1.
- **S2** — `check_parity` in `tools/runtime/gate-guard.test.sh` skips and prints every leg at or under the
  bound, whatever its words, and its comments say so. Its own failing case takes a leg row D6 still cannot
  read. Three planted arms cover S1, and the floor rises by three. Observed by AC2 and AC3.
- **S3** — In the same suite the one-line definition of `run_planted` moves up to stand directly below the
  line that sets `ASK_HOOK`. Observed by AC4.
- **S4** — In arm 43 of `tools/roles/adopt-roles.test.sh` the run-state file is written under the fixture's own
  memory root, `$MR`, and not under the literal `mem`. Observed by AC5.
- **S5** — In arm 50 of the same suite the pack gains `render-message.js` and `messages.json`, and the last
  check looks for the bare fact key, which is how the rendered text prints it. Observed by AC6.
- **S6** — The `toolchain_notes` answer in `.governance/deploy.toml` is cut to the text in §4. The charter and
  the twelve agent types are rendered again by their own writers. Observed by AC7 and AC8.
- **S7** — `check_toolchain` in `tools/runtime/conformance.py` reads the runtime kit's floor table,
  `[toolchain] node`, as that kit's declaration of node, whether or not the kit ships a fragment node runs. Every
  other kit is graded as today. The file's header and the function's docstring, the floor comment in
  `tools/runtime/kit.toml` and the paragraph on this check in `help/runtime.md` say so. One planted arm joins the
  two `36 AC9` arms of `tools/runtime/selftest.py`. Observed by AC9 and AC10.
- **S8** — The parity arm of `tools/check-spec-tokens.test.sh` exempts and prints two more kinds of leg. One is
  any leg at or under the bound, whatever its words. The other is a leg over the bound whose whole argv is a
  python launcher and one `*_fixture.py` script. Every other unmatched leg still reds the arm. The arm's comment
  block states both rules, and why the shape is not graded. Observed by AC11.

## 3. Non-goals (OUT)

- Arms 31 and 36 of the roles suite and the four mail cases of the position suite, which main fails the same way.
- No raised ceiling, no new exemption beyond the skips of S2 and S8, and no change to a role's source file.
- No change to the bar join of `tools/check-spec-tokens.py`, for S8 either. It still reads direct-check forms alone, and the
  guard's header and the README name that difference.
- No new key in any kit descriptor, and no `toolchain` list in the runtime kit's, where TOML admits one form of the key.
- No wider launcher grammar. A bare script behind `"$PY"`, `python -u -B` or an `if` still walks past, as a
  row D4 suite does, and the header names the gap.

### Edges

- **consumes-from** external — the two suites' printed reds and the toolchain check's refusal, taken by the main loop
  on 2026-12-20, and the spec lint's parity red, found by this unit's builder the same day

## 4. Design

Every cause below was reproduced, and every fix tried, in scratch copies on node a on 2026-12-20.

| item | check | cause | fix |
|---|---|---|---|
| S1 | parity: every whole-suite leg is a hit at BUILDING | seven legs over the bound run a bare `*_fixture.py`, which no row reads | below |
| S2 | the same check, `runtime hook-cap fixtures` | the arm skips a leg at or under the bound only where it holds a direct-check word | the word test goes, the ceiling test stays |
| S3 | the two `DW966 AC4` pairs | `run_planted` is called before its definition, so the pair grades an older deny | the definition moves up |
| S4 | arm 43, `drawn` and `exhausted` | the arm writes `mem/builds/tFix/RUN.md`, while the fixture's conf names `$MR`, so the draw says the build has no run-state file | the arm hands `$MR` to its script, which writes there |
| S5 | arm 50, the refusal after a spec append | the pack lacks both files the text renders from, and the check greps `fact: record:`, where the rendered text prints the key alone on its line | copy both, grep `record:$A50S@` |
| S6 | arm 32, `ac3a` and `ac3b` | the answer's node clause took it from 151 to 265 bytes (PINNED 2026-12-20), and each static block carries that line | the shorter answer |
| S7 | `36 AC9 --check-toolchain over the tree exits 0` | the check takes only a `toolchain` list as a declaration, the runtime kit holds the floor as a table, and unit 28 moved node-run fragments into it | the floor table counts as that kit's declaration |
| S8 | the spec lint's parity arm: BAR matches every whole-suite argv | `check_bar` matches none of eight legs this build added: the seven bare fixture scripts of S1, and the hook-cap replay of S2 | two exemptions in the arm, below |

**S1.** Two places change.

- `scanDenyHits` pushes a candidate when a word is a direct-check word, as today, or when the resolved `head`
  ends in `.py`, `.sh` or `.js`. The candidate gains `head`, the index of that word in `words`, or -1.
- `checkSuiteLeg` takes the leg's first direct-check word as `at`, as today. Where a leg has none, the script
  word must sit at `candidate.head`, and `at` is the leg's last word. The length and word tests that follow are
  unchanged, so the spelling must be the whole argv. The grant loop in `checkCommand` hands each tail
  `head: c.head - s`.

| command at BUILDING | verdict |
|---|---|
| `python tools/runtime/waits_fixture.py` | hit |
| `python3 tools/memory-tree/door_fixture.py` | hit |
| `cd tools/runtime && python waits_fixture.py > x.log 2>&1` | hit |
| `python tools/runtime/waits_fixture.py one-case` | miss |
| `cat tools/runtime/waits_fixture.py` | miss |
| `git add tools/runtime/waits_fixture.py` | miss |

**S2.** One planted manifest serves the arms, through `build_manifest 900` with two extra rows:
`{prefix}/zz-kit/planted_bare.py` run by `python3`, and `.githooks/planted_bare.js` run by `node`. Over the first,
the bare script denies, the same with a case word allows, and `cat` of it allows. The second is the parity rule's
failing case, since `node` is no launcher the grammar skips. The old case, the bare `.py`, is now a hit.

**S4.** The brief gave a missing policy kit as the cause. The arm already copies that kit and commits, and the
draw's own refusal names the missing run-state file. The work order's path stays under `mem`, since its marker
carries it. The script makes the new folder before it writes.

**S6.** The answer, 150 bytes (PINNED 2026-12-20):

```
bash + python3 by tools/lib/resolve-python.sh, which RUNS each candidate: the MS-Store stub exits 9009 · node 22 or newer, per tools/runtime/kit.toml
```

The writers run in this order:

```bash
python tools/playbook/render_playbook.py --render-scope charter
bash tools/roles/adopt-roles.sh --scaffold
```

**S7.** Two lines of the loop in `check_toolchain` change. The floor is already read above it, by `read_node_floor`.

```python
holds = floor is not None and desc_path.parent.name == HERE.name
says = holds or (isinstance(desc.get("toolchain"), list) and "node" in desc["toolchain"])
```

The refusal for a declaration with no fragment gains `and not holds`, since the suite's planted runtime kit ships
none. The runtime kit now joins `declared`, so an answer that names node is never refused as a fact no kit declares.

| planted kit | today | after |
|---|---|---|
| runtime, floor table, a node-run fragment | refused | passes |
| runtime, floor table, no fragment | passes | passes |
| another kit, a node-run fragment, no `toolchain` | refused, named | refused, named |
| another kit, a node-run fragment, a floor table of its own | refused, named | refused, named |

The last row keeps the floor declared once. The table speaks of the kit's own line, and not of the deploy answer's.

**S8.** The reader is right to miss these scripts. A spec names one in prose, as `tools/runtime/waits_fixture.py`,
and a reader with no command head cannot tell that mention from a run. The gate guard has the head, and S1 makes it
refuse the run. So only the arm changes. Its loop asks, in this order, and the first yes decides:

| a leg | the arm |
|---|---|
| whose script `PARITY_EXEMPT` names | exempt, printed, as today |
| at or under `DIRECT_CHECK_BOUND` | exempt, printed with its ceiling |
| of two words, `python` or `python3` and a path ending in `_fixture.py` | exempt, printed as a bare fixture script with its ceiling |
| any other | graded by `check_bar`, and named when it does not match |

The word test goes, so the arm's inline program no longer takes `DIRECT_CHECK_WORDS`. The variable stays, since the
direct-check assertions below the arm read it. Over the tree the arm went from 74 graded and 46 exempt to 52 and 68,
of 120 legs (PINNED 2026-12-20).

### Inventory

`SCRIPT_FILE_RE`, a constant in `tools/runtime/gate-guard.js`, and the field `head` on a row D6 candidate. S7 adds
the local name `holds` and no other. S8 adds none.

### Files touched (estimate)

- S1: `tools/runtime/gate-guard.js`, `tools/unattended/README.md`
- S2, S3: `tools/runtime/gate-guard.test.sh`
- S4, S5: `tools/roles/adopt-roles.test.sh`
- S6, by hand: `.governance/deploy.toml`
- S6, rendered: `AGENTS.md`, `.governance/instructions.lock`, `.claude/agents/gov-architect.md`,
  `.claude/agents/gov-builder.md`, `.claude/agents/gov-orienter.md`, `.claude/agents/gov-planner.md`,
  `.claude/agents/gov-prompt-writer.md`, `.claude/agents/gov-researcher.md`, `.claude/agents/gov-reuse-scout.md`,
  `.claude/agents/gov-reviewer.md`, `.claude/agents/gov-skeptic.md`, `.claude/agents/gov-spec-writer.md`,
  `.claude/agents/gov-synthesizer.md`, `.claude/agents/gov-tester.md`
- S7: `tools/runtime/conformance.py`, `tools/runtime/kit.toml`, `tools/runtime/selftest.py`, `help/runtime.md`
- S8: `tools/check-spec-tokens.test.sh`

### Alternatives rejected

- Matching a bare script at any word, as row D6 does for a direct-check form. Tried: it also denied
  `cat tools/runtime/waits_fixture.py`, `git add` of it and `grep -n x tools/check-wiring.test.sh`, so a builder
  could neither read nor stage a suite.
- A direct-check word added to each fixture's argv. It moves seven manifest rows and leaves the next bare script open.
- For S7, any kit's `[toolchain]` table read as a declaration. A second floor could then stand in another kit, where
  nothing reads it.
- For S8, a `*_fixture.py` pattern in the reader. It would refuse every spec that cites such a file.
- For S8, the eight scripts in `PARITY_EXEMPT`. The next fixture script would red the arm again.

## 5. Production-readiness checklist

- security — the guard refuses more and admits nothing new. It stays a hygiene rule that fails open.
- perf / scale — a command that runs a script file now reads the run records, 22 ms over this tree, and the
  manifest, 1.2 ms, only where a live run is found (both PINNED 2026-12-20).
- error / empty / loading states — an absent or unreadable manifest still leaves row D6 unarmed.
- observability — the deny names the leg and its ceiling, as today.
- risks — a false deny on a command that only names a suite, which AC1 and a planted arm hold. S7 could
  hide a kit that declares nothing, which AC10 holds. S8 could hide a new suite convention, which AC11 holds for
  a leg over the bound.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no data or installed file changes shape.
- user docs — the row D6 paragraph of `tools/unattended/README.md`, and the toolchain lines of `help/runtime.md`.

## 6. Acceptance criteria

- **AC1** — When a node probe requires `tools/runtime/gate-guard.js`, collects candidates with `scanDenyHits` and
  hands each to `checkSuiteLeg` over `readSuiteLegs` of `tools/gate-legs.json`, the six commands of §4's table
  answer as the table says, and every `selftests` leg over the bound is a row D1 to D6 hit.
  Red when: the base hook is read, which misses seven legs, or the script matches at any word, which hits `cat`.
  figure: seven is PINNED 2026-12-20; the legs are DERIVED from the manifest.
- **AC2** — When `check_parity`, cut from the gate-guard suite into a scratch script with the suite's set-up,
  runs over `tools/gate-legs.json`, `unmatched` is empty, and `popn` plus `skipn` equals `legn`.
  Red when: the word test is still there, so `runtime hook-cap fixtures` is graded and missed.
  cost: about a minute, one node start per graded leg.
- **AC3** — When the same scratch script runs over the planted manifest of §4, `unmatched` names
  `planted_bare.js` and no other leg.
  Red when: the base hook is read, which names `planted_bare.py` too.
- **AC4** — When a grep lists the lines of the gate-guard suite that open with `ASK_HOOK=` or `run_planted`, the
  first sets `ASK_HOOK`, the second defines `run_planted`, and every call is below. The `DW966 AC4` block, cut into a
  scratch script with its set-up, prints four `ok` lines.
  Red when: the definition stands below the first call; the cut block then prints `command not found`.
- **AC5** — When arm 43's block of the roles adopter suite, cut into a scratch script with `build_fixture`,
  runs, it prints `nokit 1`, `drawn 1` and `exhausted 1`.
  Red when: the run-state file is under `mem`; the last two then print 0.
  fixture: a repository the block makes under `%TEMP%`.
- **AC6** — When arm 50's block is cut and run the same way, its five checks print `ok`, and the last prints
  `FAIL` with the copy of `messages.json` taken out.
  Red when: the grep still asks for `fact: record:`, which fails with both files in the pack.
- **AC7** — When a probe reads `toolchain_notes` from `.governance/deploy.toml`, it is at most 151 bytes, and
  `python tools/runtime/conformance.py --check-toolchain` prints no line naming `toolchain_notes`.
  Red when: the node clause or its floor is dropped, or the answer outgrows main's.
  figure: 151 is PINNED 2026-12-20, main's answer at `4ee3c0113`. The command exits 0 once S7 lands; before
  it, its one refusal names `tools/runtime/kit.toml` and not this answer.
- **AC8** — When `grep -c 'node 22 or newer, per' AGENTS.md .claude/agents/*.md` runs, each
  of the thirteen files counts 1. Arm 32's block, cut and run as in AC5, prints `ac3a 1` and `ac3b 1`.
  Red when: a render was skipped, or the longer answer stands, under which both print 0.
  figure: thirteen is PINNED 2026-12-20, the charter and twelve agent types.
- **AC9** — When `python tools/runtime/conformance.py --check-toolchain` runs on the tree, it exits 0 and its one line
  ends `0 refused`.
  Red when: the floor table is not read as a declaration; the command then exits 1 and names
  `tools/runtime/kit.toml` with its node-run fragments.
- **AC10** — When `python tools/runtime/conformance.py --check-toolchain <tool root>` runs over a planted root for each
  row of S7's table, with an answer that names node 22, the first two rows exit 0. The last two exit 1 on one line,
  which names the descriptor of the other kit, `fx`.
  Red when: the base check is read, which refuses the first row, or any kit's table counts, which passes the last.
  fixture: four small tool roots the probe writes in the run's scratchpad, each with its own deploy answer.
- **AC11** — When the parity arm's block, cut from the spec lint's suite into a scratch script with its set-up, runs
  over `tools/gate-legs.json`, it prints three `arm ok` lines, so nothing is unmatched and graded plus
  exempt equals the manifest's count. Each of the eight legs is on a `skip:` line. Over a copy of the manifest with
  two legs planted at ceiling 900, `planted_bare.py` alone and `planted_fixture.py one-case`, it names those two and
  no other.
  Red when: the base arm is cut, which names the eight; or the shape test drops the suffix or the argv length, which
  hides a planted leg.
  figure: eight is PINNED 2026-12-20; the counts are DERIVED from the manifest.
  fixture: the planted manifest, written in the run's scratchpad and handed to the block as `LEGS`.

## 7. Gates

`roles adopter self-test` · `roles catalogue` · `roles render wiring` · `check-wiring self-test` · `spec-tokens self-test` · `govkit selftest` · `policy fixtures` · `runtime selftest` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `docs` · `help page commands` · `instruction render (one renderer of record)` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

New arm: tools/runtime/gate-guard.test.sh · covers AC1 · the three planted bare-script arms, the deny red against the base hook and the `cat` allow red against a match at any word · FLOOR_ASSERTIONS 259 to 262
New arm: tools/runtime/gate-guard.test.sh · covers AC2 AC3 · the parity rule's failing case moves to `planted_bare.js`, red when row D6 reads it or names the bare `.py` · none
New arm: tools/runtime/selftest.py · covers AC10 · the planted runtime kit of the `36 AC9` arms gains a node-run fragment and is not refused, red when the floor table is not read as a declaration · none
New arm: tools/check-spec-tokens.test.sh · covers AC11 · the parity arm's exemptions change, red as the base arm over this tree's manifest, which names eight legs · none

What these gates do not check: the gate-guard suite has no leg in the manifest, so no bar runs it. Its parity arm
hands the hook the literal `{prefix}`, whose brace cuts the launcher off, so it does not grade a leg's launcher.
It no longer grades a leg at or under the bound, one in a row D4 shape included.
The new runtime arm plants the first row of S7's table alone. The suite's older arms hold the second and the third,
and only AC10 observes the last.
The spec lint's arm no longer grades 14 legs `check_bar` matches today, 12 at the bound and two under it (PINNED
2026-12-20), so a pattern that stops matching one of them shows nowhere. A criterion that runs a bare fixture script
passes the spec lint, and only the gate guard refuses it, at the run. No suite plants AC11's two legs.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, by the brief 2026-12-20-prompt-TOOL-dWellOiledMachine-1016-adopt-brief.
- rev-2 · 2026-12-20 · S7 · §1, §3, §4, §5, §6 AC7 AC9 AC10, §7, §10 · the toolchain check's refusal of the kit that
  holds the floor joins the unit, by the brief 2026-12-20-prompt-TOOL-dWellOiledMachine-1016-toolchain-brief. AC7's
  note said the command exits 1, which S7 ends.
- rev-3 · 2026-12-20 · S8 · §1, §3, §4, §5, §6 AC11, §7, §10 · the spec lint's parity arm, red on eight legs this
  build added, joins the unit, by the brief 2026-12-20-prompt-TOOL-dWellOiledMachine-1016-parity-brief.

## 10. Reuse audit

The seam is row D6 itself, `tools/runtime/gate-guard.js#checkSuiteLeg`, with the `head` that
`tools/runtime/gate-guard.js#scanDenyHits` already resolves for row D4. The pack copies of S5 follow the
spawn-guard copies earlier in `tools/roles/adopt-roles.test.sh`, which already carry both files. The build's reuse
scout is `memory/builds/dWellOiledMachine/build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md`.

S7 extends `tools/runtime/conformance.py#check_toolchain`, its `declared` list and the floor
`tools/runtime/conformance.py#read_node_floor` already reads, and the two `36 AC9` arms of the runtime suite.

Recall terms used: `python tools/memory-recall/query.py "a suite leg the gate manifest runs as a bare script is let through by the gate guard" --terms "gate-guard row D6 checkSuiteLeg direct-check ceiling manifest parity selftests messages.json render-message role-ceiling toolchain_notes"`

It answered spec TOOL-aClearedLedger-3, which wrote row D6 and its parity arm, and spec TOOL-aClearedLedger-11,
which moved the row's match from the command's head to any word so a launcher hides nothing. A bare script takes
the head again, because its mention and its run spell the same words, which a direct-check word tells apart.

For S7: `python tools/memory-recall/query.py "the toolchain check refuses the runtime kit that declares the node floor as a table" --terms "check-toolchain toolchain node floor kit.toml descriptor fragment interpreter declared conformance toolchain_notes runtime"`

It answered spec TOOL-dWellOiledMachine-36, whose S8 wrote the check, and spec TOOL-dWellOiledMachine-28, which moved
the fragments.

S8 extends the parity arm of `tools/check-spec-tokens.test.sh` in place, with S2's rule for a leg at or under the bound.

For S8: `python tools/memory-recall/query.py "the spec lint's parity arm does not match bare fixture script legs of the gate manifest" --terms "check-spec-tokens check_bar parity arm PARITY_EXEMPT DIRECT_CHECK_BOUND derive_flag_suites selftests manifest bare fixture ceiling"`

It answered spec TOOL-aClearedLedger-5, which wrote the ceiling rule S8 widens, and the ask TOOL-aNimbleMend-18, the
same red over three playbook legs. The base arm is green over main's manifest at `4ee3c0113`, so that cause is gone.
