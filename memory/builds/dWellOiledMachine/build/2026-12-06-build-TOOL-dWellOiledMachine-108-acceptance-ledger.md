# TOOL-dWellOiledMachine-108 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-108
**Caused-by:** TOOL-dWellOiledMachine-108

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `e3d1313bf`. It writes no product path and edits no other spec: by S23
the rev bumps of specs 96 and 97 were the spec passes', every spec they amend reads CLOSED and stays frozen (P19),
and the spec-95 items are carried as this spec's own text. This pass observes AC1 to AC23 at HEAD on 2026-12-18 and
closes the spec. `<spec N>` and `<X of spec N>` are as the spec's §6 defines them, the predicate is loaded from
`<spec 98>` as its §6 states, and each `python -c` call ran from `tools/memory-tree/`. Every other command ran from
the repository root in Git Bash. Every count below is PINNED 2026-12-18 unless marked DERIVED.

**Evidences:** TOOL-dWellOiledMachine-108
- AC1 — `grep -c 'check_dir_shaped(token.rstrip("/") + "/")' <spec 96>` printed `2`, and `derive_arm_suite_path`
  over `New arm: tools/memory-tree/design_lib.py · covers AC1 · s · none` printed `tools/memory-tree/design_lib.py`.
- AC2 — `<S3 of spec 96>` piped to `grep -c "parse_spec_text"` printed `1`, and to `grep -c "collect"` printed `0`.
- AC3 — `<S3 of spec 108>` piped to `grep -c "gen_build_index.py --write"`, `grep -c "a first line defining"` and
  `grep -c "the reading 90 AC1 moves to"` printed `1`, `1` and `1`.
- AC4 — the S14 and AC8 slice of `<spec 94>` piped to `grep -c "tools/\*\*/\*.py"` printed `0`, and `<AC1 of spec 97>`
  piped to `grep -c "S14|AC8"` printed `1`.
- AC5 — `<S3 of spec 96>` piped to `grep -c "gen_build_index.py"` and to `grep -c "(its selftest)"` printed `1` and `1`.
- AC6 — `derive_arm_suite_path` over `New arm: python3 tools/memory-tree/gen_build_index.py --selftest · s · none`
  printed `tools/memory-tree/gen_build_index.py`, and the `New arm: python3 tools/memory-tree/gen_build_index.py `
  grep over `<spec 96>` printed `1`.
- AC7 — over the 4332 lines `git grep -h "^New arm:" -- 'memory/builds/*/spec/*.md'` printed (DERIVED), the parse
  returned `None` for 50 (DERIVED), and of those the count whose first field, backticks removed, opens with `python`,
  `python3`, `bash`, `sh` or `node` and then a token holding a `/` printed `0`;
  `grep -c "an interpreter word, then a path" <spec 96>` printed `1`.
- AC8 — `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'` listed both
  and exited `0`, and `<AC1 of spec 97>` piped to `grep -c "error-unmatch"` printed `1`.
- AC9 — `<AC8 of spec 94>` and `<S1 of spec 97>` piped to `grep -c "error-unmatch"` printed `1` and `1`.
- AC10 — 97 S1's walk, cut from spec 97 (its one spelling there), printed exactly `subprocess calls 36`
  over the quoted pair; over a scratch copy of `supervise.py` with S10's six cases appended it printed six
  `<file> <line>` lines, one per case, then `subprocess calls 26`; over a scratch file whose only spawn is
  `subprocess.run([resolve_bash(s), s])` it printed only `subprocess calls 1`; and over one whose only spawn is
  `subprocess.run(resolve_shell_argv(["bash", "x"]))` one `<file> 2` line, then `subprocess calls 1`. The
  `isinstance(n,(ast.List,ast.Tuple))` grep printed `1` over `<spec 97>`, `0` over `<spec 94>` and `0` over
  `<AC1 of spec 97>`, and `grep -c "not in ok" <spec 97>` printed `0`. The scratch files sat under the run's
  scratchpad and were removed.
- AC11 — `grep -c "joins the build-order write set" tools/memory-tree/README.md` printed `1`;
  `design_lib.derive_arm_suite_path.__doc__` names `bare filename`; spec 96's §7 slice piped to
  `grep -c "kit/dogfood doc parity"` printed `1`, and its Files touched slice piped to
  `grep -c "tools/memory-tree/README.md"` printed `1`.
- AC12 — the S1 slice of `<spec 97>`, flattened, piped to `grep -c 'tools/runtime/supervise.py'` and
  `grep -c 'tools/memory-tree/door_fixture.py'` printed `1` and `1`, and to `grep -c 'tools/\*\*'` printed `0`.
