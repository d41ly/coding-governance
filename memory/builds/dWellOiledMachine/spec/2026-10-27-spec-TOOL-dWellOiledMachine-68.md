# TOOL-dWellOiledMachine-68 — the runlog and unattended Skills read their destination through `{skill_home}`, completing the install-target re-pointing

**Status:** CLOSED · rev-3 · 2026-12-05 · node a · Tier-2 · base 0689e7fa · streams tooling · order 8 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-68-deviation-681.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-68-deviation-681.md) | deviation | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-68-acceptance-ledger.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-68-acceptance-ledger.md) | journal | — |
| [2026-12-05-build-TOOL-dWellOiledMachine-68-red-fix-16.md](../build/2026-12-05-build-TOOL-dWellOiledMachine-68-red-fix-16.md) | red-fix | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-68-deviation-1567.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-68-deviation-1567.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-68-2-prompt-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-68-2-prompt-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-68-3-spec-writer.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-68-3-spec-writer.md) | log | — |
| [2026-12-05-prompt-TOOL-dWellOiledMachine-68-built-base-brief.md](../prompts/2026-12-05-prompt-TOOL-dWellOiledMachine-68-built-base-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-63-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-79 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Promoted from the spec audit of this build, round 1
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md`),
finding 28, item H5, at HIGH. TOOL-dWellOiledMachine-14 S7 re-points five rendered Skill rows to the
token `{skill_home}`, but the tree holds seven: the runlog and unattended kits' rows, their probes and
LF pins, and their adopters' hard-coded paths are left at `.claude/skills`. Those two Skills still land
there under any harness, and 14 S8's `--check-targets`, which refuses any `.claude/skills` value in a
descriptor, cannot pass on the tree as built. This unit re-points the remaining rows and adopters, so
the check's population comes from the tree and reads clean.

## 2. Scope (IN)

- **S1** — The runlog descriptor. In `tools/runlog/kit.toml`, the rendered row's `to`
  (`tools/runlog/kit.toml@f949bdb9:52`), the `adopted` outcome's `must_exist` probe
  (`tools/runlog/kit.toml@f949bdb9:87`) and the `lf_pin` `pattern`
  (`tools/runlog/kit.toml@f949bdb9:137`) spell `{skill_home}/runlog/SKILL.md`. Observed by AC1.
- **S2** — The unattended descriptor. In `tools/unattended/kit.toml`, the rendered row's `to`
  (`tools/unattended/kit.toml@852e460c:78`), the `render-failed-half-stamped` outcome's
  `must_not_exist` probe (`tools/unattended/kit.toml@852e460c:222`) and the `lf_pin` `pattern`
  (`tools/unattended/kit.toml@852e460c:496`) spell `{skill_home}/unattended/SKILL.md`. Observed by AC1.
- **S3** — The two adopters. `tools/runlog/adopt-runlog.sh` sets `SKILL_REL`
  (`tools/runlog/adopt-runlog.sh@76852b8d:66`) and `tools/unattended/adopt-unattended.sh` sets
  `SKILL_DIR` (`tools/unattended/adopt-unattended.sh@c3cd27dc:791`) from `GOV_SKILL_HOME`, defaulting
  to `.claude/skills` when run by hand. The seam is the `${GOV_SKILL_HOME:-.claude/skills}` default
  the five adopters unit 14 re-pointed already use, as `tools/drift-audit/adopt-drift-audit.sh` sets
  `SKILL_DIR`; govkit exports `GOV_SKILL_HOME` from `{skill_home}` to an adopter spawn at
  `tools/govkit/govkit.py#run_target_argv`. The `.gitattributes` instruction `adopt-unattended.sh`
  prints (`tools/unattended/adopt-unattended.sh@c3cd27dc:1206`) names the resolved path. Observed by
  AC2.
- **S4** — The count corrected where it is stated. TOOL-dWellOiledMachine-14's §4 Evidence counts six
  `.claude/` `to` rows and its §2 S7 five Skill rows; spec 14 is CLOSED and is not edited (F1). This
  spec's §4 Evidence states the count at this base, from `git grep -n 'to = ".claude/' -- '*kit.toml'`.
  Observed by AC3.

## 3. Non-goals (OUT)

- No change to the five rows 14 S7 already re-points, to `target_context` or to the settings row.
- No Codex install target: TOOL-dWellOiledMachine-14 §3 leaves those to dShippedRelease.
- No change to which file each kit renders.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-14` — the `{skill_home}` token seeded by `target_context`, `GOV_SKILL_HOME` and `harness.py --check-targets`, which this unit's rows and adopters use and which grades them
- **hands-off** `TOOL-dWellOiledMachine-90` — the Skills' `{skill_home}` destination, whose hard-coded readers and check 31 resolve through it (findings 27, 57)

## 4. Design

### Evidence

- `python tools/runtime/harness.py --check-targets` exits 1 at this base (bc2145b4e), printing
  `205 value(s) read, 6 refused`. It refuses the six values S1 and S2 re-point,
  `tools/runlog/kit.toml@f949bdb9:52,87,137` and `tools/unattended/kit.toml@852e460c:78,222,496`, and no
  other value. DERIVED: re-running the command re-derives it.
- The count S4 states. `git grep -n 'to = ".claude/' -- '*kit.toml'` prints three rows at this base:
  the two Skill rows S1 and S2 re-point and the settings row
  `tools/govkit/entries/settings-merge.kit.toml@1bb2cc3c:24`. `git grep -n 'to = "{skill_home}' -- '*kit.toml'`
  prints five, the Skill rows spec 14's §2 S7 re-pointed. So the tree holds eight `to` rows that land
  under `.claude/` for claude-code: seven Skill rows and one settings row, where spec 14's §4 Evidence
  counts six and its §2 S7 five Skill rows. DERIVED: the two commands re-derive them.
- The adopters hard-code the path: `tools/runlog/adopt-runlog.sh@76852b8d:66`
  `SKILL_REL=".claude/skills/runlog/SKILL.md"`, `tools/unattended/adopt-unattended.sh@c3cd27dc:791`
  `SKILL_DIR="$ROOT/.claude/skills/unattended"`.
- Spec 14's §2 S7 lists five rows and five adopters; its §2 S8 refuses any `to`, `probe` or `pattern`
  beginning `.claude/skills`, and reads each adopter's `${GOV_SKILL_HOME:-...}` default
  (`tools/runtime/harness.py#check_install_targets`).

### Files touched (estimate)

- `tools/runlog/kit.toml`, `tools/runlog/adopt-runlog.sh`
- `tools/unattended/kit.toml`, `tools/unattended/adopt-unattended.sh`

### Alternatives rejected

- **Exempting the two kits from `--check-targets`.** An exemption reads as coverage and leaves two
  Skills at a Claude-only path under every other harness.

## 5. Production-readiness checklist

- security — none changes: a token govkit seeds and a target cannot supply (14 S7).
- perf / scale — none.
- error / empty / loading states — an unresolved token is a govkit refusal, never a path
  (`tools/govkit/upgrade_steps.py#resolve_tokens` returns the missing names to its caller).
- observability — `--check-targets` names any remaining literal by file and line.
- risks — an adopter run by hand with no `GOV_SKILL_HOME` keeps `.claude/skills`, today's path.
- testing — AC1 to AC3 and the arm in §7.
- migration — none for claude-code targets: `{skill_home}` resolves to `.claude/skills` there.
- user docs — none beyond `help/runtime.md`'s install-target section, which 14 S9 writes.

## 6. Acceptance criteria

- **AC1** — When `git grep -n '"\.claude/skills' -- '*kit.toml'` runs after the unit, it prints
  nothing, and `python tools/runtime/harness.py --check-targets` exits 0 over the tree.
  Red when: a descriptor still spells `.claude/skills`, as the runlog and unattended rows do at this
  base.
- **AC2** — When `GOV_SKILL_HOME=.agents/skills bash tools/runlog/adopt-runlog.sh --scaffold` runs in a
  scratch target, the Skill lands at the runlog skill's SKILL.md, and with the variable unset at
  `.claude/skills/runlog/SKILL.md`; `adopt-unattended.sh` likewise for its Skill.
  Red when: an adopter writes `.claude/skills` with `GOV_SKILL_HOME` set.
- **AC3** — When `git grep -n 'to = ".claude/' -- '*kit.toml'` runs after the unit, it prints the
  settings row alone, the three rows this spec's §4 Evidence counts less the two S1 and S2 re-point,
  and `git grep -n 'to = "{skill_home}' -- '*kit.toml'` prints seven, §4's five and those two.
  Red when: a count §4 Evidence states disagrees with either command's output.

## 7. Gates

`runlog selftest` · `pre-push run-log line` · `run-gates run-log line` · `unattended kit gate` · `govkit selftest` · `policy fixtures` · `kit placeholders (a declared token its adopter substitutes)` · `memory hygiene` · `recall floor` · `recall floor arms`

The unattended kit's self-test suites are waived for this build's landing (README rule 8).

New arm: tools/runtime/selftest.py · covers AC1 · the check-targets case staged with one runlog row restored to `.claude/skills` · none

## 8. Open questions

- **F1 — Where is spec 14's `.claude/` `to` count corrected?** Spec 14 counts six rows and five Skill
  rows, and it is CLOSED at rev-7; a CLOSED spec is never edited. Options: (a) this spec's §4
  Evidence states the count at this base from `git grep -n 'to = ".claude/' -- '*kit.toml'`, S4 and
  AC3 read it there, and spec 14 leaves Files touched; (b) spec 14 takes a rev bump at this unit's
  pass. Option (b) edits a CLOSED spec. RESOLVED (agent, 2026-12-05, delegated): (a), by the build
  method's fork rule (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`)
  and the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-68-built-base-brief.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit round 1, finding 28 (H5).
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-1
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-90.
- rev-3 · 2026-12-05 · §2 · §4 · §5 · §6 · §8 · §10 · AC1 spells `tools/runtime/harness.py
  --check-targets` and §4 states the six values it refuses at this base, S4 and AC3 read the count in
  this spec's §4 and Files touched drops spec 14 (F1), S3 names the `GOV_SKILL_HOME` default seam and
  `run_target_argv`, and every bare line citation into code is re-cited, by the brief
  2026-12-05-prompt-TOOL-dWellOiledMachine-68-built-base-brief.

## 10. Reuse audit

The seam extended is TOOL-dWellOiledMachine-14's `{skill_home}` token and `GOV_SKILL_HOME`, applied to
the two kits its S7 left out; govkit's `resolve_tokens` (`tools/govkit/upgrade_steps.py#resolve_tokens`) already
resolves every `to`, probe and pin value. The probe
`python tools/codebase-map/reuse_lookup.py "resolve a kit's Skill install destination through a token"`
ranked `resolve`, `resolve_kit_dir`, `kit_rel` and `kit_dir`, none a Skill destination; the token is
unit 14's, so no other seam fits.

Recall terms used: `python tools/memory-recall/query.py "where does each kit render its Skill under a
harness" --terms "skill_home Skill destination kit descriptor adopter GOV_SKILL_HOME install target
harness adapter"`
