# TOOL-dLeanLanding-4 — the close judges every item that does not read the bar before the bar, and refuses there naming every unmet one

**Status:** CLOSED · rev-1 · 2026-12-21 · node d · Tier-2 · base 8350e9ec · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dLeanLanding-4-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dLeanLanding-4-1-acceptance-ledger.md) | log | — |
| [2026-12-21-build-TOOL-dLeanLanding-4-deviation-3.md](../build/2026-12-21-build-TOOL-dLeanLanding-4-deviation-3.md) | deviation | — |
| [2026-12-21-build-TOOL-dLeanLanding-4-deviation-4.md](../build/2026-12-21-build-TOOL-dLeanLanding-4-deviation-4.md) | deviation | — |
| [2026-12-21-build-TOOL-dLeanLanding-4-deviation-5.md](../build/2026-12-21-build-TOOL-dLeanLanding-4-deviation-5.md) | deviation | — |
| [2026-12-21-build-TOOL-dLeanLanding-4-deviation-6.md](../build/2026-12-21-build-TOOL-dLeanLanding-4-deviation-6.md) | deviation | — |
| [2026-12-21-build-TOOL-dLeanLanding-4-deviation-7.md](../build/2026-12-21-build-TOOL-dLeanLanding-4-deviation-7.md) | deviation | — |
| [2026-12-21-build-TOOL-dLeanLanding-4-deviation-8.md](../build/2026-12-21-build-TOOL-dLeanLanding-4-deviation-8.md) | deviation | — |
| [2026-12-21-build-TOOL-dLeanLanding-4-widen-5.md](../build/2026-12-21-build-TOOL-dLeanLanding-4-widen-5.md) | widen | — |
| [2026-12-20-prompt-TOOL-dLeanLanding-1-request.md](../prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-request.md) | research | TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 |
| [2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief.md) | research | TOOL-dLeanLanding-1 TOOL-dLeanLanding-2 TOOL-dLeanLanding-3 |
| [2026-12-21-prompt-TOOL-dLeanLanding-4-fold.md](../prompts/2026-12-21-prompt-TOOL-dLeanLanding-4-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

`--close` judges every Definition-of-Done item but `gates-green` before it starts the merge bar. Where
one is unmet, it refuses there, prints every unmet item with the text and the remedy it prints today,
and says that the bar did not run and why. Where all are met, the close runs as today: the bar, then
every item judged again. A close whose only fault is a missing record stops costing a whole bar, as
dReboundCard's close of 19 December 2026 did when it passed every leg and was refused for a missing
reuse scout record. The design is U4 of
`memory/builds/aDietedBar/build/2026-12-20-build-TOOL-aDietedBar-2-landing-cost-design.md`, which the
owner approved on 2026-12-20.

## 2. Scope (IN)

- **S1** — One new function, `check_dod_items`, holds today's loop body of `verb_close`: it judges each
  item of `dod` that is not overridden, prints an unmet item as today, and sets `DOD_UNMET`. Its pass
  argument is `early` or `all`. Under `early` it skips `gates-green` and announces nothing for a met
  item. Observed by AC1, AC2 and AC5.
- **S2** — `verb_close` calls it twice. The `early` pass comes after `print_reap_targets`, unless
  `gates-green` is overridden. Where it counts an unmet item, the close prints one line saying the bar
  did not run, that `gates-green` was not judged, and why, and returns 1 after `print_drift_delta`.
  Otherwise the `all` pass runs exactly where the loop runs today. Observed by AC1, AC2 and AC3.
- **S3** — An early refusal writes nothing: no `gates-run` fact, no staged file, no park, no phase, and
  the tree's status is the one it found. Observed by AC1.
- **S4** — An overridden item is skipped in both passes, and its override is parked once, with the
  close's other writes, as today. A close that overrides `gates-green` runs one pass, as today. A
  hand-off node refuses early as any node does, and with every item met writes the bar's facts and
  refuses with check 105 as today. Observed by AC4 and AC6.
- **S5** — The docs: the `--close` entry of `tools/unattended/VERBS.template.md` and its render
  `memory/guides/UNATTENDED-VERBS.md`, and the section "The bar `--close` runs" of
  `tools/unattended/README.md`, state the order, the early refusal and its line. Observed by AC7.

## 3. Non-goals (OUT)

- No item's predicate, text or remedy changes, and no item moves into or out of `DOD_CORE`.
- No caching of the early answers: every item is judged again after the bar, as the owner's design
  says, so nothing the early pass met is trusted after the bar.
- No change to `gates-green`'s own preconditions. The clean tree and the prepared merge are checked
  inside it, before the bar, as today.
- No change to `print_reap_targets` or `print_drift_delta`. Both keep their places relative to the
  judgement: the first before it, the second after it and before the unmet return.
- `tools/unattended/PROTOCOL.template.md` is not edited. Its §4 sentence "`--close` BLOCKS on any unmet
  item" stays true, and its render already measures 68499 bytes (PINNED, at `8350e9ec`) against
  its 68374-byte row in `tools/template-size-limits.txt`.
- No new page under `help/`. None describes the close's judgement today: `git grep -n gates-green --
  help` names only `help/loop.md`, whose lines map the items onto the loop kit's checklist, and the
  docs leg's list holds
  `verb:unattended.sh:--close` as seeded in `memory/project/docs-undocumented.txt`. A page for the
  verb is its own document, so its own unit.
- No kit version constant moves: the lander mints each kit's bump (`tools/push-main.sh`, its "KIT
  VERSIONS ARE MINTED HERE" comment).
- No edit under `tools/roles/`, `tools/playbook/` or `tools/gate-lint/`, which dGradedGrowth holds.

### Edges

none

## 4. Design

### What the close does today

`verb_close` makes its free refusals, observes the anchor once into `ASHA`, validates every override
pair, checks an override on `gates-green` against the attribution, prints `print_reap_targets`, and
then walks `dod` in order (`tools/unattended/unattended.sh#verb_close`). `DOD_CORE` opens with
`gates-green` (`tools/unattended/unattended.sh#DOD_CORE`), so the bar runs first and every other item
is judged after it. An unmet item prints `fail 13` with its `DOD_OUT` and, unless it is `gates-green` or
in `DOD_NO_OVERRIDE`, the `--override` remedy. A numbered refusal sets `GG_HARD` and ends the verb.
After the walk come `print_drift_delta` and the unmet return.

### Which items read the bar

Read in each arm of `tools/unattended/unattended.sh#dod_met`:

| Item | What it reads | Reads the bar's result or writes |
|---|---|---|
| `gates-green` | the bar, its run record, and the writers it calls after it | yes: it is the bar |
| `authorization-reachable` | `ASHA`, the run-state file's `base`, the build README at that base | no |
| `records-current` | two marker regions of the run-state file and the build README | no |
| `landed-via-lander` | `LANDER` | no |
| `build-complete` | the README's regions, the specs under the index, brief records at the base, the backlog at `HEAD` | no |
| `closing-review-recorded` | review records under `reviews/` in the index, commits in range | no |
| `specs-audited` | review records and spec headers in the index | no |
| `pieces-complete`, `set-checks-recorded` | the run-state file's mode, and for a recipe run the playbook at the base | no |
| `reuse-probed` | waivers in the run-state file, and `MAP_CLI --graded-scouts` over scout records | no |
| `asks-disposed` | the backlog at `HEAD` (`backlog_blob_of`), and the ask witness run `--at` `HEAD` | no |
| `keepalive-reaped`, `parked-decisions-surfaced`, a `DOD_EXTRA` item | a fact of the run-state file | no |

The bar's writes are `write_held_asks`, `write_flake_releases` and `write_pin_ask`, which file or close
asks in the build's own `BACKLOG.md` in the working tree (`tools/unattended/unattended.sh#write_leg_ask`
writes `$M/builds/$slug/BACKLOG.md`); the leg-tail and flake records `run_leg_records` writes under
the build folder and stages; and the `gates-run` fact on an unmet bar. No other arm reads one of them.
The arms that read the backlog read it at `HEAD`, and the close commits nothing before its own close
commit. The arms that read the index read `reviews/` and `spec/`, where no bar writer writes. So only
`gates-green` is held to the `all` pass. That set is the one item named in `check_dod_items`, and no
second list is declared.

