# TOOL-dFurnishedOrders-37 — the second spec audit's 37 minors: readers that tell a missing input from an empty one, one bounded runner, the retired-key scan's shapes and conf, the card's map cell bounded and never re-derived, and criteria that read what they claim

**Status:** CLOSED · rev-9 · 2026-12-23 · node d · Tier-2 · base 8c395e3c · streams tooling · order 23 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-37-deviation-371.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-37-deviation-371.md) | deviation | — |
| [2026-10-27-build-TOOL-dFurnishedOrders-37-deviation-372.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-37-deviation-372.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-build-TOOL-dFurnishedOrders-37-deviation-373.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-37-deviation-373.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-37-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-37-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-37-deviation-853.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-37-deviation-853.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-37-deviation-854.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-37-deviation-854.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-37-deviation-855.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-37-deviation-855.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-37-red-fix-29.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-37-red-fix-29.md) | red-fix | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-37-widen-52.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-37-widen-52.md) | widen | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-37-widen-53.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-37-widen-53.md) | widen | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-37-widen-54.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-37-widen-54.md) | widen | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-58 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-37-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-37-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-37-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-37-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-37-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-37-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-37-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-37-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-37-fold.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-37-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-37-landed-minors.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-37-landed-minors.md) | research | — |
| [2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-1 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-26-review-TOOL-dFurnishedOrders-22-spec-audit-round1.md`)
confirmed 27 MEDIUM and 10 LOW findings. BUILD-METHOD M4 batches them into one unit, and §4 "Why one
unit" shows why they do not split into two disjoint write sets. Each report id is named once below
and closed by its own scope item. The report merged some ids into one item; each id still takes its
own scope item here.

| Report item | Report id | Severity | Lands on | Scope item |
|---|---|---|---|---|
| M1 | 4 | MEDIUM | unit 28 S2, AC1; unit 16 S2 | S1 |
| M2 | 5 | MEDIUM | unit 29 AC5 | S2 |
| M2 | 14 | MEDIUM | unit 29 AC5, S6 | S3 |
| M3 | 6 | MEDIUM | unit 30 AC3 | S4 |
| M4 | 11 | MEDIUM | unit 25 S2, AC2 | S5 |
| M4 | 34 | MEDIUM | unit 25 S2, AC2 | S6 |
| M5 | 12 | MEDIUM | unit 25 S4, AC4 | S7 |
| M5 | 36 | MEDIUM | unit 25 S4 | S8 |
| M6 | 18 | MEDIUM | unit 25 S4, F2 | S9 |
| M7 | 13 | MEDIUM | unit 26 S2, AC3 | S10 |
| M8 | 23 | MEDIUM | unit 24 S3, §4, AC2 | S11 |
| M9 | 20 | MEDIUM | unit 29 S24; unit 28 S3 | S12 |
| M10 | 21 | MEDIUM | unit 30 S6, §10 | S13 |
| M10 | 41 | MEDIUM | unit 30 S6, AC5 | S14 |
| M11 | 22 | MEDIUM | unit 30 S6, F2 | S15 |
| M11 | 40 | MEDIUM | unit 30 S6; unit 13 S6 | S16 |
| M12 | 26 | MEDIUM | units 29 and 30, §4 and Files touched | S17 |
| M13 | 27 | MEDIUM | unit 24 S1, S2; unit 19 S7, AC1 | S18 |
| M14 | 31 | MEDIUM | unit 26 S2; unit 28 S2 | S19 |
| M15 | 32 | MEDIUM | unit 27 S1, S3 | S20 |
| M16 | 28 | MEDIUM | unit 30 S6, S8; unit 13 AC1, AC2, S6 | S21 |
| M17 | 33 | MEDIUM | unit 27 AC2 | S22 |
| M18 | 35 | MEDIUM | unit 25 S1, §5 | S23 |
| M19 | 38 | MEDIUM | unit 29 S19, AC14 | S24 |
| M20 | 39 | MEDIUM | unit 29 S3, AC3 | S25 |
| M21 | 37 | MEDIUM | unit 29 S24, S23 | S26 |
| M22 | 43 | MEDIUM | unit 22 S2 | S27 |
| L1 | 7 | LOW | unit 28 AC3 | S28 |
| L2 | 8 | LOW | unit 25 S2; unit 4 AC9 | S29 |
| L3 | 9 | LOW | unit 30 §4 "S3's carriers" | S30 |
| L3 | 17 | LOW | unit 30 S7 | S31 |
| L4 | 15 | LOW | unit 29 S23 | S32 |
| L5 | 16 | LOW | unit 24 S4, F4 | S33 |
| L6 | 19 | LOW | unit 25 S4, F2 | S34 |
| L7 | 24 | LOW | unit 23 S2 | S35 |
| L8 | 29 | LOW | unit 30 §7 | S36 |
| L9 | 42 | LOW | unit 30 S3, AC2 | S37 |

## 2. Scope (IN)

Each item is read against `94198e3ffe`, the commit its parents landed at. "Held" means that commit
carries the item, so the pass owes its observation alone; "Left" names what is still to build.

- **S1** — id 4. A missing transcript is not an empty one. Held: `runlog.py turns` prints nothing on
  stdout and names the session on stderr, and `derive_attended` reads that as unread turns. Left: the
  verb exits 3 there, not 0 (§8 F6), its stderr words kept, and its docstring, its self-test and
  `tools/runlog/README.md` say so. Observed by AC1.
- **S2** — id 5. The sibling-kit load check scoped. Held: AC2's grep prints one line, the
  `import loop_lib` unit 29 F7 keeps. The pass owes its observation alone. Observed by AC2.
- **S3** — id 14. The self-kit path inserts left alone. Held: every other insert stands in a function
  unit 29 AC5 names. The pass owes its observation alone. Observed by AC2.
- **S4** — id 6. Unit 30 AC3's floor. Held: the absence assertions stand in both suites. The pass owes
  its observation alone. Observed by AC3.
- **S5** — id 11. Comments are no call site. Left, whole: before `scan_retired_args` of
  `tools/govkit/steps/retired_dispatch_args.py` matches a key, it skips each line whose first non-blank
  characters are `//`, `#`, `/*` or `*`, and reads no further on a line past a whitespace-preceded `//`
  or `#`. Observed by AC4.
- **S6** — id 34. The code shapes that pass no argument. Left, whole: a `case "<key>":` label, and a key
  whose value opens an object, such as the schema property `checklist: { type: 'string' }`, are no hit;
  a hand-out passes a scalar or a name. The step's "WHAT IT DOES NOT CHECK" gains the residue: an
  unrelated object key spelled as a key the step names, with a scalar value, in a file naming
  `unattended-unit.js`, still hits. Observed by AC4.
- **S7** — id 12. `MEMORY_ROOT` normalised and refused. Held: the step's `read_memory_root` strips a
  trailing `/`, and refuses a drive, a leading `/` (§8 F9) and a `..` segment at exit 1 before any scan.
  Left: a value that is blank or `.`, or that holds `\` or `:`, refuses the same way, naming the key and
  the value. Observed by AC5.
- **S8** — id 36. Where the reader loads from. Held: the step reads the conf through gov's own code, never
  the target's kits. Left: that code is S34's `parse_conf_assignment`, from the `govkit.py` the step
  already loads for `derive_call_sites`, and a load that fails is unit 35's refusal. Observed by AC5.
- **S9** — id 18. The driver's conf first. Left, whole, by the rule landed in
  `tools/loop/loop_lib.py#resolve_memory_root_source`: where the target's `.unattended.conf` is a file,
  the root is its `MEMORY_ROOT`, `memory` where it leaves the key unset; else `.memory-tree.conf`'s, else
  `memory`. Where `.memory-tree.conf` names another root than the one `.unattended.conf` gave, the step
  refuses at exit 1 naming both files. Observed by AC5.
- **S10** — id 13. An untimed record is counted. Held: `derive_attended` compares parsed times, and
  skips and counts a line whose time does not parse. Left: the verb never prints such a line, since
  `scan_owner_turns` skips a record with no readable time. The verb prints, after its events, one line
  `untimed <n>`, the `untimed` count of the main file's coverage, and `derive_attended` adds `<n>` to
  its count. Observed by AC1.
- **S11** — id 23. No evaluator nobody calls. Held: `SCHEMA_KEYWORDS` admits `anyOf`. Left:
  `check_return_schema` evaluates it as pass-if-any with one failure, the landed
  `anyOf — no branch admits the outcome` line; the reporting of the matching branch's own failures
  (unit 24 S3), which no shipped caller reaches, is taken out. `tools/roles/README.md`'s
  return-schema paragraph then names `check_return` as the source of a retry's field, and unit 24's
  ledger answers AC2 AMENDED, naming this item. Observed by AC7.
- **S12** — id 20. One runner. Left: `run_posture_reader`, inside `derive_attended`, runs both its reads
  through `run_slot_reader` in place of a `subprocess.run` of its own (§8 F7), each under its
  landed bound, since unit 29 F1 leaves each caller its own and unit 34 F1 keeps the posture's.
  Observed by AC8.
- **S13** — id 21. The map cell's bound. Held by unit 30 F7: `check_card_map` runs level 0 through
  `run_verb_bounded` under `CARD_LOAD_BOUND`, so no constant is minted. The pass owes its observation
  alone. Observed by AC9.
- **S14** — id 41. The bound observed. Held in the code, by no arm. Left: the arm. A renderer that sleeps
  past the bound leaves the append returning, the card holding `project-map — unavailable: gov_map.py
  exited 124`, or 137; one that backgrounds a sleeper holding stdout and exits 0 answers at its own exit.
  Observed by AC9.
- **S15** — id 22. One process decides. Left: `check_card_map` runs level 0 for every READY body, so a
  second run refuses a cell the scout's run composed. With a renderer resolved, it reads the body first:
  one cell whose head passes the landed grammar is accepted and nothing runs; any other cell is refused
  by the landed grammar line and nothing runs; only a body with no cell runs level 0, a failed run
  writing the `unavailable` cell and exit 0 refusing the body for its missing cell, both as landed. The
  refusal of a cell naming the unavailable state goes, with its suite case, its sentence in
  `help/orientation-card.md` and its words in the function's comment. Unit 30's ledger answers AC5
  AMENDED, naming this item. Observed by AC10.
- **S16** — id 40. The scout's instruction for a failed run. Left: the map-cell bullet of
  `tools/roles/agents/gov-orienter.agent.md` covers a missing renderer and not a failed one. It says too:
  where your own `gov_map.py` run fails or expires, compose no cell, and the append writes the
  `not-installed` or `unavailable` cell itself. Observed by AC10.
- **S17** — id 26. The kickoff manifest's re-stamp. Held for unit 30's edit, which that unit re-stamped in
  its own commit (`2026-12-23-build-TOOL-dFurnishedOrders-30-deviation-852`); unit 29 edited no watched
  path. Left: this unit's own edit of `skills/session-kickoff/manifest-check.sh`, S15's, which the
  pre-commit ratchet refuses unless the same commit re-stamps the `last-audit:` line of
  `memory/guides/SESSION-KICKOFF.md`, that file's claims on the checker read again. Observed by AC11.
- **S18** — id 27. The shared member's readers. Held: `handoff.py return-schema --part rows` reads
  `establishes` and `upstream` from `allOf[0]`, where unit 29 S13's `tasks` sits too. The pass owes its
  observation alone. Observed by AC7.
- **S19** — id 31. One classification of a `turns` line, in `derive_attended`. Held: `<utc> owner <via>`
  and `<utc> keepalive` are the grammar, one whose time does not parse is skipped and counted, and any
  other line makes the turns unread. Left: a last line `untimed <n>` is of the grammar and is no turn, so
  with no `since` the newest turn is the last line before it. The docstring says so. Observed by AC1.
- **S20** — id 32. A failed door has one outcome: the act is refused with the door's words, and nothing
  is decided (§8 F1). Held: `read_owner_question` returns 1 with those words in `OQ_VALUE` where the
  door exits non-zero or prints no answer in its closed set; `verb_dispatch`, `verb_park` and
  `render_park_clause` branch on that status and print them. Left, two silences. A door that exits
  non-zero printing nothing gives an empty cause: the helper says `handoff.py owner-question exited <rc>
  and printed nothing`. And `check_phase_gates` never prints the words: its check 82 refusal ends with
  them. Observed by AC12.
- **S21** — id 28. The respelled state's readers. Held: the kickoff script, its suite and
  `help/orientation-card.md` spell `not-installed`. Left: the sentence of `help/roles.md` that quotes
  `project-map — not installed:` takes the new spelling, and unit 13's ledger answers AC1 AMENDED, naming
  this item. Observed by AC10.
- **S22** — id 33. The no-bypass probe reads the kit, not one file. Held: every call of the door stands in
  `read_owner_question`. The pass owes its observation alone, by a probe over every `tools/unattended/*.sh`
  but `*.test.sh` that skips comment lines and takes a line holding `owner-question --kind`, or both
  `handoff.py` and `owner-question`. Unit 27's ledger answers AC2 AMENDED, naming this item. Observed by
  AC12.
- **S23** — id 35. The scan reads what it meets. Held: `derive_call_sites` lists paths with `-z`, bytes that
  are no UTF-8 decode with replacement, and a gitlink or an absent path is passed over. Left: it lists with
  `git ls-files -s -z` and skips mode `160000` by its mode; a file whose first 8 KiB holds a NUL is skipped
  as binary; and a tracked path absent from the work tree, or one whose read raises, which refuses the
  whole step today, is counted `<u> unreadable` on the scan line. Observed by AC6.
- **S24** — id 38. The answered-call leg's guard. Held: `answered-calls.js` takes `extractHandoffMarker`
  from `tools/hooks/scratch-guard.js`, which the `answered-calls self-test` row's guard names. The pass
  owes its observation alone. Observed by AC13.
- **S25** — id 39. The broken-index branch's population. Held: step 6b of `checkRouted` passes a payload
  with no `agent_type` and denies one that carries it. The pass owes its observation alone. Observed by
  AC14.
- **S26** — id 37. The class, not the list. Left: a `subprocess` call of the roles kit's Python moves into
  `run_slot_reader` wherever that function's pair answers its caller, the text on exit 0, else one line
  of why (§8 F8). §4 "Which calls move" names each that moves with its bound, and each that stays with
  its reason. A call that stays passes a `timeout` of its own, self-test code excepted. Held: an expired
  `map_diff.py --stale-records` run marks each record `stale=unchecked` and notes why. Observed by AC8.
- **S27** — id 43. One spelling of a subject key. Held: `check_role_subject` reads `reads` with its `?`
  taken off, so a `subject-reads` entry or group member carrying one is an `R3` defect naming it. Left:
  the arm. Observed by AC15.
- **S28** — id 7. A docs criterion that can fail. Left, whole: the paragraph of `help/roles.md` naming
  `derive_attended` gains the phrase `presence the run cannot read is away`, true unless the owner typed
  after the run started, and keeps the words unit 33 AC3 greps. Unit 28's ledger answers AC3 AMENDED,
  naming this item. Observed by AC16.
- **S29** — id 8. Unit 4 AC9's fixture. Left: no arm of `tools/govkit/selftest.py` plants an adopter's
  script passing `prebuild`. `check_retired_args_step` gains one, `prebuild: 'x'` beside
  `unattended-unit.js`. Observed by AC4.
- **S30** — id 9. The cold carriers. Held by unit 30 S3. The pass owes its observation alone. Observed by
  AC18.
- **S31** — id 17. Unit 30 S7's annotation `awk` is the one in `add_card_body`. Held. NOT OBSERVED: unit 30
  AC6 observes that `awk`.
- **S32** — id 15. Both `FACT_RE` copies widened. Held by unit 29 S23. The pass owes its observation
  alone. Observed by AC17.
- **S33** — id 16. Unit 24 S4's checkers are today's, `check_return` and `check_refusal_arm`. Held. The
  pass owes its observation alone. Observed by AC7.
- **S34** — id 19. govkit's own conf reader. Left, whole: the step's `read_memory_root` loads
  `tree_lib.py` for its `parse_conf`. It reads each conf line with
  `tools/govkit/govkit.py#parse_conf_assignment`, the last assignment winning, and the module name
  `gov_tree_lib` goes. Observed by AC5.
- **S35** — id 24. The index's one loader validates the new key. Left, whole: `loadRoleIndex` of
  `tools/hooks/scratch-guard.js` answers `broken` where a role's `subject-reads` is present and no list of
  strings, as it does for `gates`. An absent key still reads as no subject slot, and unit 23's ledger
  answers its S2 reading AMENDED, naming this item. Observed by AC14.
- **S36** — id 29. Unit 30's two unguarded legs named. Held on §7's leg line. NOT OBSERVED: the bar runs
  every leg once at the close.
- **S37** — id 42. The log line observed. Held by unit 30 S3's suite rows. The pass owes its observation
  alone. Observed by AC18.

## 3. Non-goals (OUT)

- Rewording the spec text of a built unit. Where its criterion cannot hold as written, that unit's
  ledger answers it AMENDED, naming the item.
- The HIGH findings of the same report: `TOOL-dFurnishedOrders-31` to `-36`.
- The report's left-shift gates, which no clause of this build names.
- Raising the card's or a Skill's size row: no item grows either beyond its row.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-22` — R3's `subject-reads` entry check, which S27 observes over a `?` (id 43)
- **consumes-from** `TOOL-dFurnishedOrders-23` — the absent-or-malformed reading of `subject-reads`, which S35 moves into `loadRoleIndex` (id 24)
- **consumes-from** `TOOL-dFurnishedOrders-24` — the `anyOf` evaluator, the shared `allOf` member and the checkers S11, S18 and S33 settle (ids 23, 27, 16)
- **consumes-from** `TOOL-dFurnishedOrders-25` — the retired-key step, which S5 to S9, S23, S29 and S34 settle (ids 11, 34, 12, 36, 18, 35, 8, 19)
- **consumes-from** `TOOL-dFurnishedOrders-26` — the unparsed count, which S10 feeds from the `turns` verb (id 13)
- **consumes-from** `TOOL-dFurnishedOrders-27` — `read_owner_question` and its no-bypass criterion, which S20 and S22 settle (ids 32, 33)
- **consumes-from** `TOOL-dFurnishedOrders-28` — the turn half of the posture read and its docs criterion, which S1, S12, S19 and S28 settle (ids 4, 20, 31, 7)
- **consumes-from** `TOOL-dFurnishedOrders-29` — `run_slot_reader`, the load check and the guards, which S2, S3, S12, S24 to S26 and S32 settle (ids 5, 14, 20, 38, 39, 37, 15)
- **consumes-from** `TOOL-dFurnishedOrders-30` — the card's map cell, the cold carriers and the re-stamp, which S4, S13 to S17, S21, S30, S31, S36 and S37 settle (ids 6, 21, 41, 22, 40, 26, 28, 9, 17, 29, 42)
- **consumes-from** `TOOL-dFurnishedOrders-32` — the `subject-reads` group, whose members S27 observes over a `?` (id 43)
- **consumes-from** `TOOL-dFurnishedOrders-34` — the posture read, whose causes and bound S12 keeps (id 20)
- **consumes-from** `TOOL-dFurnishedOrders-35` — the step's by-path load of `govkit.py`, through which S8 and S34 read the conf (ids 36, 19)
- **hands-off** `TOOL-dFurnishedOrders-38` — AC3's adopt-unattended arm and S4's amended answer for unit 30, which unit 38 S3 grades on content (id 29 of the third audit)
- **hands-off** `TOOL-dFurnishedOrders-39` — S12's one runner and AC8's stub readers, which unit 39 S3 bounds against a descendant holding stdout (id 27 of the third audit)
- **hands-off** `TOOL-dFurnishedOrders-41` — S23's population read and its unreadable count, which unit 41 S12 gives a link rule and a read cap (id 31 of the third audit)
- **hands-off** `TOOL-dFurnishedOrders-42` — AC2, AC3, AC7, AC8, AC9, AC11, AC12, AC14 and AC17, S1, S10, S17, S22 and S25, which unit 42 S1 to S8, S11 and S15 to S18 settle (ids 1, 2, 23, 16, 3, 22, 4, 5, 7, 13, 21, 26, 30 of the third audit)
- **hands-off** `TOOL-dFurnishedOrders-46` — AC8's first arm and S17's re-stamp, which unit 46 S2 and S1 settle (ids 3, 2 of the fourth audit)

## 4. Design

### Why one unit

M6 admits two batch units only when their write sets are disjoint by all three of its clauses. Its
second fails here. S16 writes the roles kit's `gov-orienter.agent.md` and S21 and S28 write
`help/roles.md`, while AC10 reads both files beside the kickoff kit's `manifest-check.sh`, which S15
writes. So the minors build as one unit.

### The `turns` read after S1, S10 and S19

```
runlog.py turns --session <sid> [--transcripts <dir>]
  no transcript                 -> exit 3, nothing on stdout, the landed stderr line naming the session
  transcript                    -> "<utc> owner <via>" | "<utc> keepalive" lines, then "untimed <n>", exit 0
derive_attended(root, session, build, since, transcripts)
  exit 3                        -> turns unread: runlog.py: <that stderr line>
  last line "untimed <n>"       -> no turn; n joins the unparsed count
  grammar line, <utc> unparsed  -> skipped, counted
  any other line                -> turns unread: runlog.py turns printed a line outside its grammar
  since given                   -> the source ends " (<count> unparsed)" where the count is above 0
```

`scan_owner_turns` of `tools/runlog/extract.py` returns its events and the `untimed` count together, and
`cmd_turns` prints that count.

### The posture read

`run_slot_reader` gains two keywords, each off by default, so no landed caller moves. `env` is a mapping
added to the child's environment: the attendance verb reads the asking session from
`CLAUDE_CODE_SESSION_ID`. `answers` makes an exit 0 with nothing on stdout and a line on stderr a failed
run whose why is that line. A run that does not start reads `<script> did not run: <the error>` for every
caller. `run_posture_reader` puts `<script>: ` before a why that does not already open with the script's
name. The runner reads stderr alone for a failed run, so where its why is only `<script> exited <n>` and
stdout holds a line, `run_posture_reader` names the last such line as the cause. Every cause of unit 34 §4
so keeps its words but one: a run that exits non-zero and prints nothing on either stream reads the
runner's `<script> exited <n>`.

### Which calls move

| Moves to `run_slot_reader` | Bound |
|---|---|
| `roles_lib.py`: `run_posture_reader` | `ATTENDANCE_BOUND`, `TURNS_BOUND`, as landed |
| `roles_lib.py`: `read_policy_setting`, `check_return_value`, `check_return`, `read_answered_calls`, `read_head_text` | `CODE_BOUND_S`; unbounded today |
| `roles_lib.py`: `read_slice_rows` | its own, as landed |
| `handoff.py`: `read_git_stdout`, `resolve_kickoff_checker`, `run_return_check`, `main` | `CODE_BOUND_S`; unbounded today |
| `handoff.py`: `resolve_card_path`, `read_reuse_slot`, `read_stale_records`, `render_handoff` | `CHECKER_BOUND_S`, as landed |
| `handoff.py`: `read_item_declaration`, `run_memory_tool`, its stdin passed on | `DECLARATION_BOUND_S`, as landed |
| `handoff.py`: `derive_shape_digest`; `check_roles.py`: `check_roles` | its own, as landed |
| `check_roles.py`: `check_tracked_path`, `write_legacy_rows`, `main`; `render_agents.py`: `derive_tool_root` | `CODE_BOUND_S`; unbounded today |

| Stays | Why the pair does not answer it |
|---|---|
| `check_load_set`, `check_memory_reads`, `run_runlog_verb` | it reads which non-zero exit came back, or stderr beside stdout |
| `run_breaker_draw`, `write_intake_message` | an act and no read: it relays the output, and an expiry may have landed |
| `read_base_source` | it reads a blob's bytes; it gains a `timeout` of `CODE_BOUND_S`, an expiry its `ValueError` |
| `scan_bash` | an inlined canonical block, byte-identical to its source |
| `check_return_arm`, `check_no_spawn_arm`, `check_framing_arm`, `check_frame_arm`, `run_role_act_fixture` | self-test code over scratch repositories |

`read_git_stdout` still raises `CalledProcessError`, which its callers catch. Each moved git read drops the
inherited `GIT_` variables, so it answers for the folder it is run in. A caller that printed the first
line of a refusal prints the last, the runner's rule.

### The `MEMORY_ROOT` read after S7 to S9 and S34

```
each conf that is a file            -> parse_conf_assignment per line, last wins -> its MEMORY_ROOT or none
.unattended.conf is a file          -> its value, else "memory"; .memory-tree.conf naming another -> exit 1, both files
else .memory-tree.conf's value, else "memory"
a trailing "/"                      -> stripped
blank | "." | leading "/" | holds "\" or ":" | a ".." segment  -> exit 1 naming MEMORY_ROOT and the value
```

### Inventory

Minted: the stdout line `untimed <n>` and exit 3 of `runlog.py turns`; the keywords `env` and `answers`
of `run_slot_reader`; the cause `handoff.py owner-question exited <rc> and printed nothing`; the count
`<u> unreadable`. No function and no bound constant.

### Migration

None: no stored data changes shape.

### Rollout

Live at landing. The pass leaves each kit's version line as it found it, and the lander mints every
move.

### Files touched (estimate)

- `tools/runlog/runlog.py`
- `tools/runlog/extract.py`
- `tools/runlog/selftest.py`
- `tools/runlog/README.md`
- `tools/roles/roles_lib.py`
- `tools/roles/handoff.py`
- `tools/roles/check_roles.py`
- `tools/roles/render_agents.py`
- `tools/roles/agents/gov-orienter.agent.md`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/answered-calls.test.sh` (`answered-calls.js` loads the index through `loadRoleIndex`, so after
  S35 its cases of a string or a mixed `subject-reads` expect the recorded hook failure of a broken index;
  the case with no such key still expects the refusal)
- `tools/roles/README.md`
- `tools/hooks/scratch-guard.js`
- `tools/hooks/scratch-guard.test.sh`
- `tools/govkit/steps/retired_dispatch_args.py`
- `tools/govkit/selftest.py`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `memory/guides/SESSION-KICKOFF.md`
- `help/roles.md`
- `help/orientation-card.md`
- `.claude/agents/` and `.claude/roles.json` (renders, by `render_agents.py --write`)

## 5. Production-readiness checklist

- security — S7 refuses a records root that leaves the target; S20 decides nothing for the owner on a
  failed door; S25 and S35 deny role agents on an index that does not read.
- perf / scale — S26 bounds every unbounded roles read; S15 removes a second renderer run.
- error / empty / loading states — S1, S20, S23 and S35 each turn a failure into a named state.
- observability — S1's exit and the counts of S10 and S23 name the cause.
- risks — S26: a git slower than its bound now fails where it was waited for.
- testing — AC1 to AC18 by probes, fixtures and greps a pass builds; the arms of §7 at the close.
- migration — none.
- user docs — `help/roles.md` by S21 and S28; `help/orientation-card.md` by S15.

## 6. Acceptance criteria

A criterion whose items all read held in §2 holds at `94198e3ffe`.

- **AC1** — When `python tools/runlog/runlog.py turns --session <sid> --transcripts <dir>` runs over a
  scratch root holding no transcript for `<sid>`, it exits 3 naming the session on stderr; over one
  whose main file holds a record that would yield an owner event and carries an unparseable
  `timestamp`, it prints `untimed 1` last; and `python -c` calling
  `roles_lib.derive_attended(root, session=<sid>, since=T1, transcripts=<dir>)`, under a posture that does
  not add `ask-live`, answers `False` with a source naming `no transcript` for the first, and `True` with a
  source ending `(1 unparsed)` for the second with a valid owner turn after T1 beside that record, and
  for a stub verb printing an owner line whose `<utc>` does not parse beside a valid one.
  Red when: a missing transcript reads as an empty one, or an untimed owner turn goes uncounted.
  fixture: scratch transcripts roots under `%TEMP%`, so no live session is read.
- **AC2** — When `git grep -n -E "^\s*(import|from) (extract|gov_tag|loop_lib|runlog_lib|legacy_ledger|backlog)\b|spec_from_file_location|load_kit_module|import_module" -- 'tools/roles/*.py'`
  runs it prints the one line of `load_loop_lib`, and over a scratch copy whose `handoff.py` gains
  `importlib.util.spec_from_file_location("gov_runlog_extract", p)` it prints that line too; and
  `git grep -n -W "sys.path.insert" -- 'tools/roles/*.py'` shows each insert of a path but `str(KIT_DIR)`
  inside one of the seven functions unit 29 AC5 names.
  Red when: a by-file load or another sibling import lands, or a faithful build must delete a self-kit
  insert to pass.
- **AC3** — When `git grep -n "for-diff HEAD~1" -- tools/unattended/adopt-unattended.test.sh` runs it
  prints at least 3 lines, each an absence assertion; and
  `git grep -n "hands out no bug-class command" -- tools/workflows/unattended-build.test.sh` prints at
  least 1 line, a `hasnt_` one.
  Red when: the arms are deleted and the probe passes on nothing.
- **AC4** — When `python retired_dispatch_args.py witness <target> checklist` runs over a scratch
  target whose `run.js` under `scripts` names `unattended-unit.js` and holds, one at a time,
  `// checklist: retired`, ` * @param checklist: the list`, `case "checklist":` and
  `checklist: { type: 'string' }`, each exits 0, as does `witness <target> prebuild` over `# prebuild: x`;
  holding `checklist: 'x'` it exits 1 naming the file; and `witness <target> prebuild` over the script
  `grep -n "prebuild: 'x'" tools/govkit/selftest.py` shows planted exits 1.
  Red when: a comment or a schema property stops `up`, or a live hand-out is missed.
- **AC5** — When the AC4 target's `.memory-tree.conf` sets `MEMORY_ROOT=memory/`, `witness` excludes
  its records; set blank, `.`, `/memory` or `..\x`, it exits 1 naming `MEMORY_ROOT` and scans nothing;
  with `.unattended.conf` setting `MEMORY_ROOT=records` and `.memory-tree.conf` setting `memory`, it exits
  1 naming both files; with `.unattended.conf` alone setting `MEMORY_ROOT=records` and no memory-tree kit
  in the target, it excludes `records/`; and `grep -c "tree_lib"` over the step prints 0.
  Red when: a blank root scans every record, or the driver's root is ignored.
- **AC6** — When the AC4 target also tracks a file of invalid UTF-8, a binary holding a NUL, a path
  named with a non-ASCII character, a gitlink and a path deleted from the work tree after its commit,
  `witness` exits with no traceback and its scan line counts `1 unreadable`.
  Red when: one file the scan cannot read ends the walk, or goes unsaid.
- **AC7** — When `python -c` calls `roles_lib.check_return_schema` with the schema
  `render_return_schema("gov-builder", [])` renders on a refused return missing `remedy`, it yields
  exactly one failure, naming `anyOf`; when it calls `roles_lib.check_return` on the same return, a defect
  names `remedy`; when `python tools/roles/handoff.py return-schema --role gov-builder --part rows
  --upstream <file>` runs over a rows file handing `d#s1`, it prints one line whose properties are exactly
  `establishes` and `upstream`; and `grep -n "def check_return\|def check_refusal_arm"
  tools/roles/roles_lib.py` prints both checkers.
  Red when: a branch evaluator no caller reaches is certified, or the rows line reads the old top level.
- **AC8** — When `python -c` walks `tools/roles/*.py` with `ast` and prints each call of `subprocess` with
  its outermost function and whether it passes `timeout`, the functions are `run_slot_reader` and those of
  the "Stays" table of §4 "Which calls move", and only that table's self-test row lacks a `timeout`; with a
  stub `map_diff.py` that sleeps and `handoff.CHECKER_BOUND_S` set to 1, `handoff.render_handoff` marks each
  claimed `record:` fact line but the card's ` stale=unchecked` and notes `map_diff.py passed its 1 s bound`;
  with `roles_lib.TURNS_BOUND` set to 1 and a stub `runlog.py` that sleeps, `derive_attended` names
  `runlog.py passed its 1 s bound`; and unit 34 AC1's stubs name the causes they name there.
  Red when: a roles read runs unbounded, a second runner is left, or a posture cause loses its words.
- **AC9** — When the card append runs with `CARD_LOAD_BOUND=2` over a READY body with no cell and a stub
  `gov_map.py` that sleeps a minute, it returns before the stub would wake and the stored card holds
  `project-map — unavailable: gov_map.py exited 124`, or 137; with one that backgrounds such a sleeper
  holding stdout and exits 0, it returns before the sleeper wakes, refusing the body for its missing cell.
  Red when: a hung renderer hangs a READY append.
  fixture: a scratch card dir and stub renderers under `%TEMP%`.
- **AC10** — When the append receives a READY body carrying one cell whose head passes the landed
  grammar, with a stub `gov_map.py` that exits 1 and appends one line per call to a counter file, it
  exits 0, the stored card keeps the cell, and the counter file stays empty; with no cell in the body the
  counter gains one line and the card holds the `unavailable` cell; `grep -n "unavailable"
  tools/roles/agents/gov-orienter.agent.md` prints a line; and `git grep -n "project-map — not
  installed" -- skills/session-kickoff/ tools/roles/agents/gov-orienter.agent.md help/roles.md` prints
  nothing.
  Red when: a second run refuses a cell the scout composed, or a reader keeps the old spelling.
- **AC11** — When `git merge-base --is-ancestor <W> <S>` runs after the pass commit, `<W>` the last commit
  touching `tools/gate-legs.json` or `skills/session-kickoff/manifest-check.sh` and `<S>` the one
  `git log -1 --format=%H -G "^last-audit: " -- memory/guides/SESSION-KICKOFF.md` prints, it exits 0.
  Red when: a watched edit lands with no re-stamp and the ratchet reds on the bar.
- **AC12** — When `bash tools/unattended/unattended.sh --dispatch <slug> --pass <unit> --writes <path>`
  runs in the unit 27 AC1 fixture with the stub `handoff.py` replaced by one that exits 2 printing
  nothing, it refuses with check 49 naming `handoff.py owner-question exited 2 and printed nothing`;
  `--phase` past the gated exit refuses with check 82 naming the same words; neither writes a decision
  row; and S22's `awk` probe prints no line outside `read_owner_question`'s body, while a call planted in
  `tools/unattended/lib-unattended.sh` makes it print that line.
  Red when: a failed door is silent on one path, or a sibling file bypasses the helper.
  fixture: unit 27 AC1's scratch clone under `%TEMP%`.
- **AC13** — When `python -c` reads the rendered `tools/gate-legs.json` and the `require(` and spawn
  lines of the roles kit's `answered-calls.js`, every repository file it requires or spawns, and
  `tools/hooks/scratch-guard.js`, which defines `extractHandoffMarker`, falls under a guard of the
  `answered-calls self-test` row; and `python tools/run-gates/leg_factory.py --check` exits 0.
  Red when: an edit to `extractHandoffMarker` skips the leg, or the guard is edited into the manifest
  beside its declaration.
- **AC14** — When `node scratch-guard.js` reads a `Write` payload for a note under `memory/`, no spec, with
  `.claude/roles.json` invalid, it exits 2 naming the broken index and `render_agents.py --write` when the
  payload carries `agent_type` `gov-tester`, and exits 0 when it carries none, which holds at
  `94198e3ffe`; and `node -e` calling `loadRoleIndex` on an index whose `gov-skeptic` entry holds
  `"subject-reads": "input:diff"` answers state `broken` naming `subject-reads`, and on one with no such
  key answers a loaded index.
  Red when: a broken index blocks the main loop's note, or a malformed key passes unreported.
- **AC15** — When `python tools/roles/check_roles.py` runs over a scratch copy of the kit in which
  `gov-skeptic.agent.md` carries `subject-reads: input:diff?`, and again `input:diff?|input:spec`, it
  exits 1 with an `R3` defect naming `input:diff?`.
  Red when: the index can hold a key no heading equals.
  fixture: a scratch copy of `tools/roles/` under `%TEMP%`, built by the pass.
- **AC16** — When `grep -n "presence the run cannot read is away"` runs over `help/roles.md`, it prints
  a line.
  Red when: the docs criterion passes on a line the parent build wrote.
  figure: the grep prints nothing at `94198e3ffe` (PINNED 2026-12-23), so it cannot pass before S28.
- **AC17** — When `python -c` matches `roles_lib.FACT_RE` and `node -e` matches the `FACT_RE` of
  `tools/roles/spawn-guard.js` against one fact line ending ` stale=unchecked`, both match.
  Red when: the spawn guard refuses a render's unchecked fact line.
- **AC18** — When `tier2-review.template.js` is rendered with `VERIFIER_CONTEXT` `cold` and run in a
  `vm` context over a stub `agent` recording every prompt and a stub `log` recording every line, with
  neither `specs` nor `context` passed, no recorded prompt or log line contains
  `the range's commit messages`.
  Red when: the clause of the `intentAbsent` warning is restored under `cold`.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `roles adopter self-test` · `scratch-guard self-test` · `spawn-guard self-test` · `format-guard self-test` · `hook destinations self-test` · `runlog selftest` · `pre-push run-log line` · `run-gates canary` · `run-gates gov canary` · `run-gates run-log line` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `govkit selfcheck` · `recall floor` · `recall floor arms` · `unattended kit gate` · `manifest-check self-test` · `kickoff-manifest ratchet` · `tier2-review self-test` · `unattended-build self-test` · `verifier fan-out self-test` · `review-join self-test` · `review-protocol parity (kit vs dogfood)` · `workflow script syntax` · `check-wiring self-test` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `adopt instructions selftest` · `answered-calls self-test`

New arm: tools/runlog/selftest.py · covers AC1 · a session with no transcript and one with an untimed owner record, staged by exiting 0 for the first and printing no `untimed` line · none
New arm: tools/roles/adopt-roles.test.sh · covers AC1 AC7 AC8 AC15 · an untimed count in the source, a refused return, sleeping map and turn readers, the walk of the kit's calls and a `?` subject entry, staged by restoring `run_posture_reader`'s own run · none
New arm: tools/govkit/selftest.py · covers AC4 AC5 AC6 · comment and schema shapes, the conf matrix and unreadable files, staged by matching the key regex over raw text · none
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC9 AC10 · sleeping and stdout-holding stub renderers and a body carrying a valid cell over a failing one, staged by running level 0 for every READY body · none
New arm: tools/hooks/scratch-guard.test.sh · covers AC14 · an index whose `subject-reads` is a string, staged by dropping the check · none
New arm: tools/unattended/unattended.test.sh · covers AC12 · a silent failing stub door behind the dispatch and the phase, and a planted sibling call, staged by dropping the door's words from check 82; the suite stays WAIVED at landing by the build README's rule, its arm owed with PLAY-dClosedLoop-18 · none

## 8. Open questions

- **F1 — What does a failed owner door answer?** Options: (a) away with the cause, picked 2026-10-26; (b)
  the act refused with the door's words, as landed. (a) undoes unit 33 F5, under which each caller
  refuses its act so nothing is decided for the owner. RESOLVED (agent, 2026-12-23, delegated): (b), rung
  3, deny by default. options: (b) > (a) · pick: (b) · admitted-by: principle.p18. widens: none ·
  relaxes: none
- **F2 — Where does the `MEMORY_ROOT` rule come from?** RESOLVED (agent, 2026-10-26, delegated):
  TOOL-dDeclaredLoop-72's, over `.memory-tree.conf` alone, rung 3, ids 18 and 19. widens: none · relaxes:
  none
- **F3 — How many units do the minors take?** RESOLVED (agent, 2026-10-26, delegated): one, rung 1,
  BUILD-METHOD M4, for §4's reason. widens: none · relaxes: none
- **F4 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent, 2026-10-26,
  delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3. widens: none · relaxes: none
- **F5 — How does this unit meet the units it lands on?** RESOLVED (agent, 2026-10-26, delegated): it
  re-grounds on each and records what a landed unit closed, rung 1, as §2 does. widens: none · relaxes:
  none
- **F6 — How does `turns` say a session has no transcript (S1)?** Options: (a) exit 3 beside the landed
  stderr line; (b) exit 0 with that line alone, as landed. Under (b) each caller must know that an empty
  stdout beside a stderr line is no answer, and unit 42 S5 keeps the exit 3. RESOLVED (agent, 2026-12-23,
  delegated): (a), rung 3, the fewest follow-ups left open. options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18. widens: none · relaxes: none
- **F7 — How does the posture read reach the one runner (S12)?** Options: (a) `run_slot_reader` gains the
  two keywords of §4; (b) the posture keeps its own bounded run; (c) it moves and drops what the pair does
  not carry. (b) leaves the second runner id 20 names; (c) loses the asking session and a cause unit 34 AC1
  reads (veto 1). RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the survivor. options: (a) > (b) >
  (c) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none
- **F8 — Which subprocess calls move into `run_slot_reader` (S26)?** Options: (a) each its pair answers,
  the rest bounded in place; (b) every call; (c) only those with no bound. (b) folds away an exit, a
  byte or a relayed output its caller reads; (c) leaves copies of one run shape. RESOLVED (agent,
  2026-12-23, delegated): (a), rung 3, the survivor that closes the class. options: (a) > (c) > (b) ·
  pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none
- **F9 — Is a leading `/` of `MEMORY_ROOT` stripped or refused (S7)?** Options: (a) refused, as landed; (b)
  stripped, as `resolve_memory_root` of the run-log kit does. (b) reads an absolute path as a folder of the
  target and reds a landed case of unit 25's arm. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3,
  deny by default. options: (a) > (b) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes:
  none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, the spec audit of the round-1 promotions' 27 MEDIUM and 10 LOW
  findings batched.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet(s) mirroring TOOL-dFurnishedOrders-38, TOOL-dFurnishedOrders-39, TOOL-dFurnishedOrders-41, TOOL-dFurnishedOrders-42, promoted from the spec audit of the round-2 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-31-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-46, promoted from the spec audit of the round-3 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-38-spec-audit-round1.md`); nothing else moved.
- rev-4 · 2026-10-28 · §2 S2, S24; §3 Edges; §4 Files touched; §6 AC2, AC13; §7 · re-grounded on the
  parents at `1a61f21a2` by the cross-check record
  `memory/builds/dFurnishedOrders/build/2026-10-28-build-TOOL-dFurnishedOrders-1-parents-crosscheck.md`,
  rows 113 and 114.
- rev-5 · 2026-12-03 · §2 S32, S33 · §4 Files touched · §6 AC7, AC17 · §7 · S33 re-grounded on the built `check_return` and `check_refusal_arm` with its absent-parent branch removed and AC7 probing those names, S32 and AC17 name the `FACT_RE` copy in `tools/roles/spawn-guard.js`, and on the leg line `agent-cap self-test`, no name in `tools/gate-legs.json`, is replaced by `spawn-guard self-test` and `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` added, a leg whose guard a Files touched path trips, by the brief 2026-12-03-prompt-TOOL-dFurnishedOrders-15-reground-brief and the record 2026-12-03-build-TOOL-dFurnishedOrders-1-asbuilt-crosscheck, rows 51, 52.
- rev-6 · 2026-12-22 · §7 · the leg line gains `adopt instructions selftest`, whose guard the Files touched path `tools/govkit/registry.toml` trips; nothing else moved, by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-1-leg-lines.
- rev-7 · 2026-12-22 · §7 · the leg line gains `answered-calls self-test`, whose guard the Files touched path `tools/roles/spawn-guard.js` trips; the paragraph below it drops its claim that the leg is not in the manifest; nothing else moved, by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-23-leg-line.
- rev-8 · 2026-12-23 · §2 to §8, §10 · re-grounded on the parents at `94198e3ffe`: each item reads held or left; F1 yields to unit 33 F5, S13 to unit 30 F7, S12 to unit 29 F1 and unit 34 F1; F6 to F9 are new; `measure-legs selftest`, which no touched path trips, leaves the leg line; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-37-landed-minors.
- rev-9 · 2026-12-23 · §4 The `turns` read, The posture read and Files touched · folds the deviation records of the built unit, read at `2ec6aa2793`: `2026-12-23-build-TOOL-dFurnishedOrders-37-deviation-853`, `2026-12-23-build-TOOL-dFurnishedOrders-37-deviation-854` and `2026-12-23-build-TOOL-dFurnishedOrders-37-deviation-855`; nothing else moved, by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-37-fold.

## 10. Reuse audit

The seams extended: `cmd_turns` of `tools/runlog/runlog.py` and the `untimed` count of
`tools/runlog/extract.py#extract_session` for S1 and S10; `run_slot_reader` of `tools/roles/roles_lib.py`
for S12 and S26; `parse_conf_assignment` of `tools/govkit/govkit.py`, under the rule of
`tools/loop/loop_lib.py#resolve_memory_root_source`, for S7 to S9 and S34; `check_card_map` and
`run_verb_bounded` of `skills/session-kickoff/manifest-check.sh` for S13 to S15; `read_owner_question` of
`tools/unattended/unattended.sh` for S20; and `tools/hooks/scratch-guard.js#loadRoleIndex` for S35.
`python tools/codebase-map/reuse_lookup.py "read the attendance posture and fail when the loop kit is
absent"` ranked `read`, `read_text`, `fail` and `absent`, so no existing seam fits beyond the ones named.
The recall probe returned the report's items and TOOL-dSafePassage-8, neither disagreeing
with source.

Recall terms used: `python tools/memory-recall/query.py "which minor findings of the second
dFurnishedOrders spec audit land where" --terms "minors batch turns untimed MEMORY_ROOT
parse_conf_assignment run_slot_reader CARD_LOAD_BOUND read_owner_question subject-reads loadRoleIndex"`
