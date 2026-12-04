# TOOL-aLoweredFloor-6 red-fix 5 — help page commands fixed in 7865feb1

**Serves:** red-fix TOOL-aLoweredFloor-6

- **Leg:** help page commands
- **Red line:** docs: RUN help/pass-legs.md:145 GOV_NODE=<tag> python tools/run-gates/pass_legs.py --scope-prove "<scoped leg>": holds the placeholder <tag>, so the block is not run; mark it run: no with its reason
- **Files:** help/pass-legs.md, memory/map/generated/symbols.json, tools/run-gates/py_reads.py
- **Commit:** 7865feb19d95a3bca92f8a32195b18f2831d0eee
- **Rerun:** not re-run alone; the next bar's reading of the leg is the rerun
- **Caused-by:** TOOL-aLoweredFloor-6
