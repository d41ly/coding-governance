# Brief — dRedeemedHarness: the specs of its eleven units, over the newest daily held run

**Serves:** research TOOL-dRedeemedHarness-1 TOOL-dRedeemedHarness-2 TOOL-dRedeemedHarness-3 TOOL-dRedeemedHarness-4 TOOL-dRedeemedHarness-5 TOOL-dRedeemedHarness-6 TOOL-dRedeemedHarness-7 TOOL-dRedeemedHarness-8 TOOL-dRedeemedHarness-9 TOOL-dRedeemedHarness-10 TOOL-dRedeemedHarness-11
**Caused-by:** TOOL-aBriskPreflight-16

## The prompt

Condensed from the prompt the reviewing session relayed, which the first brief,
`2026-12-23-prompt-TOOL-dRedeemedHarness-1-brief.md`, holds: open and carry one build for the HIGH
held-red asks on `tools/unattended/`; triage each suite as own code or runner environment before
fixing it; run a slow suite locally only on the owner's typed opt-in, and otherwise warn that the run
is owed and fix from the logs and the code; done means each suite green and its asks closed by their
accept lines.

## The brief

### Goal

Every held suite the mandate's asks name goes green on the daily held job, each red fixed at its cause.

### Items

The newest daily held run is remote-ci.yml run 51577803004 at `1142b3cb26`. It reds the same suites as
the run the first brief read, so the first brief's causes C1 to C8 stand. Reading its driver shards
split C8 into five causes. Each lead below is read off a log line or the code. It is not proved by a
run: the writer confirms it, or replaces it, before designing on it. The run's logs, one cleaned file
per suite, are under `held-logs/` in the scratch folder the harness names.

1. `TOOL-dRedeemedHarness-1` (C1, C2). A fixture that copies this kit alone holds no sibling kit, so
   `load_slug_class` in `tools/unattended/lib-unattended.sh` answers nothing and every legal slug is
   refused. The same shape hides in partial copies of the memory-tree and policy kits: driver shard 1
   prints `presets.py ... does not import`, and shard 3 prints a python traceback from a copied
   `check-spec-tokens.py`. One fixture helper that copies what the kit needs, asked by every suite,
   is preferred to a list of files at each copy site. Suites: brief-recorded, pass-order,
   cross-component, runlog-writer, the gate shards, driver shards 1, 3, 5 and 7.
2. `TOOL-dRedeemedHarness-2` (C3). The kit gate's code findings over the real tree: check 16 names
   `others-work`, `owner-refusal`, `permission`, `safety` and `spending` in the Definition-of-Done
   table; check 26 names `--restart-prompt`, `--request-publish`, `--with-key`, `--verify`,
   `--any-status` and `--deadline`; check 28 names unpinned sha reads; check 39 names
   `print_restart_prompt`; check 52 names a claim mode. Decide per finding whether the carrier, the
   driver or the check is wrong. A table row the check misreads is the check's defect.
3. `TOOL-dRedeemedHarness-3` (C4). The kit gate's record findings: check 2 over the chain-round
   records of `aTetheredBrood` and `dPlacedRequest`, check 6 over the witness `03ace026` of
   `aMeasuredDrag`, check 24 over `TOOL-dPlacedRequest-24` in `dWellOiledMachine`. The
   `dWellOiledMachine` run is node a's, reads VERIFYING, and its run-state file is not this build's to
   edit: the fix there is the check's, or a record this build owns.
4. `TOOL-dRedeemedHarness-4` (C5). The run-log writer suite's census: AC2 names unmarked exit sites in
   the driver and the library, AC7 counts python execs the slug grammar added, AC9 finds a manifest leg
   running a kit suite, and the rest follow C1's refused verbs.
5. `TOOL-dRedeemedHarness-5` (C6). `tools/unattended/pass-tree.sh` runs python out of
   `tools/run-gates/`, which leaves an untracked `__pycache__/` in a tree that does not ignore it, and
   the next `--merge` refuses the dirty tree. Every later failure in that suite follows from it.
