# TOOL-dWellOiledMachine-115 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-115
**Caused-by:** TOOL-dWellOiledMachine-115

This pass ran no merge bar and no self-test suite, and no gate but the naming lexicon, which it did not need: it
named nothing new. The pass started from base `1189f7261`. It writes no product path and edits no other spec: by S25
every rev bump was the spec passes', and specs 90 to 108 are CLOSED or WONTDO and stay frozen (P19), so this unit's
items stand as its own text, a supersession. This pass observes AC1 to AC17 at HEAD on 2026-12-18 and closes the
spec. `<spec N>`, `<X of spec N>`, `<§4 of spec N>`, `<Fixture of spec N>` and `<loader>` are as the spec's §6
defines them. Every command below ran from the repository root in Git Bash; every figure is PINNED 2026-12-18.

**Evidences:** TOOL-dWellOiledMachine-115
- AC1 — the four Edges greps over `<spec 103>`, `<spec 104>`, `<spec 106>` and `<spec 107>` printed `1`, `1`, `1`, `1`.
- AC2 — `<§4 of spec 103>` and `<§4 of spec 106>` piped to `grep -c "once on the first line of §4's fixture"` printed
  `1` and `1`.
- AC3 — `<Fixture of spec 96>` and `<Fixture of spec 97>` piped to `grep -c "<loader>"` printed `1` and `1`: each
  fixture keeps its loader line.
- AC4 — `git ls-files --error-unmatch 'tools/runtime/supervise.py' 'tools/memory-tree/door_fixture.py'` exited 0.
  `<AC8 of spec 108>` counted `tools/runtime/supervise.py` 1, `tools/memory-tree/door_fixture.py` 1,
  `only a file at the repository root` 1 and `error-unmatch supervise.py` 0; `<§4 of spec 108>` counted
  `error-unmatch lib-unattended.sh` 1; `<S8 of spec 108>` and `<S10 of spec 108>` each counted the quoted pair 1 and an
  unquoted fixture path 0.
- AC5 — `<§4 of spec 108>` counted `0 for each full path and 1 for each bare name` 1.
- AC6 — 97 S1's walk, cut from `<S1 of spec 97>` and run over the quoted pair, printed the one line
  `subprocess calls 36`. Over `<spec 97>`, `isinstance(n,(ast.List,ast.Tuple))` counted 1 and `not in ok` 0;
  `<S10 of spec 108>` counted `test_no_bare_bash_argv` 1; `^### What the walk does not check` counted 1 over
  `<spec 108>`, and its §10 onward counted `test_no_bare_bash_argv` 2 (1 or more). `<AC8 of spec 94>`,
  `<S1 of spec 97>` and `<AC1 of spec 97>` each counted `exactly the line .subprocess calls` 1 and
  `prints nothing|expecting no output` 0.
- AC7 — the same walk over a copy of `tools/runtime/supervise.py`, one of four scratch Python files under the
  run's scratchpad (the criterion's fixture), holding S12's six staged cases printed six `<file> <line>` lines, then
  `subprocess calls 29`; over a file whose only spawn is `subprocess.run([resolve_bash(s), s])` it printed only
  `subprocess calls 1`; over `subprocess.run(resolve_shell_argv(["bash", "x"]))`, and over
  `argv = ["bash", "x.sh"]; subprocess.run(resolve_shell_argv(argv))`, one `<file> <line>` line each, then
  `subprocess calls 1`. `<AC10 of spec 108>` counted `isinstance(n,(ast.List,ast.Tuple))` 1 and `isinstance(n.args` 0;
  `<S10 of spec 108>` and `<AC8 of spec 94>` each counted `cmd = ['bash'`, `args=['bash'` and `] + y` 1.
- AC8 — over `<spec 98>`, `declare -A _SUBJ` 1, `1081-commit window` 1, `read_attribution_tokens --reverse` 0 and
  `tools/unattended/lib-unattended.sh@05ab0d1f8:1149` 1.
