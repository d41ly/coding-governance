# dMendedShelf — asks

## Asks
- TOOL-dMendedShelf-13 · filed 2026-12-23 · THE PLAYBOOK RENDER SELF-TEST OUTRUNS ITS HELD BOUND, for the owner of tools/run-gates/: re-price the `playbook render selftest` row of tools/run-gates/selftest-budgets.txt from a reading of the suite alone, as that file's header names the remedy; held run 51049694464 at dcfa9270 logged `held: playbook render selftest KILLED at its 180s bound, exit 124`, PINNED to that run's log (TOOL-dMendedShelf-7 section 8 F1) · seen `{prefix}/playbook/adopt-playbook.sh`@dcfa9270 run `bash {prefix}/playbook/adopt-playbook.sh --selftest` · accept the row's bound fits the suite's reading on the held job
- TOOL-dMendedShelf-14 · filed 2026-12-23 · THE ROLES ADOPTER SELF-TEST OUTRUNS ITS HELD BOUND, for the owner of tools/run-gates/: re-price the row tools/run-gates/selftest-budgets.txt@974dbcd3:125, the `roles adopter self-test` budget PINNED at 283s by declaration and proxy, never measured, from a reading of the roles adopter self-test alone, as the row's own text asks; held run 51049694464 at dcfa9270 logged `held: roles adopter self-test KILLED at its 566s bound, exit 124` (TOOL-dMendedShelf-9 section 8 F2) · seen `{prefix}/roles/adopt-roles.test.sh`@dcfa9270 run `bash {prefix}/roles/adopt-roles.test.sh` · accept the held job's next run of the roles adopter self-test ends inside its bound

## Dispositions
- SEV · TOOL-dMendedShelf-13 · HIGH · TOOL-aCarriedStop-6 stays open on this ask: the held job kills the suite at the default prefix until the row is re-priced
- SEV · TOOL-dMendedShelf-14 · HIGH · TOOL-dQuietDisk-49 stays open on this ask: the held job kills the suite at its 566s bound (DERIVED from run 51049694464's held log line) until the row is re-priced
- KEEP · TOOL-dMendedShelf-13 · awaiting the owner of tools/run-gates/
- KEEP · TOOL-dMendedShelf-14 · awaiting the owner of tools/run-gates/
