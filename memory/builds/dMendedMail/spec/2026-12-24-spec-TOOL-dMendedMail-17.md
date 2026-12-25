# TOOL-dMendedMail-17 — the placement leg's ceiling rises to 524 over a 206.1 second reading, and the suite takes the opt-in block that ceiling owes

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-1 · base 1142b3cb · streams tooling · order 7 · ratified 2026-12-24

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 |
| [2026-12-24-build-TOOL-dMendedMail-17-deviation-15.md](../build/2026-12-24-build-TOOL-dMendedMail-17-deviation-15.md) | deviation | — |
| [2026-12-24-build-TOOL-dMendedMail-17-widen-4.md](../build/2026-12-24-build-TOOL-dMendedMail-17-widen-4.md) | widen | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 |
| [2026-12-24-prompt-TOOL-dMendedMail-17-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedMail-17-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedMail-17-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedMail-17-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedMail-17-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedMail-17-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedMail-17-4-builder.md](../prompts/2026-12-24-prompt-TOOL-dMendedMail-17-4-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedMail-17-5-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedMail-17-5-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dMendedMail-17-6-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dMendedMail-17-6-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

The merge bar's hang bound on the leg `loop placement fixtures` is
200 seconds, PINNED at `tools/gate-legs.json@b3a57800dcba:5468`, under both readings
TOOL-dMendedMail-8 records, so an opted-in bar can kill a healthy run. The owner decided 524 on
2026-12-24. This unit sets it, records the 206.1 second reading that backs it, and adds the opt-in
block that every suite with a ceiling above 300 must carry.

## 2. Scope (IN)

- **S1** — The `ceiling` of `loop placement fixtures` goes from 200 to 524. The edit is made in the
  leg's `[[exempt_leg]]` row of `tools/govkit/registry.toml`, its one declaration, and
  `python tools/run-gates/leg_factory.py --write` renders it into `tools/gate-legs.json`. Observed
  by AC1.
- **S2** — The leg's row in `tools/run-gates/ceiling-evidence.txt` goes from 79.2 to 206.1, written
  by `derive-ceilings.py --write --observed` with the `--how` text of §4, never by hand. No other
  row of that file moves. Observed by AC2 and AC3.
- **S3** — `tools/loop/placement.py` carries a byte-identical copy of the `suite_grant_py` block of
  `tools/lib/suite_grant.py`, and its whole-suite branch calls `check_suite_grant` before the first
  case. A single plant stays callable with no grant. Observed by AC4, AC5 and AC6.

## 3. Non-goals (OUT)

- The leg's row in `tools/run-gates/selftest-budgets.txt`. TOOL-dMendedMail-8 set it to 524, and it
  is the held job's only input for this suite's bound. Its note still says the leg's ceiling is
  200s, PINNED at `tools/run-gates/selftest-budgets.txt@7de7640bc57f:88`, and the owner's to
  raise. That sentence goes stale here, and the re-price the note already owes rewrites it.
  Observed untouched by AC7.
- `.github/workflows/remote-ci.yml`, `tools/run-gates/ceiling-margin.txt`, and any other leg's
  ceiling or evidence row.
- Any plant, case, check or verb of the suite. S3 adds a launch guard and nothing a plant reads.
- An evidence row for the 349 second runner reading (§4).
- A whole run of the suite. It stays OWED to the owner's typed opt-in, as TOOL-dMendedMail-8 left it.
- A loop kit version bump. The lander mints versions, and the epoch check reports the kit as owed
  there.

### Edges

- **consumes-from** `TOOL-dMendedMail-8` — both readings, and the budget row this unit leaves alone.

## 4. Design

### What the ceiling bounds

Read in the code at base `1142b3cb`:

- **It bounds one attempt of the leg inside a merge bar that runs it.** `run-gates.sh` takes the
  leg's `ceiling` as `bound` and runs the argv under `timeout -k 5s "$bound"`
  (`tools/run-gates/run-gates.sh@081e984fab4b:4557` and `:4572`). SIGTERM comes at the ceiling and
  SIGKILL five seconds later. A leg whose ceiling fired is run once more, alone, under the same
  ceiling, and only a second timeout fails it. On a host with no runnable `timeout -k` the ceiling is
  inert (`:4562`).
- **A plain bar never reaches it.** The leg is `subject: kit` and `chunk: selftests`, so it is held
  unless `GATE_SELFTESTS` is set, or set to `changed` with the leg selected (`:3295` and `:3743`).
  A verdict-flow `run` row is the one other way in.
- **The daily held job does not read it.** `held-plan` takes the name, budget and argv from
  `run-selftests.sh --list` (`.github/workflows/remote-ci.yml@66d4b6a07059:206`) and derives the
  bound as the budget plus the margin (`:274`). The `held` job applies that number (`:371`). The
  budget comes from `selftest-budgets.txt`. The manifest supplies only the argv
  (`tools/run-gates/run-selftests.sh@3ee7b2fd0a2c:749`). So the held bound stays
  1048 seconds, DERIVED from the 524 budget row by that rule.

Both halves of the claim this unit was handed therefore hold. The two values of 524 are
separate facts that happen to be equal: one is a hang bound on the bar, the other a budget.

**The ceiling has a second reader class, which the claim did not name.** A `selftests` leg whose
ceiling is above `DIRECT_CHECK_BOUND`, 300 seconds PINNED at
`tools/check-spec-tokens.py@1b87dc329d51:713`, is a slow suite by declaration:

- `tools/check-slow-suites.py#derive_slow_set` puts its script in the slow set, and
  `tools/check-slow-suites.py#check_carriers` reds a slow script with no opt-in block.
- `tools/runtime/gate-guard.js#readSuiteLegs` and `tools/check-spec-tokens.py#derive_flag_suites`
  treat the bare whole-suite command as a suite. A command that names one plant is longer than the
  leg's argv, so it stays a direct check.

A probe of `derive_slow_set` over the manifest on 2026-12-24 returned
`tools/loop/placement.py` at 524 and nothing at 200. In `tools/loop/`, only `budget.py` carries the
block at base. S1 without S3 would therefore red `slow suites carry the opt-in block`, a leg every
bar runs. That is why S3 is here (§7, F1).

### The margin

`derive-ceilings.py --check` fails a leg when its ceiling is under its reading plus
`max(floor, fraction x reading)` (`tools/run-gates/derive-ceilings.py@b8c1709f0e59:704` and `:724`).
The floor is 120 and the fraction 1.0 (`tools/run-gates/ceiling-margin.txt@171003169672:26`).

| Reading | Headroom owed | Ceiling owed | 524 |
|---|---|---|---|
| 206.1, PINNED on node d 2026-12-23 | 206.1 | 412.2, DERIVED | clears it by 111.8 |

The check itself is a gate leg, so this spec applied its rule by arithmetic and did not run it. The
leg runs at the close.

### Why the 349 second reading is no evidence row

- It is not a reading of this leg. It was taken in the `held foreign-prefix parity` job, in that
  leg's pool of width 4, at prefix `scripts`, with 3 of 34 plants red.
- Evidence rows are keyed by leg and registered node, and the hosted runner is no registered node.

The consequence is stated so nobody finds it later. Over 349 the margin would owe 698, DERIVED,
which is more than the 524 the owner chose. An opted-in bar on a host as slow as that pool would
have 175 seconds of headroom, DERIVED, not the house margin. A real reading of the leg by a bar that
finishes enters the file as `runner` evidence, and `--check` then says whether 524 still holds.

### The evidence write

The reading is the sum of the 34 plants run one at a time, not one run of the suite, and the text
says so:

```
GOV_NODE=d python tools/run-gates/derive-ceilings.py --write \
  --observed 'loop placement fixtures=206.1' \
  --how 'direct CLI, the sum of its 34 plants each run alone, every plant held, base e0f261ed plus the TOOL-dMendedMail-8 fixes on a scratch copy, node d 2026-12-23, box load not measured, not a whole run of the suite, TOOL-dMendedMail-17'
```

**Run it in a fresh clone of the pass's tree, after S1, and copy the written file back.** `--write`
also folds in every admissible reading under the current git dir's `gate-run/`. In this build's
worktree on 2026-12-24 that would move or add 24 other node d rows, PINNED by a read-only probe of
`read_runs`. A fresh clone has no `gate-run/`. The rehearsal there printed `0 raised` and
`1 raised by --observed`, and its diff was this one row. The row's date column is the clone's HEAD
date, so the reading's own date is in the `--how` text.

### The opt-in block

The copy follows `tools/loop/budget.py`, the loop kit's one existing carrier. The block, both marker
lines included, goes directly above `tools/loop/placement.py#main`. The call goes in `main`'s
`--fixture` branch, after the `if args.plant:` return
(`tools/loop/placement.py@1f9ee891225a:1959`) and before the case list:

```python
        check_suite_grant(os.path.basename(sys.argv[0]), "the loop placement fixtures leg")
        os.environ.pop("CLAUDECODE", None)   # a child this suite starts is not asked again
```

The block returns at once when `CLAUDECODE` is unset, so the owner's shell and the CI jobs see no
change. Under an agent with no grant the whole suite prints the refusal and exits 77. The owner's
line that opens it is `slow suites: placement.py`, the file name and not the leg name.

### Copies of the ceiling

The registry row and its rendered manifest row are the only two. The map's generated pages carry the
leg's name and no ceiling, and no kit fixture copies the value. S3 adds a function to
`placement.py`, so `python tools/codebase-map/gen_map.py --write` adds one entry to the generated
symbol list. `tools/gate-legs.json` is a watched path of the kickoff manifest, so that file's
`last-audit` is re-stamped in the same commit.

### Alternatives rejected

- **Edit `tools/gate-legs.json` alone.** It is generated, so `gate-leg conformance` reds and the next
  render puts 200 back.
- **Write the evidence row in the build's worktree.** It would move other legs' rows, which is
  outside this unit.

### Files touched (estimate)

- `tools/govkit/registry.toml`
- `tools/gate-legs.json`, rendered
- `tools/run-gates/ceiling-evidence.txt`, written by its tool
- `tools/loop/placement.py`
- `memory/map/generated/symbols.json`, rendered
- `memory/guides/SESSION-KICKOFF.md`, the `last-audit` re-stamp

## 5. Acceptance criteria

- **AC1** — When
  `python -c "import json, sys, tomllib; a, b = sys.argv[1:]; print([r['ceiling'] for r in json.load(open(a, encoding='utf-8')) + tomllib.load(open(b, 'rb'))['exempt_leg'] if r['name'] == 'loop placement fixtures'])" tools/gate-legs.json tools/govkit/registry.toml`
  runs, it prints `[524, 524]`. `git diff --numstat 1142b3cb -- tools/gate-legs.json` prints one line
  added and one removed.
  Red when: only one of the two files moved, which prints `[524, 200]` or `[200, 524]`, or the
  render moved another leg.
- **AC2** — When `grep -P "^loop placement fixtures\t206\.1\t1\td\t" tools/run-gates/ceiling-evidence.txt`
  runs, it prints one row, whose last field is the `--how` text of §4.
  `git diff --numstat 1142b3cb -- tools/run-gates/ceiling-evidence.txt` prints one line added and one
  removed.
  Red when: the row still reads 79.2, or the write ran where `gate-run/` holds readings, so other
  rows moved and the count is higher.
  figure: PINNED — 206.1 seconds on node d on 2026-12-23, §4 of TOOL-dMendedMail-8's spec.
- **AC3** — When
  `python -c "import json, sys; e, g, j = [open(p, encoding='utf-8') for p in sys.argv[1:]]; n = 'loop placement fixtures'; m = max(float(l.split('\t')[1]) for l in e if l.startswith(n + '\t')); f, x = next(l.split('\t')[:2] for l in g if l[0].isdigit()); c = next(r['ceiling'] for r in json.load(j) if r['name'] == n); o = m + max(float(f), float(x) * m); print(round(o, 1), c, c >= o)" tools/run-gates/ceiling-evidence.txt tools/run-gates/ceiling-margin.txt tools/gate-legs.json`
  runs, it prints `412.2 524 True`.
  Red when: the evidence moved and the ceiling did not, which prints `412.2 200 False`.
  figure: DERIVED — from the three files the command reads.
- **AC4** — When
  `timeout 20 python -c "import os, sys; os.environ.update(CLAUDECODE='1', CLAUDE_CODE_SESSION_ID=''); sys.argv = sys.argv[1:]; sys.path.insert(0, os.path.dirname(sys.argv[0])); import placement; placement.main(['--fixture'])" tools/loop/placement.py`
  runs, it prints `skipped — placement.py · owner opt-in absent` and exits 77, and no case line
  prints.
  Red when: the call is missing, so the cases start and `timeout` ends them with exit 124.
  cost: under 1 second green, PINNED in the rehearsal on 2026-12-24, and 20 seconds red.
- **AC5** — When `CLAUDECODE=1 python tools/loop/placement.py --fixture --plant declare-held` runs, it
  prints a line that ends `· held` and exits 0.
  Red when: the call sits above the `args.plant` return, so a single plant is refused with exit 77.
  cost: 11 seconds, PINNED from one run on 2026-12-24.
- **AC6** — When
  `python -c "import sys; a, b = [t[t.index('# >>> suite_grant_py'):t.index('# <<< suite_grant_py')] for t in (open(p, encoding='utf-8', newline='').read() for p in sys.argv[1:])]; print(a == b)" tools/loop/placement.py tools/lib/suite_grant.py`
  runs, it prints `True`.
  Red when: the copy was edited, or its line endings differ. With no block at all it raises
  `ValueError`, as it does at base.
- **AC7** — When
  `git diff --stat 1142b3cb -- tools/run-gates/selftest-budgets.txt .github/workflows/remote-ci.yml tools/run-gates/ceiling-margin.txt`
  runs, it prints nothing, so the held job's bound for this suite has not moved.
  Red when: the pass edited the budget row, the held plan or the margin.

## 6. Gates

`gate-leg conformance` · `leg ceilings clear their evidenced maximum` · `slow suites carry the opt-in block` · `python resolver (behaviour + inline parity + idiom ban)` · `codebase-map coverage + freshness` · `kickoff-manifest ratchet` · `memory hygiene` · `lexicon naming predicates` · `loop placement fixtures` · `adopt instructions selftest` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `policy fixtures`

The legs from `adopt instructions selftest` on are named because a guard of theirs covers a file of
§4. Of the whole line, each leg the manifest holds, `loop placement fixtures` and the python resolver
among them, runs only on the owner's typed opt-in and is named OWED otherwise. AC6 observes the
block's parity without the resolver leg. There is no new arm. The slow-set and ceiling checks already
grade this leg by name, and AC4 and AC5 observe the call's place, which `check-slow-suites.py` says
it does not check.

## 7. Open questions

- **F1** — 524 is above the 300 second direct-check bound, so `slow suites carry the opt-in block`
  reds until `tools/loop/placement.py` carries the block. The task calls this a change of two values
  and puts the suite out of scope. Where does the block land?
  - (a) In this unit, as S3. The ceiling and what it owes land in one commit, and no plant changes.
  - (b) In a unit of its own. Every bar is red between the two landings, or the new unit must land
    first, where the block is itself a finding: `check_carriers` reds a carrier outside the slow set.
  - (c) Hold the ceiling at 300. It reverses the owner's 524, and it is under the 412.2 the margin
    owes over the new evidence.
  Recommendation: (a). Neither order of (b) keeps the bar green, and (c) fails the margin.
  RESOLVED (agent, 2026-12-24, delegated): (a), under `handoff.py owner-question --kind fork`, which
  printed `resolve`.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 8. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · §1, §3, §4 · folds `2026-12-24-build-TOOL-dMendedMail-17-deviation-15`, the
  pins on the ceiling's and the held bound's figures. No design, criterion or code moves.

## 9. Reuse audit

The seams extended are the leg's one declaration in `tools/govkit/registry.toml`, rendered by
`tools/run-gates/leg_factory.py`; the out-of-band route of `tools/run-gates/derive-ceilings.py`; and
the `suite_grant_py` block, copied as `tools/loop/budget.py` carries it. No reuse scout record of
dMendedMail names this unit. The readers of the ceiling were found by
`git grep -nE "ceiling" -- tools .github`, and the block's carriers by
`git grep -l "suite_grant_py" -- tools`.

Recall terms used: leg ceiling, hang bound, ceiling evidence, observed reading, margin floor
fraction, held self-test, GATE_SELFTESTS, held-plan, budget row, slow suite, DIRECT_CHECK_BOUND,
opt-in block, suite grant.
