# TOOL-dTaggedLuggage-1 — the metrics file arm seen red on the old writer and green on the new, and check 21 over the real file

**Serves:** log TOOL-dTaggedLuggage-1
**Caused-by:** TOOL-dTaggedLuggage-1

Every run below was made on 2026-12-25 by the main loop at `a164b0cc32ee432701d845380681de42a10d0d50`, in clones of this repository outside this worktree.

**Evidences:** TOOL-dTaggedLuggage-1
- seen-red — `roles render selftest` — red `a164b0cc32ee432701d845380681de42a10d0d50` — green `a164b0cc32ee432701d845380681de42a10d0d50` — `tools/roles/handoff.py` put back to its blob at 0561beeb: arm 30's `fresh`, `older`, `no-columns`, `empty`, `grown` and `aside`
  - Red: `python -B tools/roles/render_agents.py --selftest` exited 1 on those six cases and no other, of 235 assertions.
  - Green: with the unit's writer the same command read PASS over the same 235.

AC1's second reading, `READ=check`, ran `check-memory-hygiene.sh --only 21` over the same clone three times. The file the
writer of 0561beeb creates exited 1 and was the one path named. The file this unit's writer creates exited 0. A dated
Markdown note with no Serves line, staged beside it, exited 1 and was the one path named.

The roles adopter self-test did not run: it is held for the owner's typed opt-in, so its whole run is owed.

After the fix pass, at `a889cd633bfb0d528e41c813e552ac29c8a7ea35`, the same command read PASS over 242 assertions, and once per break below in a clone of its own:

- seen-red — `roles render selftest` — red `a889cd633bfb0d528e41c813e552ac29c8a7ea35` — green `a889cd633bfb0d528e41c813e552ac29c8a7ea35` — six breaks of `tools/roles/handoff.py`, one run each, over arm 30's seven added cases
  - Red: the cause insertion suppressed where a Serves line exists failed `causeless` and `ledger-causeless`. The whole text handed to the shared function failed `body-binding`. A cause inserted whenever the Serves line is absent failed `serveless`. `text = old` failed `ledger-grown`, `ledger-causeless` and `ledger-serveless`. An empty head failed `ledger-fresh`. The forced `# ` prefix failed the four ledger cases. No run failed any other assertion.
  - Green: all seven passed.
