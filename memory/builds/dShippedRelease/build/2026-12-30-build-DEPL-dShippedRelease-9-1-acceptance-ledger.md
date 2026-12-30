# DEPL-dShippedRelease-9 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-9
**Caused-by:** DEPL-dShippedRelease-9

The builder pass of 2026-12-30, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each plant ran by itself,
and the arm of the deployer's selftest was called by `python -c`. No target of anyone's was installed into.

**Evidences:** DEPL-dShippedRelease-9
- AC1 — `python instruction_units.py fixture --plant runbook-order` — the rows read `c`, `a`, `b`, where `a` requires `c` and `b` requires `a`. The
  second edge is the plant's own: without it `b` needs nothing and stands before `c`, which `runbook-stale` shows. A second render moves no byte,
  over CRLF endings, over a file with no final newline and over prose that quotes the marker too. In the tree the numbered rows stand in the
  order `kit_factory.py --list` prints.
- AC2 — `python instruction_units.py fixture --plant runbook-hand-edit` — one byte of a row, a row taken out and a line put in each exit 1 on
  one whole line: the file, the marker, the line, the character, both texts and the remedy. The check writes nothing. The region restored is
  green, and so is a byte changed outside the pair.
- AC3 — `python instruction_units.py fixture --plant runbook-stale` — a new `requires` edge with no render exits 1. After `--render-scope
  runbook` it exits 0 and the order has moved.
- AC4 — `python instruction_units.py fixture --plant runbook-not-installable` — the kit's row carries `—` and its reason, and sorts last. With the
  key absent it is numbered.
- AC5 — `python instruction_units.py fixture --plant runbook-refusals` — each case the criterion names exits 1 by the write and by the check, on its whole
  message, with `git hash-object`'s input unmoved. A tree with no runbook prints `runbook: no target in this tree` and exits 0. `--check-render`
  with no scope is green over the row there, and red once a stale region is there.
- AC6 — `python tools/govkit/check_runbook_parity.py` — not run in the tree, being a leg. A copy of it in a scratch repository, beside this tree's own
  registry and runbook, prints `0 problem(s) · pin 0`. `check_runbook_population` of the deployer's selftest holds the other cases.
- AC7 — `tools/gate-legs.json` — the read prints one row, its argv `--check-render` with no scope and its `doc_reads` `None`. Nothing was changed.
- AC8 — `python instruction_units.py fixture --plant runbook-tokens` — the rows spell `<prefix>/a/a.sh` and `<preset>`, no brace and no literal prefix. A
  pipe stays in its cell, and `{nosuch}` refuses naming the kit and the token.
- AC9 — `git grep -n -F "playbook:runbook" -- '*renderers.toml'` — it prints lines, as the read of "the rendered order" does, and `--check-render
  --scope runbook --target .` exits 0 on the tree.
- AC10 — `python instruction_units.py fixture --plant runbook-lock` — `.governance/instructions.lock` keeps its bytes over the render, the charter's
  row its only one, and `check_lock` is green over a byte changed outside the pair.

**Seen to miss.** Each break was made in the process that ran the case, never in a file of this tree.
- The rows in the order of the alphabet: `runbook-order` misses.
- A check that is always green: `runbook-hand-edit` and `runbook-stale` miss.
- `installable` not read: `runbook-not-installable` misses. An unknown token let through: `runbook-tokens` misses.
- A lock row written by the scope: `runbook-lock` misses twice, on the lock's bytes and on `check_lock`.
- The checker reading a row outside the pair, and the checker crediting no rendered row: `check_runbook_population` misses on each.

**One order, followed and run.** Three planted kits, each requiring the one before it against the alphabet, were installed by `govkit.py install` in
a scratch gov and by hand from the rendered table in a copy of the target. The adopters ran with the same words in the same order. So did
the renders of an update.

**What stood before this pass.** The checker held the registry and the anchors to one population both ways, and that is untouched. It read no
region, so the rendered half of S6 is new. The row, the scope, the region, the sentences and the plants were all left to build. S8 asked
for a leg that declares no `doc_reads`, and it stood so.

**The regenerate order.** No stage of `regen.py` renders the region, by the spec's own non-goal. The bar's reading of it is the leg
`instruction render (one renderer of record)`, whose red names the one command.

**What the cases took**, each by itself on node d beside other sessions:
- `runbook-refusals` took 4 s, PINNED at `f2c963b4`, and each other plant 1 s or less, PINNED at `f2c963b4`.
- `check_runbook_population` took 0.3 s, PINNED at `f2c963b4`.

No ceiling moved, and no guard was added or widened.

OWED: both arms seen red by the main loop, and the legs of the spec's list with `instruction units selftest` beside them.

**Not driven.** `instruction_units.py fixture` with no plant, `selftest.py`, and the leg of `check_roles.py`, owed as the brief says.
