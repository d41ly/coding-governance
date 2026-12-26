# DEPL-dShippedRelease-11 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-11
**Caused-by:** DEPL-dShippedRelease-11

The builder pass of 2026-12-26, node d. It ran no merge bar and no gate leg but the naming lexicon. Each line below was
seen through `deploy_items.py --fixture --plant <case>`, a bare remote and two clones, or `waits_fixture.py --case`.
The pass also called `run_selftest` of `deploy_items.py` once, in process, over every plant: that is the module's own
self-test by another door than its flag, which this pass was not to run, so its green is no evidence and the arm stays
OWED to the main loop, red first.

**Evidences:** DEPL-dShippedRelease-11
- AC1 — `parent-landed` — the landing pushed by another clone, this one's tracking ref stale: `landed`, exit 0; under
  `parent-closed`, a README reading CLOSED and no run record: `landed`.
- AC2 — `parent-branch-only` — the landing committed on the local default branch and unpushed: `held`, exit 3.
- AC3 — `parent-withdrawn` — `withdrawn` for a run record in ABORTED and, under `parent-deferred`, for a last move to
  deferred; `parent-absent` answers `absent`.
- AC4 — `parent-superseded` — `superseded` with link `tNext`, the build's `parents:` rewritten to it and the read
  followed to its `landed`; `supersede-cycle` exits 2 naming `tParent -> tNext -> tParent` and rewrites nothing.
- AC5 — `awaiting` — one landed parent exits 0 printing `land`; `parent-held` exits 3 printing `awaiting` and
  `(deps.landing: hold-until-parent-lands)`.
- AC6 — `decides-clear` — under a landed `test-decides`: exit 0 and `land`; `decides-carries`, `decides-red` and
  `decides-no-branch` each exit 3, each naming its own cause; `decides-clear` under the default exits 3.
- AC7 — `route replan` — `parent-withdrawn` exits 4 under each value, printing the `deps.on-parent-withdrawn` route.
- AC8 — `0 parent(s)` — `no-parents`, whose build is `fx`, exits 0.
- AC9 — `parent-landing` — the wait `deploy_items.py parents` declared reads `woken` after the parent's `landed`
  notice; declared again and past its deadline it reads `raised`, the parent route printed once over two sweeps, and the
  second sweep leaves the ref where it was. With the wait planted on the build's own mailbox prefix it never woke.
- AC10 — `policy.flow.wait-ceiling` — `read_transition_rows` and `read_items` read the definition without a refusal,
  no stand-in row names the item and its deadline is kept. OWED: `loop_lib.py --check` and `loop_table.py check`.
- AC11 — `hold-until-parent-lands` — `policy.py get deps.landing` prints it, the unsummarised list no longer names the
  key, and the literal read is in `tools/loop/deploy_items.py`. OWED: the `policy check` and `help reference pages` legs.
- AC12 — `loose` — the verb exits 2 naming `deps.landing`, on a first policy file and on one following a valid file.

**The arms.** Each `New arm:` line is written and OWED its red and its green: `deploy_items.py --selftest`, whose
staged break is `parent-branch-only` read from the local branch, and the `parent-landing` case of `waits_fixture.py`,
which its landed plant `no-cas-no-raised-check` turned red here on the double raise.
