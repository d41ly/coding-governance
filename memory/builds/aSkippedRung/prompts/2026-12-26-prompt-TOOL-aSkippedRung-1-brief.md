# Brief — aSkippedRung: a default install's update and wiring check finish clean

**Serves:** research TOOL-aSkippedRung-1 TOOL-aSkippedRung-2
**Caused-by:** TOOL-aSkippedRung-1

## The prompt

> Done means: a scratch repository with the default install completes `govkit update --write` with no attended step left and
> exit 0, `check-wiring.sh --check` prints no false UNWIRED line there, and a regression test covers both. Use a scratch
> clone for testing; do not modify `C:/projects/sdr`. Do not push without asking.

— the task message of the session that started this one, 2026-12-26

## The brief

### Goal

Take the smallest change that ends each defect at its cause. Both were prototyped on 2026-12-26 over a scratch clone of
ac1974b5 and a scratch default install, and both held there.

### Items

1. **TOOL-aSkippedRung-1** — a landed step declares the kit it needs, and the walk owes it only where the receipt claims
   that kit. Files: `tools/govkit/upgrade_steps.py`, `tools/runtime/kit.toml`, `tools/govkit/selftest.py`,
   `help/upgrade-steps.md`, `help/runtime.md` where it describes the two steps.
2. **TOOL-aSkippedRung-2** — the wiring check reads a rule a source composes into its rule line. Files:
   `tools/check-wiring.sh`, `tools/check-wiring.test.sh`. It shares no file with unit 1.

**Unit 1, what was found**

- The cause: `derive_pending_steps` returns every row of every kit, whatever kits the target holds. U1 and U2, the two rows
  `runtime/unattended-hooks-to-packs` and `runtime/resume-tick-to-runtime`, are the only rows whose witness REFUSES where
  its subject kit is absent; every other row's witness holds there.
- Retiring the rows to a successor, the registry's way, is closed. The landed and frozen `[[retired]]` row
  `unattended/hook-files` names `runtime/unattended-hooks-to-packs` as its successor, and `read_retired` refuses a successor
  that is not live. Observed: `registry.toml [[retired]] row 11 key successor: ... is not live`.
- Editing `steps/unattended_dissolve.py` is closed too: three landed rows name it, so its bytes are frozen.
- The design: an OPTIONAL row key `needs-kit`, a registry entry id, beside `needs-target` and like it outside
  `FROZEN_FIELDS`, since it says where a step is owed and not what it does. `read_steps` refuses a value that is not the id
  of a registry entry at that revision. `StepRow` takes it as a last field with a default, since callers build rows by
  position. One predicate says whether a row is owed: no key, or a `"mode": "source"` receipt (gov's own tree, whose
  `kits` list lags and whose `check_gov_first` wants every row listed), or the receipt's `kits` holds the id.
- `derive_pending_steps` drops a row not owed. It is not recorded: an adopter that installs the kit later has the row
  pending, and its witness then holds over the fresh layout.
- `derive_reverse_steps` drops a row not owed too, unless the receipt records it `applied`. An adopter already stopped
  here holds a `failed` record, `attended: the step needs the target's code`, for a step no up ever ran, and a rollback
  would stop at it for ever.
- `needs-kit = "unattended"` goes on the two rows of `tools/runtime/kit.toml`, nothing else in them moving.

**Unit 2, what was found**

- The cause: `check_packs` counts a rule as spelled only as a literal `rule — <rule>` or as a `renderRefusal(` key.
  `act-binding.js` writes `"rule — " + d.rule` and `inflight.py` writes `"rule — %s"` over `HOLD_RULE`, so their rules read
  as spelled nowhere. Gov wires neither pack, so gov never sees it.
- Spelling the lines out in the sources instead would red gov: the check reads both ways, and gov wires no pack that
  declares them.
- The design: in a source that composes its rule line, `rule — ` followed by a closing quote and `+`, by `%s`, or by a `{`
  or `${` placeholder, a declared rule counts as spelled where the source holds it as a whole quoted string. The other
  direction does not move. A source with no composed line gains nothing, so a rule no source holds stays UNWIRED.
- The header comment's WHAT THIS DOES NOT CHECK gains the cost: an undeclared rule a composing source holds is not seen,
  and a quoted string that merely equals a declared rule's name counts as its spelling there.

### Acceptance

- Unit 1: over a receipt without `unattended`, both rows are absent from the pending steps and the walk ends `stopped at
  none`; with `unattended` claimed, and over a source-mode receipt, both are pending. `upgrade_steps.py frozen` reads 0
  problems. A `failed` record of a row not owed does not stop a rollback. The arm is a plant of `fixture walk`, which runs
  in seconds, and it is RED where the predicate is taken out.
- Unit 1 also gates the class over gov's REAL rows and not a fixture alone: a landed `needs-target` row whose program
  resolves another kit's directory, and which declares no `needs-kit`, is what let this ship. State what that arm cannot see.
- Unit 2: the arm composes a rule line from a variable in the fixture's stub, and reads ok; a declared rule absent from
  that stub still reads UNWIRED. A second arm grades the real `act-binding` and `inflight-admit` fragments and sources, the
  ones that failed. Both are RED on the check as it is at ac1974b5.
- Both: the main loop runs the scratch default install end to end. The builder does not.

### Non-goals

- No new upgrade step, no edit of a frozen program or row field, and no change to how an attended step stops the walk.
- No general inference of which kit a step concerns: the row declares it.
- The rollback of an attended step the receipt records `applied` is left as it is.
- No change to which packs gov wires, and none to the fifteen rules or the sources that hold them.

### Gates

`step-rows-frozen`, govkit selfcheck and `check-wiring`; the held suites `govkit selftest` and `check-wiring.test.sh` run
only on the owner's typed opt-in, so each new arm is observed RED and GREEN by a direct run of the arm.
