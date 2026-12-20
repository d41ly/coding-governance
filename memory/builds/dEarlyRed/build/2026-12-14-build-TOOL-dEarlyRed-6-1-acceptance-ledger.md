# TOOL-dEarlyRed-6 — acceptance ledger

**Serves:** log TOOL-dEarlyRed-6
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-6

No merge bar, self-test suite or gate leg ran in this pass. Every observation below is a pass-time probe
on 2026-12-14 in a scratch clone under `%TEMP%/er6`, cut from base `8de8eda22`, its `origin` removed,
first at the base and then with this pass's code and re-rendered view applied as one commit; the clone
was removed after. The record plant was one commit adding a deviation record under
`memory/builds/dEarlyRed/build/`, Follow-through `usage spec-revised`, amending no clause. The new arm
of §7, the five moved build-index selftest arms, is owed its RED-first observation at the close.

**Evidences:** TOOL-dEarlyRed-6
- AC1 — `False` — the probe printed `False` with the pass's `VIEW_HEAD`.
- AC2 — `git diff --quiet -- V` — at the base, after the plant, `python tools/memory-tree/gen_build_index.py --write` changed line 5 of the view from 2480 to 2481 deviation records and the diff exited 1; with the pass's code the same steps left the view unchanged and it exited 0.
- AC3 — `as-built clean ·` — `python tools/memory-tree/gen_build_index.py --check-asbuilt` read 2480 deviation records before the plant and 2481 after, at the base and with the pass's code alike. DERIVED
- AC4 — `git grep -n 'its head included' -- tools/memory-tree/asbuilt_view.py` — printed nothing, exit 1; `git grep` of `TOOL-dEarlyRed-6` counted 3 lines in `asbuilt_view.py` and 2 in `gen_build_index.py`. DERIVED
