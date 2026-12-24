# TOOL-dHeldStamp-2 — the held plant tells the base's carry from the fallback, and the README states the merge limit

**Status:** CLOSED · rev-2 · 2026-12-22 · node d · Tier-2 · base fb940935 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-22-build-TOOL-dHeldStamp-1-runlog-b126ebce.md](../build/2026-12-22-build-TOOL-dHeldStamp-1-runlog-b126ebce.md) | log | TOOL-dHeldStamp-1 |
| [2026-12-22-build-TOOL-dHeldStamp-2-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-dHeldStamp-2-1-acceptance-ledger.md) | journal | — |
| [2026-12-22-build-TOOL-dHeldStamp-2-deviation-1.md](../build/2026-12-22-build-TOOL-dHeldStamp-2-deviation-1.md) | deviation | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-2-2-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-2-2-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-2-3-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-2-3-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-2-4-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-2-4-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-2-fold.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-2-fold.md) | research | — |
| [2026-12-22-prompt-TOOL-dHeldStamp-2-spec-brief.md](../prompts/2026-12-22-prompt-TOOL-dHeldStamp-2-spec-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The `held` plant of `tools/playbook/code_enrich.py` goes red when `write_list` keeps a base row's sha but
loses its count or its disposition, and it stages the unparsable-base fallback. The kit README says a
committed merge, not a merge in progress, is what keeps a dropped row's stamp. This unit is the promoted
batch of the closing diff review's round 1 of TOOL-dHeldStamp-1: one MEDIUM and two LOWs.

## 2. Scope (IN)

- **S1** — Review item M1, id 2. The plant's base row for `a.py::h` holds the count 2 and the
  disposition `widened:x`, and the `main's row` arm asserts the carried row keeps the count, the sha
  M1 and that disposition. Observed by AC1.
- **S2** — The same class applied to the sibling arm. The held row `a.py::g` holds the count 3, the
  sha M1 and the disposition `keep:y`, and the `held row` arm asserts all three. Today that row is
  count 1 and `seeded`, so a held carry that kept only the sha would pass. Observed by AC2.
- **S3** — Review item L2, id 3. A new arm row, `unparsable base`, stages a base home that does not
  parse. It asserts that a key the working list lacks takes the count 1, HEAD's sha and `seeded`, and
  that the render exits 0. Observed by AC3.
- **S4** — Every arm the plant returned before this unit still passes on the shipped `write_list`.
  Observed by AC4.
- **S5** — Review item L1, id 1. The `code_enrich.py` paragraph of `tools/playbook/README.md` says
  that a committed merge, or `push-main.sh --prepare`, re-dates no row nobody changed. It also says a
  render during a merge still in progress reads the fork point as its base and stamps HEAD's sha on a
  row main added after it. Observed by AC5.
- **S6** — The left-shift of M1: a bug class
  `memory/gotchas/fixture-value-equals-the-fallback-it-must-tell-apart.md`, with its INDEX row and the
  playbook dossier's claim. Observed by AC6 and AC7.

## 3. Non-goals (OUT)

- No change to the behaviour of `tools/playbook/positional.py#write_list` or
  `tools/playbook/positional.py#read_base_list`. The review judged the shipped code correct, and a
  render that reads `MERGE_HEAD` is the alternative the review named and this unit does not take.
- No edit to TOOL-dHeldStamp-1's spec, which is CLOSED. Its S2 line stays as written; this unit's arm
  is the correction on top.
- No change to `tools/memory-tree/ratchet.py`, `tools/memory-tree/legacy_ledger.py`, `.gitattributes`
  or any merge driver.
- No plant step for a rename read that fails. It stays unstaged (§4, "What this does not check").
- No new instance line in `memory/gotchas/a-merge-of-the-default-branch-read-as-additions.md` or
  `memory/gotchas/observed-by-claim-no-arm-discharges.md`. Both classes exist, and the review only
  offers the instance.
- No new closing-review round. The closing step, `doc.build-method#m8-closing-the-build`, builds this
  promoted unit and goes to the close.
- No new gate leg and no edit to `tools/gate-legs.json`.

### Edges

none

This unit corrects what TOOL-dHeldStamp-1 built, which is CLOSED and landed on this branch. That spec is
frozen and cannot write the reciprocal hands-off, so the dependency is order 2 after order 1, not an
edge.

## 4. Design

### Current code

`check_held` (`tools/playbook/code_enrich.py#check_held`) builds its expected tuples as
`("1", <sha>, "seeded")` at `tools/playbook/code_enrich.py@e27d1a55:609`. Its nested `write_rows(drop,
stamp=None)` writes the list less `drop`'s row and sets one key's sha field, `f[3]`. The base row of
`a.py::h` is written by the render at M1, so it is count 1 and `seeded`, which is what the fallback
writes. The arm tells base from fallback by the sha alone.

`write_list` (`tools/playbook/positional.py#write_list`) carries a base row with `base[k][:2]` at
`tools/playbook/positional.py@7e1d417e:198`. A mutant `(1, (base[k][1][0], "seeded"))` there passes
every arm today. The held branch, `held[k][:2]` on the same line, has the same blind spot: the held row
`a.py::g` is count 1 and `seeded`.

`read_base_list` (`tools/playbook/positional.py#read_base_list`) returns `rows or {}`. Its source,
`tools/memory-tree/ratchet.py#read_base_rows`, returns `(None, why)` when the home at the base does not
parse, which `tools/memory-tree/legacy_ledger.py#_parse_rows` decides. A count field that is not a
positive integer is a `count` malformation there.

`resolve_compare_base` (`tools/lib/compare_base.py#resolve_compare_base`) answers the remote tip when
the merge-base of HEAD and the tip equals HEAD. So a tracking ref pointed at HEAD itself makes HEAD the
base.

The README sentence is `tools/playbook/README.md@30c07617:543`. It reads "so a merge or
`push-main.sh --prepare` re-dates no row nobody changed", with no qualifier.

### The plant

The nested `write_rows` takes `(drop, tails=None)`: the list less `drop`'s row, and each key of `tails`
given that tail of count, sha and disposition, written to fields 2 to 4. The present call
`write_rows("a.py::h", ("a.py::g", m1))` takes the new shape. Every value is a string, as the list holds
it.

| Step | Change from today | State staged |
|---|---|---|
| 2 | after the render at M1, before C2 | `write_rows(None, {"a.py::h": ("2", m1, "widened:x")})`, so C2's base row of `h` is count 2, M1, `widened:x` |
| 4 | the call that drops `h` | `write_rows("a.py::h", {"a.py::g": ("3", m1, "keep:y")})` |
| 7 | new, after step 6 | `write_rows(None, {"a.py::h": ("2", c3, "widened:x"), "s.sh::bare": ("x", c0, "seeded")})`; commit as C4 with the message `a list that does not parse`; `update-ref refs/remotes/fx/main C4` |
| 8 | new | `write_rows("a.py::h", {"s.sh::bare": ("1", c0, "seeded")})`; `run_population_write` |

Step 7 gives C4 a pending list whose `bare` row has the count `x`, so `read_base_rows` answers `(None,
why)` at C4. Step 8 restores a working list that parses. HEAD is C4 and `fx/main` is C4, so the base is
C4. C4's row for `h` is count 2, C3, `widened:x`, so a base that was read in part, or a fallback lost,
is told apart from the expected value in every field.

| Arm row | Assertion after this unit |
|---|---|
| `main's row` | `h` reads `("2", m1, "widened:x")` at step 5, exit 0 |
| `held row` | `g` reads `("3", m1, "keep:y")` and `bare` reads `("1", c0, "seeded")` at step 5 |
| `unparsable base` | step 8 exits 0 and `h` reads `("1", c4, "seeded")` |
| `no base`, `new key`, `no home` | unchanged |

`check_held`'s docstring names the three strengthened or new rows and TOOL-dHeldStamp-2. A new nested
helper, if any, carries a docstring, so the plant adds no row to the pending list. The commit message
puts no `update` beside a re-render claim in one sentence (red-fix 1 of this build).

| Row | Staged break that turns it red |
|---|---|
| `main's row` | `base[k][:2]` in `write_list` read as `(1, (base[k][1][0], "seeded"))` |
| `held row` | `held[k][:2]` in `write_list` read as `(1, (held[k][1][0], "seeded"))` |
| `unparsable base` | `read_base_list` raising `ti.TagError(_why)` only where `read_base_rows` answers None with a `_why` that says `does not parse`, so step 8 exits 2 and the row reads FAIL naming the count `x` |

The break the main loop observes at the close is the first. The third break is keyed on the parse
answer alone because `read_base_rows` answers None at three exits: no base, no home and a home that
does not parse. The plant's first render has no remote, so a break keyed on None alone fires at step 1,
and the plant stops on a missing list before step 8 prints the `unparsable base` line.

### What this does not check

- A rename read that fails, and a rename collision. Both raise ValueError inside `read_base_list` and
  return `{}` through its `except` branch; no plant stages either. Deleting that `try` leaves every arm
  green.
- A render during a merge still in progress. The README now states the limit; no arm stages it.
- Which of `read_base_rows`'s three None answers fired. The `no base`, `no home` and `unparsable base`
  rows each read only the written row.

### The bug class

`memory/gotchas/fixture-value-equals-the-fallback-it-must-tell-apart.md`, front matter:

| Key | Value |
|---|---|
| `name` | `fixture-value-equals-the-fallback-it-must-tell-apart` |
| `description` | one line: an arm that must tell a carried value from a fallback stages a row equal to the fallback in some promised field, so a carry that loses that field passes |
| `kind` | `class` |
| `universal` | `false` |
| `cause` | `method` |
| `language` | `any` |
| `platform` | `any` |
| `from` | `2026-12-22-review-TOOL-dHeldStamp-1-closing-diff-round1#M1` |

Its body follows its neighbours' sections: Symptom, Where it bit, The fix, Related and Its gate. The
symptom: an arm must tell a carried value from a fallback, and its fixture row holds the fallback's
value in some field the carry promises, so a carry that loses that field passes. Where it bit names
`tools/playbook/code_enrich.py` and `tools/playbook/positional.py` in backticks, which is what anchors
the class for `--for-paths`. The fix: stage a row whose every promised field differs from the
fallback's. Related names `fallback-fabricates-the-passing-value` and
`fixture-passes-by-finding-nothing`. Its gate: none, a reviewer stages the mutant.

`python tools/memory-tree/gotchas.py --write` renders its row into `memory/gotchas/INDEX.md`. The
`gotcha-classes` list in the front matter of `memory/map/features/playbook.md` gains the record's file
name, and `python tools/codebase-map/gen_map.py --write` re-renders the map.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `unparsable base` | arm row label of the `held` plant | ungraded: no naming cell declares arm labels |
| `fixture-value-equals-the-fallback-it-must-tell-apart` | gotchas class name | ungraded: no naming cell declares class names |

No function or type is minted. The nested helper keeps its name.

### Migration

None. The plant runs in its own scratch repository.

### Files touched (estimate)

- `tools/playbook/code_enrich.py`
- `tools/playbook/README.md`
- `memory/gotchas/fixture-value-equals-the-fallback-it-must-tell-apart.md`
- `memory/gotchas/INDEX.md`, re-rendered by `gotchas.py --write`
- `memory/map/features/playbook.md`
- `memory/map/generated/`, re-rendered by `gen_map.py --write`

### Alternatives rejected

- Rewording TOOL-dHeldStamp-1's S2 instead of adding the arm. That spec is CLOSED, and the reword leaves
  the fallback unobserved.
- Reading `MERGE_HEAD` in `read_base_list` to close the in-progress-merge gap. It changes `write_list`'s
  behaviour, which §3 excludes, and the review graded the gap as prose.
- A separate plant for the unparsable base. It would rebuild the remote and the list `check_held`
  already stages, and its arms would run apart from the rows they share a base with.

## 5. Production-readiness checklist

- **security** — N/A — the plant writes only inside its scratch repository, and no write path ships.
- **perf / scale** — One more commit and one more render in the plant, which runs in seconds.
- **error / empty / loading states** — The new arm is the unparsable-base state itself.
- **observability** — Unchanged: the plant prints one `arm` line per row.
- **risks** — A plant change that weakens a row passes unseen. The staged breaks in §4 are the guard.
- **testing** — The plant `held`, with three rows strengthened or added and a staged break for each.
- **migration** — None.
- **user docs** — `tools/playbook/README.md` gains the merge limit. `help/code.md` states no stamp rule,
  read on 2026-12-22, so it is not edited.

## 6. Acceptance criteria

`P` is `python tools/playbook/code_enrich.py --fixture --plant held`, which runs the plant over its own
scratch repository and prints one `arm` line per row. It runs in seconds and needs no remote of gov.

- **AC1** — When `P` runs, `arm ok    code-enrich held main's row` prints: the row `a.py::h` carries
  the count 2, M1 and `widened:x` from the base.
  Red when: `write_list` carries `(1, (base[k][1][0], "seeded"))` in place of `base[k][:2]`, so the
  line reads FAIL with count 1 and `seeded`.
- **AC2** — When `P` runs, `arm ok    code-enrich held held row` prints: `a.py::g` keeps the count 3,
  M1 and `keep:y`.
  Red when: `write_list` writes a held row as `(1, (held[k][1][0], "seeded"))`.
- **AC3** — When `P` runs, `arm ok    code-enrich held unparsable base` prints: with a base list whose
  `bare` row has the count `x`, `a.py::h` takes the count 1, C4 and `seeded`, and the render exits 0.
  Red when: `read_base_list` raises `ti.TagError` only where `read_base_rows` answers None with a why
  that says `does not parse`, so the render at step 8 exits 2 and the line reads FAIL naming the count
  `x`.
- **AC4** — When `P` runs on the shipped `write_list`, every `arm` line reads `ok` and `P` exits 0.
  Red when: the nested `write_rows` writes a tail into the wrong fields, so `no base`, `new key` or
  `no home` reads FAIL.
- **AC5** — When `git grep -n -e "a committed merge" -e "still in progress" -- tools/playbook/README.md`
  runs, it prints the `code_enrich.py` paragraph's lines naming the committed merge and the in-progress
  limit, and `git grep -n "so a merge or" -- tools/playbook/README.md` prints nothing.
  Red when: the paragraph still says a merge re-dates no row, with no qualifier.
- **AC6** — When `python tools/memory-tree/gotchas.py --for-paths tools/playbook/code_enrich.py` runs,
  its output names `fixture-value-equals-the-fallback-it-must-tell-apart`.
  Red when: the record's body backticks no path that `--for-paths` maps to `code_enrich.py`.
- **AC7** — When `git grep -n "fixture-value-equals-the-fallback-it-must-tell-apart" --
  memory/map/features/playbook.md memory/gotchas/INDEX.md` runs, it prints the dossier's
  `gotcha-classes` line and the INDEX row, and `python tools/memory-tree/gotchas.py --check` names no
  problem in the new record.
  Red when: the `from` field names a finding the review record does not hold, or the claim is missing.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `lexicon naming predicates` · `playbook render selftest` · `govkit selfcheck` · `govkit selftest` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

The close runs the bar once, after the unit is terminal. `govkit selfcheck` reads the plant's commit
messages, which is where red-fix 1 of this build came from. `playbook render selftest` is a kit leg the
plain bar holds, so the plant runs there only on the owner's typed opt-in, and the main loop observes
the arm RED and GREEN by `P` directly.

New arm: tools/playbook/code_enrich.py plant held · covers AC1 AC2 AC3 · write_list's base carry read as (1, (base[k][1][0], "seeded")), which reds the main's row line · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-22 · initial draft from `2026-12-22-prompt-TOOL-dHeldStamp-2-spec-brief`, unit 2.
- rev-2 · 2026-12-22 · folds `2026-12-22-build-TOOL-dHeldStamp-2-deviation-1`: §4's staged break for
  `unparsable base` and AC3's red-when narrowed to a base home that does not parse; the closing step
  cited as `doc.build-method#m8-closing-the-build`.

## 10. Reuse audit

The seam is `tools/playbook/code_enrich.py#check_held`, extended in place: its nested `write_rows`
takes a whole tail, and two steps join its sequence. The reuse scout's record
`2026-12-22-build-TOOL-dHeldStamp-1-reuse-scout.md` (house index `f3807716`) named `PLANTS` and
`run_plant` as the test seam for this build; this unit adds no plant, so it re-uses that finding rather
than a new scout run. The bug class is written through `tools/memory-tree/gotchas.py`'s own grammar,
its `check_class_fields` and `FROM_ITEM_RE`, and claimed in the playbook dossier, the dossier whose
paths cover `tools/playbook/`. The nearest classes, `fallback-fabricates-the-passing-value` and
`fixture-passes-by-finding-nothing`, describe a substitute that is the passing value and a fixture
that never triggers its rule. Neither names a fixture whose value equals the fallback in one field.
The recall query below, run on 2026-12-22 with the question "a fixture plant whose expected row values
equal the fallback it must tell apart", exited 0 and printed no hit, which is an answer: no recorded
decision or class covers this case.

Recall terms used: `held plant check_held fallback seeded count disposition widened carry base row unparsable compare base`.
