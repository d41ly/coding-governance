# DEPL-dBlankedReceipt-3 acceptance ledger

**Serves:** log DEPL-dBlankedReceipt-3
**Made-by:** lease-dBlankedReceipt
**Caused-by:** DEPL-dBlankedReceipt-3

The gov-builder pass over base `1e3668e18`. `J` and the probes `P1`, `P4` and `P6` were run as §6
spells them, from the worktree root; `FIX` was `$TEMP/dbr3`, holding the base worktree at `85bb5374`.
The unit adds one suite arm, `check_descriptor_catalog_arms` in `tools/govkit/selftest.py`; its
RED-first observation, its seen-red line and the suite's run are the main loop's, at the close.

The arm was also called in process over a scratch gov copy, `$TEMP/dbr3/gc`, a copy of the tree made a
one-commit repository as `main` makes its own, with `run_selfcheck` stubbed to exit 0: every one of its
in-process checks printed `ok` and none failed, the plant was restored byte-identically, and the arm
took a few seconds beside the two selfcheck runs it makes. The two real gov-copy selfcheck runs, and
so their time against the leg's 11750-second ceiling that §5 leaves UNVERIFIED, are owed to the close:
a builder runs no selfcheck. §5's sys.modules risk: no arm of `tools/govkit/selftest.py` imports
`regen`, `product_tests` or `legacy_ledger` by bare name, and `docs_leg.py`'s bare import of
`legacy_ledger` runs in a subprocess.

**Evidences:** DEPL-dBlankedReceipt-3
- AC1 — `P1` — printed `True` six times
- AC2 — `J` — printed no finding and `pairs 112`
- AC3 — `J "$FIX/base-dk.json"` — printed 36 findings and `pairs 112`, among them `catalog LEG_KEYS` `'chunk'` `for table gate_leg —`, `catalog KEY_ORDER` `'name'` `for table gate_leg.gov —`, `catalog READ_CLASSES` `'clock'` `for table gate_leg.reads —` and `catalog READ_CLASSES` `'remote'` `for table gate_leg.gov.reads —`
- AC4 — `P4` — printed 12 `<catalog> <table> ok` lines and no `MISS`
- AC5 — `python -` over four rows — printed exactly four findings: the stale `zz_gone` line, `does not load:` for `NO_SUCH_KEYS` and for `no_such.py`, and `every key it holds is excluded` for `READ_CLASSES`; the `KEY_ORDER` row keeps its `pass_leg` exclusion beside `zz_gone`, deviation 7
- AC6 — `P6` — printed `3e []`, `lf []` and a `control` line holding `reads.paths beside history`; run from `"$FIX/base"` its `3e` line held `table gate_leg.gov.reads: undeclared key 'paths'` and `table gate_leg.reads: undeclared key 'paths'`
- AC7 — `python -c` — the `govkit selftest` row's guard holds the four catalog files through `{prefix}`, and `leg_factory.py --check` printed `fresh · 234 legs, the manifest is what --write renders`
- AC8 — `"$PY" -c` — the `ast` count of `check_descriptor_catalog_arms` calls in the body of `main` printed `1`
- AC9 — `grep -n "CATALOG_JOINS" WIRE-INTO-PROJECT.md` — printed one line of the descriptor-authoring paragraph naming `LEG_KEYS`, `govkit selftest` and `CATALOG_JOINS`
- seen-red — `govkit selftest` — red `5513ab01a` — green `5513ab01a` — `check_descriptor_catalog_arms`, by direct check over a scratch gov copy without `memory/builds/`: with `chunk` cut from LEG_RENDERED_KEYS the join named it; with `paths` cut from LEG_READ_MEMBERS the copy's selfcheck named the undeclared key, and the arm then ended on a KeyError
