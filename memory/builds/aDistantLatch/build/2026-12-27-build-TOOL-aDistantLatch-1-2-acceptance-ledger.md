# TOOL-aDistantLatch-1 — acceptance ledger

**Serves:** log TOOL-aDistantLatch-1
**Caused-by:** TOOL-aDistantLatch-1

No self-test suite and no full bar ran; the suite's own run of the new rows is owed. The unit is Tier-1, so the main loop's
self-review of the diff from `a5201d7f17` to `071e22772a` stands for the closing review. The probe of the spec's section 4 ran
over the hook at each of the two, by the builder and again by the main loop.

**Evidences:** TOOL-aDistantLatch-1
- AC1 — `probe.sh` — a1 to a4 exit 2 with `G1 leg`, their leg and the index under `far`; the four exit 0 on the old hook.
- AC2 — `probe.sh` — b1 exits 0 with no line under it.
- AC3 — `probe.sh` — c1 and c2 exit 0 with no line under them, as on the old hook.
- AC4 — `probe.sh` — d1 exits 2 naming the index under `torn`. d2 and d3 exit 0 with one witness line naming the manifest
  under `mute`, and only d2's ends in `G3 suite still bind`.
- AC5 — `probe.sh` — e1 exits 2 by `G3 suite` and e2 by `G2 runner`, each naming the index under `here`.
- AC6 — `probe.sh` — f1 and f2 exit 2 naming the index under `here`; f3, f4 and f5 exit 0 with no line.
- AC7 — `probe.sh` — g1 prints `null`, then the index and the manifest under `far`, each once.
- AC8 — `grep -n "TOOL-aDistantLatch-1"` — a line in the hook's header, in the evaluation-order comment and in the README.
- seen-red — `scratch-guard self-test` — red `a5201d7f17` — green `071e22772a` — the hook as it stood before the change, under the new rows called directly

**The replay.** The main loop ran `checkRoleGate` of both hooks over 89361 recorded shell commands of `gov-*` agents
(PINNED 2026-12-27) on node a. No verdict moved, so the change refuses no recorded work. No recorded command holds the form it
now refuses, so the planted cases carry that side.

**The pass legs** over `9dbc8c5bd5` were green but for two shell findings on the suite's file. The repeated fork is folded in
`071e22772a`, and the line count is widened by the record beside this one.
