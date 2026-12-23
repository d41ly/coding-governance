# TOOL-dMendedShelf-4 — acceptance ledger

**Serves:** journal TOOL-dMendedShelf-4
**Caused-by:** TOOL-dMendedShelf-4

Observed by the gov-builder pass on node d, 2026-12-23, over base `64d83caac4`, each probe importing
`tools/govkit/selftest.py` as a module and calling `check_fragment_wiring` alone over a scratch
directory. No gate, suite or bar ran in the pass: the `govkit selftest` run and the new arm's RED-first
observation are the main loop's at the close.

**Evidences:** TOOL-dMendedShelf-4
- AC1 — `check_fragment_wiring` — at BASE, blob `654cf89b`, the call raises `FileNotFoundError` naming `<scratch>/frag/tools/settings-merge.py`; with the runtime kit's `mkdir` moved ahead of the copy it raises nothing, every `fragment wiring:` arm prints `ok` and `FAILURES` is empty.
- AC2 — `govkit selftest` — the full suite run is OWED to the owner's typed `slow suites:` and then to the daily held job; it has not been observed, so no red past `check_fragment_wiring` is named or classed here, and the suite is not claimed green. A red that run reveals is classed by this build's README rule before it is fixed, as its own mechanism.
