# TOOL-aHonedEdge-1 — acceptance ledger

**Serves:** log TOOL-aHonedEdge-1
**Caused-by:** TOOL-aHonedEdge-1

One builder pass, commit `89e6825255`, on 2026-12-27, node a. "Builder" marks what the pass observed by direct calls;
"main loop" marks what was observed afterwards at `89e6825255` or `888ae53f41`. The held suite `improve selftest` was
not run: it waits for the owner's typed opt-in.

**Evidences:** TOOL-aHonedEdge-1
- AC1 — `run_plant` over the proven plants — builder: `proven-less-work`, `proven-smaller`, the two joined, `proven-faster`.
- AC2 — `run_plant` over the changed-output and no-gain plants — builder: each verdict with its reason words.
- AC3 — `run_plant` over a replaced line plus an unrun branch — builder: `unproven`, naming the new line; the old line too.
- AC4 — `run_plant` over the two gates — builder: `proven-smaller` with `red` true, and `unproven` with `no planted red`.
- AC5 — `run_plant` over the files that judge and an empty commit — builder: `does-not-apply`, no command run.
- AC6 — `run_plant` over the scripts with a leg, with `--check` and with neither — builder: as the criterion says.
- AC7 — `owed` of the two plants — builder: `timing` and the held leg on the first, no `timing` on the second.
- AC8 — the command line over a proven, an unproven and a merge commit — builder and main loop: exits 0, 1 and 2, and every key under `--json`.
- AC9 — the digest of the fixture repository, and `git status` here around commit d750b1dd52 — builder: unchanged, the work directory empty.
- AC10 — `run_command` over the two fixtures, by `check_runs` — builder and main loop: three opens, one uncounted child, no child after a timeout, every subprocess in the two bounded blocks.
- AC11 — `run_plant` under each stand-in — builder: every one of the ten broken rules moved its verdict.
- AC12 — `govkit.py selfcheck`, `docs_leg.py`, `gen_map.py --check` — main loop: exit 0 each; the one line that names `improve` is the report every sibling kit gets.
- AC13 — arm T's commit in a scratch clone at `04dc1950eb` — builder: `proven-smaller`, `gate` names `gen_build_index.py`, `red` true. That run predates the last edit of `prove.py`, which touches links and altered files alone.
- seen-red — `improve selftest` — red `89e6825255` — green `89e6825255` — the verdict arm, by the builder: each of the ten broken rules put in place of its function, each moving its plant's verdict
- seen-red — `improve selftest` — red `888ae53f41` — green `888ae53f41` — the command-line and run arm, in a scratch copy: progress printed on stdout, the copies kept after the run, and one in place of the count of opens, each red alone
