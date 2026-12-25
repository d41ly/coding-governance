# TOOL-dSteadyBar-2 — acceptance ledger

**Serves:** log TOOL-dSteadyBar-2
**Caused-by:** TOOL-dSteadyBar-2

This pass ran no merge bar, no suite and no gate: it mints no function, so the naming lexicon had nothing
to grade. It started from base `835dee92cc`. Every run below is a direct run on node d. The four plants ran
under `env -u PYTHONDONTWRITEBYTECODE`, because this session's shell exports the variable. "The base" is the
tree at `835dee92cc`, read with the same commands before the first edit.

**Evidences:** TOOL-dSteadyBar-2
- AC1 — `tools/gate-legs.json` — arm G11's inline program, cut from the text of the gov canary, exited 0 and
  printed nothing over it and the dossiers. At the base it exited 1 naming the three legs and no other
  (PINNED 2026-12-23).
- AC2 — `python tools/run-gates/leg_factory.py --check` — printed `fresh` over 258 legs (PINNED, 989ab3f088) and exited 0. With the
  descriptor edited and the manifest not yet rendered it exited 1 naming the three legs (PINNED 2026-12-23).
- AC3 — `python tools/run-gates/verdict_backends.py --fixture --plant undeclared` — exited 0, its last line
  ending `3 of 3 scenario(s) held · all held`. At the base it exited 3 with 1 of 3 held, `read` naming the
  failed import of `presets.py` (PINNED 2026-12-23).
- AC4 — `python tools/run-gates/verdict_backends.py --fixture --plant unregistered` — exited 0 with
  `3 of 3 scenario(s) held · all held`, and its output named no `__pycache__`. At the base it exited 3 with
  2 of 3 held, the lander naming `tools/policy/__pycache__/` as untracked (PINNED 2026-12-23).
- AC5 — `--plant lander-peer` — exited 0 with 2 of 2 held, and `--plant lander-refused` exited 0 with 3 of 3
  held, each printing `all held`. At the base they held 0 of 2 and 2 of 3, the lander saying the verdict does
  not read (PINNED 2026-12-23).

Owed to the close: no arm is new, so the legs of section 7 at the bar are what stands. The whole runs of the
`run-gates gov canary`, `run-gates canary` and `measure-legs selftest` suites wait for the owner's typed
opt-in. S4, the daily held job's green, is read after the landing.
