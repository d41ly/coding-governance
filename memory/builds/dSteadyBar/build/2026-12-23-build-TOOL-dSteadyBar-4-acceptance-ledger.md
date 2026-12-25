# TOOL-dSteadyBar-4 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-4
**Caused-by:** TOOL-dSteadyBar-4

This pass ran no merge bar and no suite, and asked the naming lexicon about its new names. It started from
base `e1abaedff6`. Each line below is one arm's function, or one small driver, called alone on node d with a
fresh temp folder. None called `cmd_selftest`.

**Evidences:** TOOL-dSteadyBar-4
- AC1 — `scan_leg_trees` — a leg whose script runs a second script through `exec` had that script's
  process in its joined tree and not in the walk alone. `test_leg_trees` passed over the planted rows, and
  failed with the job lists withheld.
- AC2 — `test_turnstile_run` — every check passed, the leg's wait reading 19.6 s (PINNED 2026-12-23). The
  ticket cell ended in the leg's index at every tick that showed it, and no root was the leg's. With the job
  lists withheld the wait read `0.0`; with the trees left out of `own` the arm's new fifth check failed.
- AC3 — `test_stall_run` — `AC7 the job veto` passed; the churn leg's windows read tree deltas of 0.0 to
  0.078 s against job deltas of 1.734 to 2.422 s (PINNED 2026-12-23). With `steady.py` in the churn row the arm
  failed and its message held `tree_delta`.
- AC4 — `test_turnstile_key` — every check passed under the resolved bash and under the launcher in Git's
  own `bin` folder. Both new cases failed once the bash-spelling fallback was put back.
- AC5 — `read_rename_faults` — the four planted sources and two stricter ones were each refused, and a safe
  plant and the carried `init_owned_tempdir` were admitted.
- AC6 — `test_write_atomic_temp` — every check passed. In a scratch copy of the kit with `write_routing` back on
  a fixed name, the rename check failed naming `write_routing`.
- AC7 — `write_replaced` — in a scratch repository `write_routing` and `cmd_select` wrote the bytes their base
  versions wrote and left no temp. The hard links planted at the old temp names kept their bytes; the base
  versions wrote through both.
- AC8 — `process list` — the README holds it on one line and the kit file on two (PINNED 2026-12-23), and
  `test_signal_docs` passed.
- seen-red — `measure-legs selftest` — red `facf0c1c33` — green `facf0c1c33` — `scan_leg_trees` returning the walk alone; `test_leg_trees` called alone
- seen-red — `measure-legs selftest` — red `facf0c1c33` — green `facf0c1c33` — an empty `members` map; `test_turnstile_run` called alone
- seen-red — `measure-legs selftest` — red `facf0c1c33` — green `facf0c1c33` — `steady.py` named in the churn row; `test_stall_run` called alone
- seen-red — `measure-legs selftest` — red `facf0c1c33` — green `facf0c1c33` — the bash spelling handed back when the conversion fails; `test_turnstile_key` called alone
- seen-red — `measure-legs selftest` — red `facf0c1c33` — green `facf0c1c33` — a fixed temp name in `write_routing`; `test_write_atomic_temp` called alone

A first form of the AC7 probe, over a clone of this whole repository, did not return within its bound. It was
dropped for the small fixture repository `verdict_flow.py` builds for its own arms.

Owed to the close: the five `New arm:` arms of the spec's section 7 observed RED and GREEN as seen-red lines. The
whole run of the `measure-legs selftest` waits for the owner's typed opt-in. S10, the daily held job's green, is
read after the landing.
