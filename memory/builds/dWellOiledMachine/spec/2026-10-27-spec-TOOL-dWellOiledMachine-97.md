# TOOL-dWellOiledMachine-97 — the round-3 promotions audit's 23 medium and low findings, batched: pathspecs, the fixture session, probe environments, the ask row, renders and criteria green before their build

**Status:** CLOSED · rev-5 · 2026-12-18 · node a · Tier-2 · base 0689e7fa · streams tooling · order 68 · advances TOOL-dWellOiledMachine-62

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-1-agent-ledger.md) | log | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 |
| [2026-10-27-build-TOOL-dWellOiledMachine-97-deviation-971.md](../build/2026-10-27-build-TOOL-dWellOiledMachine-97-deviation-971.md) | deviation | — |
| [2026-12-06-build-TOOL-dWellOiledMachine-97-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-97-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-97-deviation-1595.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-97-deviation-1595.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-97-deviation-1601.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-97-deviation-1601.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-97-deviation-1602.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-97-deviation-1602.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dWellOiledMachine-1-parents-crosscheck.md) | research | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-126 |
| [2026-12-17-prompt-TOOL-dWellOiledMachine-97-1-prompt-writer.md](../prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-97-1-prompt-writer.md) | log | — |
| [2026-12-17-prompt-TOOL-dWellOiledMachine-97-2-spec-writer.md](../prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-97-2-spec-writer.md) | log | — |
| [2026-12-17-prompt-TOOL-dWellOiledMachine-97-spec-pass-brief.md](../prompts/2026-12-17-prompt-TOOL-dWellOiledMachine-97-spec-pass-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dWellOiledMachine-95-spec-audit.md](../reviews/2026-10-27-review-TOOL-dWellOiledMachine-95-spec-audit.md) | spec-audit | TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-3 promotions
(`memory/builds/dWellOiledMachine/reviews/2026-10-27-review-TOOL-dWellOiledMachine-91-spec-audit.md`)
exited CONVERGED with 23 confirmed findings below HIGH. BUILD-METHOD M4 promotes every one of them,
batched into ONE unit, and this is that unit. It closes, by report id:

- MEDIUM (15): 3, 5, 6, 7, 11, 12, 13, 14, 17, 18, 19, 22, 26, 27, 28.
- LOW (8): 2, 8, 9, 16, 20, 21, 24, 30.

Several findings share a report item (M1: 3, 11, 26; M2: 6, 12, 19; M3: 7, 13, 27; M4: 14, 28), and
each keeps its own scope item here. Finding 20 (L5) is M3's defect at its skeptic's low grade and
takes M3's fix. Each finding takes the fix its skeptic judged SOUND, or the skeptic's corrected fix
where the report marks the finder's UNSOUND (findings 8, 9, 11, 17). The findings land on specs 91,
92, 93 and 94, so this unit repairs none in particular and sits after every unit of the build. One
unit, not two: findings 6, 12, 19, 24 and 27 all amend spec 91, findings 2, 9 and 18 spec 93, and
every amendment moves this build's README rev cells, a generated render two halves would both write
(M6 clause 3).

By the amendment tree's wave 5b, specs 90, 91 and 93 are CLOSED and spec 92 is WONTDO. An item
amending a CLOSED spec is a supersession: the text that spec would have taken is recorded in the
item, never written into the frozen spec (P19). Where that text corrects code the CLOSED unit built,
this unit's pass writes the correction: S15 moves the checker's Gates slice onto the kit's. An item
amending spec 92 is retired as moot. Spec 94, not yet built, takes its rev bump at the wave 5b spec
pass.

## 2. Scope (IN)

Each item names its finding, its report item and the spec it amends. "Spec 94 takes a rev bump"
means spec 94 is amended by S24's route, its §9 line naming this unit and the finding, so unit 94
builds the corrected text. Specs 90, 91 and 93 are CLOSED at 01fb6edd9, 68853f15f and 4ab47571e and
stay frozen (P19): an item amending one records here what that spec would have said. Spec 92 is
WONTDO by RUN.md's rescope entry of 2026-12-13T08:29:02Z: an item amending it is retired. Paths are
those at HEAD 1244c2ad8.

- **S1** — Finding 3 (M1), on TOOL-dWellOiledMachine-94 S14 and AC8, and through 94 S14 on
  TOOL-dWellOiledMachine-90 AC20. Spec 90 is CLOSED at 01fb6edd9 and stays frozen (P19), so the
  AC20 that 94 S14 would have given it is recorded here, as a supersession: it checks the class, any
  spawn whose argv's first element is the literal `bash`, with the walk
  `python -c "import ast,sys;T=[(f,ast.parse(open(f,encoding='utf-8').read())) for f in sys.argv[1:]];[print(f,n.lineno) for f,t in T for n in ast.walk(t) if isinstance(n,(ast.List,ast.Tuple)) and n.elts and isinstance(n.elts[0],ast.Constant) and n.elts[0].value=='bash'];print('subprocess calls',sum(isinstance(c,ast.Call) and isinstance(c.func,ast.Attribute) and isinstance(c.func.value,ast.Name) and c.func.value.id=='subprocess' for f,t in T for c in ast.walk(t)))"`
  over `'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`, 90 S20's population, its
  code span on one line, in place of the line regex. The walk flags every List or Tuple literal whose
  first element is the constant `'bash'` wherever it sits, and exempts nothing, a
  `resolve_shell_argv` argument included, for the reason TOOL-dWellOiledMachine-108 §4 gives. It
  prints `<file> <line>` per bare argv literal, then one last line, `subprocess calls <k>`. Before
  the walk,
  `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`
  must exit 0, its liveness half. Spec 94 takes a rev bump whose S14 states that 90's AC20 is
  superseded by this item, and whose AC8 carries the same liveness half and runs this item's walk
  over the same quoted pair, in place of its `git grep` line and that line's unquoted pathspec,
  expecting exactly the line `subprocess calls <k>` with `k` of 1 or more. AC8 stages its red arm
  with six cases in a scratch copy of `supervise.py`: `['bash', 'x']`, a list whose `"bash",` sits
  on the next line, a tuple `("bash", "x")`, `cmd = ['bash', 'x']; subprocess.run(cmd)`,
  `subprocess.run(args=['bash', 'x'])` and `subprocess.run(['bash', 'x'] + y)`. The walk is spelled
  in this item alone among the specs. The code unit 90 built owes no correction: the walk over the
  two files printed only `subprocess calls 35` at 1244c2ad8 (§4). Observed by AC1.
