# TOOL-dWellOiledMachine-82 — govkit's stale probe asks the pack table whether a fragment was wired, so a pre-existing guard is never recorded as added

**Status:** CLOSED · rev-3 · 2026-12-06 · node a · Tier-2 · base 0689e7fa · streams tooling · order 13 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-82-deviation-821.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-82-deviation-821.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-82-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-82-acceptance-ledger.md) | journal | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-82-red-fix-29.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-82-red-fix-29.md) | red-fix | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-82-deviation-1582.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-82-deviation-1582.md) | deviation | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-82-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-82-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-82-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-82-2-spec-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dWellOiledMachine-82-alignment-brief.md](../prompts/2026-12-06-prompt-TOOL-dWellOiledMachine-82-alignment-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-80-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-90 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of the round-1 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md`,
"### HIGH", H3), finding 18. Rev-2 found govkit's stale probe deciding whether a fragment was already
wired from the settings bytes of a scratch `--unwire`, which a dispatcher entry shared by several packs
no longer shows. At this base that probe is gone: TOOL-dWellOiledMachine-10 replaced it with a read of
the target's own pack table by pack name before and after its one settings-merge call, so a fragment
with a row before the call is never recorded as added. One case of the defect survives. A target
adopted before unit 10 holds no pack table and wires each hook as its own settings entry, so its first
update reads every fragment as absent before the call and records each as added. A rollback of that
update then unwires guards the target held before it. This unit records the built half and makes the
probe read a fragment's own pre-dispatcher settings entry as wired.

## 2. Scope (IN)

- **S1** — The table probe, BUILT by TOOL-dWellOiledMachine-10. `tools/govkit/govkit.py#run_fragment_merges`
  reads the target's `hook-packs.json` beside its settings file by pack name before and after its one
  `settings-merge.py` call. A fragment whose name has no row before the call prints `wired` and is
  recorded in `added`; a row that changed prints `wired (a stale pack rewritten)`; an unchanged row
  prints `already wired`. A fragment whose pack shares its event and matcher with other packs is
  therefore never recorded as added while its row stands. Nothing is built for S1; AC1 and AC2 are the
  observations that prove it. Observed by AC1, AC2.
  **Readers:** by name: `tools/govkit/govkit.py` (`run_fragment_merges`). by value:
  `tools/govkit/govkit.py#remove_wired_fragments`, which `tools/govkit/govkit.py#write_kit_restore`
  calls with exactly the `added` set this probe decides.
- **S2** — The legacy probe, the part to build. For each live fragment whose pack name has no row
  before the call, `run_fragment_merges` first runs the target's settings-merge as
  `settings-merge.py <settings> --resolve-legacy <fragment>`. A fragment it names is wired before the
  call as its own pre-dispatcher entry: it prints `wired (a stale pack rewritten)` and is not recorded
  in `added`. Only a fragment with no row and no own entry is recorded. Observed by AC3.
  **Readers:** by name: `tools/govkit/govkit.py` (`run_fragment_merges`). by value:
  `tools/govkit/govkit.py#remove_wired_fragments`, as under S1.
- **S3** — The verb. `tools/settings-merge.py#main` gains the print verb `--resolve-legacy F`, beside
  `--resolve-fragment`. It loads `F` as `--resolve-fragment` does, resolves its hook path through
  `tools/settings-merge.py#resolve_hook_path`, and prints `F`'s pack name when the settings file holds
  a hook command under `F`'s event that `tools/settings-merge.py#check_ours` joins to `F`'s marker and
  hook path. It prints nothing otherwise, an absent settings file included, and exits 0. An unreadable
  fragment or settings file exits 2 naming it, as the other verbs do. It writes nothing. Observed by
  AC4.
  **Readers:** by name: `tools/govkit/govkit.py` (`run_fragment_merges`). by value: NO VALUE READERS,
  since the printed name is read by `run_fragment_merges` alone, which the by-name half names.

## 3. Non-goals (OUT)

- No change to where the table lives or how a fragment is spelled: finding 60 (M28), carried by the
  minors batch TOOL-dWellOiledMachine-90.
- No change to `remove_wired_fragments`, `write_kit_restore` or the rollback order.
- No change to settings-merge's `--check`, `--unwire` or upsert, nor to
  `tools/settings-merge.py#remove_legacy_entries`, which still takes the legacy entry out at render.
- No second copy of the marker and hook-name join in govkit: `check_ours` stays the one join.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-71` — built: the rows ordered by `fragment` in `tools/settings-merge.py#set_pack_rows`, which leaves the rows read by name unchanged, and its S3 finding that no scratch probe remains, since unit 10 built the read of the table by pack name inside `tools/govkit/govkit.py#run_fragment_merges` that S1 records; unit 10 also built `tools/settings-merge.py#remove_legacy_entries` over `tools/settings-merge.py#check_ours`, the join S3 prints
- **hands-off** `TOOL-dWellOiledMachine-94` — AC2's rollback and the stale probe's table and exit handling (findings 1, 10, 33, 40)

## 4. Design

### Evidence

Probed at `5da4b384c`.

- `tools/govkit/govkit.py#run_fragment_merges` runs ONE `settings-merge.py <settings> --fragment <p> ...`
  call over every live fragment. Its inner `read_pack_rows` maps each row of the table to its pack
  name, and `read_frag_name` reads each fragment's `name`. `name not in before` alone decides `added`.
  With no table, `read_pack_rows` returns an empty map, so every fragment is added.
- `tools/settings-merge.py#run` calls `tools/settings-merge.py#remove_legacy_entries` for each fragment,
  which drops the command `check_ours` joins to the fragment's marker and hook name. A legacy entry is
  therefore gone after the call, and only a read before it can see one.
- `tools/settings-merge.py#main` already carries four print verbs, `--resolve-fragment`,
  `--resolve-pack`, `--resolve-foreign` and `--resolve-hook`, each printing a decision of this file so
  that a reader does not re-derive it.
- `tools/govkit/selftest.py#check_fragment_wiring` drives `run_fragment_merges` and
  `remove_wired_fragments` over a scratch target with the unattended kit's three fragments, its table
  read by its inner `test_wired`.
- `tools/hooks/format-guard.fragment.json` and `tools/unattended/stop-guard.fragment.json` both declare
  event `Stop` and matcher `*`, from two kits.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `--resolve-legacy` | `tools/settings-merge.py` flag | none |
| `shared-event-rewire`, `no-table` | `tools/govkit/selftest.py#check_fragment_wiring` case labels | none |

### Files touched (estimate)

- `tools/govkit/govkit.py`: S2
- `tools/govkit/selftest.py`: the two cases
- `tools/settings-merge.py`: S3 and its arm in `_selftest`
- `memory/LIVE.md`, `memory/backlog/TOOL.md`, `memory/builds/dWellOiledMachine/README.md`: the close

### Alternatives rejected

- **A `settings-merge.py --has-rows --fragment <f>` verb.** The table half is already answered by
  `run_fragment_merges`' own read by pack name.
- **The join inline in govkit.** A third copy of `check_ours`' marker and hook-name pair, beside
  check-wiring's `matchers_of`, drifting from the render's (§8 F1).
- **No fragment added when the table is absent.** A rollback would then leave a new fragment's pack
  wired to a hook file it removed, which a closed failure turns into a block on every matching call.

## 5. Production-readiness checklist

- security — a rollback never removes a guard the update did not add.
- perf / scale — one `--resolve-legacy` subprocess per fragment without a row, which is every fragment
  on a pre-table target's first update and none after.
- error / empty / loading states — an absent settings file prints nothing; a `--resolve-legacy` exit 2
  leaves the fragment as added, today's reading, and prints its line.
- observability — a legacy fragment prints `wired (a stale pack rewritten)`.
- risks — none beyond the subprocess the probe already makes per fragment for `--resolve-fragment`.
- testing — AC1 to AC4 and the arms in §7.
- migration — none: a target's first update after this unit reads its legacy entries.
- user docs — none: no verb or key a user types changes; `--resolve-legacy` is govkit's reader.

## 6. Acceptance criteria

- **AC1** — When a scratch target built as `check_fragment_wiring` builds one wires `stop-guard` and
  `format-guard` in one `settings-merge.py --fragment` call, its stop-guard fragment copy then gets a
  new `budget-ms`, and `run_fragment_merges(t, rows, landed, set(), "update")` runs with stop-guard's
  fragment alone in `landed`, the returned map is empty and its line reads
  `wired (a stale pack rewritten)`. The `shared-event-rewire` case on §7's `New arm:` line re-observes it.
  Red when: stop-guard is recorded as added.
- **AC2** — When `remove_wired_fragments(t, rows, added.get("unattended", []), "update")` then runs
  over AC1's target and returned map, both packs' rows stay in its `hook-packs.json`.
  Red when: the rollback unwires stop-guard's pre-existing pack.
- **AC3** — When `run_fragment_merges` runs over a scratch target holding a settings file with
  stop-guard's own pre-dispatcher `Stop` entry and no `hook-packs.json`, landing stop-guard and
  stall-recorder, the returned map names stall-recorder alone. The `no-table` case on §7's `New arm:`
  line re-observes it.
  Red when: stop-guard is recorded as added.
- **AC4** — When `python tools/settings-merge.py <settings> --resolve-legacy <stop-guard fragment>`
  runs in the settings-merge selftest's scratch directory over that settings file, it prints
  `stop-guard`; over a settings file holding only a dispatcher entry it prints nothing; both exit 0.
  Red when: the dispatcher entry reads as stop-guard's own.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `settings-merge selftest` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/govkit/selftest.py · covers AC1 AC2 AC3 · the shared-event and no-table cases staged against a probe whose `before` read returns no row · none
New arm: tools/settings-merge.py · covers AC4 · the dispatcher-only settings file staged against a verb joining on the hook name alone · none

## 8. Open questions

- **F1 — How does govkit's probe see a fragment's legacy settings entry?** Options: (a) a print verb,
  `settings-merge.py --resolve-legacy F`, which govkit runs before its one call, `check_ours` staying
  the one join; (b) govkit reads the settings file and joins each command on the fragment's marker and
  hook name itself. Option (b) is a third copy of the join, beside `check_ours` and check-wiring's
  `matchers_of`. RESOLVED (agent, 2026-12-06, delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`) and the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-82-alignment-brief.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of the round-1 promotions, finding
  18 (H3).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-2
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-94.
- rev-3 · 2026-12-06 · §1 · §2 S1 to S3 · §3 Edges · §4 · §5 · AC1 to AC4 · §7 · §8 F1 · §10 ·
  aligned with TOOL-dWellOiledMachine-10 and TOOL-dWellOiledMachine-71 built: no scratch probe
  exists, unit 10's read of the table by pack name already keeps a shared-event fragment out of
  `added`, so S1 records it as built; the surviving case, a pre-table target's legacy entries, is S2,
  read through the print verb S3 adds (F1); AC2 runs `remove_wired_fragments`, since govkit has no
  `rollback` verb; Files touched and §7 re-derived; every bare line citation re-cited by symbol or
  heading; by the brief 2026-12-06-prompt-TOOL-dWellOiledMachine-82-alignment-brief.

## 10. Reuse audit

The seams extended are `tools/govkit/govkit.py#run_fragment_merges`' own read before its one call, and
settings-merge's print-verb family in `tools/settings-merge.py#main`, which exists so a reader asks
this file for a decision rather than re-deriving it; `--resolve-legacy` prints the decision
`tools/settings-merge.py#check_ours` makes. The probe `python
tools/codebase-map/reuse_lookup.py "decide whether a fragment was already wired before a merge"`
ranked `merge` (`tools/settings-merge.py`) and `wired` (`tools/check-wiring.sh`); the first is the file
S3 extends, and the second joins in bash for its own report.

Recall terms used: `python tools/memory-recall/query.py "how does govkit tell a stale fragment from an
added one" --terms "run_fragment_merges stale probe legacy entry check_ours pack table added rollback
remove_wired_fragments resolve-legacy"`
