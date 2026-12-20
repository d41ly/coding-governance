# TOOL-dWellOiledMachine-60 — the landing, its lease beat and its `landed` notice in one atomic push, and the commit queue's push through the same fence

**Status:** CLOSED · rev-5 · 2026-12-08 · node a · Tier-2 · base 0689e7fa · streams tooling · order 25 · advances TOOL-dWellOiledMachine-62

**Carries:** cl-dClosedLoop-0337@91e18a60 whole

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 |
| [2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md](../build/2026-10-26-build-TOOL-dWellOiledMachine-1-spec-stage-returns.md) | journal | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-61 |
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-60-deviation-601.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-60-deviation-601.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-60-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-60-acceptance-ledger.md) | journal | — |
| [2026-12-08-build-TOOL-dWellOiledMachine-60-widen-31.md](../build/2026-12-08-build-TOOL-dWellOiledMachine-60-widen-31.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-60-deviation-1525.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-60-deviation-1525.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-60-deviation-1526.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-60-deviation-1526.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-60-deviation-1527.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-60-deviation-1527.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-60-deviation-1528.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-60-deviation-1528.md) | deviation | — |
| [2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md](../prompts/2026-10-26-prompt-TOOL-dWellOiledMachine-1-spec-brief.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 |
| [2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-1-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dPlacedRequest-15 fences the lander's push with the holder's lease beat and leaves out the
`landed` notice and the commit queue's pushes, each to join "through the `fence` act" when it lands
(its §3). Separate pushes leave orphans: with the endpoint down after the main push, main says
landed, the lease still reads live and no mail is written (research P5). This unit carries the
lander's push to the default branch, the build's lease beat and its `landed` notice in one
`git push --atomic`, the push releasing nothing so the lease lives on for the Deploy items after it,
and routes the commit queue's branch push through the same fence (P40; the owner's FK-2-1).

## 2. Scope (IN)

- **S1** — The chain builder, `build_mail_chain <tip read> <message> [<message> ...]` in
  `tools/unattended/unattended.sh`: the commit-building half of KICK-dKeptSession-63 S12's
  `write_mail_ref` (`tools/unattended/unattended.sh#write_mail_ref`), the loop that builds one commit
  per message through `tools/unattended/unattended.sh#build_gov_commit`, extracted so that function
  calls it and then lands its last commit with
  `tools/unattended/unattended.sh#write_gov_ref <ref> <tip> <last> <lower commits...>`, its
  bytes and exit codes unchanged; it prints every commit of the chain in order, oldest first, one per
  line, and writes no ref, since `write_gov_ref` takes the lower commits as arguments and appends one
  feed line per landed commit, oldest first (KICK-dKeptSession-63 S12, S16). Observed by AC5.
- **S2** — The notice, `unattended.sh --mail landing <slug> <landed sha>`: builds, never pushes, the
  `landed` messages KICK-dKeptSession-7 S5 posts (`tools/unattended/unattended.sh#write_landed_notices`),
  one per dependent `loop_transition.py dependents --build=<slug>` lists, read through
  `tools/unattended/unattended.sh#run_loop_verb` as `write_landed_notices` reads them, each to `build:<dependent>`,
  kind `landed`, subject `landing <slug>`, body the landed sha and `pass` the sha's first eight hex
  digits, so each message carries the same eight id fields
  `tools/unattended/unattended.sh#derive_message_id` reads as that post's, each through
  KICK-dKeptSession-5's `tools/unattended/unattended.sh#build_gov_message`, chained by
  `build_mail_chain` on this session's mail ref tip read with one bounded fetch, and prints one
  line: `notice — <mail ref> <tip read or 0> <chain tip>`, the chain tip the last commit
  `build_mail_chain` prints, or `notice — none · <why>` with
  `RUN_CLAIMS` off, no session id or no dependent, exit 0 both ways and 2 when a message is refused.
  Observed by AC1, AC5.
- **S3** — The landing push: in `tools/push-main.sh`, after TOOL-dPlacedRequest-15 S3's fence read,
  `tools/push-main.sh#read_fence_line`, and before the verdict files are cleared, in
  `tools/push-main.sh#cmd_land` and in the attended landing given `--slug`, the lander runs S2 once
  per attempt for the sha it will push, so a `refenced` retry reads the mail tip afresh. On a
  `notice —` line, `tools/push-main.sh#write_effect_push`, the landing's one push, sends
  `git push --atomic "--force-with-lease=<lease>:<tip>" "--force-with-lease=<mail ref>:<mail tip>" <remote> <branch refspec> <beat>:<lease> <chain tip>:<mail ref>`,
  a mail ref the remote lacks expected absent, and once it lands each chain commit joins this node's
  change feed oldest first through `tools/push-main.sh#write_feed_success`, as the beat already does.
  On `notice — none` it pushes TOOL-dPlacedRequest-15's two refspecs; on `fence — none` it pushes the
  single refspec as that unit says. Observed by AC1, AC2.
- **S4** — The push releases nothing: `tools/push-main.sh#check_fence_beat` `<tip> <beat>`
  (TOOL-dPlacedRequest-15), which `read_fence_line` calls on every fence line, also
  refuses a beat whose record's `status` differs from the tip's or whose `renews` is not `no`,
  before anything is sent, printing `push-main: the landing beat must release nothing (<field>)`. So
  the lease lives on after the landing, and a build that dies between its landing and its close
  keeps a lease that expires or hands over by TOOL-dPlacedRequest-16 and -17's rules. Observed by
  AC3.
- **S5** — A failed landing push lands nothing of the three: the classes
  `tools/push-main.sh#derive_push_failure` prints hold (TOOL-dPlacedRequest-15 S4 and -29 S2), and
  its `unfenced` line names the three refspecs it sent, so a notice the remote refused reads as a
  landing that did not happen. Observed by AC2.
- **S6** — A re-run landing finds its sha already held: before S2 runs, a lander whose pushed sha
  equals the remote tip it read, the case `tools/push-main.sh#check_push_allow` reports as
  `already held` after a push, builds no beat and no notice and pushes nothing, so the first
  landing's notice is the only one. Observed by AC4.
- **S7** — The commit queue's push through the fence: TOOL-dWellOiledMachine-40's `run_build_push`
  in `commit_queue.py` runs `--lease fence build <slug>` once per push and, on a fence line, pushes
  `git push --atomic "--force-with-lease=<lease>:<tip>" <remote> HEAD:refs/heads/<branch> <beat>:<lease>`
  with the lease ref the lease store's `git-refs` adapter names (TOOL-dWellOiledMachine-55);
  `fence — none` pushes as that unit says, and a refusal pushes nothing and prints
  `build push — not pushed: lease refused`. Observed by AC6.
- **S8** — The documentation: the lander's header comment, the verbs guide's `--mail landing` row
  (`tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`), and
  `help/runtime.md`'s build-push section naming the fence. Observed by AC7.

## 3. Non-goals (OUT)

- The fence act, the beat's builder, the fenced push and its failure classes:
  TOOL-dPlacedRequest-15's, extended here by one refspec and one beat check.
- The release at `deploy.unlease` and the release arm a supervisor killed between land and unlease
  reds: dShippedRelease's (the owner's FK-2-1, W7-1).
