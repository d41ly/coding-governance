# TOOL-dLinkedLibrary-45 deviation 452 — the lexicon's verb pin re-measured, since deleting the nested `_is` drained one offender

**Serves:** deviation TOOL-dLinkedLibrary-45

- **Departs from:** TOOL-dLinkedLibrary-45@rev-3 [S1]
- **Hand-off:** spec-to-code
- **Before:** the spec's Files touched names `tools/govkit/govkit.py`, `tools/govkit/selftest.py`, `tools/lib/region.py` and `tools/lib/resolve-python.test.sh`, and states no move of `.lexicon.conf#VERB_OFFENDER_PIN`.
- **After:** `.lexicon.conf#VERB_OFFENDER_PIN` reads one fewer than its value at base, with a comment naming what left and that nothing arrived.
- **Cause:** builder discovery
- **Reason:** S1 deletes `find_block`'s nested `_is`, which the lexicon grades as a verb offender (`lexicon.py --suggest _is --as py.function` answers `use _check`), and the pin is an equality in both directions, so `lexicon.py --check` refuses the drain until the declaration records it. The names this pass adds, `scan_param_sites`, the suite's `write_thing` and govkit's inline `region_py` block, are verb-led and arrive as no offender.
- **Evidence:** `python tools/lexicon/lexicon.py --check` exited 1 naming the drain before the edit and 0 after it (DERIVED from the builder's probe).
- **Risk:** editorial
- **Approver:** author, the gov-builder pass of the unattended run, under the build README's `author-recorded` value
- **Follow-through:** ask TOOL-dLinkedLibrary-119
- **Caused-by:** TOOL-dLinkedLibrary-45
