# TOOL-dWellOiledMachine-1000 — the session period: `derive_period` gains `every-session`, and a cadence row admits it or a `period-key`

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base ce47cf6a0 · streams tooling · order 94 · advances TOOL-dWellOiledMachine-62 · closes TOOL-dTendedCadence-29
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1000-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1000-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1000-deviation-1637.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1000-deviation-1637.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1000-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1000-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

A cadence row runs `daily` or `weekly` only, and its period is a literal. Two policy keys,
`maintain.cadence` and `kits.watch-cadence`, also admit `every-session`
(`tools/policy/catalogue.toml@c4abddb4ae06:1270`), which no row can run. This unit adds the period
that names a session, and lets a row read its period from a policy key.

It builds two items the owner-approved ask fold wrote into specs that were already CLOSED here:

- spec 13's S8 and AC9, at
  `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-13.md@699d31f6:72-85`;
- spec 59's S8 and AC8, at
  `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-59.md@a09b6ac9:91-101`.

## 2. Scope (IN)

- **S1** — The kind. `PERIOD_KINDS` in `tools/runtime/cadence.py` gains `every-session`, and
  `derive_period("every-session", at)` returns `s-` and the first 12 lowercase hex digits of the SHA-256
  of `GOV_SESSION_ID`'s value, encoded as UTF-8. It does not read `at`. An unset or empty
  `GOV_SESSION_ID` raises `ValueError` naming the variable, so `python cadence.py period every-session`
  exits 2 and the period never reads as a date. The usage line and the module docstring name the kind.
  Observed by AC1.
- **S2** — The row check. `check_cadence_row` admits the `period` `every-session` and an optional row
  field `period-key`, a policy catalogue key that names the row's period. A row carries exactly one of
  `period` and `period-key`; both, or neither, is refused. A `period-key` the catalogue holds no row for
  is refused as a `host-key` is. Observed by AC2.
- **S3** — The tick. Once the row's host is ready, `run_cadence_row` takes the kind from `period`, else
  from the `period-key`'s value, read through the same bounded `policy.py get` call `host-key` uses. §4
  "The tick's lines" gives the three refusals. Each prints one line, runs nothing for that row, and the
  tick goes on to the next row. Observed by AC3.
- **S4** — The fixture. `render_cadence_row` takes a `period-key`, the plant `check` gains the rows AC2
  names, and a new plant `period-key` observes the tick. Observed by AC2 and AC3.
- **S5** — The arm. `tools/runtime/selftest.py#test_cadence` gains the three `every-session` calls of
  AC1. Observed by AC1.
- **S6** — The words. The `point.cadence-items` row and its comment in `tools/runtime/points.toml` say a
  row carries `period` or `period-key`. `help/runtime.md` names the kind, its key and `GOV_SESSION_ID`
  beside the ISO week and date, `period-key` and the one-of-two rule beside the row example, and the new
  lines beside the tick's others. Observed by AC4.

## 3. Non-goals (OUT)

- Setting `GOV_SESSION_ID`. No file under `tools/` names it at base. The session or hook that runs a
  cadence row sets it, and DEPL-dShippedRelease-3 S7 specs one such hook.
- The `maintain` and kit currency rows. TOOL-dTendedCadence-2 and DEPL-dShippedRelease-7 register them.
- The `session-start` host those rows name, which their builds register.
- A row woken by an event, the other half of ask DEPL-dShippedRelease-33.
- The kinds `monthly` and `every-n-landings`, which ask TOOL-dWellOiledMachine-128 holds open.
- A check that every value a `period-key`'s catalogue row allows is a period kind. The tick refuses the
  value it reads, and `kits.cadence` admits two that are no kind.
- The period lease, the witness, the budget and the two endings. They read any key and do not change.
- No edit to a CLOSED spec (P19).

### Edges

- **consumes-from** external — the policy kit's `policy.py get` and its catalogue rows, landed
- **hands-off** external — TOOL-dTendedCadence-2's `maintain` row, which reads `period-key` and `every-session`, and TOOL-dTendedCadence-35's `session` key family, which admits `s-[0-9a-f]{12}`
- **hands-off** external — DEPL-dShippedRelease-7's rows, which take `period-key = "kits.watch-cadence"`, and DEPL-dShippedRelease-3's hook, which sets `GOV_SESSION_ID`

## 4. Design

### What is built already