- AC9 — `mktemp -d` counted 1 over `<spec 96>`, 1 over `<spec 97>` and 2 over `<spec 101>`; `rm -rf "$fx"; git init`
  counted 0 over each. The two concurrent runs of spec 101's `### The fixture` slice printed `3` twice, in about
  5 seconds, and left no `abb95.*` directory under `%TEMP%`. `abb95.XXXXXX` over `<spec 101>`, `abb96.XXXXXX` over
  `<spec 104>` and `abb97.XXXXXX` over `<spec 107>` each counted 3; `never share a repository` counted 1 over each.
- AC10 — `spec-9[5-7]\.md:[0-9]` counted 0 over each of specs 98, 99, 100, 102, 103, 105 and 106; `prints lines`
  0 over specs 103 and 106; `RUN.md:30` 0 over spec 100; `lines 20 and 124` 0 over spec 108.
- AC11 — `<AC14 of spec 97>` counted `exactly 1` 1; `<AC12 of spec 97>` counted `SEV · ` 0; `<S21 of spec 108>`
  counted `AC14` 1.
- AC12 — `<AC15 of spec 108>` counted `grep -c "tree-wide re-render"` 1, `grep -c "TOOL-dWellOiledMachine-93"` 0 and
  `grep -c "re-render"` 0; `<S17 of spec 108>` counted the tree-wide re-render sentence 1.
- AC13 — the §10 onward of specs 101, 104 and 107 each counted `routed_commits.py` 1.
- AC14 — the script under spec 97's `### Fixture`, piped to bash, printed `ordered []`, `late [94]` and
  `unamended [94]`, exited 0 and left no `abb97.*` directory under `%TEMP%`. `<Fixture of spec 97>` counted
  `^loop() { r=""; for n` 0 and `AC15` 2 (1 or more). Liveness: `late` and `unamended` read `[94]`, so the loop can
  read a negative and `ordered []` is not an empty population.
- AC15 — spec 108's Files touched counted `RUN.md` 1; `<S11 of spec 108>` counted `park entry` 1.
- AC16 — `<AC11 of spec 108>` counted `kit/dogfood doc parity` 1 and `Files touched/{p=1;next}` 1; over `<spec 96>`
  the §7 slice counted `kit/dogfood doc parity` 1 and the Files touched slice `tools/memory-tree/README.md` 1.
- AC17 — the loop over specs 98 to 104 printed nothing, and `grep -c '^\*\*Status:\*\* WONTDO' <spec 92>` printed `1`.

Found while probing, folded by M3 with no criterion moved:
- S25 asks that the rev bumps' spec pass name this unit and none of TOOL-dWellOiledMachine-90 to -94. `b1b9c4771`,
  "amendment tree wave 3 — units 109 to 115 land on specs 98 to 108", touches specs 98 to 108, names this unit by
  range, spells none of `TOOL-dWellOiledMachine-90` to `-94`, carries `Pass: none`, and is an ancestor of unit 108's
  build commit `9ad77c65f` (`git merge-base --is-ancestor` exits 0). The clause is read as met.
- §4 and §10 cite `build_commit`, `read_attribution_tokens`, `build_fixture` and `test_no_bare_bash_argv` by bare line numbers that have drifted; at HEAD they are found by
  `grep -n "^build_commit()" tools/unattended/lib-unattended.sh`,
  `grep -n "^read_attribution_tokens()" tools/unattended/lib-unattended.sh`,
  `grep -n "def build_fixture" tools/memory-tree/routed_commits.py` and
  `grep -n "def test_no_bare_bash_argv" tools/run-gates/measure_legs.py` (DERIVED). No criterion reads the lines.
- Files touched names specs 98 to 108 and the build README; the specs are CLOSED and frozen and were not written,
  and the README changes only by the build index render.
- The status header read DEFERRED at the pass's start, not INPROGRESS; the pass sets it CLOSED.

Owed to the main loop at the close: no arm is added or moved (spec §7). The gate legs §7 names run at the bar.
