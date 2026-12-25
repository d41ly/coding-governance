# dRedeemedHarness — asks

## Asks
- TOOL-dRedeemedHarness-12 · filed 2026-12-25 · on MSYS a read of the change feed's last-fetch stamp during the driver's rename finds no file, so a queued offline write is refused as epoch-fence · seen `tools/unattended/unattended.sh`@54e52122 run `grep -n gov-last-fetch tools/unattended/unattended.sh` · accept a reader beside the writer never gets `-` on MSYS, and the DPR16 AC13 arm counts a failed open on every host
- TOOL-dRedeemedHarness-13 · filed 2026-12-25 · `--restart-prompt` on a record that is not HELD prints its refusal and exits 0, because the dispatch drops the function's return code · seen `tools/unattended/unattended.sh`@54e52122 run `grep -n print_restart_prompt tools/unattended/unattended.sh` · accept the verb exits non-zero on its refusal, and an arm holds it
- TOOL-dRedeemedHarness-14 · filed 2026-12-25 · a `--close` whose repository and kit sit on two drives stops at check 121, because the runtime kit's spend check cannot read the act records there; the failing line is not traced · seen `tools/unattended/unattended.sh`@54e52122 run `grep -n check_spend_close tools/unattended/unattended.sh` · accept a fixture close on another drive than the kit passes check 121
- TOOL-dRedeemedHarness-15 · filed 2026-12-25 · the supersession arm of check 24, and two carry-forward tests of the driver, ask whether a unit is on a roster by any mention, titles included · seen `tools/unattended/check-unattended.sh`@54e52122 run `grep -n id_in tools/unattended/check-unattended.sh tools/unattended/unattended.sh` · accept each reads a row's own id through read_row_ids, and an arm with a title-only id reds
- TOOL-dRedeemedHarness-16 · filed 2026-12-25 · the runner of the tier2-review suite strips a spawn label's input print from the label's end, while the harness writes it before the last segment, so the whole label keeps it · seen `tools/workflows/tier2-review.test.sh`@54e52122 run `grep -n 'opts.label' tools/workflows/tier2-review.test.sh` · accept the suite is green on the daily held job at the default branch's tip
- TOOL-dRedeemedHarness-17 · filed 2026-12-25 · the commit-msg hook calls load_python in its refusal exit before the function is defined, so an early refusal is never journaled · seen `.githooks/commit-msg`@54e52122 run `grep -n load_python .githooks/commit-msg` · accept a refused commit in a bound session leaves its line in the refusal journal
- TOOL-dRedeemedHarness-18 · filed 2026-12-25 · the long-block ledger disagrees with the tree on many keys of the unattended kit · seen `memory/project/untouched-long-blocks.txt`@54e52122 run `grep -c tools/unattended memory/project/untouched-long-blocks.txt` · accept every row of the ledger names a block the tree holds at that digest
- TOOL-dRedeemedHarness-19 · filed 2026-12-25 · `derive_kit_files` of the fixture seeder hand-writes the rule for which open is a read that `tools/lib/read_open.py` owns, and the pre-push suite derives the policy kit's file list a second way · seen `tools/unattended/fixture-kits.sh`@c7ea5382 run `grep -n note_open tools/unattended/fixture-kits.sh` · accept the seeder carries the gated read_open_py block, and one derivation of the policy kit's list serves both suites
- TOOL-dRedeemedHarness-20 · filed 2026-12-25 · two helpers repeat part of an older one: the seeder's `--whole` copy of a kit's tracked files, and `readCall` of the unattended-build suite · seen `tools/unattended/landing_run.py`@c7ea5382 run `grep -n write_kit_files tools/unattended/landing_run.py` · accept one lister serves the kit copies, and one bracket walk serves both workflow suites
- TOOL-dRedeemedHarness-21 · filed 2026-12-25 · `write_ready_spec` of the driver suite says it is the one writer of a fixture spec meant READY, while eight places still print the same bytes by hand · seen `tools/unattended/unattended.test.sh`@c7ea5382 run `grep -n write_ready_spec tools/unattended/unattended.test.sh` · accept each of the eight calls the helper, or its comment says which do not

## Dispositions
- SEV · TOOL-dRedeemedHarness-12 · HIGH · the driver can refuse a sound write on Windows, and unit 7's arm no longer counts the case there
- SEV · TOOL-dRedeemedHarness-13 · MED · a caller reading the exit status takes a refusal for an answer
- SEV · TOOL-dRedeemedHarness-14 · MED · a local run of driver shards 7 and 8 on node d reds where TEMP is on another drive
- SEV · TOOL-dRedeemedHarness-15 · MED · a unit named only in another unit's title counts as landed or as a starting unit
- SEV · TOOL-dRedeemedHarness-16 · MED · the arms that compare whole labels see an extra segment; the arms that read the stage alone are unaffected
- SEV · TOOL-dRedeemedHarness-17 · MED · every refusal by the unattended commit check goes unrecorded
- SEV · TOOL-dRedeemedHarness-18 · LOW · a stale row lets a touched long block pass unread
- KEEP · TOOL-dRedeemedHarness-12 · filed by this build's unattended run for a later build; outside this build's goal, which is the held suites its asks name
- KEEP · TOOL-dRedeemedHarness-13 · filed by this build's unattended run for a later build; outside this build's goal, which is the held suites its asks name
- KEEP · TOOL-dRedeemedHarness-14 · filed by this build's unattended run for a later build; outside this build's goal, which is the held suites its asks name
- KEEP · TOOL-dRedeemedHarness-15 · filed by this build's unattended run for a later build; outside this build's goal, which is the held suites its asks name
- KEEP · TOOL-dRedeemedHarness-16 · filed by this build's unattended run for a later build; outside this build's goal, which is the held suites its asks name
- WONTDO · TOOL-dRedeemedHarness-17 · filed in error: the hook defines load_python above the refusal that calls it, at this build's own tip and at main's
- KEEP · TOOL-dRedeemedHarness-18 · filed by this build's unattended run for a later build; outside this build's goal, which is the held suites its asks name
- SEV · TOOL-dRedeemedHarness-19 · LOW · both answer alike today, so the risk is drift
- SEV · TOOL-dRedeemedHarness-20 · LOW · each is a small copy inside one suite's reach
- SEV · TOOL-dRedeemedHarness-21 · LOW · a change to the READY shape misses the copies
- KEEP · TOOL-dRedeemedHarness-19 · filed by this build's unattended run for a later build; outside this build's goal, which is the held suites its asks name
- KEEP · TOOL-dRedeemedHarness-20 · filed by this build's unattended run for a later build; outside this build's goal, which is the held suites its asks name
- KEEP · TOOL-dRedeemedHarness-21 · filed by this build's unattended run for a later build; outside this build's goal, which is the held suites its asks name