Read at base ce47cf6a0. Everything else in specs 13 and 59 is built and stays: `weekly` and `daily`,
`run_cadence_period`, `check_cadence_row`, `run_cadence_tick` and the period budget. Nothing of the two
S8 items is. `python tools/runtime/cadence.py period every-session` exits 2 with `the period kind is
weekly or daily, not 'every-session'`, and no file of `tools/` spells `period-key` or `GOV_SESSION_ID`
(PINNED 2026-12-19, `git grep`).

The key needs no change downstream. `s-a9b13c9a211b` matches the period half of
`tools/loop/budget.py#PERIOD_KEY`, `[A-Za-z0-9][A-Za-z0-9-]*`, and is one legal ref segment for
`tools/unattended/unattended.sh#derive_lease_ref`.

### The kind

```python
if kind == "every-session":   # it names the session, so `at` is not read
    sid = os.environ.get("GOV_SESSION_ID", "")
    if not sid:
        raise ValueError("every-session is keyed by GOV_SESSION_ID, which is unset or empty")
    return "s-" + hashlib.sha256(sid.encode("utf-8")).hexdigest()[:12]
```

It comes before the line that reads `at`. The hash makes any value safe in a ref name, so no session id is
refused for its characters.

### The tick's lines

| Case | Line | Origin |
|---|---|---|
| the key's value is not read | `cadence — <name> · <key> refused` | as `host-key` prints today |
| the value is no period kind | `cadence — <name> · period <value> refused` | new |
| `derive_period` raises | `cadence — <name> · period every-session refused · <why>` | new |

The third case is not in the folded text. It is the folded refusal met at the tick: `run_cadence_row`
calls `derive_period` outside any `try` at base, so one `every-session` row on the node tick, where no
session sets the variable, would end the whole tick in a traceback and starve every later row.

`host-key` and `period-key` are read the same way, so the read moves into one helper,
`read_key_value(key)`, which answers the value or an empty string.

### The plants

Both use real catalogue keys. The folded AC8 names a planted key `fx.cadence`, but
`read_catalogue_keys` reads the policy kit's own catalogue and has no plant seam, and adding one would be
a test-only door on a check.

The plant `period-key` commits one policy file: `maintain.cadence` as `weekly`, `kits.cadence` as `daily`
and `kits.watch-cadence` as `every-session`. `policy.validate` accepts that text (PINNED 2026-12-19). It
registers four rows, in this order, each with its own marker file:

| Row | `period-key` | Runs across the four ticks |
|---|---|---|
| `fx-session` | `kits.watch-cadence` | 2, once per session |
| `fx-week` | `maintain.cadence` | 1 |
| `fx-day` | `kits.cadence` | 2, once per date |
| `fx-other` | `build.worktree`, default `shared` | 0, refused |

| Tick | `--now` | `GOV_SESSION_ID` |
|---|---|---|
| 1 | 2026-10-26T12:00:00Z | `fx-a` |
| 2 | 2026-10-27T12:00:00Z | `fx-a` |
| 3 | 2026-10-27T12:00:00Z | `fx-b` |
| 4 | 2026-10-27T12:00:00Z | unset |

Both dates lie in `2026-W44`. `fx-session` is first so that a raise at tick 4 would lose the rows after it.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `every-session` | `derive_period` kind, key `s-<12 hex>` | none |
| `GOV_SESSION_ID` | environment read, `cadence.py` | none |
| `period-key` | `[[adapter]]` row field at `point.cadence-items`, and a plant name | none |
| `read_key_value` | Python function, `tools/runtime/cadence.py` | `py.function`, OK |

The verdict is `python tools/lexicon/lexicon.py --suggest read_key_value --as py.function`, 2026-12-19.

### Files touched (estimate)

- S1 to S4: `tools/runtime/cadence.py`
- S5: `tools/runtime/selftest.py`
- S6: `tools/runtime/points.toml`, `help/runtime.md`
- the new function's render: `memory/map/generated/symbols.json`, by the map generator's `--write`

No leg is added and no guard moves, so the leg table is not rendered and the kickoff manifest is not
re-stamped. `tools/runtime/README.md` says nothing of cadences, so it does not change.

### Alternatives rejected

- **The raw session id as the key.** It can hold bytes a ref refuses, and it would publish the id.
- **`daily` where `GOV_SESSION_ID` is unset.** The key would then say a thing the policy value does not.
- **`CLAUDE_CODE_SESSION_ID` as the source.** The folded item and both readers name `GOV_SESSION_ID`, and
  the lease's holder already reads the other for a different purpose.

## 5. Production-readiness checklist

- security — the lease ref carries a hash prefix, never the session id. No new write path.
- perf / scale — one more `policy.py get` per `period-key` row per tick. `every-session` leaves one lease
  ref per session, the cost of the value the owner sets.