- The mailbox, its messages and their ids: KICK-dKeptSession-5, -7 and -22. The `landed` post
  `verb_landed` makes after the landing finds each id held and writes none.
- The lease store point and its conformance fixture: TOOL-dWellOiledMachine-55.
- When the branch is pushed: TOOL-dWellOiledMachine-40's `build.push`.
- The door's writer binding and token-shape scan over the notice chain and the lease beat, which
  reach the remote in the lander's push rather than through `write_gov_ref`: handed to
  TOOL-dWellOiledMachine-58, whose `check_writer_binding` runs TOOL-dWellOiledMachine-57's payload
  scan.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-40` — `build.push` and `run_build_push`, the branch push S7 fences
- **consumes-from** `TOOL-dWellOiledMachine-55` — `point.lease-stores`, the store whose `git-refs` adapter names the lease ref and whose atomic-landing probe this push meets
- **hands-off** `TOOL-dWellOiledMachine-58` — `check_writer_binding`, which the landing's notice chain and lease beat pass before the push, since neither is written through `write_gov_ref`
- **consumes-from** external — built: TOOL-dPlacedRequest-15's `--lease fence` (`tools/unattended/unattended.sh#write_fence_beat`), fenced push (`tools/push-main.sh#read_fence_line`, `tools/push-main.sh#write_effect_push`), `tools/push-main.sh#check_fence_beat` and failure classes (`tools/push-main.sh#derive_push_failure`); -11's `tools/unattended/unattended.sh#build_gov_commit` and `tools/unattended/unattended.sh#write_gov_ref`; -16's hand-over and tombstone; KICK-dKeptSession-5's mail ref and `tools/unattended/unattended.sh#build_gov_message`, -7's `landed` notice (`tools/unattended/unattended.sh#write_landed_notices`), -22's `tools/unattended/unattended.sh#check_mail_duplicate` and -63's chained `tools/unattended/unattended.sh#write_mail_ref`
- **hands-off** `TOOL-dWellOiledMachine-79` — `run_build_push`'s fence (finding 16), which the spec audit's minors batch repairs

