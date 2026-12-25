**Serves:** research TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12
**Caused-by:** TOOL-dSteadyBar-1
**Answers:** memory/builds/dSteadyBar/prompts/2026-12-24-prompt-TOOL-dSteadyBar-1-2-reuse-scout.md task-sha=e93346a69c6b

# Reuse scout: dSteadyBar's twelve units, its return

The return of the gov-reuse-scout dispatched from `memory/builds/dSteadyBar/prompts/2026-12-24-prompt-TOOL-dSteadyBar-1-2-reuse-scout.md`, run direct/a0a85f467b75eb9a8, extracted from its transcript by script. It ran after the build, so it grades the seams the specs chose and chose none of them.

**outcome:** seam
**seam:** `tools/run-gates/run-gates.sh`
**Index:** c8bd9572

## Matches

- tools/run-gates/run-gates.sh — bytecode-free spawns (units 1, 10, 12) — use the runner's own `"$PYBIN" -B` per spawn; where a child starts further programs, set PYTHONDONTWRITEBYTECODE in that child's env= only, as the `govkit.py shipped` call does (line 3523); never export it, every leg would inherit it
- tools/run-gates/run-gates.test.sh — arms for those spawns (units 1, 12) — extend run_pl_legs (5154), and build_hv_repo (3965) with run_hv_bar (3977); take the variable out with `env -u` or `unset`, or the host's setting hides the red
- tools/run-gates/verdict_backends.py — policy copy and bytecode in the verdict plants (unit 2) — extend write_fixture_tree with its policy.glob("*.py"), and FIX_ENV
- .githooks/pre-push.test.sh — policy copy in the pre-push fixtures (unit 5) — extend POLICY_COPY and write_policy_kit (406-414), which feed FX_INPUTS
- .githooks/pre-push.runlog.test.sh — policy copy in the bypass arm, and the exit table (unit 7) — extend the copy loop in check_byp_refused (1171) and the table's `exempt:` rows (from 1269)
- tools/check-line-length.test.sh — policy copy in the line-length fixture (unit 9) — extend build_repo (365) and its P/kit staging, with a *.py and *.toml glob
- tools/run-gates/run-gates.sh — bounded census ps read (units 10, 12) — extend measure_foreign (4995), its $WORK/census.ps file and its `unknown` path
- tools/run-gates/run-gates.evidence.test.sh — arms for the bounded read (units 10, 12) — extend the AC3 ps-* stub loop (1300-1330) and the V3 arm that slices measure_foreign (1472)
- tools/run-gates/measure_legs.py — job-list read of the profiler (units 4, 12) — extend the held job handle and the QueryInformationJobObject binding read_job_accounting (905) uses, then scan_leg_trees (1194) and scan_census_tick (1225)
- tools/lexicon/selftest.py — merge-loss arms (unit 11) — add cases to the TOOL-aMendedFleet-3 fixture history (from 6262); the check is check_merge_losses in tools/lexicon/lexicon.py (2519), so no second gate is needed
- tools/run-gates/run-gates.evidence.test.sh — the GATE_CAUSE arm (unit 3) — follow the labelled-line shape of the basefrom leg (1005, 1022)
- tools/push-main.test.sh — stale lander arms (unit 6) — extend setup_repo (327), build_regen_fixture (1295), write_stale_index (1312) and PREPARE_REFUSALS (1682)
- tools/govkit/upgrade_steps.py — retired steps in the receipt arm (unit 6) — call read_retired (1045)
- tools/lib/resolve_prefix_token.py — hand-written {prefix} resolution (unit 8) — import a sibling's marked block, or carry it byte-identical
- tools/lib/refuse-wrong-shell.sh — wrong-shell coverage (unit 8) — carry the marked block, or add a named exclusion row

## Evidence

CONDITIONS. Paths are relative to C:/projects/coding-governance/.claude/worktrees/bar-lander-highs-4a37de. house_index.py ran from that root, exited 0, and its output was read whole, including its own '… more' cuts. HEAD moved to 90155f21 during the run, a commit titled as a records fold. All twelve units are already CLOSED in this tree, so the seams were read with the build's changes in them; to separate old from new I read the product diff from e0f261ed, all of it for the runner and only part for some suites. The mapping of units to behaviours is mine, from the build README and each spec's section 10; the task supplies none. The seam field names the runner because two of the five behaviours land there; the other seams are in matches.

ROWS

- TOOL-dSteadyBar-1 · grep for both bytecode spellings in tools/run-gates and tools/lib · seam · the runner already spells -B; no shared switch exists
- TOOL-dSteadyBar-2 · grep for policy copies, read write_fixture_tree · seam · one fixture writer owns the copy
- TOOL-dSteadyBar-3 · read the GATE_CAUSE and basefrom arms · seam · outside the five behaviours; the same suite holds the shape
- TOOL-dSteadyBar-4 · grep for BasicProcessId and IsProcessInJob in tools · seam · the job handle is held here; no other reader of the list exists
- TOOL-dSteadyBar-5 · read POLICY_COPY and FX_INPUTS · seam · the suite's own copy list is the place
- TOOL-dSteadyBar-6 · grep for the suite's builders and read_retired · seam · outside the five behaviours; the suite's helpers and one govkit reader fit
- TOOL-dSteadyBar-7 · read check_byp_refused and the exit table · seam · both are the suite's own
- TOOL-dSteadyBar-8 · index canonical copies, grep for cygpath -ml · seam · outside the five behaviours; two canonical blocks fit, the long-path conversion has none
- TOOL-dSteadyBar-9 · read build_repo · seam · the fixture already stages the kit
- TOOL-dSteadyBar-10 · grep for ps, read -t and timeout -k · seam · measure_foreign owns the read; no shared bound works without timeout
- TOOL-dSteadyBar-11 · grep for merge-losses across tools and .githooks · seam · the check and its fixture history already ship
- TOOL-dSteadyBar-12 · the searches for units 1, 4 and 10 · seam · it extends those same functions and arms

PIECES WITH NO FITTING SEAM

1. Policy-kit copy list: no shared helper owns it. The four fixtures derive it separately: the two .githooks suites repeat the same sed import scan, the other two use a glob. This is a kind past its second instance, so the charter's reuse rule points to one factory; the specs for units 5 and 7 give the counter-reason, that the suites ship apart and share no library. READER_FILES in tools/policy/check_policy.py (567) is no substitute, because it leaves out presets.py.
2. Shell bound that needs no timeout: none exists outside measure_foreign. tools/lib/run_tree_kill.py is Python and kills a child process it is handed, so it does not fit the shell read.
3. Long-path conversion (unit 8): winp in tools/memory-recall/recall-opened.test.sh (25) is a precedent inside one suite, not a shared copy.

BUG CLASSES. gotchas.py --for-paths selected fixture-passes-by-finding-nothing, two-answers-to-one-question and bounded-through-a-pipe-is-unbounded among 45 in all; I read only the start of that list.

NOT CHECKED. I ran no suite or gate, so no claim here says an arm passes.