- error / empty / loading states — an unset variable, an unread key and a value that is no kind each print
  their row and run nothing.
- observability — one `cadence —` line per row per tick, as today.
- risks — an `every-session` row hosted on the node tick never runs and prints its refusal at each wake,
  because the OS scheduler holds no session. The line says which variable is missing.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no cadence row is registered, and a row with `period` reads as before.
- user docs — `help/runtime.md`, S6.

## 6. Acceptance criteria

- **AC1** — When `GOV_SESSION_ID=6c1e0a2b-77d4 python tools/runtime/cadence.py period every-session --at 2026-10-26T00:00:00Z`
  runs, it prints `s-a9b13c9a211b`, and with `--at 2026-12-31T12:00:00Z` the same key. With
  `GOV_SESSION_ID` unset, and again with it empty, it exits 2 naming `GOV_SESSION_ID`.
  Red when: the raw id is printed, an unset variable prints a date, or the key moves with `--at`.
  figure: the key is DERIVED, the first 12 hex of SHA-256 over `6c1e0a2b-77d4`, recomputed 2026-12-19.
- **AC2** — When `python tools/runtime/cadence.py --fixture --plant check` runs, it prints `held`. Over the
  rows this unit adds, `--check` registers one with `period = "every-session"` and one with
  `period-key = "maintain.cadence"`, printing `2 item(s) registered` and exit 0. It refuses by name, with
  exit 1, a row carrying both fields, a row carrying neither, and one with `period-key = "no.such-key"`.
  Red when: a session row is refused, or a row with two periods registers.
- **AC3** — When `python tools/runtime/cadence.py --fixture --plant period-key` runs, it prints `held`: over
  the four ticks of §4 the markers count 2, 1, 2 and 0 lines for `fx-session`, `fx-week`, `fx-day` and
  `fx-other`. Every tick prints `fx-other · period shared refused`. Tick 4 prints `fx-session · period
  every-session refused` naming `GOV_SESSION_ID`, and still prints a line for each later row.
  Red when: a `period-key` row runs at a period other than its key's value, or the unset variable ends the
  tick before `fx-week`.
  cost: minutes. The plant `converges`, one run and two witness reads, took 47 s on node a (PINNED
  2026-12-19), and this one makes five runs.
- **AC4** — When `grep -c "period-key" help/runtime.md tools/runtime/points.toml` runs, each file counts at
  least 1, and `grep -c "GOV_SESSION_ID" help/runtime.md` prints at least 1.
  `python tools/runtime/points.py check` exits 0.
  Red when: the page or the point's contract still names `period` alone. Before this unit every count is 0.

## 7. Gates

`runtime selftest` · `runtime session-binding fixtures` · `runtime workspace fixtures` · `commit-keys selftest` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `lexicon naming predicates`

New arm: tools/runtime/cadence.py · covers AC2 · the `check` plant's five added rows, red against a `check_cadence_row` that reads `period` alone · none
New arm: tools/runtime/cadence.py · covers AC3 · the `period-key` plant, red against a tick that reads `row["period"]` alone, and against one that calls `derive_period` outside a `try` · none
New arm: tools/runtime/selftest.py · covers AC1 · `test_cadence`'s `every-session` calls, red against a `derive_period` that reads the kind as `daily` · none

What these gates do not check: no leg runs a plant of `cadence.py`. 'runtime selftest' skips a fixture that
needs a plant word, so AC2 and AC3 are observed by the direct calls above and by nobody afterwards.

## 8. Open questions

none

The folded text settles what this unit reads, and each ruling is carried as settled: the witness is the
period lease's own record (spec 13 §8 F1), a lap that ended without the witness is the one draw on a
period's budget (spec 59 §8 F1), and `park-for-owner` holds the period (spec 59 §8 F2).

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1000-adopt-brief.

## 10. Reuse audit

The seams extended are all in `tools/runtime/cadence.py`: `derive_period`, `check_cadence_row`,
`run_cadence_row`'s `host-key` read through `run_kit_verb`, and the fixture's `render_cadence_row` and
`run_cadence_plant`. The scout record 2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-d named the
tick probe and the lease verbs these already use. The recall query found no other reader or writer of a
session period: its first hits are the two asks this unit serves, and the specs that will read it.

Recall terms used: `python tools/memory-recall/query.py "how is a cadence period keyed by the session that runs it" --terms "derive_period every-session GOV_SESSION_ID period-key cadence row maintain.cadence kits.watch-cadence period lease witness"`
