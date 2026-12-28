# Spec brief amendment — PLAY-aKeenWhetstone-2: a measure that load cannot move, and a trial that ends today

**Serves:** research PLAY-aKeenWhetstone-2
**Caused-by:** PLAY-aKeenWhetstone-2

Written after the first brief, from a probe of the candidate commands on node a at `04dc1950eb` while other sessions
kept the machine busy. Where the two briefs differ, this one wins.

## What the probe found

Two runs of each command. `spawn` counts processes started by Python, `open` files opened, both summed over the
command and its Python children by a `sitecustomize` module on `PYTHONPATH` that adds an audit hook.

| Command | Wall s | Child CPU s | spawn | open |
|---|---|---|---|---|
| `tools/loop/loop_lib.py --check` | 2.9 · 3.7 | 0.7 · 0.7 | 49 · 49 | 229 · 229 |
| `tools/codebase-map/gen_map.py --check` | 21.5 · 20.6 | 21.1 · 20.3 | 3 · 3 | 836 · 836 |
| `tools/memory-tree/record_kinds.py --check` | 29.3 · 34.8 | 16.5 · 17.9 | 221 · 221 | 10754 · 10754 |
| `tools/memory-tree/gen_build_index.py --check` | 95.8 · 51.0 | 38.0 · 21.4 | 113 · 111 | 25794 · 25781 |
| `tools/roles/check_roles.py` | 74.0 · 35.7 | 58.8 · 52.4 | 300 · 300 | 21059 · 21059 |
| `tools/policy/check_policy.py` | 87.6 · 105.2 | 30.4 · 30.8 | 284 · 277 | 6349 · 6277 |
| `tools/roles/render_agents.py --check` | 84.0 · 84.4 | 61.0 · 59.1 | 551 · 593 | 10572 · 11004 |

Wall time doubled between two runs of the same bytes; the counts moved by at most 7%, and by nothing in four of the
seven.

## What changes

1. `judge.py` counts work first: processes started and files opened, over the command and its Python children, by
   the audit hook. A change proven to lower a count by more than that command's own run-to-run spread is
   `proven-less-work`. Timing stays: alternating pairs, median paired change, 95% bootstrap interval, five pairs, and
   only for a change that claims speed. A timing interval that straddles zero on a busy machine says
   `not-shown`, never `slower`.
2. Verdicts are then `proven-faster`, `proven-less-work`, `proven-smaller` (they can combine), `no-gain`,
   `behaviour-changed`, `does-not-apply`.
3. The sample is four files, not six: the most-touched non-test Python files of the window whose read-only command
   exits 0 inside 300 s (PINNED here). The rule and the command table stay as the first brief asks.
4. Behaviour is compared on the real tree and three perturbed copies, at least two of them shown to change the old
   command's output. The old command's outputs are taken once per tree and kept.
5. Each arm is capped: at most eight improvements, 45 minutes and one agent.
6. The replay prices nothing by wall time taken today; its agent times come from the committed ledgers.

## Kept from the first brief

The five plans, the three arms, the losing conditions with their numbers, the scoring order, the limits.
