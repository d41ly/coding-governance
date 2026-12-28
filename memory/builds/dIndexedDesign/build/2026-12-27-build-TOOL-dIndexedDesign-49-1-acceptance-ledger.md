# TOOL-dIndexedDesign-49 — acceptance ledger

**Serves:** log TOOL-dIndexedDesign-49
**Caused-by:** TOOL-dIndexedDesign-49

Every observation is the builder's, on 2026-12-27, node d, at base `0595cac904`. The probe took the driver and its suite as
its two path arguments, each cut by `git show` from the commit named, and loaded `tools/memory-tree/check-arms.py` by path;
that file is the same bytes at both commits and at this base. Its causes are the double-quoted assignments to `_d_why` and
`_dx_msg` outside comments whose `signature`, over `message_of`, meets the length S2 of TOOL-dIndexedDesign-49 states. A line
arms a cause when it holds that signature and is no comment and no negative assertion by `NEGATIVE_RE`. No suite, no slice of
one and no gate leg ran. S1 landed in the pass of TOOL-dIndexedDesign-16, as the spec's Rollout says, so this pass writes S3's
note alone.

**Evidences:** TOOL-dIndexedDesign-49
- AC1 — `python -c` — at `13ad8a5c35`, the pass commit of TOOL-dIndexedDesign-16, it lists the THIN clause and the two coverage
  clauses, `design.coverage could not be read` and `design.coverage refuse holds the Design exit`, and each has an arming line.
  The dispatch arm of the refuse clause holds that clause and not the site's own run. Over an empty driver the list is empty
  and the probe reads red.
- AC2 — `python -c` — at `dc2c553075`, the pass commit of TOOL-dIndexedDesign-1, it lists those and the two hand-off clauses,
  `design.handoff could not be read` and `the hand-off from Design to Build admits no such unit`, each armed; this pass's base
  reads the same. With both lines that assert the refuse clause deleted from a scratch copy of the suite, that clause counts 0
  and the probe reads red. With the dispatch arm alone deleted, the arm at the move into `BUILDING` still arms it, which this
  pass's deviation record states.
- AC3 — `grep -n "TOOL-dIndexedDesign-49 S3"` — over the ledger of TOOL-dIndexedDesign-16 it prints the note, a continuation
  line under AC7's answer that names `design.coverage`; this pass wrote it.

Owed to the close: the legs of the spec's Gates section, and the RED-first reading of the arm on its `New arm:` line.
