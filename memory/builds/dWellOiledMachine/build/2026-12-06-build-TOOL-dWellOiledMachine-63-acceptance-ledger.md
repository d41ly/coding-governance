# TOOL-dWellOiledMachine-63 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-63
**Caused-by:** TOOL-dWellOiledMachine-63

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon, whose run
printed `lexicon OK` and named none of the pass's new names. The criteria were observed on 2026-12-08 at the pass's
base `a7cd5a1dd`, over the pass's working tree, by `python tools/memory-tree/door_fixture.py --case <name>`, each
node case running its verb in clone `a` with `CLAUDE_CODE_SESSION_ID` removed, the user `fleet.toml` gives tag `a`,
and a run-state file of `fxFix` naming session `s1` on this host (`read_host_name`).

Folded by M3, each a fixture route and none a design change:
- The fixture's registry is the playbook kit's own `fleet.toml`, matched by user, so AC5's "empties the registry"
  runs as a user no row names (`no-fleet-row`), which `resolve_fleet_tag` answers no tag for.
- AC1's `--lease acquire run wake w1` runs in process past `run_lease_verb`'s own session gate, which refuses a
  sessionless holder act (`lease not written — no session …`) before any write, a gate older than this unit and
  outside its paths. The case runs the verb's tag, claim read, table and `write_claim` after that gate, so the door
  alone judges the record. The cadence lease a sessionless tick takes is therefore still refused by the verb, not
  the door: owed to the unit that drives the cadence lease without a session (TOOL-dWellOiledMachine-13, -54).
- AC2 and AC3 run in process: the claim table refuses another tag's renewal and another session's tombstone
  (`live-holder`) before the door, so the forged renewal is `write_gov_ref` over the tip's record with `session:
  absent`, and the tombstone is `write_lease_tombstone`, as spec 58's `forged-tombstone` case runs it. AC3's `s2`
  holds the lease on tag `a` through a binding planted in clone `a`.
- AC4 prunes `s2`'s own ref `refs/gov/mail/fxFix/b/s2`, since `s2` posts on tag `b` and no verb writes
  `refs/gov/mail/fxFix/a/s2`; the mail is first copied by `s1`'s `mail-records`, so `not-holder` is the clause read.
- AC7 runs the beat's claim read, table and `write_claim` in process: `--beat` skips another host's run on its
  own host check (`skipped: leased on …`) before any write, so it never reaches the door.

**Evidences:** TOOL-dWellOiledMachine-63
- AC1: `--case node-beat` printed `unattended: beat — fxFix · renewed 2026-12-08T05:54:59Z`, exit 0, and the
  remote's build lease moved. `--case node-acquire-run` wrote `run/wake/w1` (`write_claim exit 0`), its record
  reading `session: absent` and `fleet-tag: a`.
- AC2: `--case node-cross-tag` printed `write_gov_ref exit 2 · door — refused · refs/gov/leases/fxFix/build ·
  cross-session`, and the lease was unchanged.
- AC3: `--case node-foreign-tombstone` printed `lease not written — door — refused ·
  refs/gov/leases/fxFix/unit/TOOL-fxFix-1 · forged-tombstone`, exit 2, and `s2`'s lease stayed `live`; over the
  lease held by `s1` it printed `lease — fxFix/unit/TOOL-fxFix-1 · released withdrawn · epoch 1`, exit 0. Its first
  run read `git push exited 0 and printed no status line` on that second write, past the door; the re-run held.
- AC4: `--case node-prune` printed `remove_gov_ref exit 2 · door — refused · refs/gov/mail/fxFix/b/s2 · not-holder`,
  and the ref stayed.
- AC5: `--case node-unregistered` printed `unattended: beat — fxFix · skipped: the write did not complete: door —
  refused · refs/gov/leases/fxFix/build · no-session`, and the lease was unchanged.
- AC6: `grep -n "node writer"` named it at `tools/unattended/VERBS.template.md:611,615` and `help/runtime.md:923-928`;
  the render `memory/guides/UNATTENDED-VERBS.md` carries the same lines.
- AC7: `--case node-foreign-host` printed `write_claim exit 2 · door — refused · refs/gov/leases/fxFix/build ·
  cross-session`, and the lease was unchanged.
- The request draw: over a fixture world, `--request-draw <key> --cause route-back --item item-1` as `s1`, with no
  record on the remote and the kept text in clone `a`, printed `request — <key> · recorded` and `draw · route-back ·
  item-1 · 1/4`, exit 0, the record's first commit reading `fleet-tag: a` and `session: absent`. With `--node`
  stripped from `GOVREF_DOOR` the create printed `door — refused · refs/gov/requests/<key> · no-session` and the
  draw exited 2.
- Spec 58's cases over the changed door: `own-mail`, `cross-session-mail`, `foreign-release`, `forged-tombstone`,
  `holder-tombstone`, `prune-no-lease`, `closing-build`, `other-mailbox`, `unwired` (`3 3 3 3 3`) and
  `fenced-push-forged` each held. `quiesce-ceiling` did not finish within its 115 s bound and was skipped.
- `python tools/memory-tree/build_records.py --fixture --plant node-writer` printed `PASS node-writer · 5 cases`
  with the plant's `RUN.md` carrying this host's `host:`.

Owed to the main loop at the close:
- the `New arm:` line's RED-first observation for `tools/memory-tree/door_fixture.py`, its node cases staged against
  `check_writer_binding` with the node branch removed, with the `sessions` check removed, and with
  `read_run_session`'s host check removed. The builder observed one red directly: the request draw above with
  `--node` stripped.
- the legs section 7 lists. The unattended kit's suites stay waived (README rule 8); `resume-tick.test.sh` GH11,
  which ledger 58 names red `no-session`, is owed its run: it now reaches the node writer only where the suite's
  user has a `fleet.toml` row, since a node with no row gets no `--node`.