## 4. Design

### Evidence

- Probed at `d576303df`. TOOL-dPlacedRequest-15 is built: the landing's one push is
  `tools/push-main.sh#write_effect_push`, a single-ref `git push` with no fence and, with one, the
  refspec and the beat in one `--atomic` push under `--force-with-lease=<lease ref>:<tip>`, the beat
  then joining the feed through `tools/push-main.sh#write_feed_success`. `tools/push-main.sh#cmd_land`
  passes `HEAD:refs/heads/$def`, and the attended landing `refs/heads/$def:refs/heads/$def` with a
  fence and `$def` without. Each path reads the fence once per attempt through
  `tools/push-main.sh#read_fence_line` before it clears the verdict files, and a failed push is
  classified by `tools/push-main.sh#derive_push_failure` as `refused`, `unreachable`, `unchanged`,
  `refenced`, `fenced`, `unfenced` or `race`.
- `tools/push-main.sh#check_push_allow` already reports a push whose sha the remote held before it.
- The fence beat already carries `renews: no` and the tip's `witness`
  (`tools/unattended/unattended.sh#write_fence_beat`), and `check_fence_beat` checks only its parent.
- TOOL-dPlacedRequest-15 §3 names the release with `landed` and the commit queue as later joiners
  of its fence, through the `fence` act.
- `verb_landed` (`tools/unattended/unattended.sh#verb_landed`) is where KICK-dKeptSession-7 S5 posts
  the `landed` notice after the landing, through `#write_landed_notices` at both of its success exits,
  `--to build:<dep> --kind landed --subject "landing <slug>" --pass <first 8 of sha>`, and KICK-dKeptSession-22's `check_mail_duplicate` refuses a
  message whose id is already held.
- P5 measured one atomic push of main, lease and `landed` mail writing all three or none
  (`memory/builds/dClosedLoop/build/2026-10-19-build-PLAY-dClosedLoop-1-research-cloud-headless.md@8b16e422:41`);
  the owner's FK-2-1 kept the release out of the landing push, so the lease lives on.

### The landing, in order

| Step | Owner |
|---|---|
| 1. fetch, reconcile, mint, regen; the sha to push | the lander |
| 2. already held: report and stop | this unit (S6) |
| 3. `--lease fence build <slug>` → lease, tip, beat | TOOL-dPlacedRequest-15 |
| 4. `--mail landing <slug> <sha>` → mail ref, mail tip, chain tip | this unit (S2) |
| 5. `check_fence_beat`, with the release-nothing check | TOOL-dPlacedRequest-15, this unit (S4) |
| 6. clear the verdict files; one atomic push of three refspecs | the lander, this unit (S3) |
| 7. classify a failure, or record the landing | TOOL-dPlacedRequest-15 S4 |

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `build_mail_chain` | shell function | `build`, OK |
| `--mail landing` | verb | none |
| `notice —` | output line | none |

`build_mail_chain` was checked with `python tools/lexicon/lexicon.py --suggest build_mail_chain --as
py.function`, which printed OK.

### Migration

None: the notice's ids are KICK-dKeptSession-22's, and S2 builds each over the same eight id fields
`write_landed_notices` posts, `pass` the sha's first eight hex digits included, so a build landed
before this unit, whose notice was posted after its push, is never re-notified.

### Files touched (estimate)

