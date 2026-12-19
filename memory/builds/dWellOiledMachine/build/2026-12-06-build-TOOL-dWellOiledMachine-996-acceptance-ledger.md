# TOOL-dWellOiledMachine-996 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-996
**Caused-by:** TOOL-dWellOiledMachine-996

No merge bar and no self-test suite ran in this pass. A hook refused the bare `py_reads.py`, the argv of the
'python reads' leg, so AC2 is owed to the close. The rest was observed on 2026-12-19 at base `455a60b97` with this
pass's change applied.

**Evidences:** TOOL-dWellOiledMachine-996
- AC1 — `python tools/run-gates/py_reads.py --guards "<leg>"` exited 0 with no `RED guard` line for each of the
  four legs. Before the edit the four runs exited 1 with 9, 116, 115 and 120 such lines, in the criterion's order
  (PINNED 2026-12-19).
- AC2 — owed: `python tools/run-gates/py_reads.py` is a gate leg's whole command, so it is the close's, with
  `tools/gate-legs.json` as rendered here. In its place AC1's four runs read the same
  rendered manifest through the same `derive_guard_gaps` and printed no gap for these four legs. The whole-tree
  count was not taken.
- AC3 — `check-spec-tokens.py --spec` over this unit's spec printed the same list before and after the edit, 16
  names (PINNED 2026-12-19). It is not the criterion's 13; the first deviation below says why.
- AC4 — `python tools/run-gates/leg_factory.py --check` exited 0 and printed
  `leg-factory: fresh · 250 legs, the manifest is what --write renders` (PINNED 2026-12-19).
- AC5 — the criterion's program, reading `l.get('guard') or []` for `l['guard']`, printed `True True True`
  (PINNED 2026-12-19). As written it stops on a `KeyError`; the third deviation below says why.

The rendered guards hold 11, 51, 50 and 51 entries, in AC1's order (PINNED 2026-12-19).

**Owed to the close (M6):** AC2 by its own command. The 'python reads' leg stays red there for the two legs §3
hands off. The four legs themselves did not run in this pass. The spec declares no new arm.

## Deviation — three more guards were broad before this pass

AC3 pins 13 names at base 710b9f0c0. At `455a60b97`, before this pass's edit, the line already printed 16: the
13, with `skills/session-kickoff/`, `tools/runtime/` and `tools/unattended/` added (PINNED 2026-12-19). Unit 995's
seven fixture legs carry those directories. The criterion says a later unit that changes another leg's guard moves
the figure, so it was read as "this edit adds no name", which held. Two sentences of §4 no longer hold at this
base: that `{prefix}/unattended/` is carried by no leg, and that `{prefix}/runtime/` is under the floor. F1's pick
was not reopened.

## Deviation — the workspace leg also names the unattended kit, because the walk is not deterministic

S1's table gives the workspace leg seven sibling directories, without `{prefix}/unattended/`. The built row adds
it, by S1's own rule that every sibling kit the closure reaches is named. Over ten values of `PYTHONHASHSEED`,
that leg's closure was 118 modules in 4 runs and 119 in 6, the extra one being the unattended kit's
`commit_trailers.py` (PINNED 2026-12-19). The other three closures did not move over the same ten values.
`py_reads.py#derive_closure` walks a set of import names, so the order it finds kit directories in, and which
kit's copy of a shared module name it takes, follow Python's string hash. Without the entry, AC1 would hold on
some runs and fail on others. With it, all ten runs of each leg printed no gap. §3 keeps `py_reads.py` out of
this unit, so the walk is unchanged and its order is for the main loop to disposition.

## Deviation — AC5's program stops on a leg with no guard

The program reads `l['guard']` for every row, and 152 rows of the manifest carry no `guard`, at base 710b9f0c0 and
at `455a60b97` (PINNED 2026-12-19). It raises `KeyError: 'guard'` on either. The observation above reads a missing
guard as empty and changes nothing else.
