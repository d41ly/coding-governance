# TOOL-dLinkedLibrary-80 — acceptance ledger

**Serves:** journal TOOL-dLinkedLibrary-80
**Caused-by:** TOOL-dLinkedLibrary-80

No merge bar, no self-test suite and no gate leg ran in this pass. Its probes ran on 2026-12-14 in the
pass tree cut from `91ecacd53`, each the criterion's own command or a `python -I` probe of the code it
names, every input's bytes written under the session scratch directory rather than `%TEMP%/rl80`, as the
run's harness requires, the bytes the criterion names. The `New arm:` line of the spec's Gates section is
OWED to the main loop at the close: its red on the staged break named there, then its green, inside the
`python resolver (behaviour + inline parity + idiom ban)` leg. Every line marked OWED belongs to the main
loop at the close.

**Evidences:** TOOL-dLinkedLibrary-80
- AC7 — `run_tree_kill_py` — the free-name read S11 adds to `tools/lib/resolve-python.test.sh`, cut from the suite as written and run by hand with `python -I` (3.12) and `python3 -I` (3.15), over every `*.py` file `git grep -l` lists for a parity row's opener, the canonicals included, read every block (DERIVED, the probe's own count of blocks read) and printed nothing; over a scratch copy of `tools/memory-tree/gotchas.py` with its `import signal` line deleted it printed `run_tree_kill_py <copy> block 1: signal is bound neither by the block, the host at module level, nor builtins`. A host planting `from os import *` was named `a star import binds names no read can name`, and an empty population printed `no Python block read`. Red at the pass base: `git grep -n symtable -- tools` printed nothing, so no arm read a block's free names. OWED: the `python resolver (behaviour + inline parity + idiom ban)` leg, and the arm's red on the staged break, `import signal` deleted from a copy of `tools/memory-tree/gotchas.py`.
- AC14 — `UNSET` — `python -I -c` loading `tools/govkit/steps/retire_reuse_lookup.py` by its path and calling `tools/govkit/steps/retire_reuse_lookup.py#read_map_cli` returned `None`, `x.py` and `x.py` for a BOM before `MAP_CLI="x.py"`, a BOM before a comment line and that assignment, and the assignment with CRLF, under Python 3.12 and 3.15 alike; `bash -c '. <file>; printf %s "${MAP_CLI-UNSET}"'` printed `UNSET`, `x.py` and `x.py` for the same bytes. Red at the pass base: the base blob of the step returned `x.py` for all three. `tools/govkit/steps/retire_reuse_lookup.py#render_conf` returned a BOM-led lookup conf's bytes unchanged, and re-pointed the lookup on the line after a BOM-led comment, its CRLF kept.

## S20 — the measured parity

Each input of unit 69's AC1, a BOM before a first-line assignment, a BOM before a comment line, and CRLF line ends, was compared with bash's output on the same bytes on 2026-12-14, this pass, on `GNU bash, version 5.3.15(2)-release (x86_64-pc-cygwin)` (PINNED, `bash --version` at this pass): bash leaves `MAP_CLI` unset for the first, where the step now reads `None`, and reads `x.py` for the other two, each line read without its CR, as the step does. The parity is claimed for the bashes the spec's S20 row names and for no other.

## Held rows

Copied from the spec's Scope table, each read at `4594a443c` by rev-4 or at `7834c75f9` by rev-5, and observed by no criterion of this unit; this pass writes nothing for any of them.

- S1 — held by unit 64 — unit 64 rev-7 S13 took the `region_py` population under `tools` and `skills`, and its ledger's AC10 line exec'd every listed copy.
- S2 — held by unit 64 — the same pathspec leaves `memory/` out.
- S3 — held by unit 64 — unit 64 built the refusal on `tools/lib/region.py#set_region`; each copy's `set_region` raised `RegionError` (its ledger, AC10).
- S4 — held by the lander — no unit pass moves a version: the lander mints at the landing through `tools/govkit/govkit.py#cmd_mint`.
- S5 — held at `7834c75f9` — unit 75 is WONTDO at rev-3; its predicate over `tools` and `memory/map` prints nothing, and no `.reuse.toml` part is tracked under `memory/map`.
- S6 — held at `7834c75f9` — over a scratch repository planting `unit.reuse.run-gates-2` and `unit.reuse.run-gates.2`, the predicate printed the first line only.
- S7 — held — unit 74 rev-6 holds its S23 and runs no render; `codebase-map coverage + freshness` reds a stale render.
- S8 — held — the Files touched list names `symbols.json` only where a row adds a function, and none does.
- S9 — held by the lander — `tools/govkit/govkit.py#cmd_mint` moves every carrier of a minted value through `tools/govkit/govkit.py#write_version_carriers`.
- S10 — goes with unit 74's held rows — unit 74 rev-6 declares no arm in the microformat or run-gates suites, so no floor owes a rise.
- S12 — held by unit 67 — the observed run is headed by `tools/memory-tree/gotchas.py#resolve_observed_argv`'s resolved bash.
- S13 — held by unit 67 — a missing pidfile fails the case's read as an exception, never a pass.
- S14 — held by unit 74 — `tools/memory-tree/reuse_entries.py#run_propose` refuses only on a whole-part, `$`-anchored compare; `propose` of `alpha.1` beside a live `alpha.12` exited 0.
- S15 — held — `memory/map/generated/symbols.json` lists `resolve_observed_argv` under `tools/memory-tree/gotchas.py`.
- S16 — held by unit 67 — `tools/memory-tree/gotchas.py#resolve_observed_argv` catches `mod.Problem`, the class `tools/memory-tree/corpus_ids.py#resolve_bash` raises.
- S17 — held by unit 67 — the same ledger line observes its path.
- S18 — held — `tools/memory-tree/corpus_ids.py#resolve_bash` and `tools/govkit/upgrade_steps.py#resolve_bash` both run a copy of the `resolve_bash_py` block, and `tools/govkit/upgrade_steps.py#resolve_shell_argv` refuses.
- S21 — held by unit 55 — unit 55 rev-3's arm drops every line naming the source path before it greps `region`.
- S22 — held by unit 55 — the arm writes one copy, the awk strip step, and no inserted-line copy.
- S23 — goes with unit 68 — the row-grammar read of `derive_log_departures` is never built.
- S24 — goes with unit 68 — no call into `row_grammar` from `derive_log_departures` or a `log-diff` plant exists under `tools`.
- S25 — held by unit 55 — the arm's comment says it observes exit 2 with a line only an absent reader prints.
- S26 — goes with unit 74's held S4 — no criterion reads the phrase.
- S27 — goes with unit 74's held S4 — the same.
- S28 — held — unit 74 rev-6 AC17 reads its pointer anchored on a comment line, and `tools/run-gates/regen.py#run_command` hands `Popen` a `TemporaryFile`.
- S29 — held by unit 64 — its pass landed no `resolve_bash` call; the one product call sits in `tools/memory-tree/gotchas.py#resolve_observed_argv`.
- S30 — held by units 71 and 72 — `help/adopt.md` carries each of AC24's tokens, written by their passes.