- `tools/push-main.sh`
- `tools/push-main.test.sh`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`: AC5's arm
- `tools/unattended/VERBS.template.md`, rendered to `memory/guides/UNATTENDED-VERBS.md`
- `tools/runtime/commit_queue.py`
- `tools/runtime/selftest.py`: AC6's queue arm
- `tools/run-gates/selftest-budgets.txt`: the `runtime selftest` row, re-read for AC6's queue arm
- `tools/govkit/registry.toml`, rendered to `tools/gate-legs.json`: the `runtime selftest` row's `ceiling`, which
  units 40 and 55's arms outgrew
- `memory/guides/SESSION-KICKOFF.md`: the `last-audit` re-stamp, since `tools/gate-legs.json` is watched
- `help/runtime.md`
- `memory/LIVE.md`, `memory/backlog/TOOL.md`, `memory/builds/dWellOiledMachine/README.md`: the close
- `memory/map/generated/symbols.json`, `memory/map/generated/inventories.json` and `memory/map/generated/MAP.md`:
  re-rendered by `gen_map.py --write` when a symbol moves

### Alternatives rejected

- **The release in the landing push.** The owner's FK-2-1 chose "live until unlease": a release here
  would leave the Deploy items after the push unfenced.
- **Posting the notice after the push.** P5's orphan: main landed and no notice.
- **A second mail writer in the lander.** The record's format is the driver's; S1 extracts the
  builder so the lander asks the driver for the chain.

## 5. Production-readiness checklist

- security — the push writes the default branch, the lease ref and this session's own mail ref, each
  under its own `--force-with-lease`; no new credential path.
- perf / scale — one more bounded fetch of one mail ref per landing, one push.
- error / empty / loading states — no dependent or `RUN_CLAIMS` off reads `notice — none`, and the
  landing pushes the two refspecs; a refused message exits 2 before anything is pushed.
- observability — the `notice —` line and the `unfenced` or `fenced` line name every ref sent.
- risks — a remote refusing `--atomic` lands nothing, which TOOL-dPlacedRequest-15's `unfenced`
  class names with its remedy.
- testing — the fixture cases AC1 to AC6 and the arms in §7.
- migration — none.
- user docs — the verbs guide and `help/runtime.md` (S8).

## 6. Acceptance criteria

The fixture is a bare remote and two clones, `na` and `nb`, under `%TEMP%` with short names,
`RUN_CLAIMS` on, a build `fx` with one dependent `fy`, and `na`'s session holding `fx`'s build lease.

- **AC1** — When `bash push-main.sh --land --slug fx` lands from `na`, one push moves the default
  branch, `refs/gov/leases/fx/build` to a beat whose parent is the tip read, and `na`'s mail ref to
  a commit whose subject is `gov-mail fx/<id>` of kind `landed` to `build:fy`, all three read by
  `git ls-remote` after it.
  Red when: any of the three is written by a second push, or missing.
- **AC2** — When the remote's planted `pre-receive` refuses the mail ref, the landing exits 1
  printing `unfenced` and naming the three refspecs, and `git ls-remote` shows the default branch,
  the lease and the mail ref each at its value before the landing.
  Red when: the branch lands while the notice is dropped.
- **AC3** — When the lander is planted to build a beat with `status: released`, it exits before the
  push printing `the landing beat must release nothing (status)`; after AC1's landing,
  `--lease read build fx` shows the lease live, its epoch and status unchanged.
  Red when: a landing push writes a released lease.
- **AC4** — When `push-main.sh --land --slug fx` runs again after AC1, it prints `already held`,
  pushes nothing, and `fy`'s mailbox holds exactly one `landed` row for the sha.
  Red when: a second notice or a second beat is pushed.
- **AC5** — When `--mail landing fx <sha>` runs, it prints one `notice —` line and the remote gains
  no ref; and `--mail post` over a fixed input writes a ref byte-equal to its output before S1's
  extraction.
  Red when: the verb pushes, or the post's bytes move.
- **AC6** — When `nb` takes `fx`'s lease over after `na` read it, a lander stubbed to re-read the
  epoch and then push normally lands its stale write, which shows the case is live; the unstubbed
  `push-main.sh` in `na` exits 1 printing `fenced` and the branch is unchanged; and `na`'s queue
  push prints `build push — not pushed: lease refused`.
  Red when: the unstubbed lander or the queue lands a write after the take-over.
- **AC7** — When `grep -n -- "--mail landing"` runs over `VERBS.template.md`, and `grep -n "fence"`
  over the runtime kit's page `runtime.md`, each names the notice and the fenced branch push.
  Red when: either is missing.

## 7. Gates

`push-main self-test` · `unattended kit gate` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `tier2-review self-test` · `runtime selftest` · `runtime points registry` · `commit-keys selftest` · `runtime workspace fixtures` · `govkit acceptance matrix` · `govkit refusal join` · `govkit selftest` · `measure-legs selftest` · `policy fixtures` · `run-gates canary` · `run-gates gov canary`

New arm: tools/push-main.test.sh · covers AC1 AC2 AC3 AC4 AC6 · the three-refspec landing, a dropped notice, a released beat, a re-run and a take-over, staged against TOOL-dPlacedRequest-15's two-refspec lander · none
New arm: tools/unattended/unattended.test.sh · covers AC5 · the notice verb and the extracted builder, staged against a `write_mail_ref` that builds its own chain · none
New arm: tools/runtime/selftest.py · covers AC6 · the queue's fenced push after a take-over, staged against `run_build_push`'s unfenced push · none

## 8. Open questions

- **F1 — Where is the notice built?** (a) In the driver, `--mail landing`, the lander asking for the
  chain tip; (b) in the lander. (b) is a second writer of the mail record's format, which
  TOOL-dPlacedRequest-15 rejects for the beat on the same ground. Rung 3, the most capable option
  that keeps one writer. RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none
- **F2 — Does the re-run's held check come before or after the fence read?** (a) Before: a held sha
  builds nothing; (b) after, as today's check runs after the push. (b) would build and push a fresh
  beat and notice for a landing that already happened. Rung 1, the clause: "a re-run landing finding
  its SHA already held". RESOLVED (agent, 2026-10-26, delegated): (a). widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit round 1's
  promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-79.
- rev-3 · 2026-12-03 · §2 S1, S2 · §4 Evidence, Migration · §7 Gates · `build_mail_chain` prints every
  commit of the chain, oldest first; the notice builds each message over `write_landed_notices`' eight
  id fields, `pass` included, and its dependents read; `#verb_landed` and `#write_landed_notices` cited;
  the legs `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`,
  `scratch-guard self-test` and `tier2-review self-test` join the leg line, tripped by
  `tools/unattended/unattended.sh`, by the brief
  2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows 67, 68.
