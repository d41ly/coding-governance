# TOOL-dRedeemedHarness-3 — acceptance ledger

**Serves:** journal TOOL-dRedeemedHarness-3
**Caused-by:** TOOL-dRedeemedHarness-3

This pass ran no merge bar, no self-test suite and no run of the kit gate's script, which answers exit 77
to an agent with no opt-in typed by the owner. Each probe is a scratch script that sources the changed
`lib-unattended.sh` and lifts the functions under test out of the changed `check-unattended.sh`.

**Evidences:** TOOL-dRedeemedHarness-3
- AC1 — `read_row_ids` over the WONTDO rows of `dWellOiledMachine`'s units region — it printed ids 66 and 92 alone.
  Over the 264 build README regions that hold rows it printed what one awk `match` per row prints.
  `grep -rn row_ids_of tools/unattended` named no line.
- AC2 — `scan_rescope_gaps` over planted rows — nothing for the retired unit whose title names a foreign id,
  `retire ARCH-tRos-1` for the dropped unit an older WONTDO title names, and `add ARCH-tRos-7` for the unit only a
  baseline title names. An add row for id 70 did not excuse id 7.
- AC3 — `scan_rescope_gaps` over the six named runs, with `baseline_units` and `pinned_units` — no line for any. The
  pinned roster of `aBriskPreflight`, `aClosedDocket` and `aUnblockedFleet` names no unit, so their retire arm was
  skipped. This build's own run printed no line either.
- AC4 — `read_round_dates` and `scan_chain_rounds` over the seven tracked chain records — no fault in any.
  `dPlacedRequest` answered `0 0` and `aTetheredBrood` `0 1`.
- AC5 — `scan_chain_rounds` over a scratch repository with a row of 3 highs in an archive and a later row of 1
  in `RUN.md` — a round after both and disposing none was named with 1 high, disposing one it passed, and a round
  between the two rows was compared with 3. A round before both was compared with the earliest row, 3.
- AC6 — the loop's own call lines over a copy of the `aTetheredBrood` record — set aside as it stands. The
  audited-ids fault printed with the stop row removed, with a round after the stop, and with the cited record
  untracked.
- AC7 — `check_witness_sha` over `aMeasuredDrag`'s record with the predicate stubbed — 0 with the `check 6 EXCLUDED`
  line, 1 in silence, and 1 with one `UNAVAILABLE` line that a second call did not repeat. A witness that
  resolves answered 0 and printed nothing.
- AC8 — the grep over `check-unattended.sh` — the header's exception paragraph, the emitting line and the chain
  comment, and no line that says the first row by timestamp answers.
