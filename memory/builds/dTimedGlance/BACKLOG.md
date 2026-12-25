# dTimedGlance — asks

## Asks
- TOOL-dTimedGlance-2 · filed 2026-12-24 · A ps THAT ANSWERS BADLY STILL READS AS NOTHING RUNNING. `read_ps_table` in run-gates.sh takes exit 0 as a whole table. Over a `ps` that prints its header and no rows and exits 0, check_residue_gone reads an attempt as clear beside a live process and remove_descendants says nothing while a child lives; measure_foreign alone asks for its own row. The code before TOOL-dTimedGlance-1 did the same. On node d the MSYS `ps -ef` also aborts for seconds at a time while `ps -e` answers, and the reap then kills only the root · seen `tools/run-gates/run-gates.sh`@a8e0631ed4 run `grep -n "= 0 ] && return 0" tools/run-gates/run-gates.sh` · accept a table that lacks the reading shell's own row reads as unknown for every caller, and the spec says whether a crashed `ps -ef` falls back to `ps -e`

## Dispositions
- SEV · TOOL-dTimedGlance-2 · MED · a reap reports a tree as gone when the table simply lacked its rows, and a leg can then read HOST beside live processes
- KEEP · TOOL-dTimedGlance-2 · a run-gates runner change of its own; this build bounds the read and does not judge an answered table
