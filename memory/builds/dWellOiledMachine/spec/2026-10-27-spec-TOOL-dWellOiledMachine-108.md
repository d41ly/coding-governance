# TOOL-dWellOiledMachine-108 — the round-4 promotions audit's 22 medium and low findings, batched: the arm parse, liveness halves, scoped greps, stale figures and the ask's second row

**Status:** CLOSED · rev-7 · 2026-12-18 · node a · Tier-2 · base 0689e7fa · streams tooling · order 70 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-108-deviation-1081.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-108-deviation-1081.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-108-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-108-acceptance-ledger.md) | journal | — |
| [2026-12-17-build-TOOL-dWellOiledMachine-108-disposition-3.md](../build/2026-12-17-build-TOOL-dWellOiledMachine-108-disposition-3.md) | disposition | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-108-deviation-1549.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-108-deviation-1549.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-10-27-review-TOOL-dWellOiledMachine-98-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-98-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-4 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-95-spec-audit.md`)
exited CONVERGED with 22 confirmed findings below HIGH. BUILD-METHOD M4 promotes every one of them,
batched into ONE unit, and this is that unit. It closes, by report id:

- MEDIUM (11): 2, 3, 4, 5, 6, 14, 15, 23, 28, 32, 33.
- LOW (11): 7, 8, 9, 10, 16, 17, 18, 22, 25, 26, 27.

Several findings share a report item (M6: 14, 28; M7: 15, 32; L1: 7, 25; L3: 9, 17), and each keeps
its own scope item here. Finding 22 is taken at its skeptic's low grade, which binds. Each finding
takes the fix its skeptic judged SOUND, or the skeptic's corrected fix where the report marks the
finder's UNSOUND (finding 7). The findings land on specs 95, 96 and 97, so this unit repairs none in
particular and sits after every unit of the build. One unit, not two: findings 4, 10, 16 and 18 amend
spec 95, nine findings amend spec 96 and eleven spec 97, findings 10 and 18 amend both 95 and 97, and
every amendment moves this build's README rev cells, a generated render two halves would both write
(M6 clause 3).

## 2. Scope (IN)

Each item names its finding, its report item and the spec it amends. "Spec N takes a rev bump" means
spec N is amended by S23's route, its §9 line naming this unit and the finding; where the amended
text is itself a rev bump of a further spec, that further spec receives the corrected text when spec
N's own amendment lands at the same M2 cross-read.

- **S1** — Finding 2 (M1), on TOOL-dWellOiledMachine-96 S2 and S3. Spec 96 takes a rev bump whose S2
  returns the token "without a trailing `/`, only when `check_dir_shaped(token.rstrip("/") + "/")`
  holds", and whose S3 carries the same wording into 93 S3. Observed by AC1.
- **S2** — Finding 3 (M2), on 96 S3. Spec 96's S3 also rewrites 93 S3's join site to "`parse_spec_text`'s
  unit entry (`tools/memory-tree/gen_build_index.py:548`)" and 93 S3's Readers line to name
  `parse_spec_text` where it names `collect`. Observed by AC2.
- **S3** — Finding 4 (M3), on TOOL-dWellOiledMachine-95 S1 and S2, superseded here. Spec 95's S1
  would also have rewritten 90 AC2 to open "When `python tools/memory-tree/gen_build_index.py --write`
  re-renders the build README" in place of "When the same render runs", and added to 90's §6 a first
  line defining `<BASE>` as the build run's pinned `base:` fact in
  `memory/builds/dWellOiledMachine/RUN.md`; and its S2 would also have deleted 93 §4 Evidence's clause
  "the reading 90 AC1 moves to `no`". Spec 95 is CLOSED at d2c7b8609, and specs 90 and 93 with it,
  all frozen (P19), so the correction is recorded here and no pass writes those three specs.
  Observed by AC3.
  **Readers:** by name: `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-93.md`, the one spec spelling the clause, which stays frozen with it. by value: NO VALUE READERS — spec prose no program reads.
- **S4** — Finding 5 (M4), on TOOL-dWellOiledMachine-97 S2 and AC1. Spec 97 takes a rev bump whose
  AC1 counts the tree-wide glob only over spec 94's S14 and AC8 bullets,
  `awk '/^- \*\*(S14|AC8)\*\*/{p=1;print;next} /^- \*\*/{p=0} /^#/{p=0} p' <spec 94> | grep -c "tools/\*\*/\*.py"`,
  so S2's evidence line may record the probe with its literal glob. Observed by AC4.
- **S5** — Finding 6 (M5), on 96 S3. Spec 96's S3 has 93's AC7 fixture list
  `tools/memory-tree/gen_build_index.py` under Files touched in the arm-carrying spec as well, as 96
  AC2 already does, so one fixture is described one way. Observed by AC5.
- **S6** — Finding 14 (M6), on 96 S2 and AC1. Spec 96's S2 skips one leading interpreter token,
  `python`, `python3`, `bash`, `sh` or `node`, before taking the first token, and its AC1 gains the
  line `New arm: python3 tools/memory-tree/gen_build_index.py --selftest · s · none`, which prints
  `tools/memory-tree/gen_build_index.py`. Observed by AC6.
- **S7** — Finding 28 (M6), on 96 §3, §4 and AC3. Spec 96's §4 table replaces the row "a one-segment
  name such as `row_grammar.py --selftest` | 31 | `None`" with three rows: that row at 19, "an
  interpreter word, then a path | 7 | the path", and "a prose phrase naming a path later | 5 |
  `None`", MEASURED 2026-10-27; its §3 third non-goal names the 19 bare filenames and the 5 prose
  lines as a measured residual; and its AC3 also requires that no line whose first field, backticks
  removed, opens with an interpreter word and then a two-segment path yields `None`. Observed by AC7.
- **S8** — Finding 15 (M7), on 97 AC1. Spec 97's AC1 requires, before its bare-bash check,
  `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'` to
  exit 0, so the check cannot pass over files that do not exist. Each path sits inside single quotes,
  so the `spec tokens` paths join skips it before units 90 and 94 build the files. Observed by AC8.
