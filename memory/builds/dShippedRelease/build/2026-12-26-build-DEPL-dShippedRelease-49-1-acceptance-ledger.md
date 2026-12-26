# DEPL-dShippedRelease-49 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-49
**Caused-by:** DEPL-dShippedRelease-49

The builder pass of 2026-12-26, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each
line below was seen through `deploy_items.py --fixture --plant <case>`, a bare remote and two clones.

**Evidences:** DEPL-dShippedRelease-49
- AC1 — `parent-landed` — a README reading CLOSED with its unit row CLOSED, pushed by another clone: `landed`, exit 0;
  `parent-rotated`, a rotated run record beside a README reading OPEN: `held`, exit 3; `parent-retired`, a README
  reading CLOSED whose one row is WONTDO: `held`, exit 3.
- AC2 — `parent-spec-run-landed` — the run record in LANDING on the tip and the README DEFERRED: `held`, exit 3.
- AC3 — `parents-at-head` — `tParent` reads `landed` and `tNext` reads `held`, exit 0; `parents-at-head-forced`, the
  test forced true: `tNext` reads `landed` beside DEFERRED, exit 1.
- AC4 — `parent-carried-forward` — a build run's merge that left one row CLOSED and one DEFERRED: `landed`, exit 0;
  `parent-spec-run-closed`, the same rows over a base with an open ask and roster units with no spec: `held`, exit 3.
  `parent-carried-unread`, the policy kit's reader refusing: `held`, exit 3, the reason printed.

Over the real builds at the default branch's tip, `test_parent_landed` answers true for dWitnessedBar and dTotalRecall
and false for dIndexedDesign and dRankedPlan, the four `DEPL-dShippedRelease-49` names.

**The arm.** The `New arm:` line is written and OWED its red and its green: `deploy_items.py --selftest`, whose staged
break is `test_parent_landed` reading `phase: LANDING`.
