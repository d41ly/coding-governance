# TOOL-aTetheredBrood-4 — acceptance ledger

**Serves:** journal TOOL-aTetheredBrood-4
**Caused-by:** TOOL-aTetheredBrood-4

No merge bar, self-test suite or gate leg ran in this pass. Every observation below is a pass-time
probe on node a, 2026-11-25, from base `9e92ba84a`, over the working tree's own files: the arms' own
`node` and `python` drivers, run outside the suite, and a `node` script driving `scratch-guard.js` on
payloads. Each is a stand-in for `scratch-guard self-test`, whose three new arms carry the same rows.
OWED at the close: those arms run in the suite, and each one's RED-first observation. The seven removed
steps of the first arm each answered a table wrong in this pass's run of its driver.

**Evidences:** TOOL-aTetheredBrood-4
- AC1 — `checkLeak` — the probe answered `R1` for the four substitution rows and `R2` for the five others, as written in the criterion; without the substitution scan, the `coproc` step or the `-c` recursion a row answered wrong.
- AC2 — `timeout 590 tail -f x` — it and the thirteen other near-misses answered null; without the view, the comment cut or the `timeout` test a row answered wrong.
- AC3 — `scanLeaks` — over `tail -f x; read < <(sleep 5)` it answered `R2` then `R1`, and `checkLeak` answers the R1; without the row order it answered the R2.
- AC4 — `tail -f /dev/null` — the main-loop payload exited 2 naming `R1`, that text and a `wait.py` path that exists; with `agent_type` no-such-role it exited 2 under a cwd in no checkout (`R1`) and in this repository (`P1`). OWED: the red twin with the call removed.
- AC5 — `P1 tail follow` — the gov-builder payload's refusal named it and no `R2`; the main loop's named `R2`; both texts as `PowerShell` exited 0 with nothing on stderr.
- AC6 — `scratch-guard.js` — a copy with no `leak-rows.js` beside it, and one beside a `checkLeak` that throws, each exited 0 with nothing on stderr, under a cwd in no checkout.
- AC7 — `node leak-rows.js --scan` — exit 0 over the 192 tracked shell files and hooks, the edited suite among them (PINNED); the planted file exited 1 naming it and `3`; no file and an absent one exited 2.
- AC8 — `wait.py --bound 5 --exists <f>` — exit 0 inside 3 s for a file made after 1 s; `--matches` over the two halves exited 0 no sooner than the second, written at 2.5 s (PINNED).
- AC9 — `wait.py --bound 2 --exists <absent>` — exit 124 between 2 s and 4 s; no `--bound`, `--bound 0`, `--bound inf`, two conditions and none each exited 2 at once (PINNED).
- AC10 — `conhost.exe` — the census held no child of the file wait at all; the command wait's `python` child was in the census before the bound, the wait exited 124, and 1 s later the child was gone (PINNED).
- AC11 — `wait.py` — the three lines of the refusal, filled, each exited 0.
- AC12 — `tomllib` — one `[[files]]` row includes `leak-rows.js`, role `engine`, to `{prefix}/hooks/leak-rows.js`.
