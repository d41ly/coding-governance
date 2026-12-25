**Serves:** log TOOL-aDatedDelegate-1
**Caused-by:** TOOL-aDatedDelegate-1

# Acceptance ledger — TOOL-aDatedDelegate-1, the minter owes a version for the delegates the verdict-epoch gate scans

Node `a`, 2026-12-24. BASE is `00ac1f245f`, the build is `04aeaa1041` and its fix pass is `a40611aaa1`. The builders took their
own readings. The main loop took every reading below again on `a40611aaa1`, by scratch scripts that import the module and
call it; no whole suite ran.

**Evidences:** TOOL-aDatedDelegate-1

- AC1 — `derive_epoch_state` — over `36c4a2ea80^..36c4a2ea80` memory-tree read `moved`, its text naming `36c4a2ea80` and one file.
  The base's `govkit.py` read `clean · 2.205` over the same range.
- AC2 — `check_mint_verb` — called alone: `epoch` FAILED for the fixture kit, `mint` wrote 1.0 -> 1.1, `epoch` then read clean.
  Over the base's `govkit.py` the three lines were red.
- AC3 — `check_mint_verb` — the same call: each unreadable form was a FAILED line from `epoch` and from `mint`, exit 1, over an
  empty range. The fix pass added a second assignment after `&&`, after `export` and indented, an absent file and a byte that is
  not UTF-8.
- AC4 — `tools/memory-tree/check-verdict-epoch.sh HEAD` — 31 scanned paths, none missing from the shipped sources and what
  `read_delegates` returns together. `tools/check-spec-tokens.py` was in the second and not in the first.
- AC5 — `check_descriptor_keys` — no finding; the base's module names `delegates` as undeclared on the same tree. `grep` printed
  the exemption's two new lines, and a read of the diff found each text of section 4 changed.
- AC6 — `cmd_shipped` — over one tree, the base's and the built `govkit.py shipped` printed the same bytes with `--epoch` and
  without, by `cmp`.
- AC7 — `gov:kit memory-tree@2\.[0-9]+` — one value, 2.207, equal to `KIT_MEMORY_TREE_VERSION`.
- seen-red — `govkit selftest` — red `04aeaa1041` — green `04aeaa1041` — the `govkit.py` of 00ac1f245f put back: the AC2 and AC3 lines red
- seen-red — `govkit selftest` — red `a40611aaa1` — green `a40611aaa1` — the reader of 04aeaa1041 put back: the `&&` and `export` forms red
- seen-red — `govkit selftest` — red `a40611aaa1` — green `a40611aaa1` — the `except` branch answering no fault: the absent file and the undecodable byte red
- seen-red — `govkit selftest` — red `a40611aaa1` — green `a40611aaa1` — the rule for a path above the repository removed: the AC2 lines red
- seen-red — `govkit selftest` — red `6a77a7787b` — green `7bf3a18dfe` — the checker's row in the guard, over the merge of origin/main: the arm that plants the checker as the missing entry red

The whole landing case, in a scratch clone of `a40611aaa1`: one commit moved `tools/check-spec-tokens.py` alone. The gate, with
`GATE_PUSH_BASE` set, exited 1. `govkit.py mint` wrote memory-tree 2.207 -> 2.208 and its carriers, where the base's minter had
printed `clean`. With that committed, the gate exited 0.

In the same clone the kickoff manifest's check went red after the mint, because the mint writes
`tools/memory-tree/check-memory-hygiene.sh`, which that manifest watches. That is `TOOL-aMendedFleet-108`, and it stands.

On 2026-12-25 the branch took origin/main at `0561beeb0b`. Over that merge the arms of `check_mint_verb`, `check_own_delegates` and
`check_selftest_guard_inputs` held, each called alone. The gate printed 36 scanned paths, the five that main had added among them,
and `read_delegates` and the shipped sources held them all with no edit here.

OWED at the landing: the `govkit selftest` and `verdict-epoch self-test` legs whole, which are held.
