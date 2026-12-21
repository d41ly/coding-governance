# TOOL-dWellOiledMachine-13 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-13
**Caused-by:** TOOL-dWellOiledMachine-13

No merge bar and no self-test suite ran in this pass; the naming lexicon ran (`--suggest` OK for each new
function name, and `--check` read one verb offender arriving, `wrong_shell_at` in the inline `resolve_bash_py`
block of `tools/runtime/hosts.py`, re-measured in `.lexicon.conf`). `points.py check` and `grants.py --check`, the
argvs of two runtime legs, were run once each over the tree while building and read clean. The criteria were
observed on 2026-12-05 at base `08fc9674e` by the unit's own CLIs over the tree and over fixtures: a scratch
registry in the run's scratch, a PATH of stubs, and a bare remote with two clones under `%TEMP%`, RUN_CLAIMS on,
each clone its own session. The section 7 `New arm:` line was written, not run: `test_hosts` and `test_cadence`
in `tools/runtime/selftest.py`; their RED-first observation and the legs section 7 lists are owed to the main loop
at the close. The arm's staged break, `read_cadence_witness` and `read_parent_status` both stubbed to answer
nothing, was seen by direct probe: clone A's second wake of a landed period ran the stub again, the marker
holding two lines.

**Evidences:** TOOL-dWellOiledMachine-13
- AC1 — `grep -c 'point = "point.host-adapters"' tools/runtime/points.toml` printed `2`, and the file holds
  `name = "point.host-adapters"`; `points.py check` printed `17 point(s), 4 adapter(s), 0 finding(s)`.
- AC2 — `hosts.py --check` printed `hosts: 2 host row(s), 0 refused`, exit 0; over a scratch registry of a row
  with no `tick`, one whose `remote-time` reads `ntp` and one whose `tick` carries a generated
  `https://user:<token>@host` shape, it printed `no tick`, `remote-time 'ntp' is not one of http-date, none`
  and `tick carries a value shaped url-userinfo`, then `3 host row(s), 3 refused`, exit 1, the token printed
  nowhere.
- AC3 — `hosts.py ready os-scheduler` under a PATH holding only stubs printed `host — os-scheduler · ready`
  (exit 0) with the stub answering registered, `· not registered` (exit 1) with it answering nothing, and
  `· could not ask · schtasks is not on PATH` (exit 2) with it absent. The stubbed command is `schtasks`: under
  MSYS `read_tick_registration` asks it and never the crontab, which it asks on every other host.
- AC4 — `cadence.py period weekly --at 2026-10-26T00:00:00Z` printed `2026-W44`, `--at 2026-12-31T12:00:00Z`
  printed `2026-W53`, and `daily` at the first instant `2026-10-26`.
- AC5 — clone A's `cadence.py run nightly-audit --period 2026-W44 -- <stub>` printed `ran · exit 0 · landed`,
  the marker gained one line and the remote's `refs/gov/leases/run/nightly-audit/2026-W44` read
  `status: landed`; clone B's same command printed `witnessed by a`, the marker still one line.
- AC6 — `witnessed` from both clones, with the first read patched to answer no record after A landed the
  period: B's take was refused over the landed record and printed `witnessed by a`; A's take renewed its own landed record, the parent check read
  `landed`, released it `--as landed` and printed `witnessed by a`; the marker held one line. Two clones
  started together on `2026-W46`/`-W47`/`-W48`: one printed `ran · exit 0 · landed`, the other `held by a`, one
  marker line and one `landed` record each time.
- AC7 — on `2026-W45`, with no record, A ran the stub exiting 1 and printed `ran · exit 1 · released`, the
  remote reading `status: released`; B's next wake ran it again, `ran · exit 0 · landed`, the marker holding two
  lines, and A's wake after it printed `witnessed by a`.
- AC8 — `grep -n "point.host-adapters" help/runtime.md` found the section "Host adapters and cadence
  witnesses", lines 107 and 112.