6. `TOOL-dRedeemedHarness-6` (C7). `tools/workflows/unattended-build.test.sh`: agent labels gained an
   input print the arms do not expect, the prompts moved into rendered instruction units whose text
   the scratch arms no longer match, a dead writer is no longer counted as the arm wants, an
   unplaceable spec path no longer throws, and a renamed-prefix layout's Skill citations resolve
   differently. Decide per arm whether the harness or the arm is wrong; a lost refusal is the harness's.
7. `TOOL-dRedeemedHarness-7` (C8). The driver suite's residue, built last: an `eval` of driver lines cut
   by a fixed count that now ends inside a continued command, `run_bounded` sourced alone where it now
   reads `ROOT`, `render_edges` called with no `relations`, `run_offer_arm` called before it exists, a
   second sourcing that meets the read-only `DRIVER_T0_US`, the usage line `--any-status` joined, and
   the shard 1 and 2 arms whose expected text moved (`--status`, `--plan`, the parity cells).
8. `TOOL-dRedeemedHarness-8` (C9). Driver shard 8's claim, lease and mail arms. The record door judges
   each coordination write against its writer's session binding, since `TOOL-dWellOiledMachine-58`. The
   suite's `write_writer_binding` says itself that the arms outside the lease and offer fixtures bind
   nothing. Confirm with one driver call that the refused take-over is the door's, and say what else
   the shard's `GH`, `DPR` and `KDS` arms meet.
9. `TOOL-dRedeemedHarness-9` (C10). `plan_state` grades a spec whose section 8 is empty or absent
   FORKED, and `--dispatch` holds a FORKED unit since `TOOL-dBoundRoles-11`. `build_specced_tree`
   writes specs with no section 8, so driver shard 4's dispatch arms, and some of shards 1 and 7, stop
   at that hold.
10. `TOOL-dRedeemedHarness-10` (C11). The gates-green arms of driver shards 7 and 8: the
    `verdict.blocks` value read at the graded commit, the attribution route line, the auto-filed ask
    and the `pre-push --decide` answer.
11. `TOOL-dRedeemedHarness-11` (C12). Driver shard 6's settle arms stop at check 103, which cannot
    decide whether the fixture's work landed.

### Acceptance

- Each unit's criteria are observations a pass can make: a probe of the changed code in a scratch
  fixture, or a read of the changed file. A suite arm it changes is declared on a `New arm:` line.
- No unit starts a suite. Each spec names the suites whose run it owes.
- An ask closes when its suite is green on the daily held job at the default branch's tip, so a unit
  names the asks its work answers and says that the close waits for that run.

### Gates

The merge bar, the unattended kit gate, and the held suites the asks name.

### Non-goals

- The mail fixes of `dMendedMail`, which landed at `1142b3cb26`: `write_mail_post` and
  `derive_message_id` stay as they are.
- Held suites outside the mandate, the adopter end-to-end suite among them.
- Any CI workflow edit: no suite is classed environment.
- Loosening a check so that a real defect passes it.

### Limitations

- `tools/unattended/unattended.sh` and `tools/unattended/unattended.test.sh` are shared by most units,
  so the units build one after another in their declared order.
- The declared order is 1, 2, 3, 4, 5, 6, 8, 9, 10, 11, 7, as `order` 1 to 11.
- `memory/project/spawn-idiom-sites.txt` holds the driver at the full scan's count; `pass_shell.py`
  reads one less, so no unit lowers that row on its word.
- A slow suite runs only on the owner's typed opt-in, and none was given.

### Reuse

`load_slug_class`, `resolve_kit_dir`, `plan_state` and `run_bounded` in the driver and its library;
`fixture`, `build_specced_tree` and `write_writer_binding` in the driver suite; `RT_KIT_DIR` and
`MT_KIT_DIR`, which that suite already resolves. Each writer runs its own reuse probe.

## Drawn from the session

> every suite is OWN code, no runner-environment class
— agent, the triage of 2026-12-23, re-read over the newer run on 2026-12-24

## Owner confirmation

Asked: the reviewing session put to the owner whether to land the build's README or switch to an attended build.
Answer: "land this", typed in this session on 2026-12-24. The run starts from that landed README.