- **S2** — Finding 11 (M1, the skeptic's corrected fix), on 94 S14. No exclusion filter is added: an
  exclusion of `resolve_shell_argv(` and TOML `argv =` lines still leaves the dict fixtures and
  `check_policy.py`'s real spawns. Spec 94's §4 Evidence records the tree-wide pathspec's 99 lines
  over 8 files at base and why it is not the population. Observed by AC1.
- **S3** — Finding 26 (M1), on 94 AC8. The scoped pathspec names its two files exactly, so the
  `tools/**/*.py` form, which skips top-level `tools/*.py` files, is gone from spec 94. Spec 90's
  AC20, frozen, names two bare filenames and no glob, and S1 supersedes it. Observed by AC1.
- **S4** — Finding 6 (M2), on TOOL-dWellOiledMachine-91 S4. Spec 91 is CLOSED at 68853f15f and stays
  frozen (P19), so the S4 it would have taken is recorded here: 81's AC1 and AC2 payloads carry the
  session of the fixture's record beside the clock, and the matching `stall-recorder.test.sh` cases
  pass the same session. Unit 91 built that. The cases observing 81 AC1 and AC2 pass the `sessionId`
  the fixture's last line carries, `00000000-0000-0000-0000-000000000081`, read from the fixture,
  beside the clock `2026-09-10T00:25:20Z` (`tools/runtime/stall-recorder.test.sh@9277a5db8:454-470`),
  and 91's §4 states that those cases supersede 81's AC1 and AC2 text. The fixture keeps that
  `sessionId`, so a payload naming `fixture-session` reads as another session's and gives `none`. No
  code is owed (§8 F2). Observed by AC2.
- **S5** — Finding 12 (M2), on 91 AC7. 91's AC7 would also have required
  `grep -c "session_id: 'fixture-session'"` over spec 81 to print 1 or more. Spec 81 is CLOSED, and
  91's rev-5 dropped the rev bump of spec 81 that grep would read, so the observation is recorded
  here as AC2's run of 81 AC1's call under the fixture's own session. Observed by AC2.
- **S6** — Finding 19 (M2), on 91 S1 against 81 AC1. 91's AC7 would also have run 81 AC1's own
  `node -e` with the session and clock after S1 is built, requiring `2026-09-10T00:26:40Z`. AC2 runs
  it here, beside the same call under another session, which must give `none`, so S1's session test
  stands and is never relaxed to green 81's criterion. Observed by AC2.
- **S7** — Finding 7 (M3), on 94 S25. Spec 94 takes a rev bump whose S25 has each planter bind its
  lease to the session the dated copy's API-error record carries, and pass that `sessionId` as
  `session_id` in the payload naming the copy, read from the copy: the fixture's
  `00000000-0000-0000-0000-000000000081`, as 91 S4 built it (S4). The rev bumps S25 makes to specs
  65 and 47 say so too. Observed by AC3.
- **S8** — Finding 13 (M3), on 94 AC18. 94's AC18 requires the stall line the plant journals, which the
  beat's hold reads, to carry `limit_record=last`, 91 S3's key as built. Observed by AC3.
- **S9** — Finding 27 (M3), on 91 §3 Edges. Spec 91 is CLOSED at 68853f15f, so the hands-off line to
  TOOL-dWellOiledMachine-94 it would have carried is recorded here. Its reader tests three
  conditions: the payload's session equal to the record's `sessionId`, the record dated now, and the
  reset an hour ahead. Spec text only: no code unit 91 built reads it. Observed by AC3.
- **S10** — Finding 20 (L5), on 94 S25 and 91's hands-off line. The session condition is stated in
  94 S25 by S7 and here by S9; no second plant shape is admitted. Observed by AC3.
- **S11** — Finding 14 (M4), on 94 AC29. Spec 94 takes a rev bump whose AC29 probe runs with its
  working directory in the scratch repository and `ROOT` exported as that repository, reads the health
  event from the scratch repository's `<common-dir>/health.log`, and requires the live checkout's
  `health.log` to hash the same before and after. Observed by AC4.
  **Readers:** by name: `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-94.md`, whose AC29 spells the withdrawn probe. by value: NO VALUE READERS — spec prose no program reads.
  **Mark:** withdrawn at rev-5 with 94 AC29, moot (94 §8 F4): TOOL-dPlacedRequest-11 removed the claim-push lock at d057ad30d, so the probe has no call site to read.
- **S12** — Finding 28 (M4), on 94 AC29. The probe exports `REMOTE_BOUND=60`, asserts it is
  non-zero, and passes as the deadline the call site's own expression, read from
  `tools/unattended/unattended.sh` by the grep half and evaluated, so a call site that drops
  `REMOTE_BOUND` or its `+ 10` moves the `until` the probe checks against now plus 70. Its staged break
  edits the call site in a scratch copy. Observed by AC4.
  **Readers:** by name: `tools/unattended/unattended.sh`, the call site the probe reads. by value: NO VALUE READERS — the exported bound is read only by the probe.
  **Mark:** withdrawn at rev-5 with S11, moot (94 §8 F4).
- **S13** — Finding 5 (M5), on 94 AC15. Spec 94 takes a rev bump whose AC15 counts bare `runtime.md`
  only over 90's AC14 and AC23 bullets, the lines S21 rewrites, so 90's S12 and the AC12 detector
  `VERBS.template.md runtime.md` stay as they are. Observed by AC5.
  **Mark:** re-pointed at rev-5 by the amendment tree's wave 5c: spec 90 is CLOSED and its bullets never take S21's text, so 94's AC15 counts bare `runtime.md` over 94's S21 bullet, which records 90's AC14 and AC23 (94 §8 F3).
- **S14** — Finding 17 (M6, the skeptic's corrected fix), on TOOL-dWellOiledMachine-92 S1. Spec 92 takes
  a rev bump whose ask row names every dPlacedRequest spec
  `git grep -l "write_node_lock\|remove_node_lock\|node-lock-broken\|node-lock-guard-cleared" -- memory/builds/dPlacedRequest/spec/`
  lists, 13 at base (§4), and whose `accept` clause also requires every call site to pass 83 S1's
  `<until-epoch>` and `<event-stem>`, and every criterion grepping a health event to name the
  `<stem>-lock-broken` and `<stem>-guard-cleared` pair for the stem its caller passes. 92's §4
  Evidence records the grep and its count. Observed by AC6.
  **Mark:** withdrawn at rev-4 as moot: unit 92 is WONTDO by RUN.md's rescope entry of 2026-12-13T08:29:02Z, since one `write_dir_lock` factory leaves no second definition for an ask row to warn about, so spec 92 takes no rev bump and no ask row is filed.
- **S15** — Finding 18 (M7), on TOOL-dWellOiledMachine-93 S1 and S2. Spec 93 is CLOSED at 4ab47571e
  and stays frozen (P19), so the rev bump it would have taken is recorded here, and this unit's pass
  corrects the code unit 93 built. Spec 93's S1 would have moved `extract_gates` whole into
  `design_lib`, which `read_spec_arm_lines` calls, and its S2 would have bound the checker's
  `extract_gates` to the kit's as `NOT_A_TOKEN` is bound, so the callers read one slice, and dropped
  the checker's `GATES_HEAD`. Unit 93 built instead an `arm_walk` block holding `GATES_HEAD`,
  `extract_gates` and `scan_arm_lines`, canonical in the checker
  (`tools/check-spec-tokens.py@974713947:948-988`) and carried byte-identical in
  `tools/memory-tree/design_lib.py@ce749b70a:617-657` and `tools/memory-tree/seen_red.py@c7a4db60c:64-104`,
  which the `arm_walk` row of `tools/lib/resolve-python.test.sh` holds to the checker's. This unit's
  pass, by §8 F3, deletes the checker's `arm_walk` block and binds `extract_gates` from the kit beside
  `NOT_A_TOKEN` (`tools/check-spec-tokens.py#NOT_A_TOKEN`), as `load_design_lib().extract_gates`
  when `DESIGN_LIB` resolves and `None` otherwise, so the checker's four callers read the kit's
  slice. The block's canonical moves to `design_lib.py`: the `arm_walk` parity row names
  `design_lib.py` under `$MEMTREE_DIR` as its canonical, as the `slug_legacy_py` row names that kit,
  and the block's marker line in `design_lib.py` and in `seen_red.py` names `design_lib.py` in the
  memory-tree kit as the canonical copy, the two copies staying byte-identical. The checker's
  comments naming `GATES_HEAD` (`tools/check-spec-tokens.py@974713947:628` and `:648`) are reworded
  to name `design_lib.extract_gates`, and the parity table's comment naming `arm_walk` among the
  checker's own readers (`tools/lib/resolve-python.test.sh@5292795af:605-608`) names the kit. No
  function is renamed. Observed by AC7.
  **Readers:** by name: `tools/check-spec-tokens.py`, whose four `extract_gates` calls read the bound kit function, and `tools/lib/resolve-python.test.sh`, whose `arm_walk` row names the canonical. by value: `tools/memory-tree/seen_red.py`, whose copy the row holds to the kit's.
- **S16** — Finding 22 (M8), on 94 §7. Spec 94 takes a rev bump whose leg line also names
  `shell hygiene (a fork spent on builtin work)`, `shell hygiene (a loop fed by a command substitution)`,
  `shell hygiene (a location probe asked from a moved directory)`,
  `shell hygiene (a fixed-name temp renamed into place)`, `spawn budget (forks per hot entrypoint)`,
  `unattended skill size` and `template size <=48KiB`, the legs that read
  `memory/project/spawn-idiom-sites.txt`, `tools/template-size-highwater.txt` and `resume-tick.sh`,
  three files its Files touched edits. Observed by AC8.
- **S17** — Finding 2 (L1), on 93 AC3. Spec 93 is CLOSED at 4ab47571e, so the AC3 it would have taken
  is recorded here: after this unit it prints no `[guards]` hit and prints the `covers` hit for AC9,
  and under §7's staged break, a `read_spec_writes` that returns arm paths, it prints the `[guards]`
  hit. Spec text only: 93's §7 arm line already names that staged break, and no code is owed.
  Observed by AC9.
- **S18** — Finding 8 (L2, the skeptic's corrected fix), on 94 AC2 and AC17. Spec 94 takes a rev bump
  whose AC2 counts `fixture-store` over spec 33, and whose AC17 counts `read as deleted` over spec 72,
  through `grep -v 'hands-off' <spec> | grep -c <term>`, each 1 or more, so the hands-off line alone
  cannot satisfy them. Observed by AC10.
  **Mark:** re-pointed at rev-5 by the amendment tree's wave 5c: specs 33 and 72 are CLOSED and never take the text, so 94's AC2 observes the salt plants and 94's AC17 reads 94's S24, the items recording what specs 33 and 72 would have said (94 §8 F3).
- **S19** — Finding 9 (L3, the skeptic's corrected fix), on 94 S26 and AC19, and 93 S5. Spec 94 takes a
  rev bump whose AC19 also extracts spec 90's S1 paragraph, from `- **S1**` to the next `- **S`, and
  its Files touched section, and requires S1 to name TOOL-dWellOiledMachine-93 and not
  `read_spec_writes`, and Files touched to name 93's tree-wide re-render. 93 S5's rev bump of spec 90
  was deleted by TOOL-dWellOiledMachine-95, whose AC1 observes the same paragraph. The same rev bump
  of spec 94 deletes S26's S1 clause and keeps its Files touched pointer at
  TOOL-dWellOiledMachine-93's tree-wide re-render, since TOOL-dWellOiledMachine-95 sets 90's S1, and
  94's hands-off line to TOOL-dWellOiledMachine-97 gains S26. Observed by AC11.
  **Readers:** by name: `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-94.md`, whose S26 spells the deleted clause. by value: NO VALUE READERS — spec prose no program reads.
  **Mark:** re-pointed at rev-5 by the amendment tree's wave 5c: spec 90 is CLOSED, so 94's AC19 reads 94's S26, which records the Files touched pointer spec 90 would have taken (94 §8 F3).
- **S20** — Finding 16 (L4), on 92 S1 and AC1. Spec 92 takes a rev bump whose S1 keys the append on
  content: before filing, it greps `memory/builds/dPlacedRequest/BACKLOG.md` for an ask row titled
  `THE NODE LOCK IS ALREADY LIFTED.` and reuses that row's id when one exists; its AC1 requires
  `grep -c "THE NODE LOCK IS ALREADY LIFTED"` to print exactly 1. Before appending the disposition
  row S23 names, the pass greps the backlog's `## Dispositions` section for
  `SEV · TOOL-dPlacedRequest-<id> ·` and appends only when it is absent. Observed by AC12, AC14.
  **Mark:** withdrawn at rev-4 as moot with S14: spec 92 takes no rev bump.
- **S21** — Finding 21 (L6), on 92 §4 Files touched and §6. Spec 92 takes a rev bump listing
  `memory/builds/dPlacedRequest/README.md`, `memory/backlog/TOOL.md` and
  `memory/builds/dWellOiledMachine/README.md` under Files touched, each re-rendered by
  `python tools/memory-tree/gen_build_index.py --write`, and adding an AC4 that
  `gen_build_index.py --check` exits 0 after the row lands. Observed by AC13.
  **Mark:** withdrawn at rev-4 as moot with S14: spec 92 takes no rev bump and no row lands.
- **S22** — Finding 24 (L7), on 91 §4 Files touched and §6. Spec 91 takes a rev bump listing
  `memory/builds/dWellOiledMachine/README.md` under Files touched, re-rendered the same way, and adding
  an AC8 that `gen_build_index.py --check` exits 0 after S4's rev bump. Observed by AC13.
  **Mark:** withdrawn at rev-4 as moot: spec 91 is CLOSED and takes no rev bump, so no rev cell of it moves.
- **S23** — Finding 30 (L8), on 92 AC1. Spec 92 takes a rev bump whose AC1 second grep is
  `grep -c "SEV · TOOL-dPlacedRequest-<id> · HIGH · a second write_node_lock"`, `<id>` the id S1
  derives at the pass, expecting 1, and whose Red when names the missing disposition row. Observed by
  AC14.
  **Mark:** withdrawn at rev-4 as moot with S14: spec 92 takes no rev bump.
- **S24** — The route. Spec 94 is the one spec this unit amends. Its rev bump is made at the amendment
  tree's wave 5b spec pass, before unit 94's first code pass, as one spec pass whose commit touches
  spec 94 and writes its §9 line naming this unit, and whose subject names none of
  TOOL-dWellOiledMachine-91 to -94, so unit 94 builds and observes the corrected text. Before unit 94
  builds means that commit is a strict ancestor of unit 94's build commit, the one `build_commit`
  (`tools/unattended/lib-unattended.sh#build_commit`) selects, as `check_amended_before_built` tests.
  Specs 90, 91 and 93 are CLOSED, so S1, S4 to S6, S9, S15 and S17 are superseded here and no spec
  pass writes them; spec 92 is WONTDO, so S14, S20, S21 and S23 are withdrawn. At this unit's own
  pass, at order 68, the pass writes S15's code under §4's Files touched and runs AC1 to AC16.
  Observed by AC15, AC16.

## 3. Non-goals (OUT)

- Both HIGHs of the report: TOOL-dWellOiledMachine-95 and -96, one unit each.
- The report's left-shift gates and checklist entries: each finding here is closed by its own
  criterion, and a lint over specs or a checklist row is a separate mechanism (M2).
- No code beyond S15's: unit 91's built cases already pass the fixture's session (S4), and the code
  spec 94 describes is built by unit 94.
- No rename of the kit's `extract_gates` (§8 F3).
- No allowed-set table for the tree-wide bare-bash grep (S2): the population is 90 S20's two files.
- Spec 94's own rev bumps of CLOSED specs, among them its S21 and S26 on spec 90 and its S3 and S24
  on specs 33 and 72: the amendment tree's wave 5c made each a supersession carried in spec 94, which
  AC5, AC10 and AC11 read.

### Edges

- **consumes-from** `TOOL-dWellOiledMachine-91` — S4's cases, which already pass the fixture record's session, and the hands-off line to unit 94 that S9 records here, spec 91 being CLOSED (S4 to S6, S9, S10, S22)
- **consumes-from** `TOOL-dWellOiledMachine-92` — S1's ask row and its key, AC1, Files touched and §4 Evidence, which S14, S20, S21 and S23 no longer amend, unit 92 being WONTDO
- **consumes-from** `TOOL-dWellOiledMachine-93` — the `arm_walk` block unit 93 built and its AC3, superseded here, spec 93 being CLOSED (S15, S17)
- **consumes-from** `TOOL-dWellOiledMachine-94` — S14, S25, S26, AC2, AC8, AC15, AC17, AC18, AC19, AC29, §4 Evidence and the §7 leg line (S1 to S3, S7, S8, S10 to S13, S16, S18, S19)
- **consumes-from** `TOOL-dWellOiledMachine-95` — 90's rewritten S1 paragraph and the deletion of 93 S5's rev bump, which S19's criterion reads (S19)
- **hands-off** `TOOL-dWellOiledMachine-105` — S24 and §5's risks line, which state the commit pair per amended unit (round-4 promotions audit, finding 13)
- **hands-off** `TOOL-dWellOiledMachine-106` — AC15 and the §6 preamble, rewritten to call the ordering probe once per amended unit (round-4 promotions audit, finding 21)
- **hands-off** `TOOL-dWellOiledMachine-107` — §4, §5's testing line and §6, which gain the fixture and AC16 that observe the ordering check red (round-4 promotions audit, finding 31)
- **hands-off** `TOOL-dWellOiledMachine-108` — S1, S2, S15, S19, S20, §3 Edges, §4 Evidence, AC1, AC8, AC12 and AC14, amended before this unit builds (round-4 promotions audit, findings 5, 7, 8, 10, 15, 18, 25, 26, 27, 32 and 33)

## 4. Design

### Evidence

Each finding's evidence is its row of the report's appendix, which its skeptic re-read and confirmed;
the items cite the clause they correct. Probes re-run for this spec at base `0689e7fa`:

- `git grep -cE "\[\"bash\"|\['bash'" -- 'tools/**/*.py'` hits 8 files, 99 lines, among them
  `govkit/matrix.py:911`'s wrapped `resolve_shell_argv(["bash", ...])` (S1 to S3). Neither
  `tools/runtime/supervise.py` nor `tools/memory-tree/door_fixture.py` exists at base: both are built
  by earlier units of this build, before unit 94's pass.
- The flattened AC20 slice of spec 90, piped to `grep -c 'tools/memory-tree/door_fixture.py'`,
  printed 0 on spec 90 as committed at 05ab0d1f8, before 97 S1's rewrite (S1, AC1).
- Spec 81's AC1 calls `extractResetUtc` with `transcript_path` alone (`spec-81.md:123`), and 91 S1
  refuses a record whose `sessionId` is not the payload's (`spec-91.md:31-37`) (S4 to S6).
- 94 S25 substitutes the reset and the timestamp only (`spec-94.md:140-145`), and 91's hands-off line
  to TOOL-dWellOiledMachine-94 names the date and the reset (S7 to S10).
- `REMOTE_BOUND="60"` is assigned only at `tools/unattended/unattended.sh:162`, the claim-push call
  site sits in `write_claim` (`:2396`, `:2403`), the lifted body logs through
  `resolve_health_log "$ROOT"` (`:2338`, `:2350`), and `resolve_health_log` runs `git -C "$1"`
  (`tools/unattended/lib-unattended.sh:77-82`), which for an empty `$1` resolves the working
  directory's repository (S11, S12).
- `grep -nE '(^|[^/])runtime[.]md'` over spec 90 prints five lines: one in its S12 bullet, two in
  its AC12 bullet and one each in its AC14 and AC23 bullets; 94 S21 rewrites the AC14 and AC23
  bullets only (S13).
- `git grep -l` of the four node-lock names over `memory/builds/dPlacedRequest/spec/` lists 13 specs:
  TOOL-dPlacedRequest-24, -30, -34, -36, -37, -38, -39, -43, -48, -49, -52, -56 and -58 (S14).
- `extract_gates` holds the `GATES_HEAD.search` and the slice (`tools/check-spec-tokens.py:519-536`)
  for callers at `:1340`, `:1518`, `:1552`, `:1605` and `:1609`; `NOT_A_TOKEN` is bound from the kit
  at `:878` (S15).
- `tools/gate-legs.json` names `shell hygiene (a fork spent on builtin work)` with argument
  `memory/project/spawn-idiom-sites.txt`, and `unattended skill size` and `template size <=48KiB` run
  `check-template-size.sh` (S16).
- `grep -c fixture-store` over spec 33 and `grep -c 'read as deleted'` over spec 72 each print 1, from
  each spec's hands-off line to unit 94 (S18).
- `grep -n "SEV · TOOL-dPlacedRequest-"` over `memory/builds/dPlacedRequest/BACKLOG.md` prints six rows
  at base, ids 22, 65, 66, 67, 70 and 71 (S23).

Re-read at the amendment tree's wave 5b, 2026-12-17, at 1244c2ad8:

- Spec 90 is CLOSED at 01fb6edd9, spec 91 at 68853f15f and spec 93 at 4ab47571e, the commits whose
  status flip closed each; spec 92 is WONTDO by RUN.md's rescope entry of 2026-12-13T08:29:02Z.
- S1's walk over `'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'` printed only
  `subprocess calls 35`, after `git ls-files --error-unmatch` over the same pair exited 0 (S1).
- The cases observing 81 AC1 and AC2 build their payload with `build_limit_payload "$LIMIT_SID"`,
  `LIMIT_SID` the `sessionId` of the fixture's last line
  (`tools/runtime/stall-recorder.test.sh@9277a5db8:454-470`), and `grep -c fixture-session` over that
  file prints 0. Run from `tools/runtime/`, the recorder's `extractResetUtc` over the fixture under
  the clock `2026-09-10T00:25:20Z` printed `2026-09-10T00:26:40Z` with session
  `00000000-0000-0000-0000-000000000081` and `none` with session `fixture-session` (S4 to S6).
- The checker's `arm_walk` block sits at `tools/check-spec-tokens.py@974713947:948-988`, its
  `extract_gates` callers at `:2171`, `:2206`, `:2260` and `:2264`, and the checker binds
  `NOT_A_TOKEN` from the kit it loads by path (`tools/check-spec-tokens.py#NOT_A_TOKEN`). The kit
  copies sit at `tools/memory-tree/design_lib.py@ce749b70a:617-657`, read by `read_spec_arm_lines`,
  and `tools/memory-tree/seen_red.py@c7a4db60c:64-104`; the parity row is
  `tools/lib/resolve-python.test.sh@5292795af:497`, and the row `slug_legacy_py` names a canonical
  under `$MEMTREE_DIR` (`:506`). `memory/map/generated/symbols.json` lists `extract_gates` three
  times (S15).
- `grep -c "claim-push" tools/unattended/unattended.sh` prints 0, and `REMOTE_BOUND="60"` is
  assigned at `tools/unattended/unattended.sh@f3c65861d:203`: the claim-push call site that S11 and
  S12 have 94 AC29 read is not found by that name at 1244c2ad8 (S11, S12).

### Inventory

Nothing is minted: S15 binds the kit's existing `extract_gates` in the checker (§8 F3).

### Fixture

AC16 runs this script from the repository root: AC15's own loop over a scratch history where spec
91 holds `fixture-session` before the floor and one of four amendments lands late.

```bash
eval "$(sed -n '/^check_amended_before_built() {/,/^}/p' memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-98.md)"
export LIB="$PWD/tools/unattended/lib-unattended.sh"
l=$(awk '/^- \*\*AC15\*\*/{p=1} /^- \*\*AC16\*\*/{p=0} /^## 7\./{p=0} p' memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-97.md | tr -s '\n ' ' ' | grep -o 'for n in [^`]*done')
[ -n "$l" ] || exit 1
fx=$(mktemp -d "$(cygpath -u "$TEMP")/abb97.XXXXXX"); trap 'cd /; rm -rf "$fx"' EXIT; git init -q "$fx"; cd "$fx" || exit 1
git config user.email fx@fx; git config user.name fx
s=memory/builds/dWellOiledMachine/spec; mkdir -p "$s"
c() { git add -A; git commit -qm "$1"; }
for n in 91 92 93 94; do echo "session_id: 'fixture-session'" > "$s/x-TOOL-dWellOiledMachine-$n.md"; done
c "spec(dWellOiledMachine): TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94"
echo 1 > "$s/x-TOOL-dWellOiledMachine-97.md"; c "spec(dWellOiledMachine): TOOL-dWellOiledMachine-97"; git tag floor
am() { for n in "$@"; do printf '## 9.\n- a · TOOL-dWellOiledMachine-97\n' >> "$s/x-TOOL-dWellOiledMachine-$n.md"; done; c "spec(dWellOiledMachine): TOOL-dWellOiledMachine-97 amends specs $*"; }
ps() { mkdir -p tools; echo p >> "tools/x$1.py"; c "build(dWellOiledMachine): TOOL-dWellOiledMachine-$1 built"; }
loop() { r=$(eval "$l" | tr '\n' ' '); echo "[${r% }]"; }
git checkout -q -B ordered floor; am 91 92 93 94; for n in 92 91 93 94; do ps $n; done; echo "ordered $(loop)"
git checkout -q -B late floor; am 91 92 93; for n in 92 91 93 94; do ps $n; done; am 94; echo "late $(loop)"
git checkout -q -B unamended floor; for n in 92 91 93 94; do ps $n; done; echo "unamended $(loop)"
git log -S fixture-session --format=%s -- "$s/x-TOOL-dWellOiledMachine-91.md"
cd - >/dev/null; rm -rf "$fx"; trap - EXIT
```

### Files touched (estimate)

- `tools/check-spec-tokens.py`: S15, its `arm_walk` block deleted, `extract_gates` bound from the
  kit, and the two comments naming `GATES_HEAD` reworded
- `tools/memory-tree/design_lib.py`: S15, the `arm_walk` block's marker line and lead comment
- `tools/memory-tree/seen_red.py`: S15, its copy's marker line
- `tools/lib/resolve-python.test.sh`: S15, the `arm_walk` parity row and its comment
- `memory/map/generated/symbols.json` (re-rendered by `python tools/codebase-map/gen_map.py --write`,
  since the checker's copy of `extract_gates` leaves the symbol tier)
- `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-94.md` (S24's rev bump)
- `memory/builds/dWellOiledMachine/README.md` (re-rendered by
  `python tools/memory-tree/gen_build_index.py --write`, since 94's rev cell moves)

### Alternatives rejected

- **Two batches.** Spec 91 takes findings 6, 12, 19, 24 and 27 and spec 93 takes 2, 9 and 18, so any
  split by finding item shares a spec file, and every split shares the README render (§1).
- **The rev bumps at this unit's own pass.** It is order 68, after units 91 to 94: unit 94's AC8 and
  AC15 would be red at its own pass, its AC18 plant could read `stale`, and its AC29 probe would write a
  forged event into the live shared `health.log`.
- **An allowed-set table for the tree-wide bare-bash grep (S2).** The report's other option; it lists
  99 rows outside the unit's population, which go stale as those files change.
- **Rev bumps of the CLOSED specs 90, 91 and 93.** P19 freezes a CLOSED spec, so each such amendment
  is recorded in its item here.

## 5. Production-readiness checklist

- security — S11 keeps a probe's forged health event out of the live shared `health.log`, which every
  node's readers consume; S7 to S10 keep 91's session test, the guard against another session's reset.
- perf / scale — the checker's four Gates reads call the kit's function, one copy fewer to load.
- error / empty / loading states — the checker binds `extract_gates` to `None` when `design_lib` does
  not resolve, and `main` refuses by name before any join reads it (`tools/check-spec-tokens.py#main`).
- observability — S8's `limit_record=last` on the planted hold.
- risks — a build run that skips the wave 5b spec pass builds unit 94 as first written; AC15 prints
  94 when no amendment naming this unit precedes its build commit.
- testing — AC1 to AC16.
- migration — none.
- user docs — none: no verb or key a user types changes.

## 6. Acceptance criteria

`<spec N>` is `memory/builds/dWellOiledMachine/spec/2026-10-27-spec-TOOL-dWellOiledMachine-N.md`, or
the 2026-10-26 file for specs 33 and 47, and `check_amended_before_built` is the function spec 98's
§4 defines, loaded by
`eval "$(sed -n '/^check_amended_before_built() {/,/^}/p' <spec 98>)"`
from the repository root. Each criterion runs at this unit's pass, after unit 94 has built.

- **AC1** — When
  `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`
  runs, it exits 0; when S1's walk then runs over
  `'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'`, it prints exactly the line
  `subprocess calls <k>`, `k` 1 or more;
  `awk '/^- \*\*(S14|AC8)\*\*/{p=1;print;next} /^- \*\*/{p=0} /^#/{p=0} p' <spec 94> | grep -c "tools/\*\*/\*.py"`
  prints 0; and
  `awk '/^- \*\*S14\*\*/{p=1} /^- \*\*S15/{p=0} p' <spec 94> | tr '\n' ' '`
  piped to `grep -c 'tools/runtime/supervise.py'`, to `grep -c 'tools/memory-tree/door_fixture.py'`
  and to `grep -c 'TOOL-dWellOiledMachine-97 S1'` each prints 1.
  Red when: either file is absent and the check passes over nothing, a bare `bash` argv literal sits
  in either file, the tree-wide glob remains in 94's S14 or AC8 bullet, or 94's S14 rewrite was
  skipped and the slice names neither file nor this spec's walk.
- **AC2** — When `node -e` in the runtime kit's directory prints the recorder's `extractResetUtc` over
  the stall fixture's `limit-transcript.jsonl` at `2026-09-10T00:25:20Z`, with `session_id` the
  `sessionId` the fixture's last line carries, it prints `2026-09-10T00:26:40Z`, and with
  `session_id: 'fixture-session'` it prints `none`; and
  `grep -c 'build_limit_payload "$LIMIT_SID"' tools/runtime/stall-recorder.test.sh` prints 1 or more.
  Red when: the cases observing 81 AC1 and AC2 pass no session, or 91's session test was relaxed to
  green them.
- **AC3** — When `python supervise.py --fixture --plant limit` runs from `tools/runtime/`, the stall line
  the plant journals carries `limit_record=last`, and the beat journals `limit-hold` naming a reset
  an hour ahead; `grep -c "00000000-0000-0000-0000-000000000081"` over `<spec 94>` prints 1 or more;
  and `awk '/^- \*\*S9\*\*/{p=1} /^- \*\*S10\*\*/{p=0} p' <spec 97>` piped to `grep -c "sessionId"`
  prints 1 or more.
  Red when: the plant's session differs from the record's and `limit_record=stale` prints.
- **AC4** — When 94's AC29 probe runs from the checkout,
  `git hash-object` over the common git directory's `health.log` prints the
  same before and after, or the file is absent both times, and the scratch repository's `health.log`
  holds `claim-push-lock-broken`; with the probe pointed at a scratch copy of `unattended.sh` whose
  call site drops `REMOTE_BOUND`, the probe fails.
  Red when: the probe writes the live `health.log`, or its deadline check compares the probe's own
  argument with itself.
  **Mark:** withdrawn at rev-5 with S11 and S12, moot (94 §8 F4): 94's AC29 is withdrawn.
- **AC5** — When 94's AC15 command,
  `awk '/^- \*\*S21\*\*/{p=1} /^- \*\*S22\*\*/{p=0} p' <spec 94> | grep -cE "(^|[^/])runtime[.]md"`,
  runs, it prints 0, and `grep -c "VERBS.template.md runtime.md"` over `<spec 90>` prints 1.
  Red when: AC15 still counts a whole file, or the AC12 detector was reworded to green it.
- **AC6** — When `grep "THE NODE LOCK IS ALREADY LIFTED" memory/builds/dPlacedRequest/BACKLOG.md` runs,
  its row names each of the 13 dPlacedRequest spec ids §4 lists and an accept clause naming call
  sites; and `grep -c "git grep -l"` over `<spec 92>` prints 1 or more.
  Red when: the ask hands the factory to two specs while thirteen spell it.
  **Mark:** withdrawn at rev-4 with S14, moot: unit 92 is WONTDO.
- **AC7** — When `grep -c "GATES_HEAD" tools/check-spec-tokens.py` and
  `grep -c "def extract_gates" tools/check-spec-tokens.py` run, each prints 0;
  `grep -c "def extract_gates" tools/memory-tree/design_lib.py` prints 1;
  `grep -cF 'arm_walk|$ROOT/$MEMTREE_DIR/design_lib.py' tools/lib/resolve-python.test.sh` prints 1;
  and `python tools/check-spec-tokens.py --spec <spec 97>` and
  `python tools/codebase-map/gen_map.py --check` each exit 0.
  Red when: the checker keeps its own Gates slice beside the kit's, or the parity row holds the kit's
  copies to a canonical the checker no longer carries.
- **AC8** — When `grep -c` runs over `<spec 94>` for each of `shell hygiene (a fork spent on builtin work)`,
  `shell hygiene (a loop fed by a command substitution)`, `shell hygiene (a location probe asked from a moved directory)`,
  `shell hygiene (a fixed-name temp renamed into place)`, `spawn budget (forks per hot entrypoint)`,
  `unattended skill size` and `template size <=48KiB`, each prints 1 or more.
  Red when: 94's leg line omits a leg that reads a file it edits.
- **AC9** — When `awk '/^- \*\*S17\*\*/{p=1} /^- \*\*S18\*\*/{p=0} p' <spec 97>` runs, its output
  piped to `grep -c "staged break"` prints 1 or more, and piped to `grep -c "before and after this"`
  prints 0.
  Red when: the AC3 recorded for spec 93 still asks for a state its own Goal calls red.
- **AC10** — When `awk '/^- \*\*S3\*\*/{p=1} /^- \*\*S4\*\*/{p=0} p' <spec 94> | grep -c fixture-store`
  and `awk '/^- \*\*S24\*\*/{p=1} /^- \*\*S25\*\*/{p=0} p' <spec 94> | grep -c 'read as deleted'` run,
  each prints 1 or more, and
  `awk '/^- \*\*(AC2|AC17)\*\*/{p=1;print;next} /^- \*\*/{p=0} /^#/{p=0} p' <spec 94> | grep -cE "TOOL-dWellOiledMachine-(33|72)"`
  prints 0.
  Red when: 94's AC2 or AC17 still reads a CLOSED spec for text no pass writes, or the superseding
  item drops it.
- **AC11** — When `awk '/^- \*\*S26\*\*/{p=1} /^- \*\*S27\*\*/{p=0} p' <spec 94>` runs, its output
  names `TOOL-dWellOiledMachine-93` and `tree-wide re-render` and, piped to
  `grep -c read_spec_writes`, prints 0.
  Red when: the Files touched pointer recorded for spec 90 is dropped, or 94's AC19 reads frozen
  spec 90 for it.
- **AC12** — When `grep -c "THE NODE LOCK IS ALREADY LIFTED" memory/builds/dPlacedRequest/BACKLOG.md`
  runs, it prints exactly 1.
  Red when: a re-run pass filed a second ask carrying the same hand-off.
  **Mark:** withdrawn at rev-4 with S20, moot: unit 92 is WONTDO.
- **AC13** — When `python tools/memory-tree/gen_build_index.py --check` runs, it exits 0, and
  `grep -c "dPlacedRequest/README.md"` over `<spec 92>` and
  `grep -c "dWellOiledMachine/README.md"` over `<spec 91>` each print 1 or more.
  Red when: a render moved by an ask row or a rev bump is left stale.
  **Mark:** withdrawn at rev-4 with S21 and S22, moot: spec 92 is WONTDO and spec 91 CLOSED, so neither takes a rev bump.
- **AC14** — When `grep -c "SEV · TOOL-dPlacedRequest-<id> · HIGH · a second write_node_lock" memory/builds/dPlacedRequest/BACKLOG.md`
  runs, `<id>` the ask row's id, it prints exactly 1.
  Red when: the new disposition row is missing and only older rows print.
  **Mark:** withdrawn at rev-4 with S23, moot: unit 92 is WONTDO.
- **AC15** — When `for n in 94; do check_amended_before_built $n 97 $n || echo $n; done`
  runs, it prints nothing.
  Red when: this unit's amendment of spec 94 is not an ancestor of unit 94's build commit, and the
  loop prints 94. Units 91 to 93 leave the loop by §8 F4.
- **AC16** — When §4's fixture script runs from the repository root, it prints `ordered []`,
  `late [94]` and `unamended [94]`, and its last line, the subject `git log -S fixture-session`
  finds for the fixture's spec 91, names `TOOL-dWellOiledMachine-91`.
  fixture: a git repository in a fresh `abb97.XXXXXX` under `%TEMP%` directory, removed when the
  script exits.
  Red when: a content string present before this spec's own commit, or an amendment of spec 94 that
  lands after unit 94's pass, reads as ordered.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `recall floor` · `recall floor arms` · `tier2-review self-test` · `policy fixtures` · `spec-tokens self-test` · `memory-hygiene self-test` · `build-index selftest` · `python resolver (behaviour + inline parity + idiom ban)` · `codebase-map coverage + freshness` · `lexicon naming predicates` · `codebase-map gate coverage` · `codebase-map kit selftest` · `codebase-map adopter e2e`

No arm is added or moved: S15's code is held by the `arm_walk` parity row the
`python resolver (behaviour + inline parity + idiom ban)` leg runs, and each criterion above is a
probe or a grep.

## 8. Open questions

- **F1 — When do this batch's rev bumps land, given its order is 68 and every spec it amends is
  ordered below it?** (a) at this unit's own pass; (b) at the build run's M2 cross-read, before its
  first code pass, the route TOOL-dWellOiledMachine-95 §8 F1 takes; (c) a rev bump per amended unit
  placed one step after each. (a) leaves unit 94's AC8 and AC15 red at its pass and lets its AC29 probe
  write the live `health.log`. (c) is one unit per minor, which M4 forbids. (b) has each amended unit
  build and observe the corrected text. RESOLVED (agent, 2026-10-27, delegated): (b). widens: none · relaxes: none
- **F2 — What code does S4 owe unit 91, now that spec 91 is CLOSED?** Wave 5a's 106 §8 F1 read the
  owed change as the `stall-recorder.test.sh` cases passing `session_id: 'fixture-session'`, citing
  the payload builder at `tools/runtime/stall-recorder.test.sh@9277a5db8:330`. That builder serves
  the hook-run cases; the cases observing 81 AC1 and AC2 build their payload from the fixture's own
  `sessionId` (`:454-470`), and the fixture carries `00000000-0000-0000-0000-000000000081`, which
  91's rev-5 kept. (a) none: the built cases already pass the session of the record they read, the
  finding's fix, and AC2 observes it; (b) rewrite the fixture's `sessionId` to `fixture-session` and
  have the cases type it, which edits the fixture unit 81 built and types one value in two files;
  (c) have the cases pass `fixture-session` against the fixture as it is, which reads `none` and
  turns 81 AC1's case red. RESOLVED (agent, 2026-12-17, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F3 — In what shape does S15 correct the Gates slice unit 93 built?** Unit 93 built the slice as an
  `arm_walk` block canonical in the checker, with byte-identical copies in `design_lib.py` and
  `seen_red.py` held by a parity row. (a) delete the checker's block, bind `extract_gates` from the
  kit as `NOT_A_TOKEN` is bound, and move the row's canonical to `design_lib.py`; (b) as 108 S22
  wrote, rename the kit's function `read_spec_gates`, which renames it in `seen_red.py`'s copy and
  its caller too; (c) keep the block, since the parity row already holds the copies equal. (c)
  leaves a gated copy where the checker, which already loads `design_lib` by path, needs only a
  binding. (b) moves a parity block and a caller for a name no reader needs. (a) leaves one
  definition in the checker's reach and keeps `seen_red.py`'s copy, which its kit carries inline.
  RESOLVED (agent, 2026-12-17, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F4 — Which units does AC15's ordering loop call, given units 91 and 93 are CLOSED and unit 92
  WONTDO?** No line naming this unit joins the §9 of a CLOSED spec after the floor, so a call for 91
  or 93 can only read red, and unit 92 never builds. (a) the loop over 94 alone, kept a loop so the
  fixture reads it; (b) the loop over 91 to 94, which can only read red; (c) delete AC15. (a) is
  TOOL-dWellOiledMachine-106 §8 F1's answer for its AC2, and the supersessions here carry 91 and 93.
  RESOLVED (agent, 2026-12-17, delegated): (a).
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the round-3 promotions audit's 23 medium and low findings
  batched.
- rev-2 · 2026-10-27 · §3 · Edges: the reciprocal of each edge the spec audit of the round-4
  promotions' promoted units declare on this unit, mirrored from TOOL-dWellOiledMachine-105, TOOL-dWellOiledMachine-106, TOOL-dWellOiledMachine-107, TOOL-dWellOiledMachine-108.
- rev-3 · 2026-12-17 · S1, S15, S19, S20, S24, §3, §4, §5, §6 preamble, AC1, AC8, AC14 to AC16 · the
  amendment tree's wave 4c spec pass applies, in roster order, the round-4 promotions audit's units:
  TOOL-dWellOiledMachine-105 (finding 13: S24 states the commit pair per unit, §5's risks line names
  AC15's loop), TOOL-dWellOiledMachine-106 (finding 21: AC15 is one predicate call per unit from 91
  to 94, and the §6 preamble loads the predicate from spec 98 in place of its unused placeholder),
  TOOL-dWellOiledMachine-107 (finding 31: §4's `### Fixture`, AC16, and §5's testing line) and
  TOOL-dWellOiledMachine-108's spec-97 items S4, S8 to S10, S12 to S14, S17, S19, S21 and S22
  (findings 5, 15, 32, 33, 7, 25, 8, 10, 18, 26 and 27: S1 rewrites 90's AC20 and 94's AC8 to the
  walk with its liveness half and six staged cases; AC1 checks liveness, runs the walk, counts the
  glob over 94's S14 and AC8 bullets and greps 90's AC20 slice; §4 Evidence gains the 05ab0d1f8
  line and cites specs 90 and 91 by bullet label; AC8 greps all seven legs; S19 and the
  consumes-from line to TOOL-dWellOiledMachine-94 take S26; S20 and AC14 make the disposition row
  appear exactly once; S15 drops 93 S2's binding of `GATES_HEAD`). Later units land on earlier
  units' text: 105 S1's S24 names AC16, which 107 adds, and 108's AC1 clauses replace the
  pre-105-to-107 ones, leaving AC15 and the preamble as 106 sets them. M3 folds: 105 S1 cites
  `build_commit` at `tools/unattended/lib-unattended.sh@05ab0d1f8:1186`, which sits at `:1850` at
  HEAD 2026-12-17, so S24 cites
  it as `#build_commit`; 108 S22 names one checker comment at `:363` at base, which is `:648` at HEAD
  beside a second comment naming `GATES_HEAD` at `:628`, so S15 rewords both, blob-pinned, as 108
  AC20's zero count needs; and the hands-off line to TOOL-dWellOiledMachine-108 gains AC14, the
  reciprocal of 108's consumes-from line.

- rev-4 · 2026-12-17 · §1, §2, S1, S3 to S10, S14, S15, S17, S19 to S24, §3, §4, §5, §6, AC1 to AC3,
  AC6, AC7, AC9, AC12 to AC16, §7, §8, §10 · the amendment tree's wave 5b applies the supersession
  rule to this unit's own items: specs 90, 91 and 93 are CLOSED, so S1, S4 to S6, S9, S15 and S17
  record here what each would have said, and S15 carries the code correction unit 93 owes, in Files
  touched and AC7 (F3); S4 owes no code, since unit 91's cases pass the fixture's own session (F2);
  spec 92 is WONTDO by RUN.md's rescope entry of 2026-12-13T08:29:02Z, so S14, S20, S21 and S23 and
  AC6, AC12, AC13 and AC14 are retired, and S22 with them; AC15 loops over unit 94 alone (F4); §4's
  fixture is re-copied byte for byte from TOOL-dWellOiledMachine-107 §4 at 1244c2ad8, and AC16 names
  what it prints over the narrowed loop. M3 folds: S8 names the stall key `limit_record` as 91 S3
  built it; S7 names the fixture's built `sessionId`; and S15's binding names the kit's
  `extract_gates`, since no `read_spec_gates` exists
  (2026-12-17-prompt-TOOL-dWellOiledMachine-97-spec-pass-brief).
- rev-5 · 2026-12-17 · S11, S12, S13, S18, S19, §3, AC4, AC5, AC10, AC11 · the amendment tree's
  wave 5c applies the wave 5c brief's item 2: spec 94's items on CLOSED specs 33, 72 and 90 became
  supersessions in spec 94, so AC5 runs 94's AC15 over 94's S21, AC10 reads 94's S3, S24, AC2 and
  AC17, and AC11 reads 94's S26, each in place of a frozen spec; S13, S18 and S19 carry marks saying
  so. M3 fold: 94 §8 F4 withdraws 94's AC29, the claim-push lock gone at d057ad30d, so S11, S12 and
  AC4 are withdrawn with it (2026-12-17-prompt-TOOL-dWellOiledMachine-94-spec-pass-brief).

## 10. Reuse audit

Each item extends the seam its finding names: 90 S20's spawn population (S1 to S3), 91 S1's session
test and the stall fixture's own `sessionId` (S4 to S10), `resolve_health_log` and the claim-push
call site (S11, S12), the builds-mode ask row (S14, S20 and S23, retired), the kit's `extract_gates`,
the `NOT_A_TOKEN` binding and the `arm_walk` parity row (S15), `tools/gate-legs.json` (S16) and
`gen_build_index.py --check` (S21, S22, retired). The probe
`python tools/codebase-map/reuse_lookup.py "batch the round-3 promotions audit minor
findings"` ranked `audit` and three `find`-stem builders, none a fix's seam, so the seams are the
per-item ones above; the recall query below ranked TOOL-dWellOiledMachine-79 and -94 first, the two
earlier batches whose shape this unit follows. No item mints a module.

Recall terms used: `python tools/memory-recall/query.py "how are the round-3 spec audit's medium and
low findings batched" --terms "minors batch spec audit medium low promoted findings session binding
pathspec probe environment ask row renders"`