- **S9** — Finding 32 (M7), on 97 S1. Spec 97's S1 gives the rewritten 94 AC8 and 90 AC20 the same
  liveness half, S8's quoted pathspec. Observed by AC9.
- **S10** — Finding 33 (M9), on 97 S1 and AC1. The class is any spawn whose argv's first element is
  the literal `bash`. Spec 97's S1 has 90 AC20 check it with the walk
  `python -c "import ast,sys;T=[(f,ast.parse(open(f,encoding='utf-8').read())) for f in sys.argv[1:]];[print(f,n.lineno) for f,t in T for n in ast.walk(t) if isinstance(n,(ast.List,ast.Tuple)) and n.elts and isinstance(n.elts[0],ast.Constant) and n.elts[0].value=='bash'];print('subprocess calls',sum(isinstance(c,ast.Call) and isinstance(c.func,ast.Attribute) and isinstance(c.func.value,ast.Name) and c.func.value.id=='subprocess' for f,t in T for c in ast.walk(t)))"`
  over `'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`, its code span on one line,
  in place of the line regex. The walk flags every List or Tuple literal whose first element is the
  constant `'bash'` wherever it sits: a direct argv, a variable or walrus target, an `args=` keyword,
  or the left operand of `+`. It exempts nothing, a `resolve_shell_argv` argument included, for the
  reason §4 gives. It prints `<file> <line>` per bare argv literal, then one last line,
  `subprocess calls <k>`, a liveness count modelled on `test_no_bare_bash_argv`
  (`tools/run-gates/measure_legs.py#test_no_bare_bash_argv`), which it leaves unchanged: that guard
  runs `tools/run-gates/measure_legs.py#scan_bare_bash` over every tracked `*.py` and `*.js`, reads a call's first argument only
  where the literal sits inline, and counts an unread population as a hit, while the walk reads every
  `bash`-led literal in the two files, one bound to a name and spawned later included, and expects `k`
  of 1 or more. Every consumer of the walk expects
  exactly that one line with `k` of 1 or more: 90 AC20; 94 AC8, for which 97 S1's clause runs 90
  AC20's walk over the same quoted pair in place of its `git grep` line and that line's unquoted
  pathspec, and whose 'expecting no output' in 97 S1 reads 'expecting exactly the line
  `subprocess calls <k>`'; and 97 AC1, which runs 90 AC20's walk, whose 'it prints nothing' reads 'it
  prints exactly the line `subprocess calls <k>`' and whose files, 'the supervisor and the door
  fixture, `supervise.py` and `door_fixture.py`', read the same quoted pair. 94 AC8 stages its red arm
  with six cases in a scratch copy of `supervise.py`: `['bash', 'x']`, a list whose `"bash",` sits on
  the next line, a tuple `("bash", "x")`, `cmd = ['bash', 'x']; subprocess.run(cmd)`,
  `subprocess.run(args=['bash', 'x'])` and `subprocess.run(['bash', 'x'] + y)`. The walk is spelled
  in 90 AC20 alone. Observed by AC10.
  **Mark:** re-pointed at rev-7 by the amendment tree's wave 5c: spec 90 is CLOSED, so 97 S1 records the walk as 90 AC20's supersession and is its one spelling among the specs; AC9, AC10 and AC12 read 97 S1 (F3).
- **S11** — Finding 23 (M8), on 96 S3. Spec 96's S3 has unit 93 state the first-field rule where the
  build order is derived: `derive_arm_suite_path`'s docstring and the `--new-spec` paragraph of
  `tools/memory-tree/README.md` say that the first path-shaped token of two or more segments in a
  `New arm:` line's first field, after one interpreter word, joins the build-order write set, and that
  a bare filename joins nothing; 93's Files touched gains `tools/memory-tree/README.md` and its §7 leg
  line gains `kit/dogfood doc parity`. The two spec templates are not edited (§8 F1); the M2
  cross-read that lands S11 appends to `memory/builds/dWellOiledMachine/RUN.md` the surfaced park
  entry F1 names. Observed by AC11.
