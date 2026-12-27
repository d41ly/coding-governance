# TOOL-aHonedEdge-2 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-2
**Caused-by:** TOOL-aHonedEdge-2

One builder pass, commit `8d7876a3e7`, merged at `20de7da222`, on 2026-12-27, node a. "Builder" marks what the pass
observed by direct calls; "main loop" marks what was observed at the merge. The held suite `improve selftest` was not
run: it waits for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-2
- AC1 — `run_range("limits")` — builder: each planted file is over the limits its row names, `repeated` and `unused` with their names.
- AC2 — `run_range("limits")` — builder: `again.py` first, `busy.py` behind each file over a limit, its old commit left out.
- AC3 — `no_command` of the same range — builder: `bare.py` and `sour.py`, and no judging file in any list.
- AC4 — `run_range("limits", order="plain")` with `build_bench` raising — builder: ranked by touches, each reading null.
- AC5 — `measure.py` twice over the range, with and without `--json` — builder and main loop: the same bytes.
- AC6 — `mended.py`, `fresh.py` and `budget=0` — builder: null old counts with their reasons, and `budget_reached`.
- AC7 — `measure.py` over the two empty ranges and the four that are none — builder and main loop: the reason, and `REFUSING`.
- AC8 — the digest of the repository around `measure.py`, a `RuntimeError` planted — builder and main loop: unchanged, the work directory empty.
- AC9 — `measure.py 4994211b08^1..4994211b08 --budget 0 --json` — builder: the three files in order, seven in `no_command`, `net_lines` equal to `git diff --numstat`.
- AC10 — `measure.py 564de11a66^1..564de11a66 --json` — builder: `pick` is `tools/govkit/upgrade_steps.py` over `net_lines`; `frozen` counted on both sides, `--check` with its reason. `git status --porcelain` moved by one line, the builder's own open edit; the digest of AC8 is what shows an unchanged repository.
- AC11 — `run_range` under the four stand-ins — builder: each outcome moved, and `run_plant("more processes")` reads `no-gain`.
- AC12 — `docs_leg.py` and `gen_map.py --check` — main loop at `20de7da222`: exit 0 both.
- seen-red — `improve selftest` — red `8d7876a3e7` — green `8d7876a3e7` — the range arm, by the builder: `check_judging_file` that says no, an order by touches alone, `measure_work` that reads the same and `scan_unused` that finds nothing, each moving its outcome
- seen-red — `improve selftest` — red `20de7da222` — green `20de7da222` — the command arm of `measure.py`, in a scratch copy: an empty pick with no reason, the copies kept after an exception, and a reason that keeps its volatile tail, each red alone against 13 held on the kit as merged
