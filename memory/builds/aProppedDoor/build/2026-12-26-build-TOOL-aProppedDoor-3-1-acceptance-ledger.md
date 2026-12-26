**Serves:** log TOOL-aProppedDoor-3
**Caused-by:** TOOL-aProppedDoor-3

# Acceptance ledger — TOOL-aProppedDoor-3, a build the owner asked to attend waits for the owner's own record

Node `a`, 2026-12-26. The unit's builder made each observation by a direct run. No suite, gate or bar ran, and nothing was written to the
real `refs/gov/attendance`. "The clone" is a clone of this repository under `%TEMP%` whose remote is a bare repository, with this pass's
files on `main`, `WIRING_CHECK="true"` and `RUN_CLAIMS="off"`. The owner's commands ran there from the home folder, with no session id and
with the proof that `tools/runtime/lifecycle_fixture.py` plants. "Before" names the files at `032c667c`, and "broken" a copy with the one
change the criterion warns of.

**Evidences:** TOOL-aProppedDoor-3

- AC1 — `--open-build tDoor --attended` — exit 0 after 225 s (PINNED), three commits, `phase: HELD`, `hold-until: attend`,
  `resume-owed: none · attend`, and an empty `git status --porcelain`. Under `ANCHOR_SCOPE="published"` it ended the same way, with the
  remote's branch at the commit that was held. With `--keepalive-id k1` beside the flag it printed check 122, and the status, the index and
  `HEAD` were what they had been. Before, the flag was check 14, an unknown argument. Broken so that the hold comes before the record's
  commit, the run stays `RUNNING` and `RUN.md` is staged.
- AC2 — `--resume tDoor --keepalive-id k2` — `still held`, with the reader's line under it, and an empty status. A record of the run's
  earlier hold ended a later hold no more than none did. Before, the same call took over the `owner` hold: `taken over — phase RUNNING`.
  Broken so that `attend` reads as met, the resume takes over with no record.
- AC3 — `lifecycle.py attend tDoor --value confirm-steps --repo <clone>` — from the home folder, exit 0 and a commit on the remote's
  `refs/gov/attendance`. Without the proof `life — proposal` and exit 2, from bash, PowerShell and `cmd`, with the line as printed.
  Before, `--repo` was an argument the parser refused.
- AC4 — `lifecycle.py attendance --build tDoor --since <held-at> --wait` — exit 0, 8 s (PINNED) after the record was written, and
  the resume then read `phase: RUNNING`. The fixture's case `attend-release` shows the record written before the instant ends neither the
  read nor the wait. Broken by its plant `since-ignored`, both end at once. With fetches that fail and a local read that times out,
  the wait went on, said so once, and still found the record.
- AC5 — `--hold tDoor --until owner`, then `--resume tDoor --keepalive-id k3` — taken over, with no new record.
- AC6 — `breakpoints.py list --build tDoor` — with a disposition record of `item.design.exit` the gate read `held`, and `--close` printed
  check 82 with one line of the owner's, a `--confirm` for each held tag. After `attend tDoor --confirm item.design.exit` that gate read
  `confirmed 184b94433ce2` and the other three `held`. Under `announce` the close printed no check 82. Broken so that
  the disposition reader is asked for a marked gate, the plant `attendance-confirm` reads it released.
- AC7 — `breakpoints.py list --build tDoor` — with `base` moved past the confirmed commit the gate read `held` again. `--confirm
  item.build.nothing` exited 2 and named the three held tags. Broken so that any confirmation of the tag counts, the plant is missed.
- AC8 — `gate-guard.js` — with a `driver.sh` that leaves a marker: `BUILDING` under `confirm-steps` exit 0, no marker, 0.8 s
  (PINNED); `LANDING` named by the landed log exit 0, no marker, 0.2 s (PINNED); `BUILDING` under `unattended` exit 2 with the marker;
  `LANDING` with a lease newer than the log exit 2 with the marker. Before, the first of these exited 2 with the marker. Broken so that
  the phase alone counts as landed, the last one exits 0.
- AC9 — `lifecycle.py attend fxLife` — under `attendance.scope` `session` with no session id: exit 2 naming the key, and no ref on the
  remote. The fixture's case `attend-sessionless`. Broken by taking the refusal away, the writer is handed a record with
  `session: absent`.
- AC10 — `breakpoints.py list --build tDoor` — with the remote moved away: `breakpoints: attendance · confirm-steps`, and the confirmed
  gate still confirmed. Broken so that the cached read fails too, the list falls to the policy value.
- AC11 — `grep -c 'until attend'` — 1 in the stop contract and 2 in the verbs guide (DERIVED), and `--confirm` 3 times in
  `help/runtime.md` (DERIVED). At `032c667c` each count is 0. The two guides equal their templates, and the Skill renders to 11623
  bytes (DERIVED), inside its row.

Owed to the close, because only a suite observes them: the arms of the `attend` hold in region 5 and of `--attended` in region 3 of
`tools/unattended/unattended.test.sh`; Q18 to Q21 of `tools/runtime/gate-guard.test.sh`; the cases `attend-release` and `attend-sessionless`
of `tools/runtime/lifecycle_fixture.py`; and the plant `attendance-confirm` of `tools/loop/breakpoints.py`. Each was run here alone, outside
its suite, green, and its check red on a staged break.