- AC13 — each of the seven leg names grepped over `<spec 94>` printed `1`, and `<AC8 of spec 97>` names all seven,
  each grepped over it printing `1`.
- AC14 — `grep -c "274" <spec 96>` printed `0`, and `grep -c "244"` printed `5`.
- AC15 — `<S17 of spec 108>` piped to `grep -c "tree-wide re-render"` printed `1`; `<S26 of spec 94>` piped to
  `grep -c "S1 and Files touched"` printed `0`; the consumes-from line of `<spec 97>` naming TOOL-dWellOiledMachine-94
  (its §3 Edges line) and the hands-off line of `<spec 94>` naming TOOL-dWellOiledMachine-97 each name `S26`.
- AC16 — `<S18 of spec 108>` piped to `grep -c "design_lib.py|gen_build_index.py"` printed `1`, and spec 90's Files
  touched slice piped to `grep -cE "design_lib.py|gen_build_index.py"` printed `0`.
- AC17 — `grep -c "spec-91.md:70"` and `grep -c "85, 401, 402, 407 and 425"` over `<spec 97>` printed `0` and `0`,
  and `<S19 of spec 108>` piped to `grep -c "90's Files touched sub-head for"` printed `1`.
- AC18 — `grep -c "derive_arm_suite_path" tools/workflows/unattended-unit.js` printed `1`, over the committed blob at
  HEAD as over the working copy, and `<S3 of spec 96>` piped to `grep -c "derive_arm_suite_path"` printed `1`.
- AC19 — `<S20 of spec 97>` piped to `grep -c "## Dispositions"` printed `1`, `<AC14 of spec 97>` piped to
  `grep -c "exactly 1"` printed `1`, and `<AC12 of spec 97>` piped to `grep -c "SEV · "` printed `0`. The first
  clause, `grep -c "· HIGH · a second write_node_lock" memory/builds/dPlacedRequest/BACKLOG.md`, printed `0`, not
  the `1` it names: folded below.
- AC20 — `grep -c "GATES_HEAD" tools/check-spec-tokens.py` printed `0`.
- AC21 — spec 96's §9, flattened, piped to `grep -c "TOOL-dWellOiledMachine-108 S1, S2, S5"` printed `1`; the
  ancestry loop over `cd9a7e690 01fb6edd9 9a3f2457e eba3fa9b6` printed nothing; spec 97's §9, flattened, piped to
  `grep -c "TOOL-dWellOiledMachine-108's spec-97 items"` printed `1`; and
  `for n in 94; do check_amended_before_built 97 108 $n || echo $n; done` printed nothing.
- AC22 — `<AC1 of spec 97>` piped to `grep -cF "tr '\n' ' '"` and to
  `grep -c "grep -c 'tools/memory-tree/door_fixture.py'"` printed `1` and `1`, and spec 97's §4, flattened, piped to
  `grep -c "printed 0 on spec 90 as committed at 05ab0d1f8"` printed `1`.
- AC23 — the §4 fixture, cut from the spec and piped to `bash` from the repository root, printed
  `ordered [] old 0`, `late [] old 0` and `unamended [94] old 1` and exited `0`; its `abb108.XXXXXX` repository
  under `%TEMP%` was gone after it exited.

Found while probing, folded by M3 with no criterion moved:
- AC19's first clause counts a disposition row for a `write_node_lock` ask in dPlacedRequest's `## Dispositions`
  section, a row only unit 92's pass appends. Unit 92 is WONTDO, retired as moot by RUN.md's rescope entry of
  2026-12-13T08:29:02Z (this spec's §8 F2), and 97 S20 and 97 AC14 each carry a mark withdrawing them at rev-4 as
  moot: no pass appends the row, so the count reads `0`. The clause's red case is a second row appended by a re-run, which
  a count of `0` excludes; the three clauses that read spec 97's text hold. The spec is frozen at its close, so the
  clause stands as written and the reading is recorded here.
- AC7 names "a token of two or more segments" without a probe spelling; this pass read it as a token holding a `/`
  after its trailing `/` is stripped, the reading S1's `check_dir_shaped` gives a file path.
- AC15's consumes-from grep over `<spec 97>` matches two lines, the §3 Edges line and a §9 revision-log line; the
  criterion reads the Edges line, which names `S26`.
- Files touched names `RUN.md` and specs 96 and 97; this pass wrote none of them: specs 96 and 97 are CLOSED and
  frozen, their amendments landed by the spec passes AC21 reads, and RUN.md is the main loop's. The README changes
  only by the build index render. The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets
  it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
