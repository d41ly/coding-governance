# TOOL-dWellOiledMachine-23 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-23
**Caused-by:** TOOL-dWellOiledMachine-23

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon, which
exited 0 once the one new offender, a test helper named `strip_load_lines`, was renamed `extract_card_lines`. The
criteria were observed on 2026-12-07 at base `d031c1a1c`, over the pass's working tree. The evidence is probes of
`skills/session-kickoff/manifest-check.sh` and `tools/runtime/conformance.py`. The probes ran in scratchpad
repositories that hold copies of the policy and runtime kits, a committed `.governance/policy.toml` for each value,
a capability table under `GOV_HARNESS_TABLES`, a stub `next.py` and a tracked stub `gov_map.py`.

The arms added to `skills/session-kickoff/manifest-check.test.sh` were written but not run. `bash -n` parsed the
suite. The existing AC1 arm, the AC5 arm and `check_replay` now compare the card's bytes with the `load —` and
`next —` lines taken out, and they also check that `next —` is the last line. The runtime kit's descriptor lists
the twelve new fixture files as `project-owned`. A probe of the self-test's equality between that list and the files
under `fixtures/` printed `True`.

Owed to the main loop at the close:
- each `New arm:` line's RED-first observation: the `manifest-check.test.sh` WOM23 arms against the base script,
  and `tools/runtime/conformance.py` against a derivation that reads the transcript's length as the delivered
  count
- the leg `runtime hook-cap fixtures` and `python tools/run-gates/leg_factory.py --check` (AC8's last clause)
- AC5, a live harness launch that a role agent may not run
- the legs section 7 lists. The card verbs now spawn a policy read, an owner read and the `next` verb on every
  write and replay, so the wall time of `manifest-check self-test` and `card-store.fixture.sh` grows.

**Evidences:** TOOL-dWellOiledMachine-23
- AC1: `--card --write --session t1` ran once per committed value. `card` printed no `load —` line and
  ended with the stub's `next —` line. `card-and-map` printed `load — card-and-map · 459 bytes` and then the
  stub renderer's 39 lines (PINNED 2026-12-07). `card-and-live` printed `load — card-and-live · 24 bytes` and then
  `memory/LIVE.md`'s two lines. Each run exited 0.
- AC2: with the binding's owner set to `act-0123456789ab` and the value `card-and-map`, the write printed no
  `load —` line and no map line, only the card and `next —`.
- AC3: a `--card --replay` with the binding's build named `slow`, a stub that sleeps 15 s, and
  `CARD_NEXT_BOUND=1` ended with `next — none · next verb did not answer`. Without the sleep, the replay ended
  with the stub's line after the `now —` line. A hook-run replay over the card cap still ended with `next —`. It
  printed `card — not delivered`, `now —` and `next —`, and exited 0.
- AC4: `python tools/runtime/conformance.py run --replay tools/runtime/fixtures/hook-cap` printed
  `session-start-output-cap · 32768`, `· 10000` and `· unmeasured`, no `differs` line, and exited 0. The cut
  record's row carries `cut = "yes"` and the whole record's carries `cut = "no"`. A direct stage made
  `measure_start_context` return the transcript's size. The same replay then printed three `differs` lines (10750,
  356 and 33877 against the claims, PINNED 2026-12-07) and exited 1. The probe hook's `cap` mode printed an
  `additionalContext` of 32768 bytes over 512 lines.
- AC5: owed: `python tools/runtime/conformance.py run --live --write`, a live harness launch, then
  `python tools/runtime/harness.py --check`; the main loop runs both.
- AC6: `load — card only: the hook output cap is unmeasured for claude-code` printed, and no map, when the
  planted table held no row and the value was `card-and-map`.
- AC7: `load — over cap · 9526 bytes · cap 6000 · withheld map` printed when a stub map of 125 lines, each
  padded to 63 characters, ran under a 6000-byte row. The replay printed no map line and `next —` last. It printed
  1550 bytes and exited 0. Under a 400-byte row it printed only the over-cap, `now —` and `next —` lines, 282 bytes
  (PINNED 2026-12-07).
- AC8: `grep -n -B1 -A14 'name = "runtime hook-cap fixtures"' tools/govkit/registry.toml` printed `[[exempt_leg]]`
  on the line before the name. Inside the row it printed the `why`, the one-line argv naming
  `{prefix}/runtime/fixtures/hook-cap`, `subject = "kit"` and `enforces = ["principle.p27"]`. The `grep` over
  `--include=kit.toml` printed nothing. `leg_factory.py new` wrote the row and rendered `tools/gate-legs.json`, 240
  legs (PINNED 2026-12-07). The row's argv was then folded onto one line, so the row fits AC8's 14-line window.
  `--check` is owed.
- AC9: with `gov_map.py` removed from the index and the tree, the write printed `load — card only: no map
  renderer`, no map line and `next —` last. A tracked stub renderer that sleeps 10 s, run with `CARD_LOAD_BOUND=1`,
  printed `load — card only: the map renderer did not answer` and no map.
