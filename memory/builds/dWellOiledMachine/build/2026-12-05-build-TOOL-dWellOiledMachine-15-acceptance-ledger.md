# TOOL-dWellOiledMachine-15 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-15
**Caused-by:** TOOL-dWellOiledMachine-15

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon, which exited 0
with the verb offenders at their pin of 1454 once three nested fixture helpers of the new arm were renamed.
The criteria were observed on 2026-12-05 at base `bf3a32d78` by the unit's own CLI and the driver over
scratch homes under the session scratchpad and scratch git repositories under `%TEMP%`. The section 7
`New arm:` line was written, not run: `test_facts` in `tools/runtime/selftest.py` carries AC1 to AC6; its
RED-first observation, against an age pass with the corrected rule removed and one reading OR as AND, and the
legs section 7 lists are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-15
- AC1 — under a scratch `GOV_NODE_HOME`, `write_node_fact('clock', …)` then two `[[binary]]` writes keyed
  `git`/`C:/git.exe` read back `[clock] offset-seconds = 11` and one `[[binary]]` row, the second write
  replacing the first; a planted `schema = "2.0"` file was refused: `… facts.toml names schema 2.0, newer than
  this reader's 1`. A github-token-shaped value was refused naming its class, never the value.
- AC2 — in a scratch repository pushed to a bare remote, `python facts.py measure-clock --repo <it>` printed
  `facts — clock · offset - · remote origin is a local path`; with the URL set to `https://example.invalid/x.git`
  and `read_remote_time` stubbed to `time.time() + 11`, `offset 11 · http-date`; unstubbed, `offset - ·
  http-date: gaierror`, and against `git@github.com:a/b.git` a real `offset -8 · http-date`.
- AC3 — in a fixture clone of a bare remote, RUN_CLAIMS on, `--lease acquire build one` with the facts at
  `offset-seconds = -3600` wrote a record ending `clock-offset: -3600`; `--lease acquire build two` with no
  facts file wrote `clock-offset: -`.
- AC4 — a planted holder `skew`, its `beat-utc` 30 minutes ago and `clock-offset: -3600` (its clock an hour
  ahead, its beat 90 true minutes old), first sighted seconds before the read, read
  `skew z live 6 stale` under `leases.expiry-hours = 1` with this node's offset 0; with this node's facts
  file absent the same read printed `skew z live 19 live`, the observer rule judging alone.
- AC5 — a planted holder `liar` with `clock-offset: 360000`, its beat first sighted 25 hours ago by a planted
  feed line, read `liar z live 90005 stale` under `leases.expiry-hours = 24`.
- AC6 — `python facts.py measure-node --repo <it>` with `core.autocrlf=true` and `CLAUDE_CONFIG_DIR` holding one
  `PreToolUse` hook without `onFailure` wrote `autocrlf = "true"`, `start-ms = 29` and one `[[user-guard]]` row
  with `on-failure = "absent"`; `--due` then printed `facts — node · not due`. A `resume-tick.sh --repo`
  over a fixture with one bound record ran it once (`facts — node · autocrlf input · …`) and on the second
  tick printed `facts — node · not due`. The unset-autocrlf `-` case is the arm's, under an empty
  `GIT_CONFIG_GLOBAL`; this node's global config sets `input`, so the probe read that.
- AC7 — `grep -n "clock-offset" help/runtime.md` printed lines 233 and 241, in the section "The node's facts
  and the clock offset".
