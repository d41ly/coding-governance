# TOOL-dPardonedBriefs-1 — the two historic brief-recorded violations, each waived through its own widen record

**Status:** CLOSED · rev-2 · 2026-12-03 · node d · Tier-1 · base 222b73299 · streams tooling · records-only · order 1 · closes TOOL-dTrackedAtlas-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-dPardonedBriefs-1-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-dPardonedBriefs-1-1-acceptance-ledger.md) | log | — |
| [2026-12-03-build-TOOL-dPardonedBriefs-1-widen-1.md](../build/2026-12-03-build-TOOL-dPardonedBriefs-1-widen-1.md) | widen | — |
| [2026-12-03-build-TOOL-dPardonedBriefs-1-widen-2.md](../build/2026-12-03-build-TOOL-dPardonedBriefs-1-widen-2.md) | widen | — |
| [2026-12-03-build-TOOL-dPardonedBriefs-1-widen-3.md](../build/2026-12-03-build-TOOL-dPardonedBriefs-1-widen-3.md) | widen | — |
| [2026-12-03-prompt-TOOL-dPardonedBriefs-1-2-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dPardonedBriefs-1-2-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dPardonedBriefs-1-3-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dPardonedBriefs-1-3-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dPardonedBriefs-1-4-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dPardonedBriefs-1-4-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dPardonedBriefs-1-5-builder.md](../prompts/2026-12-03-prompt-TOOL-dPardonedBriefs-1-5-builder.md) | log | — |
| [2026-12-03-prompt-TOOL-dPardonedBriefs-1-brief.md](../prompts/2026-12-03-prompt-TOOL-dPardonedBriefs-1-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

At the remote tip `222b73299` the `brief-recorded` leg grades the whole history and reds on two
CLOSED units whose build commits carry no brief row, and P19 forbids rewriting either commit. This
unit waives each of the two through the waiver registry's one write door, so the leg reads green
in whole-history mode and remote CI's next run at a new tip does too.

## 2. Scope (IN)

- **S1** — One widened row of the `brief-recorded-waiver` population keyed `TOOL-aTetheredBrood-46`,
  written by `tools/memory-tree/ratchet.py widen`, with its own widen record under
  `memory/builds/dPardonedBriefs/build/`. Observed by AC1, AC2 and AC3.
- **S2** — One widened row keyed `TOOL-dBoundRoles-110`, by the same door, with its own second
  widen record. Observed by AC1, AC2 and AC3.
- **S3** — Both rows and both records committed on this build's branch, because the leg reads the
  registry at HEAD and never the working tree (`tools/unattended/check-brief-recorded.sh`, its
  `WAIVER_FILE` read). Observed by AC1.

## 3. Non-goals (OUT)

- No edit under `memory/builds/aTetheredBrood/`, `memory/builds/dBoundRoles/` or
  `memory/builds/dClosedLoop/`. A reconstructed brief in either home build is out: both builds are
  node a's.
- No change under `tools/`, and no change to the leg's whole-history grading or its range rule.
- No hand edit of `memory/project/brief-recorded-waiver.txt`: the door writes both rows.
- One widen call per key. A single call with two `--key` flags writes one record holding both keys,
  which the brief refuses.
- No merge and no push.

## 4. Design

### The two population members

| Build commit | Member | What its build's RUN.md holds | Verdict |
|---|---|---|---|
| `220cf5f4e` | `TOOL-aTetheredBrood-46` | a `rescope` row adding it and two `dispatch` rows, no `brief` row | waive |
| `de01abb34` | `TOOL-dBoundRoles-110` | no row naming the unit | waive |

Both specs read `CLOSED` at the base, both build commits are ancestors of `222b73299`, and the
registry at the base holds no row for either. Each was read at the worktree, not by a run of the leg.

### The door

`tools/memory-tree/ratchet.py#run_widen` refuses a key that is not one field of the population's
`unit` key, refuses a `--reason` that is not one line, and writes nothing under `retrofit.widen =
"refuse"`. The policy here reads `record-reason` (`.governance/policy.json`, its `retrofit.widen`
entry). The door derives the build from the `--unit` id, so each record lands in this build's
folder, and `tools/memory-tree/build_records.py#write_record` numbers it one above the highest
`widen` record there. This build holds none, so the two records are `widen-1` and `widen-2`, dated
the build day. Each row is `<key> 1 <HEAD sha> widened:<record stem>`.

The builder runs these two commands, in this order, from the repository root:

```bash
python tools/memory-tree/ratchet.py widen brief-recorded-waiver --key TOOL-aTetheredBrood-46 --reason 'TOOL-aTetheredBrood-46 was added to aTetheredBrood by a rescope row and built at 220cf5f4e, and memory/builds/aTetheredBrood/RUN.md carries its rescope and dispatch rows but no brief row; the build commit cannot be rewritten (P19) and the build belongs to node a, so the unit is waived from dPardonedBriefs on the owner choice filed as TOOL-dTrackedAtlas-23' --unit TOOL-dPardonedBriefs-1
python tools/memory-tree/ratchet.py widen brief-recorded-waiver --key TOOL-dBoundRoles-110 --reason 'TOOL-dBoundRoles-110 was built at de01abb34, and memory/builds/dBoundRoles/RUN.md carries no row naming it, a brief row included; the build commit cannot be rewritten (P19) and the build belongs to node a, so the unit is waived from dPardonedBriefs on the owner choice filed as TOOL-dTrackedAtlas-23' --unit TOOL-dPardonedBriefs-1
```

### Why the green is observed in whole-history mode

At a HEAD carrying commits the advertised tip lacks, the leg runs in RANGE mode
(`tools/unattended/lib-unattended.sh#read_history_range`). Both units' build commits sit on the tip,
so RANGE mode grades neither and counts both rows as `waivers not judged`. It reads green with the
rows and without them, so it cannot observe this unit. WHOLE mode is the mode that redded at the
base, and the mode remote CI runs after the landing.

The leg falls back to WHOLE mode when the push's own base disagrees with the advertised tip
(`tools/unattended/lib-unattended.sh#read_advertised_head`, its `GATE_PUSH_BASE` compare). AC1 sets
`GATE_PUSH_BASE` to a sha the remote never advertises, so the leg grades the whole history at this
build's HEAD. A stale row reds in WHOLE mode, so the green also says both units are still violations.

The build README's generated regions are re-rendered by the build index generator's `--write` verb
after the records exist, because its record count moves from 0.

### Files touched (estimate)

- `memory/project/brief-recorded-waiver.txt`, two rows appended by the door
- `memory/builds/dPardonedBriefs/build/`, the two widen records the door writes
- `memory/builds/dPardonedBriefs/README.md`, its generated regions re-rendered
- the unit's acceptance ledger under `memory/builds/dPardonedBriefs/build/`, a log record whose
  `**Evidences:** TOOL-dPardonedBriefs-1` block answers AC1 to AC4

## 5. Acceptance criteria

- **AC1** — When `GATE_PUSH_BASE=0000000000000000000000000000000000000000 bash
  tools/unattended/check-brief-recorded.sh` runs at the commit holding both rows, it exits 0, its
  summary line carries `range whole`, and its `violation(s) waived by` line names both
  `TOOL-aTetheredBrood-46` and `TOOL-dBoundRoles-110`.
  Red when: either row is absent from the committed registry, so the leg's `FAILED` line names that
  unit. The builder observes this red first, by the same command at this build's HEAD before the
  widen calls, where the `FAILED` line names exactly the two units.
  cost: one whole-history walk under the leg's 900 s ceiling in `tools/gate-legs.json`; its wall
  time here is UNVERIFIED by a run.
  permission: the leg runs one bounded `ls-remote` against `origin`, so the node needs the remote
  reachable.
- **AC2** — When `python tools/memory-tree/ratchet.py never-gains` runs, it exits 0 and prints one
  `widened` line for each of `TOOL-aTetheredBrood-46` and `TOOL-dBoundRoles-110`, each reading
  `admitted by` one of this build's two widen records.
  Red when: a row names a record that is untracked, names another key, or carries an empty Reason.
- **AC3** — When `grep -l 'brief-recorded-waiver' memory/builds/dPardonedBriefs/build/*-widen-*.md`
  runs, it lists two records, and `grep -h '^- \*\*Keys:\*\*' memory/builds/dPardonedBriefs/build/*-widen-*.md`
  prints one line holding `TOOL-aTetheredBrood-46` and one holding `TOOL-dBoundRoles-110`.
  Red when: one call carried both keys, so one record holds both.
- **AC4** — When `git diff --stat 222b73299 HEAD -- tools/ memory/builds/aTetheredBrood/
  memory/builds/dBoundRoles/ memory/builds/dClosedLoop/` runs, it prints nothing.
  Red when: the unit touched a path its non-goals rule out.

## 6. Gates

`brief-recorded` · `memory hygiene` · `build README slot contract` · `ratchet (never gains)` · `record-kinds` · `recall floor` · `recall floor arms`

The unit adds no arm. The full bar runs once after the build is complete.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft from brief `2026-12-03-prompt-TOOL-dPardonedBriefs-1-brief`,
  item 1. Grounded at `222b73299`. AC1 adds the WHOLE-mode observation the brief's acceptance
  needs, because RANGE mode does not judge either row.
- rev-2 · 2026-12-03 · §4: the member table's first two columns swapped, so no row leads with a
  foreign unit id that hygiene check 13 reads as this build's claim on it; owner: "Re-word the tables".

## 9. Reuse audit

The seam is `tools/memory-tree/ratchet.py#run_widen`, the waiver registry's one write door, which
writes through `tools/memory-tree/build_records.py#write_record`. Its precedent is the record
`2026-12-01-build-TOOL-dBoundRoles-111-widen-59` and aTetheredBrood's widen-7, widen-8 and widen-9.
`python tools/codebase-map/reuse_lookup.py` ranked `write_record` among its seams.

Recall terms used: `python tools/codebase-map/reuse_lookup.py "waive a closed unit whose build commit records no brief, through the ratchet widen door and its widen record"`