### Which arms write, fetch, or cost more than seconds

None of the arms judged early writes or stages: a grep of the arms for `set_fact`, `stage_or_fail`,
`park` and `git add` finds the last only inside `closing-review-recorded`'s message text, and the same
grep, with a redirect into a file added, finds nothing in the helpers they call: `trusted_base`,
`check_authorization`, `check_brief_items`, `check_carry_forward`, `load_spec_facts`, `read_ask_scope`
and `run_ask_witness`. None fetches:
`ASHA` is observed once before both passes, and `trusted_base` reads it locally
(`tools/unattended/unattended.sh#trusted_base`). Two cost more than seconds, and on a met close each
now runs twice:

- `asks-disposed` starts the declared ask generator once, 10 to 13 seconds a start (DERIVED, the
  design record's U1, node `d`).
- `reuse-probed` runs `MAP_CLI --graded-scouts`, under a bound of `60` seconds.

**No arm's second run differs but through the tree.** Each reads the inputs in the table above. The
anchor is the one `ASHA` read, and the backlog and the witness are read at `HEAD`, which the bar does
not move. No arm reads the clock for its verdict. An arm the bar's own writes could move is the defect
this asks about, and the table finds none.

### The two passes

```bash
check_dod_items() { # slug · run-state file · early|all -> DOD_UNMET; 1 on a numbered refusal
  local slug=$1 rel=$2 pass=$3 item ck
  DOD_UNMET=0
  for item in $(dod); do
    item=${item%%:*}; ck=$(checker_of "$item")
    is_overridden "$item" && continue
    [ "$pass" = early ] && [ "$item" = gates-green ] && continue
    # ... today's body: DOD_OUT and GG_HARD cleared, dod_met, the GG_HARD return,
    # the unmet count and its printing, byte for byte ...
    # a met item's announcement prints under `all` only
  done
}
```

In `verb_close`, in place of the loop:

```bash
unmet=0
if ! is_overridden gates-green; then
  check_dod_items "$slug" "$rel" early || return 1
  unmet=$DOD_UNMET
  [ "$unmet" = 0 ] || echo "unattended: --close refused before the merge bar — $unmet Definition-of-Done item(s) above are unmet, so the bar did not run and gates-green was not judged; nothing was written. Meet them, then close again"
fi
if [ "$unmet" = 0 ]; then
  check_dod_items "$slug" "$rel" all || return 1
  unmet=$DOD_UNMET
fi
print_drift_delta "$rel"
[ "$unmet" = 0 ] || return 1
```

The early pass prints an unmet item exactly as the walk prints it today, `UNATTENDED check 13 FAILED`
line, indented detail and remedy, so a refusal names every unmet item at once. It prints nothing for a
met item, so a close whose items are all met prints what it prints today. Each `fail 13` sets `status`,
so the exit is today's. The refusal line opens `unattended:` and names no leg, no verdict and no bar
run id, so nothing reads it as a bar's result. `GG_HARD` is set only inside `gates-green`, which the
early pass skips, and the early pass keeps the branch so the body stays one.

### What stays where

- `print_reap_targets` prints once, before the early pass, because `keepalive-reaped` is read back
  from the record and the list is what the attestation is made over.
- `print_drift_delta` prints once, after whichever pass ended the judgement. On an early refusal it
  reads a drift history with no new bar in it; it is report-only.
- The free refusals, the anchor round-trip, the override validation and check 83 run before the early
  pass, as today.
- The tree: the early pass writes nothing, so `gates-green`'s clean-tree precondition under
  `in-place` sees the tree the close found.

### Inventory

| Minted | Kind | Graded by |
|---|---|---|
| `check_dod_items` | `sh.function` | lexicon: `--suggest check_dod_items --as sh.function` answered OK on 2026-12-20 |
| `DOD_UNMET` | shell global | none declared |

### Files touched (estimate)

- `tools/unattended/unattended.sh` — `check_dod_items`, and `verb_close`'s two calls and line.
- `tools/unattended/unattended.test.sh` — the fixture arms of §7, and `FLOOR_ASSERTIONS`.
- `tools/unattended/README.md` — the section "The bar `--close` runs".
- `tools/unattended/VERBS.template.md` — the `--close` entry.
- `memory/guides/UNATTENDED-VERBS.md` — its render, written by `bash tools/unattended/adopt-unattended.sh`.
- `memory/builds/dLeanLanding/build/2026-12-20-build-TOOL-dLeanLanding-4-1-acceptance-ledger.md` — the
  unit's acceptance ledger.

This unit and `TOOL-dLeanLanding-1` both write `tools/unattended/unattended.sh`, its suite and its
README. The two are of different orders, so they never run at once. `TOOL-dLeanLanding-3` shares no
file with this unit.

### Alternatives rejected

- (a) Move `gates-green` to the end of `DOD_CORE`. Rejected: one pass then judges every other item
  before the bar, but a close with an unmet item still runs the bar, and nothing judges the items again
  after it. It would also move a core registry that check 53 grades through the loop kit's checklist,
  for no gain over the second pass.
- (b) Judge early and trust the early answers after a met bar. Rejected: the owner's design judges every
  item again after the bar, which is what keeps "nothing let through" true.

## 5. Production-readiness checklist

- security — no new write path; the early pass writes nothing and the refusal is one stdout line.
- perf / scale — a close with an unmet item no longer runs the bar. A met close judges every item but
  `gates-green` twice, which adds one ask generator start and one `--graded-scouts` run (§4).
- error / empty / loading states — an early refusal: every unmet item, then the line, then the drift
  delta, exit 1. No unmet item: today's close. `gates-green` overridden: one pass. `GATE_CMD` blank:
  the early pass meets, and `gates-green` is unmet in the `all` pass as today.
- observability — the refusal line says the bar did not run and why; no `gates-run` fact is written, so
  `--handoff --code owner-landing` and the hold paths read no bar for this close.
- risks — an unmet item hides the bar's reds until it is fixed. The refusal lists every unmet item
  at once, so that costs one round. An arm that later reads the bar's writes must be held to the
  `all` pass; the table in §4 is where that is decided.
- testing — the fixture arms of §7, each also observed by its own direct check.
- migration — none: no record, conf key or verb changes.
- user docs — the verbs guide and the kit README. §3 says why no page under `help/` changes.

## 6. Acceptance criteria

The fixture is the driver suite's close fixture: a scratch repository with a live run-state file, a
`DOD_EXTRA` of `demo-item:agent`, and `GATE_CMD` a counting stub that appends one line to a `starts` file
and exits 0. The item is met when the run-state file carries `demo-item: yes`.

- **AC1** — When `--close` runs with `demo-item` unattested, it exits 1, prints the
  `UNATTENDED check 13 FAILED` line naming `demo-item`, then one line opening
  `unattended: --close refused before the merge bar`, and `starts` holds no line. The run-state file
  carries no `gates-run` fact, and `git status --porcelain` prints what it printed before the call.
  Red when: the bar runs before the item is judged, or the refusal writes a fact or a file.
- **AC2** — When a second unmet item is added beside `demo-item`, one early refusal names both, and
  `starts` still holds no line.
  Red when: the close stops at the first unmet item.
- **AC3** — When `demo-item` is attested, `--close` runs the stub once, so `starts` holds one line, and
  the close's stdout is identical to the base's for the same fixture once the run id is masked.
  Red when: a met early pass prints, or the bar runs twice.
- **AC4** — When the stub also rewrites `demo-item: yes` to `demo-item: no`, `--close` exits 1 with
  `starts` holding one line and the `UNATTENDED check 13 FAILED` line naming `demo-item` after the bar.
  Red when: the item judged early is trusted after the bar.
- **AC5** — When `--close` runs with `demo-item` unattested and `--override demo-item --reason r`, the
  stub runs once, and `grep -c 'override · item demo-item'` over the run-state file prints `1`.
  Red when: an overridden item is judged early, or its override is parked twice.
- **AC6** — When the fixture's landing resolves to a hand-off node and `demo-item` is unattested, the
  close refuses early with no `gates-run` fact and no `UNATTENDED check 105` line; with it attested,
  the close prints check 105 and writes the `gates-run` fact, as at the base.
  Red when: a hand-off node runs the bar over an unmet item, or loses its check 105 exit.
  fixture: the suite's hand-off close fixture, with `demo-item` added.
- **AC7** — When `git grep -n "refused before the merge bar" -- tools/unattended/VERBS.template.md
  memory/guides/UNATTENDED-VERBS.md tools/unattended/README.md` runs, each file is named.
  Red when: a doc still says the close evaluates the set in one pass after the bar.
  cost: AC1 to AC6 drive the real driver over a fixture repository; each takes seconds.

## 7. Gates

`driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `adopt program selftest` · `adopt instructions selftest` · `scratch-guard self-test` · `tier2-review self-test` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

The legs before `memory hygiene` are owed because their guards name a file this unit edits.
The driver suite is not a bar leg: the kit's self-tests left the bar by the owner's ruling of
2026-08-23 (`tools/unattended/README.md`), and `run-unattended-gates.sh --serial` runs them only on the
owner's typed opt-in. Each new arm is observed RED by its criterion's direct check at the base, where
every item is judged after the bar.

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 AC4 AC5 AC6 · the early pass removed, so the bar runs before an unmet item is judged, and the early pass made to trust its answers after the bar; red on the base · its `FLOOR_ASSERTIONS` rises by the assertions added

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft from the brief
  `2026-12-20-prompt-TOOL-dLeanLanding-1-spec-brief`, grounded at `8350e9ec`.

## 10. Reuse audit

No reuse scout record names a unit of dLeanLanding yet, so the `reuse-first` probe here is this
writer's own read of the house index, `python tools/codebase-map/house_index.py` at index `a2240f0e`:
no shared library under `tools/lib/` judges a Definition of Done. The seam this unit extends is
`verb_close`'s own walk and `dod_met` in `tools/unattended/unattended.sh`, whose body moves whole into
`check_dod_items` so both passes print through one body. The recall query returned
`TOOL-dDerivedDocket-24`, the attribution `gates-green` reads, which this unit leaves as it is.

Recall terms used, through `python tools/memory-recall/query.py "run one gate leg alone after the pool drains, and judge the close's cheap Definition of Done items before the merge bar" --terms "leak shapes GATE_JOBS contention serial retry pool width turnstile exclusive gates-green definition of done held ask auto-file newest unit warn attribution"`:
leak shapes GATE_JOBS contention serial retry pool width turnstile exclusive gates-green definition of done held ask auto-file newest unit warn attribution
