# DEPL-dShippedRelease-22 — the fix pass of the closing review's round 1, the integrations half of area C

**Serves:** log DEPL-dShippedRelease-22
**Caused-by:** DEPL-dShippedRelease-22

The builder pass of 2026-12-30, node d, from `4255c14568`, over the brief `2026-12-30-prompt-DEPL-dShippedRelease-22-fix-brief.md` and the
review `2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-c-round1.md`. It ran no merge bar, no self-test suite and no gate
leg but the naming lexicon. Each arm ran alone. Its red was seen in a scratch clone under the temp folder that held this pass's files with
the one repair taken out, and its green in this pass's own tree. Every world is a bare folder and its clones, so nothing reached this
repository's remote.

One line per break: the finding, the arm, the break it was seen RED on, and that it is GREEN with the repair in.

- H4 — `release_fixture.py --case probe-secret` — RED with the redaction out of `check_adapter_probe`: the planted token of a verify and of an engine stood in the tick's output — GREEN.
- M4 — `adapters.py --fixture --case own-secret` — RED with the whole environment handed on: a row saw the other row's secret, and an `anonymous` one saw both — GREEN.
- M4 — `adapters.py --fixture --case dead-run` — RED with the exit of a run that was cut off read as done, and RED again with that of one that never started: each probe then read as alive — GREEN.
- M5 — `adapters.py --fixture --case refused` — RED on each refusal of the header taken out by itself, the kind, the grant, the witness source, the fallback, the probe, the run, `{tool}` in the run, in the probe and with no anchor, the target and the `cas`, and on the header check of `new` taken out — GREEN.
- M5 — `adapters.py --fixture --case new` — RED with the registry's own check out of `new`: a double and a row at a point nobody declared were written — GREEN.
- M5 — `adapters.py --fixture --case no-verdict` — RED with a registry of no header at exit 0, and RED again with an unread one there — GREEN.
- H5 — `ci_emit.py --fixture --case currency` — RED with the step out of the template: the bar's leg read `dead probe` in the fresh clone — GREEN.
- H5 — the same case — RED with `--record-only` out of the step: an item was raised under `owner-item` — GREEN.
- H5 — the same case — RED with the step's `|| true` out: a program that failed ended the job — GREEN.
- H5 — the same case, `run_half` of `run-held-wsl.sh` over the fresh clone — RED with its measure out: `dead probe` in the plain bar — GREEN.
- H5 — `check_currency.py --fixture --plant record-only` — RED with the test of the word out: the item was raised — GREEN.
- H7 — `release_fixture.py --case cadence-row` — RED with the row's `host-key` back on `run.host`: the tick of a session's start ran nothing — GREEN.
- M3 — `release_fixture.py --case taken-record` — RED with the lease check out of `run_release_record`: the holder that was taken over wrote `verified` — GREEN.
- M3 — `release_fixture.py --case taken-promote` — RED with it out of `run_engine_move`: that holder took the next one's promotion for its own — GREEN.
- M3 — `release_fixture.py --case taken-retry` — RED with it out of `run_promote_tries`: the retry ended `promoted` on the next holder's work — GREEN.
- L3 — `release_fixture.py`, `run_blind_control`, which `--all` runs beside the cases — RED with the blind engine not blind: the case held and the control said so — GREEN.

**H6, the page alone, and where it departs from the brief.** The brief and the review say that an update replaces a project's row in
`points.toml`. It does not: `govkit.py` grades an edited file `patched` where the release left it and `diverged` where it moved it, and neither
is a verdict that writes over the file. A probe of its `three_way` merged a planted row with an edit elsewhere in the file, and met a
conflict where the release had added a row at the end too. So `help/release.md` and the README of the kit say that the leg `receipt sync` reds,
that an update keeps the row, merges it or stops on it, and that a row which is gone is added again. The README's own sentence, that the file is replaced
at every update, is out.

**M6 with M7.** The three held legs carry no guard now, each with its `unguarded_why`, and the manifest is rendered. No arm can fail on that:
the gate of the class, `python reads`, is the close's.

**Not a case, and why.** `check_currency.py` measures over a planted remote, so no arm asked the real one. A probe's credential is redacted by
the shapes of `redaction.tsv`, and one of a shape that table does not know would stay in the line. The README says so.

**What this pass did not measure.** The legs `integrations release`, `emitted ci self-test` and `compose-systemd engine fixtures` run longer
by these cases, and none of their ceilings was measured again.

**Where a repair departs from a spec:** the deviation records 1444, 1445, 1446 and 1447 of this unit.
