# TOOL-dEarlyRed-5 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-5
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-5

No merge bar, self-test suite or gate leg ran in this pass. Every observation below is the builder's
pass-time probe on 2026-12-14 in its pass tree, cut from base `57d9d55d3`. `M` is
`python tools/run-gates/attr_cache.py` from the tree's root, and `D` the spec's scratch directory under
`D:/tmp/claude/s/066523575844/scratchpad/dEarlyRed/wf/er5`, laid out as §6 states. AC5 runs the merge
bar's runner in a fixture, which a role agent may not run, so the main loop observed it; arm 7c of
`run-gates.test.sh`, the `New arm:` of §7, is the same case and is owed its RED-first observation at
the close. In place of AC5 the builder lifted `derive_attribution`, `add_attr_worktree` and
`derive_age` from the runner by name into a scratch repository under `%TEMP%/er5p`, wrote A's entry
with `M write`, and drove the reader with the globals `run_attribution` sets.

**Evidences:** TOOL-dEarlyRed-5
- AC1 — `out file: bad` — `M write --common D/common --sha` forty `a`s `--run D/run --root D --legs D/legs` exited 0, and `M read` with the same sha and the key `derive_entry_key("h1", "-")` exited 0 printing `status` TAB `fail`, `rc` TAB `1`, `run`, `root`, `when` and an `out` line whose file read `bad`.
- AC2 — `h2 rc=1 out=[]` — `M read` with the key from `h2` exited 1 printing nothing, and with the key from `h1` and the blob `0123456789abcdef0123456789abcdef01234567` exited 1 printing nothing. In a scratch repository with `tools/x.sh` committed, `--row h1 --argv` its argv hit, `--row h2` missed, and one appended line in `tools/x.sh` missed until the file was restored.
- AC3 — `trunc rc=1 out=[]` — with the entry file cut to its first line, `status` TAB `fail`, `M read` exited 1 printing nothing.
- AC4 — `0` — after `touch -d '31 days ago'` on `common/gate-attr-cache/aa/<a sha>`, `M write` for forty `b`s exited 0 and `ls` of `aa/` counted 0 entries; the first write had left no `pruned` stamp, and the second wrote one.
- AC5 — `INHERITED` — the main loop observed it in a one-leg fixture repository built as arm 7c builds it, under `%TEMP%/er5fx-base` and `%TEMP%/er5fx-unit`: a plain bar at commit A, then commit B adding a text file, then the bar at B with `GATE_ATTRIBUTE` naming A. With the kit at base `079361b1` the leg printed `GATE attr  branch only  OWN · green at R · blocks` after an `R worktree` line, the behaviour replaced. With this pass's kit it printed `GATE attr  branch only  INHERITED · offenders 1 · at <A> · from R's cached run <run id> · blocks`, the summary ended ` · 1 from the cache`, and no `R worktree` line printed. The builder's lifted-reader probe, which stood in before the main loop ran this, is recorded in the paragraph above.
- AC6 — `attr_cache.py read --common` — re-observed by TOOL-dEarlyRed-13 against the anchor its deviation record `2026-12-14-build-TOOL-dEarlyRed-5-deviation-18` moves AC6 to: `git grep -n 'attr_cache.py read' -- tools/run-gates/run-gates.sh` printed one line, 5431, and an `awk` from `derive_attribution() {` (5388) to its closing `}` alone (5549) printed line 5418 holding `the diff against R touches its comparator`, then 5431, then line 5483 holding the `add_attr_worktree` call that makes the R worktree, all inside the function. The first observation's bound, line 5541 holding `add_scratch_worktree`, sits in `add_attr_worktree` outside it, and measured nothing there.
- AC7 — `widened:2026-12-14-build-TOOL-dEarlyRed-5-widen-4` — `python tools/gate-lint/sh_hygiene.py --shell-role --measure . tools/run-gates/run-gates.sh` printed 3996, the runner row's second field is 3996, and its last field names that widen record; the suite's row holds its measured 3422 under widen-5.
- AC8 — `gate-attr-cache` — `git grep -c` counted 3 lines in the run-gates README and 2 in `run-gates.sh`, `bar-attribution` 1 in `help/README.md`, and `attr_cache` 1 in the dossier and 14 in `symbols.json`, each count DERIVED from the run.
