**Serves:** log KICK-aKeptRoute-3
**Caused-by:** KICK-aKeptRoute-3

# Acceptance ledger — KICK-aKeptRoute-3, the incident's sequence as one fixture

Node `a`, 2026-12-02. Every observation below was made in the unit's second build pass, on the
working tree over `03998fc4b` holding the unit's whole change, before its commit. The plant was run
alone by direct CLI, `bash skills/session-kickoff/card-store.fixture.sh --plant incident`, and its
printed lines were read. No suite, no bar and no `--selftest` ran.

**Evidences:** KICK-aKeptRoute-3

- AC1 — `incident` — exit 0, and the three lines it printed each end `held`: the commit at item
  none refused once with its list, every later hook call admitted, and the stored card and the card
  file routing two units after every step. The run took 170 s of wall time, PINNED, one reading
  alone on node `a`, under the suite loop's per-plant bound of 300 s, PINNED by the spec's AC1.
- AC2 — `skills/session-kickoff/card-store.fixture.sh#run_card_route` — the sed over the plant
  printed its whole body, and the grep for `route-only` printed 1, DERIVED from the plant's comment
  naming step 3. The body holds one `run_card_route` call, at step 3, after the kickoff's
  `run_card_append`.
- AC3 — `FLOOR_ASSERTIONS` — the grep printed the pin at 450 under a line reading
  `+1: RAISED by KICK-aKeptRoute-3 S3`; the pin the pass found was 449, PINNED by the tree at
  `03998fc4b`, and one is DERIVED from the suite loop's one row per plant.
- AC4 — `help/orientation-card.md` — the grep for `every card precondition` printed 1, DERIVED
  from the sentence added under "With no item in flight".
- AC5 — `tools/run-gates/selftest-budgets.txt` — the grep for this unit's id printed 1, DERIVED
  from the one row it is named in, and the awk over the `manifest-check self-test` row printed
  6322, DERIVED from the row's earlier proxy plus the plant's worse reading of 185 s, PINNED by
  the spec's AC1, times the file's own factor. That is under the leg's ceiling of 6480, DERIVED
  from `tools/gate-legs.json`, and the diff of that file against `7c685cecc` printed nothing. The
  `git show --stat` half of AC5 reads the commit this ledger rides in, so it is the close's.

## What this ledger does not claim

- The plant was not run against the base engine or the base hook in this pass. The RED-first
  observation is the close's, by the spec's `New arm:` line.
- The kickoff suite did not run, so the floor of 450 has no reading against the suite's own count.
- In the scratch repository `actions.free` reading its default is seen only through step 4's
  refusal and step 10's admission, never by a direct read of the policy value.
- The naming lexicon, run bare, exited 1 on the tree's standing offenders; none of the lines it
  printed names `run_card_hook` or a file this unit touches.