- rev-4 · 2026-12-05 · §7 · names the runtime selftest leg its files touched trip, by the brief 2026-12-05-prompt-TOOL-dWellOiledMachine-16-runtime-leg-brief.
- rev-5 · 2026-12-06 · §2 S1 to S6 · §3 Edges · §4 Evidence, Files touched · §7 · §10 · aligned with
  the built base: TOOL-dPlacedRequest-15's fenced push is `write_effect_push`, so S3 extends that
  one push with the notice's refspec and lease, runs S2 once per attempt beside
  `read_fence_line` for a `refenced` retry, and feeds the chain's commits as the beat is fed;
  `derive_push_failure`'s classes include `refenced`; the external parents are cited by symbol; the
  queue's arm moves to `tools/runtime/selftest.py`, the file the `runtime selftest` leg runs; Files
  touched gains the driver's suite, the arm and the close, and §7 is re-derived; every bare line
  citation re-cited by symbol or blob-pinned line; by the brief
  2026-12-06-prompt-TOOL-dWellOiledMachine-23-alignment-brief.

## 10. Reuse audit

The seams extended are TOOL-dPlacedRequest-15's fenced push, `tools/push-main.sh#write_effect_push`
with `tools/push-main.sh#read_fence_line`, `tools/push-main.sh#check_fence_beat` and
`tools/push-main.sh#derive_push_failure`, `tools/push-main.sh#check_push_allow`'s held branch, and
KICK-dKeptSession-63's `tools/unattended/unattended.sh#write_mail_ref`, whose builder this unit
extracts at its second caller rather than copying it. The probe `python tools/codebase-map/reuse_lookup.py "push the landing, the lease
beat and a landed notice in one atomic push"` ranked `resolveLease` (`tools/unattended/run-lease.js`),
`check_landed_facts_due` and `read_landing_commit` (`tools/unattended/lib-unattended.sh`) by name
stem; none pushes a ref. Scout C's cites of the lander's two push lines, its failure classifier and its held branch by line
no longer hold by number: both push lines now go through `write_effect_push`, as §4 Evidence cites by
symbol.

Recall terms used: `python tools/memory-recall/query.py "how does the lander push the landing with the
lease beat and landed notice atomically" --terms "fenced push atomic force-with-lease lease beat landed
notice lander push-main take-over epoch"`