- **S12** — Finding 7 (L1, the skeptic's corrected fix), on 97 AC1's third clause. Spec 97's AC1
  replaces `grep -c "door_fixture.py"` over spec 90 with a flattened slice of 90's AC20,
  `awk '/^- \*\*AC20\*\*/{p=1} /^- \*\*AC21/{p=0} p' <spec 90> | tr '\n' ' '`, piped to
  `grep -c 'tools/runtime/supervise.py'` and to `grep -c 'tools/memory-tree/door_fixture.py'`, each
  printing 1. Observed by AC12, AC22.
- **S13** — Finding 25 (L1), on 97 AC1 and §4. The same slice piped to `grep -c 'tools/\*\*'` prints
  0, and 97's §4 Evidence gains the sentence "The flattened AC20 slice of spec 90, piped to
  `grep -c 'tools/memory-tree/door_fixture.py'`, printed 0 on spec 90 as committed at 05ab0d1f8,
  before 97 S1's rewrite.", so the clause tells a skipped rewrite from a made one. Observed by AC12, AC22.
- **S14** — Finding 8 (L2), on 97 AC8. Spec 97's AC8 greps each of the seven leg names S16 lists over
  spec 94, each printing 1 or more. Observed by AC13.
- **S15** — Finding 9 (L3), on 96 §1. Spec 96's Goal states 244 annotated lines and cites §4's table
  for the figure. Observed by AC14.
- **S16** — Finding 17 (L3), on 96 §4 Alternatives rejected. Its first alternative states 244.
  Observed by AC14.
- **S17** — Finding 10 (L4), on 95 S1 and 97 §3 and S19. Spec 95's S1 text for 90's S1 would have
  ended with the sentence 'Its build-order rows are refreshed by TOOL-dWellOiledMachine-93's tree-wide
  re-render.', recorded here because spec 95 is CLOSED at d2c7b8609;
  spec 97's S19 deletes 94 S26's S1 clause and keeps
  its Files touched pointer; 97's consumes-from line to TOOL-dWellOiledMachine-94 gains S26, and 94's
  hands-off line to TOOL-dWellOiledMachine-97 gains S26 in the same rev bump of spec 94, so the edge
  keeps both ends. Observed by AC15.
- **S18** — Finding 16 (L5), on 95 AC3, superseded here. Spec 95's AC3 would have counted
  `grep -cE "design_lib.py|gen_build_index.py"`, printing 0. Spec 95 is CLOSED at d2c7b8609, so that
  count is recorded here and spec 95's AC3 stands as written. Observed by AC16.
- **S19** — Finding 18 (L6), on 95 §4 and 97 §4. Each citation of an OPEN spec the report names is
  rewritten by bullet label: in 97, 90's AC14 and AC23 bullets for "lines 85, 401, 402, 407 and 425",
  and 91's hands-off line to TOOL-dWellOiledMachine-94 for `spec-91.md:70`; in 95 they would have
  read 90's Files touched sub-head for `:316` and 90's AC1 bullet for `:367-369`, recorded here because
  spec 95 is CLOSED at d2c7b8609. Observed by AC17.
- **S20** — Finding 22 (L7, the skeptic's grade), on 96 S3. Spec 96's S3 also rewrites 93 S4's
  dispatch sentence to name the parse: "the first whitespace-delimited token of each `New arm:` line's
  first field, after one interpreter word, one trailing comma stripped, when it is a path of two or
  more segments (`design_lib.derive_arm_suite_path`)", and extends 93 AC5 to require
  `grep -c "derive_arm_suite_path" tools/workflows/unattended-unit.js` to print 1 or more. Observed by
  AC18.
- **S21** — Finding 26 (L8), on 97 S20 and AC14. Spec 97's S20 has the pass grep `## Dispositions`
  for `SEV · TOOL-dPlacedRequest-<id> ·` before appending, and append only when it is absent; its AC14
  reads 'prints exactly 1' in place of 'prints 1', and no count is added to its AC12. Observed by AC19.
- **S22** — Finding 27 (L9), on 97 S15. Spec 97's S15 rev bump of spec 93 drops S2's binding of
  `GATES_HEAD` into the checker, since `extract_gates`, its only reader, moves to `design_lib`; the
  comment at `tools/check-spec-tokens.py:363` is reworded to name `design_lib.read_spec_gates`.
  Observed by AC20.
  **Readers:** by name: `tools/check-spec-tokens.py`, which spells `GATES_HEAD` at its binding and its comment. by value: `tools/memory-tree/design_lib.py`, whose `read_spec_gates` reads the pattern once `extract_gates` moves there.
- **S23** — The route. Every rev bump above is made by the build run's main loop at BUILD-METHOD M2's
  cross-read, before its first code pass, in a spec pass whose commit touches specs 96 and 97 and
  whose subject names this unit and none of TOOL-dWellOiledMachine-90 to -94, before the amendments
  those two specs make are applied, by the route TOOL-dWellOiledMachine-95 §8 F1 takes. Spec 95 is
  CLOSED, so S3 and the spec-95 halves of S17 to S19 are recorded here and no pass writes it. At this
  unit's own pass, at order 70, nothing is written: the pass runs AC1 to AC23 and records them.
  Observed by AC21.

## 3. Non-goals (OUT)

- The HIGH item H1 and its ten findings: TOOL-dWellOiledMachine-98 to -107, one unit each.
- The report's left-shift gates and checklist entries: each finding here is closed by its own
  criterion, and a lint over specs or a checklist row is a separate mechanism (M2).
- No edit to `memory/TEMPLATE-SPEC.md` or `tools/memory-tree/SPEC-TEMPLATE.template.md` (§8 F1).
- No code written at this unit's pass: the code the amended specs describe is built by their units.
- The 5 prose arm lines S7 records stay outside the write set: their path is a fixture, a manifest or
  a directory as often as the suite.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-95` — S1's text for spec 90, S2, AC3 and §4 Evidence (S3, S17 to S19), which this unit supersedes here while spec 95 stays frozen
- **consumes-from** `TOOL-dWellOiledMachine-96` — §1, S2, S3, §3, §4, AC1 and AC3 (S1, S2, S5 to S7, S11, S15, S16, S20)
- **consumes-from** `TOOL-dWellOiledMachine-97` — S1, S2, S15, S19, S20, §3 Edges, §4 Evidence, AC1, AC8, AC12 and AC14 (S4, S8 to S10, S12 to S14, S17, S19, S21, S22)
- **consumes-from** `TOOL-dWellOiledMachine-98` — the ordering predicate AC21 calls
- **hands-off** `TOOL-dWellOiledMachine-109` — AC12, rewritten to grep the two full paths over 90's AC20 slice (round-5 promotions audit, finding 27)
- **hands-off** `TOOL-dWellOiledMachine-110` — S12, S13 and §6, which gain the joins, the exact §4 line and AC22 reading spec 97 (round-5 promotions audit, finding 4)
- **hands-off** `TOOL-dWellOiledMachine-111` — AC21, whose spec-97 clause becomes one predicate call per unit from 90 to 94 (round-5 promotions audit, finding 5)
- **hands-off** `TOOL-dWellOiledMachine-112` — S23, §4, §5's testing line and §6, which gain the fixture and AC23 that observe AC21's loop red (round-5 promotions audit, finding 29)
- **hands-off** `TOOL-dWellOiledMachine-115` — S8, S9, S10, S11, S21, §4, AC8, AC10, AC11, AC15 and AC19, amended before this unit's own amendments land (round-5 promotions audit, findings 3, 7, 10, 11, 12, 13, 15, 16, 23, 25, 30 and 32)

## 4. Design

### Evidence

Each finding's evidence is its row of the report's appendix, which its skeptic re-read and confirmed;
the items cite the clause they correct. Probes re-run for this spec at base `0689e7fa`, 2026-10-27:

- `derive_dir_segments` returns `[]` for a token without a trailing `/`
  (`tools/memory-tree/design_lib.py:567-585`), so a file path passes `check_dir_shaped` only with one
  appended (S1).
- `def parse_spec_text` is at `tools/memory-tree/gen_build_index.py:494`, `"writes"` is set at `:548`
  inside it, and `def collect(` is at `:1106` (S2).
- Spec 96's S2 parse, implemented over the 2496 lines of
  `git grep -h "^New arm:" -- 'memory/builds/*/spec/*.md'` with `check_dir_shaped`, returns `None`
  for 57 lines: 31 one-segment, 9 `none` and 17 with no separator, as 96's table says. Of the 31, 12
  carry a path-shaped token; with one interpreter word skipped, 7 of them yield the path and 5 stay
  `None`, each a prose phrase such as "a `namespace ban` leg over `tools/process-monitor/`" (S6, S7).
- `git grep -cE` of the bare-bash regex over `tools/**/*.py` hits 99 lines in 8 files, and neither
  `supervise.py` nor `door_fixture.py` is tracked at base (S8 to S10, S13).
- The walk above, re-run 2026-10-27 over scratch files, printed the direct list, the list held in a
  variable, the `args=` keyword, the walrus target, the `+` operand, the tuple and the list split
  across lines, then `subprocess calls 7`. Over `["bash.exe", "x"]` and `[BASH, "x"]` it printed only
  the count line. Over `subprocess.run(resolve_shell_argv(["bash", "x"]))`, and over the same call
  with the list held in a variable, it printed one line each, and over
  `subprocess.run([resolve_bash(s), s])` only the count line. Over `tools/run-gates/held_halves.py`
  at 63dbec5e8 it printed lines 129, 516, 518, 519, 520 and 543, then `subprocess calls 1`: line 129
  is a row argv, `["bash", SHIM, "--leg"] + list(...)`, that reaches a spawn later, and lines 516 to
  543 are self-test fixture rows and a comparison literal that are never spawned, the last 'does not
  check' bullet's class.
- The walk exempts nothing because it tests literals, not calls: 90 S20 prescribes `resolve_bash()`,
  whose call leads the argv and is not a literal, so the one prescribed form passes and a `bash`-led
  literal handed to `resolve_shell_argv`, inline or held in a variable, is flagged. Read at HEAD
  2026-12-17, `resolve_shell_argv` (`tools/govkit/upgrade_steps.py#resolve_shell_argv`) refuses when no bash
  resolves rather than returning a bare `bash`, so that flag is a red the walk keeps to stay one
  literal test, not a spawn it catches (S10).
- From the repository root, `git ls-files --error-unmatch lib-unattended.sh` exits 1 and
  `git ls-files --error-unmatch tools/unattended/lib-unattended.sh` exits 0, measured 2026-10-27: a
  bare pathspec matches only a file at the root (S8).
- `memory/TEMPLATE-SPEC.md:283-288` and its kit copy at the same lines say the `covers` field is the
  one part of an arm line a checker reads; the build README's `may: PLAY-dClosedLoop-3` grants only
  the carrier changes the build's own chain clauses name, and dWellOiledMachine's row names no spec
  template (S11).
- The flattened AC20 slice of spec 90, as committed at 05ab0d1f8, prints 0 for each full path and 1
  for each bare name, so AC12's full-path counts read red before 97 S1's rewrite and bare-name counts
  could not (S12, S13).
- 97 S16 lists seven legs and 97 AC8 greps three (S14).
- 96's table rows read 141, 75 and 28, which sum to 244, against 274 in 96's §1 Goal and its first
  rejected alternative (S15, S16).
- 94 S26 rev-bumps 90's S1 and Files touched, 95 S1 sets 90's S1, and 97's consumes-from line to 94
  omits S26 (S17).
- `GATES_HEAD` is defined at `tools/check-spec-tokens.py:343`, named in the comment at `:363`, and
  read only inside `extract_gates` at `:531` (S22).

### Fixture

AC23 cuts this script out of the spec, from its `eval` line to its `run unamended` line, and runs
it: AC21's loop, read from AC21 itself, beside the single call AC21 made before
TOOL-dWellOiledMachine-111, on a scratch history where the amendment of spec 97 lands after unit
92's build commit and before unit 94's.

```bash
eval "$(sed -n '/^check_amended_before_built() {/,/^}/p' memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-98.md)"
export LIB="$PWD/tools/unattended/lib-unattended.sh"
l=$(awk '/^- \*\*AC21\*\*/{p=1} /^- \*\*AC22\*\*/{p=0} /^## 7\./{p=0} p' memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-108.md | tr -s '\n ' ' ' | grep -o 'for n in [^`]*done')
[ -n "$l" ] || { echo "no loop in AC21"; exit 1; }
fx=$(mktemp -d "$(cygpath -u "$TEMP")/abb108.XXXXXX"); trap 'cd /; rm -rf "$fx"' EXIT
git init -q "$fx"; cd "$fx" || exit 1
git config user.email fx@fx; git config user.name fx; git config core.autocrlf false
s=memory/builds/dWellOiledMachine/spec; mkdir -p "$s"
c() { git add -A; git commit -qm "$1"; }
echo 1 > "$s/x-TOOL-dWellOiledMachine-97.md"; c "spec(dWellOiledMachine): TOOL-dWellOiledMachine-97"
echo 1 > "$s/x-TOOL-dWellOiledMachine-108.md"; c "spec(dWellOiledMachine): TOOL-dWellOiledMachine-108"; git tag floor
am() { printf '## 9.\n- a · TOOL-dWellOiledMachine-108\n' >> "$s/x-TOOL-dWellOiledMachine-97.md"; c "spec(dWellOiledMachine): TOOL-dWellOiledMachine-108 amends spec 97"; }
ps() { mkdir -p tools; echo p >> "tools/x$1.py"; c "build(dWellOiledMachine): TOOL-dWellOiledMachine-$1 built"; }
run() { r=$(eval "$l" | tr '\n' ' '); check_amended_before_built 97 108 94; echo "$1 [${r% }] old $?"; }
git checkout -q -B ordered floor; am; for n in 92 91 90 93 94; do ps $n; done; run ordered
git checkout -q -B late floor; ps 92; am; for n in 91 90 93 94; do ps $n; done; run late
git checkout -q -B unamended floor; for n in 92 91 90 93 94; do ps $n; done; run unamended
```

The passes run in build order, unit 92 first, as orders 31, 56, 65, 66 and 67 put them. `old` is the
exit status of the single call. Each amendment writes a §9 line naming this unit, the content the
predicate reads (TOOL-dWellOiledMachine-98 S4). Since wave 5a AC21's loop holds unit 94 alone (§8
F2), so the loop and the single call agree: the `late` history, whose amendment precedes unit 94's
build, reads as ordered, and the `unamended` one names 94.

### What the walk does not check

- An argv whose first element is not the literal `'bash'`: a name such as `BASH`, `'bash.exe'`, or a
  path to bash.
- A command string run with `shell=True`, `os.system` or `os.exec*`.
- A `bash`-led literal that is never spawned, such as a list of candidate names or a self-test's
  fixture rows, which it flags as a false red that surfaces as a deviation and passes nothing wrong.

### Files touched (estimate)

- `memory/builds/dWellOiledMachine/RUN.md` (the surfaced park entry S11 appends)
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-96.md`
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-97.md`
- `memory/builds/dWellOiledMachine/README.md` (re-rendered by
  `python tools/memory-tree/gen_build_index.py --write`, since two rev cells move)

### Alternatives rejected

- **Two batches.** Spec 95 and spec 97 each take items from finding 10 and finding 18, so any split by
  spec shares an item, and every split shares the README render (§1).
- **The first path-shaped token of the first field, whatever precedes it (S6).** On the 5 prose lines
  it returns `tools/gate-legs.json`, a fixture's home or a directory rather than the suite.
- **The rev bumps at this unit's own pass.** It is order 70, after every unit it corrects has built.

## 5. Production-readiness checklist

- security — N/A — spec text and criteria change.
- perf / scale — N/A — no runtime path.
- error / empty / loading states — S8 and S9 make an absent file a red rather than an empty pass.
- observability — S7's table names what the parse leaves out.
- risks — a build run that skips M2's cross-read builds units 90 to 97 on the uncorrected text; AC21
  is red at this unit's pass in that case.
- testing — AC1 to AC23.
- migration — none.
- user docs — none: no verb or key a user types changes.

## 6. Acceptance criteria

`<spec N>` is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-N.md`, and
`<X of spec N>` is the bullet labelled X of that spec, from its label to the next column-0 `- **`
label or heading, flattened with `tr -s '\n ' ' '`. Each `python -c` call runs from
`tools/memory-tree/` and imports `design_lib`; every other command runs from the repository root, and
the predicate is loaded as TOOL-dWellOiledMachine-98 §6 states. Each criterion runs at this unit's
pass, after units 90 to 97 have built.

- **AC1** — When `grep -c 'check_dir_shaped(token.rstrip("/") + "/")'` runs over `<spec 96>`, it
  prints 2 or more, and `python -c` printing `derive_arm_suite_path` over
  `New arm: tools/memory-tree/design_lib.py · covers AC1 · s · none` prints the path with no slash.
  Red when: a file path is tested as-is and every arm returns `None`.
- **AC2** — When `<S3 of spec 96>`, which records spec 93's S3, is piped to
  `grep -c "parse_spec_text"`, it prints 1 or more, and piped to `grep -c "collect"` it prints 0.
  Red when: the join site is named two ways.
- **AC3** — When `<S3 of spec 108>` is piped to `grep -c "gen_build_index.py --write"`, to
  `grep -c "a first line defining"` and to `grep -c "the reading 90 AC1 moves to"`, each prints 1.
  Red when: 90 AC2 has no command, or the superseding S3 drops the `<BASE>` line or 93's stale
  Evidence clause.
- **AC4** — When `awk '/^- \*\*(S14|AC8)\*\*/{p=1;print;next} /^- \*\*/{p=0} /^#/{p=0} p' <spec 94> | grep -c "tools/\*\*/\*.py"`
  runs, it prints 0, and `<AC1 of spec 97>` piped to `grep -c "S14|AC8"` prints 1.
  Red when: the glob count reads the whole spec, evidence included.
- **AC5** — When `<S3 of spec 96>`, which records spec 93's AC7 fixture, is piped to
  `grep -c "gen_build_index.py"` and to `grep -c "(its selftest)"`, each prints 1 or more.
  Red when: the arm-carrying fixture spec names no Files touched and the render reads `unknown`.
- **AC6** — When `python -c` prints `derive_arm_suite_path` over
  `New arm: python3 tools/memory-tree/gen_build_index.py --selftest · s · none`, it prints
  `tools/memory-tree/gen_build_index.py`, and `grep -c "New arm: python3 tools/memory-tree/gen_build_index.py "`
  over `<spec 96>` prints 1 or more.
  Red when: an interpreter word is taken as the suite and the line yields `None`.
- **AC7** — When `python -c` runs `derive_arm_suite_path` over every line
  `git grep -h "^New arm:" -- 'memory/builds/*/spec/*.md'` prints, it prints 0 for the lines yielding
  `None` whose first field, backticks removed, opens with `python`, `python3`, `bash`, `sh` or `node`
  and then a token of two or more segments; and `grep -c "an interpreter word, then a path"` over
  `<spec 96>` prints 1.
  figure: 0 is the bound; the line set is DERIVED from the tree at observation time.
  Red when: an interpreter-led suite path is dropped, or the table still files it as a bare name.
- **AC8** — When
  `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`
  runs, it exits 0, and `<AC1 of spec 97>` piped to `grep -c "error-unmatch"` prints 1.
  Red when: either file is absent and the bare-bash check passes over nothing, or a pathspec names a
  bare filename, which matches only a file at the repository root.
- **AC9** — When `<AC8 of spec 94>` and `<S1 of spec 97>`, which records 90's AC20, are each piped
  to `grep -c "error-unmatch"`, each prints 1.
  Red when: the rewritten criteria carry no liveness half.
- **AC10** — When 97 S1's walk runs over
  `'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`, it prints exactly one line,
  `subprocess calls <k>` with `k` of 1 or more; over a scratch copy of `'tools/runtime/supervise.py'`
  holding S10's six staged cases it prints six `<file> <line>` lines before that one; over a scratch
  file whose only spawn is `subprocess.run([resolve_bash(s), s])` it prints only
  `subprocess calls 1`, and over one whose only spawn is
  `subprocess.run(resolve_shell_argv(["bash", "x"]))` it prints one `<file> <line>` line before it;
  `grep -c "isinstance(n,(ast.List,ast.Tuple))"` prints 1 over `<spec 97>` and 0 over `<spec 94>`,
  `grep -c "not in ok"` prints 0 over `<spec 97>`, and the first count prints 0 over
  `<AC1 of spec 97>`.
  Red when: a variable-held, keyword or concatenated argv passes, a `resolve_shell_argv` form passes,
  the `resolve_bash` form reads as bare, or the walk is spelled in two specs.
- **AC11** — When `grep -c "joins the build-order write set" tools/memory-tree/README.md` runs, it
  prints 1, and `python -c` printing `design_lib.derive_arm_suite_path.__doc__` prints text naming
  `bare filename`; and
  `awk '/^## 7\./{p=1;next} /^## 8\./{p=0} p' <spec 96> | grep -c "kit/dogfood doc parity"` prints
  1, and `awk '/^### Files touched/{p=1;next} /^#/{p=0} p' <spec 96> | grep -c "tools/memory-tree/README.md"`
  prints 1, spec 96 carrying the §7 leg and the Files touched row S11 gives the code unit 93 built.
  Red when: the rule is stated nowhere an author or adopter of the kit reads.
- **AC12** — When `awk '/^- \*\*S1\*\*/{p=1} /^- \*\*S2\*\*/{p=0} p' <spec 97> | tr '\n' ' '`, the
  AC20 97 S1 records for spec 90, is piped to `grep -c 'tools/runtime/supervise.py'` and to
  `grep -c 'tools/memory-tree/door_fixture.py'`, each prints 1, and piped to `grep -c 'tools/\*\*'` it
  prints 0.
  Red when: 97 S1's record of 90's AC20 was skipped, so no slice names the two full paths.
- **AC13** — When `grep -c` runs over `<spec 94>` for each of `shell hygiene (a fork spent on builtin work)`,
  `shell hygiene (a loop fed by a command substitution)`, `shell hygiene (a location probe asked from a moved directory)`,
  `shell hygiene (a fixed-name temp renamed into place)`, `spawn budget (forks per hot entrypoint)`,
  `unattended skill size` and `template size <=48KiB`, each prints 1 or more, and `<AC8 of spec 97>`
  names all seven.
  Red when: a leg S16 adds is dropped from 94's leg line and AC8 still passes.
- **AC14** — When `grep -c "274"` runs over `<spec 96>`, it prints 0, and `grep -c "244"` prints 2 or
  more.
  Red when: the annotated-line figure is stated two ways.
- **AC15** — When `<S17 of spec 108>` is piped to `grep -c "tree-wide re-render"`, it prints 1;
  `<S26 of spec 94>` piped to `grep -c "S1 and Files touched"` prints 0; and the consumes-from line of
  `<spec 97>` naming TOOL-dWellOiledMachine-94 and the hands-off line of `<spec 94>` naming
  TOOL-dWellOiledMachine-97 each name `S26`.
  Red when: two units write 90's S1, or an edge omits S26.
- **AC16** — When `<S18 of spec 108>` is piped to `grep -c "design_lib.py|gen_build_index.py"`, it
  prints 1, and `awk '/^### Files touched/{p=1;next} /^#/{p=0} p' <spec 90> | grep -cE "design_lib.py|gen_build_index.py"`
  prints 0.
  Red when: `gen_build_index.py` stays in 90's Files touched and AC3 passes.
- **AC17** — When `grep -c "spec-91.md:70"` and `grep -c "85, 401, 402, 407 and 425"` run over
  `<spec 97>`, each prints 0, and `<S19 of spec 108>` piped to `grep -c "90's Files touched sub-head for"`
  prints 1.
  Red when: a line-number citation of an OPEN spec stays one line off, or the superseding S19 drops
  spec 95's bullet-label citations.
- **AC18** — When `grep -c "derive_arm_suite_path" tools/workflows/unattended-unit.js` runs, it prints
  1 or more, and `<S3 of spec 96>`, which records spec 93's dispatch sentence, piped to
  `grep -c "derive_arm_suite_path"` prints 1.
  Red when: the dispatch sentence and the render read one arm line by two rules.
- **AC19** — When `grep -c "· HIGH · a second write_node_lock" memory/builds/dPlacedRequest/BACKLOG.md`
  runs, it prints exactly 1, and `<S20 of spec 97>` piped to `grep -c "## Dispositions"` prints 1;
  and `<AC14 of spec 97>` piped to `grep -c "exactly 1"` prints 1, and `<AC12 of spec 97>` piped to
  `grep -c "SEV · "` prints 0.
  Red when: a re-run of unit 92's pass appends a second disposition row.
- **AC20** — When `grep -c "GATES_HEAD" tools/check-spec-tokens.py` runs, it prints 0.
  Red when: the checker keeps a binding nothing reads.
- **AC21** — When `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 96> | tr -s '\n ' ' '` is piped
  to `grep -c "TOOL-dWellOiledMachine-108 S1, S2, S5"`, it prints 1, when
  `for c in cd9a7e690 01fb6edd9 9a3f2457e eba3fa9b6; do git merge-base --is-ancestor 24ceb3147 $c || echo $c; done`
  runs, it prints nothing, when `awk '/^## 9\./{p=1;next} /^## 10\./{p=0} p' <spec 97> | tr -s '\n ' ' '`
  is piped to `grep -c "TOOL-dWellOiledMachine-108's spec-97 items"`, it prints 1, and when
  `for n in 94; do check_amended_before_built 97 108 $n || echo $n; done` runs, it prints nothing.
  Red when: spec 96's or spec 97's revision log records no amendment by this batch, unit 95's
  amendment is not an ancestor of one of unit 90's build commits, or this batch's amendment of spec
  97 lands after unit 94's build commit and the loop prints 94.
  figure: 24ceb3147, unit 95's amendment of specs 90 and 93, and unit 90's four build commits are
  PINNED, read 2026-12-17.
- **AC22** — When `<AC1 of spec 97>` is piped to `grep -cF "tr '\n' ' '"` and to
  `grep -c "grep -c 'tools/memory-tree/door_fixture.py'"`, each prints 1, and
  `awk '/^## 4\./{p=1;next} /^## 5\./{p=0} p' <spec 97> | tr -s '\n ' ' ' | grep -c "printed 0 on spec 90 as committed at 05ab0d1f8"`
  prints 1.
  Red when: S12's slice or S13's base line is missing from spec 97.
- **AC23** — When
  `sed -n '/^### Fixture/,/^### /p' <spec 108> | sed -n '/^eval/,/run unamended$/p;/run unamended$/q' | bash`
  runs from the repository root, it prints `ordered [] old 0`, `late [] old 0` and
  `unamended [94] old 1`.
  fixture: a git repository in a fresh `abb108.XXXXXX` under `%TEMP%` directory, removed when the
  script exits.
  Red when: AC21's loop reads an unamended history as ordered, or an amendment landed before unit
  94's build commit as late.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms` · `tier2-review self-test` · `policy fixtures`

No arm is added or moved at this unit's pass: each criterion is a probe or a grep, and the arms the
amended units declare stay on their own §7 lines.

## 8. Open questions

- **F1 — Where is the first-field rule stated for authors (finding 23)?** (a) in
  `memory/TEMPLATE-SPEC.md` and its kit copy, the report's fix; (b) in `derive_arm_suite_path`'s
  docstring and the kit README's `--new-spec` paragraph, which are not carriers; (c) nowhere. (a)
  changes a governance carrier (BUILD-METHOD M11 lists the spec template), which M3 veto 2 reserves to
  the owner, and the `may:` grant `PLAY-dClosedLoop-3` covers only carriers this build's chain clauses
  name, and they name no spec template. (c) leaves the finding open. (b) survives and states the rule
  where the build order is derived and where an adopter of the kit reads about specs. RESOLVED (agent,
  2026-10-27, delegated): (b); (a) is recorded at the M2 cross-read that lands S11, as a surfaced
  park entry in the run-state file naming the two template paragraphs, so the wrap-up offers it to
  the owner. widens: none · relaxes: none
- **F2 — How is AC21 settled, whose calls name units 90 to 93 as built?** Unit 90 built at
  cd9a7e690, 91 at 68853f15f and 93 at 4ab47571e, all CLOSED; unit 92 is WONTDO, retired as moot by
  RUN.md's rescope entry of 2026-12-13T08:29:02Z. This batch's amendments of specs 96 and 97 landed
  at c5e8c0b12, the wave 4b and 4c pass, after all three build commits, so `96 108 93` and `97 108
  $n` for 90, 91 and 93 can only read red, and for 92 can never hold. The ordering was missed
  because the amendment tree's spec passes ran after the run had already built units 90, 91 and 93,
  so M2's cross-read did not precede those code passes. What the amendments correct is spec text:
  the corrections of specs 96 and 97 reach units 90, 91 and 93 only through those specs' own
  amendments of CLOSED specs, which specs 96 and 97 owe as supersessions, written by wave 5b. (a)
  For 91, 92 and 93's calls and `96 108 93`, rewrite each clause as the observation that the
  amending revision line is recorded in spec 96 or 97, drop 92 from the loop as moot, and keep `97
  108 94`, which can hold; (b) keep the calls, which can only read red; (c) delete AC21. RESOLVED
  (agent, 2026-12-17, delegated): (a); the pinned 24ceb3147 clause stays, since unit 95's amendment
  is an ancestor of unit 90's four build commits, read 2026-12-17.
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F3 — Where do AC2, AC3, AC5, AC9 to AC12 and AC18 read, whose text was to land in CLOSED specs
  90 and 93?** Spec 90's AC2 and AC20 and spec 93's S3, AC5, AC7, §7 and Files touched are frozen
  (P19): TOOL-dWellOiledMachine-97 S1 records 90's AC20, TOOL-dWellOiledMachine-96 S3 records spec
  93's parse, fixture, dispatch sentence and rule, and this spec's S3 records 90's AC2. A clause
  grepping spec 90 or 93 for that text can only read red, or reads frozen text no pass can change.
  (a) each clause reads the live item carrying the superseding text, 97 S1, 96 S3 and spec 96's §7
  and Files touched, or this spec's S3; (b) keep the clauses, red-only; (c) delete them. (a) keeps
  each observation where the text now lives; AC16 keeps its count over spec 90's Files touched,
  which reads the frozen text as it stands. RESOLVED (agent, 2026-12-17, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the round-4 promotions audit's 22 medium and low findings
  batched.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-5
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-109, TOOL-dWellOiledMachine-110, TOOL-dWellOiledMachine-111, TOOL-dWellOiledMachine-112, TOOL-dWellOiledMachine-115.
- rev-3 · 2026-12-03 · §6 AC6 · the grep over spec 96 re-spelled to match its `New arm:` line without
  the suite's `--selftest` word, so the observation names no suite, by the brief
  2026-12-03-prompt-TOOL-dWellOiledMachine-45-reground-brief and the record
  2026-12-03-build-TOOL-dWellOiledMachine-1-asbuilt-crosscheck, rows none.
- rev-4 · 2026-12-17 · S8 to S13, S17, S21, S23, §3, §4, §5, §6 AC8, AC10 to AC12, AC15, AC19, AC21
  to AC23, §10 · the amendment tree's wave 3b spec pass applies, in roster order, the round-5
  promotions audit's units: TOOL-dWellOiledMachine-109 (finding 27: AC12 greps the two full paths),
  TOOL-dWellOiledMachine-110 (finding 4: S13 spells 97's §4 sentence, S12 and S13 join AC22, AC22
  reads spec 97), TOOL-dWellOiledMachine-111 (finding 5: AC21's spec-97 clause loops over units 90
  to 94), TOOL-dWellOiledMachine-112 (finding 29: §4's `### Fixture`, AC23, and AC1 to AC23 in S23
  and §5) and TOOL-dWellOiledMachine-115 (findings 3, 7, 10, 11, 12, 13, 15, 16, 23, 25, 30 and 32:
  S8, S9, S10 and AC8 quote the two fixture paths, AC8's red case names a bare pathspec, S10 runs the
  widened walk with its count line and six staged cases, AC10 is 115 §4's text, §4 gains the
  pathspec, slice and walk Evidence lines and `### What the walk does not check`, S21 and AC19 move
  the exact count to 97 AC14, S17 and AC15 key on `tree-wide re-render`, S11 and Files touched name
  `RUN.md`, AC11 reads spec 93's §7 and Files touched, the hands-off line to
  TOOL-dWellOiledMachine-115 gains S8 and S9). Later units land on earlier units' text: AC22 and
  AC23 follow 111's AC21, and 115 leaves AC12, AC21 and S23 as 109, 111 and 112 set them. M3 folds:
  115 S10 and S11 cite `test_no_bare_bash_argv` at `tools/run-gates/measure_legs.py@05ab0d1f8:2682`
  as a guard over its own `__file__` asserting `calls >= 3`, and `resolve_shell_argv` at
  `tools/govkit/govkit.py@05ab0d1f8:1200` as returning a bare `bash`; read at HEAD 2026-12-17, the guard is at `:3051` and runs `scan_bare_bash` over every
  tracked file, and `resolve_shell_argv` is `tools/govkit/upgrade_steps.py#resolve_shell_argv` and refuses, so
  S10, §4 Evidence and §10 state them as read, keeping 115's decisions: the count line, and a walk
  that exempts nothing. The reason 115 S11 points at in §4 is set as its own Evidence bullet. 108's
  consumes-from line to TOOL-dWellOiledMachine-97 gains AC14, which S21 and AC19 now read.
- rev-5 · 2026-12-17 · S3, S17, S18, S19, S23, §3, §4, §6, AC3, AC15, AC16, AC17, AC21 · the
  amendment tree's wave 4a spec pass applies the supersession rule to this unit's spec-95 items:
  TOOL-dWellOiledMachine-95 is CLOSED at d2c7b8609, so S3, S18 and the spec-95 halves of S17 and S19
  become a supersession carried here, S23's pass touches specs 96 and 97 only, Files touched drops
  spec 95, S3's Readers clause names the clause spec 93 keeps, the fixture loads the predicate from spec 98, its one home,
  AC3, AC15, AC16 and AC17 read this spec's S3, S17, S18 and S19 where they read the superseded text,
  and AC21's spec-95 call reads unit 95's amendment 24ceb3147 as an ancestor of unit 90's four build
  commits. The spec-96 and spec-97 items stand for waves 4b and 4c
  (2026-12-17-prompt-TOOL-dWellOiledMachine-98-spec-pass-brief).
- rev-6 · 2026-12-17 · §4, §6, AC21, AC23, §8 · the amendment tree's wave 5a settles the ordering
  criteria whose built unit is CLOSED or WONTDO: AC21's calls for units 90, 91, 92 and 93 can only
  read red, so by F2 they become revision-log observations, 92 leaves the loop as moot and 94 stays;
  the fixture's amendment writes a §9 line naming this unit, the content spec 98's predicate now
  reads, and AC23 states the counts it prints
  (2026-12-17-prompt-TOOL-dWellOiledMachine-98-ordering-brief).
- rev-7 · 2026-12-17 · S10, §6 AC2, AC3, AC5, AC9 to AC12, AC18, §8 · the amendment tree's wave 5c
  applies the wave 5c brief's item 4: specs 90 and 93 are CLOSED, so AC2, AC5, AC11 and AC18 read
  96 S3 and spec 96's §7 and Files touched, AC9, AC10 and AC12 read 97 S1, the walk's one home, and
  AC3 reads this spec's S3; S10 carries a mark saying so (F3)
  (2026-12-17-prompt-TOOL-dWellOiledMachine-94-spec-pass-brief).

## 10. Reuse audit

Each item extends the seam its finding names: `check_dir_shaped` and `derive_arm_suite_path` (S1, S6,
S7, S11, S20), `parse_spec_text` (S2), 90's own criteria and 94's leg line (S3, S8 to S10, S12 to
S14), the walk's count line modelled on `test_no_bare_bash_argv`
(`tools/run-gates/measure_legs.py#test_no_bare_bash_argv`), which the walk leaves unchanged: that guard runs
`scan_bare_bash` over every tracked file and sees no `bash` literal bound to a name and spawned
later, and the walk reads the two fixture files, that form included, and asserts one spawn (S10), the builds-mode ask row and its key (S21), `design_lib`'s spec readers (S22), and
TOOL-dWellOiledMachine-98's predicate (S23). The probe `python tools/codebase-map/reuse_lookup.py "take
the suite path from a New arm line after an interpreter word"` ranked `arm`, `armed` and `run_arms`
by name stem, none an arm-line parser, so the seams are the per-item ones above; the recall query
below ranked TOOL-dWellOiledMachine-90, -79, -94 and -97 first, the earlier batches whose shape this
unit follows. No item mints a module.

Recall terms used: `python tools/memory-recall/query.py "how are a spec audit's medium and low
findings batched into one promoted unit" --terms "minors batch spec audit medium low promoted findings
arm suite path interpreter liveness pathspec"`
