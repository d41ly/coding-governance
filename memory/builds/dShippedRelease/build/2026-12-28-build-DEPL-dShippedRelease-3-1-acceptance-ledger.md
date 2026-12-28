# DEPL-dShippedRelease-3 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-3
**Caused-by:** DEPL-dShippedRelease-3

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every case ran alone,
in a scratch world under the host temp dir with a bare repository as its remote, and no tag, lease or hook left this machine.

**Evidences:** DEPL-dShippedRelease-3
- AC1 — `read_release_tags` — `kit_release.py --fixture --case tags` answers the two annotated tags in date order, a number of two digits
  among them, and `shims.read_releases` their two commits, oldest first. A lightweight tag, one whose date is no date and one off the
  line are each skipped with a line, `archive/old` is not read, and a clone made with no tags reads none.
- AC2 — `--case span-first` — the span starts at the oldest record's first parent, read by the loop kit's own reader. `--case span-none`
  prints `cut — nothing landed`. `--case span-dead` refuses a reader at exit 2, one that crashed at exit 1, one that printed no
  field and a remote that is gone, and leaves a refused claim out with a line.
- AC3 — `--case notes` — the text holds one line for each landing and one for the version, and two runs answer equal text.
- AC4 — `python govkit.py cut --check <planted notes> --prev <rev> --head <rev>` — through the deployer's dispatch in the same case: exit 1 and
  the landing's `MISSING` line where one is dropped or is named inside another line alone, exit 1 naming the kit where its line is
  dropped, exit 0 over the notes whole.
- AC5 — `--case cut` — `python govkit.py cut` leaves one annotated tag on the bare remote, its message the generator's own bytes,
  which `check_release_notes` passes. A second cut says that nothing landed.
- AC6 — `--case tag-taken` — a push hook makes the same tag on the remote while the cut pushes, and the cut tags the next number with notes
  since that one. With `--case tag-refused` the remote refuses, no tag stays in the clone and one `kits-cut` item is raised; a
  tick holds while it is open and cuts once it reads `retry`.
- AC7 — `--case cadence-daily` — under a committed policy one planted day is cut once though a second landing came in it, the next day
  cuts again, and a day with no landing prints `nothing landed`.
- AC8 — `--case cadence-weekly` — two planted days of one ISO week cut once. `--case cadence-every-landing` makes three tags, oldest first,
  each on its landed commit, and a second tick makes none.
- AC9 — `--case cadence-owner` — one `kits-cut` item opens through the real mailbox, a second tick opens none, and the answer `cut` tags the
  commit it was asked of though a later one had landed.
- AC10 — `--case cadence-declined` — after `decline` the next tick opens nothing and tags nothing, and a later landing opens one item for the
  new tip.
- AC11 — `python hosts.py ready session-start` — `test_hosts` and `test_session_tick` of the runtime selftest, each called alone: ready under
  `GOV_TICK_HOST=session-start`, exit 1 with it unset, and `3 host row(s), 0 refused`. `session-tick.sh` returns while its
  stubbed tick still sleeps, with its pipes at their end, and exits 0 with a tick that fails, no payload, a payload that is no JSON, an
  id no session has and no python. The stub reads the payload's id under both names. `settings-merge.py` wires the fragment on a
  scratch target, after the binding's.
- AC12 — `--case rows` — `loop_lib.py --check`, `python factories.py check-commands` and `record_kinds.py --check` pass, and a tick of
  the shipped row in a tree whose tool root is `kits` prints `kits.cut — not installed` and is witnessed. `--notes` is seen in `--case cut`.
- AC13 — `python policy.py get kits.cadence` — it prints `weekly`, `grep -c kits.cadence tools/policy/unsummarised-keys.txt` prints 0, and
  each of the four values is read back from a planted landed policy by the cadence cases. The literal call is in `run_cut_tick`.
- AC14 — `python cadence.py --fixture --plant landed-wake` — three ticks before a landing record run the row once, two after it run it once
  more, an unreachable remote prints `landed` with its cause and runs nothing, and `events = ["pushed"]` is refused by name at exit 1.

The shipped row `release`, whose events are two record kinds' tags, registers: `cadence.py --check` answers `2 item(s) registered`.

The dearest cases are the ones that go through the mailbox and `rows`, which takes most of its time in the three checks it runs. The leg
that runs them all, `govkit selftest`, was not run here, so its new total is not measured.
