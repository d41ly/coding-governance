# TOOL-dWellOiledMachine-87 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-87
**Caused-by:** TOOL-dWellOiledMachine-87

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon, whose run
printed `lexicon OK` and whose `--suggest` read `read_run_facts`, `check_node_keepalive` and `check_parity_case` OK.
The criteria were observed on 2026-12-08 at the pass's base `2d62873c5`, over the pass's working tree, by
`python tools/memory-tree/door_fixture.py --case <name>`, each node case running its verb in clone `a` with
`CLAUDE_CODE_SESSION_ID` removed and the user `fleet.toml` gives tag `a`; the three new cases' run-state file of
`fxFix` names this host, `session: s2` and `prior-session: s1`.

Folded by M3, none a design change:
- The write rule's prior-session members reach a lease, run or request record's `session` and a tombstone's tip
  only; a mail ref's segment and `from-session` keep 63's `sessions`, since S1 names a record's or a tip's
  `session` and the mail branch compares neither.
- One predicate, `check_node_keepalive`, serves both rules, so a tip carrying no `keepalive` key is judged by
  `fleet-tag` and `session` alone, as a written record is (S2's "one predicate serves both rules").
- `node-parity` adds one line past its 12 row lines, that the matrix holds a row both readings admit and one both
  refuse, so a matrix that reads nothing cannot hold.

**Evidences:** TOOL-dWellOiledMachine-87
- AC1: `--case node-prior-session`, keepalive `absent`, printed `unattended: beat — fxFix · renewed …`, exit 0, the
  remote's build lease moving, and the sessionless `write_lease_tombstone` under `lease.release` printed
  `lease — fxFix/unit/TOOL-fxFix-1 · released withdrawn · epoch 1`, exit 0, the unit lease reading `withdrawn`.
- AC2: `--case node-foreign-keepalive`, keepalive `k2`, printed `write_claim exit 2 · door — refused ·
  refs/gov/leases/fxFix/build · cross-session` with the build lease unchanged, and `lease not written — door —
  refused · refs/gov/leases/fxFix/unit/TOOL-fxFix-1 · forged-tombstone`, exit 2, the unit lease reading `live`.
- AC3: `--case node-parity` printed 12 row lines, each ending `yes`: `check_claim_writable` read `mine` and the door
  admitted for `s2 absent beat`, `s2 absent take-over` and `s1 absent beat`; `s1 absent take-over` read `same` and
  every other row `foreign-live`, each refused by the door; then `the matrix holds a row both admit and one both
  refuse · yes` and `held · exit 0`.
- AC4: `grep -c "superseded by this [u]nit"` over this unit's spec printed 1; this pass writes nothing in spec 63.
- AC5: `node-beat`, `node-acquire-run`, `node-cross-tag`, `node-foreign-tombstone`, `node-prune`,
  `node-unregistered`, `node-foreign-host`, `token-beat` and `token-lease` each printed
  `door-fixture: <case> · held · exit 0`.
- `python tools/memory-tree/build_records.py --fixture --plant node-writer` printed `PASS node-writer · 5 cases`
  over `read_run_session`, now read through `read_run_facts`.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation for `tools/memory-tree/door_fixture.py`: `node-prior-session`,
  `node-foreign-keepalive` and `node-parity` staged against 63's `read_node_writer` (`sessions` of `absent` and
  `session:`, no keepalive compared), and `node-foreign-keepalive` also against the prior-session members admitted
  with no keepalive compared. The builder observed none red.
- the legs section 7 lists: `unattended kit gate`, `memory hygiene`, `spec tokens`, `recall floor`, `recall floor
  arms` and `policy fixtures`. The unattended kit's suites stay waived (README rule 8).
