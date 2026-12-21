# Reuse scout — TOOL-dLeanLanding-3, its return

**Serves:** research TOOL-dLeanLanding-3
**Caused-by:** TOOL-dLeanLanding-3
**Answers:** memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-3-2-reuse-scout.md task-sha=3fa6ff5f4dd5

The return of the gov-reuse-scout dispatched from
`memory/builds/dLeanLanding/prompts/2026-12-21-prompt-TOOL-dLeanLanding-3-2-reuse-scout.md`, run
direct/a295abc2e6b9dc6ce. It ran at the close, after the unit was built, so it reports duplicates and
informed no design. Its line citations are pinned at the index commit, and its rows are shortened.

outcome: seam

The behaviour extends the house's seams. It repeats one rule: the factory and the runner both refuse
an `exclusive` value other than true.

## Matches

- `tools/run-gates/leg_factory.py#KEY_ORDER` and the `LEG_KEYS` line it renders into the run-gates suite — register a new leg-row key — EXTENDED; the canary's key-set arm follows the `level` arm's two halves (tools/run-gates/run-gates.test.sh@ad967df2:1051)
- `tools/run-gates/leg_factory.py#check_declarations` — refuse a malformed declaration by name — EXTENDED; the `exclusive` arm (tools/run-gates/leg_factory.py@ad967df2:602) uses the same arm tuple and side loop as the `ceiling` and `reads` arms, and its fixture cases use the planted-row harness
- `tools/govkit/govkit.py#LEG_RENDERED_KEYS` — say the factory renders the key onto gov's own row — EXTENDED by one word, so the govkit selftest's catalog join covers it
- `tools/govkit/govkit.py#LEG_KEY_FLOORS` — carry a key into an adopter's manifest — NOT USED, by declaration: no `[[gate_leg]]` declares the key, and the run-gates README says the deployer does not carry it
- `tools/run-gates/run-gates.sh`, the manifest program's RS-joined row fields — carry the key to bash — EXTENDED; a fifteenth field, and an `exclusives` array beside its siblings in the reader loop
- `tools/run-gates/run-gates.sh`, the `prior` dispatch sort of TOOL-aSparedSpawn-3 — put exclusive legs last — EXTENDED with a leading component
- `tools/run-gates/run-gates.sh`, the dispatch pass's `nlive < JOBS` condition — start an exclusive leg only on an empty pool — EXTENDED with one conjunct over `EXCL_FROM`; the resource-pause seam `check_dispatch_pause` does not fit, since an ordering condition is not a pause
- `tools/run-gates/run-gates.sh#run_tail_retry` and `run_leg_retry` — hold the tail retry while an exclusive leg runs, and retry it alone — EXTENDED; two tests in the release, and the exclusive leg falls through to the serial retry unchanged
- `tools/run-gates/run-gates.sh`, the manifest program's refusal (tools/run-gates/run-gates.sh@ad967df2:3071), against `tools/run-gates/leg_factory.py#check_declarations` — refuse an `exclusive` value other than true — DUPLICATE, by design: the spec's AC5 asks for both. The runner's sibling keys read a malformed value in the safe direction, four of four, so `exclusive` is the one key both layers refuse.

**Index:** ad967df2

seam: tools/run-gates/run-gates.sh

## Disposition

Decided by the main loop under the unattended mandate, nothing parked. The duplicate stays. The two
refusals guard two inputs: the factory grades the TOML declaration, the runner grades the rendered
manifest it is handed, which a hand edit or a foreign render can reach without the factory. The runner
reading `exclusive` in the safe direction instead would run a malformed row in the pool, and running a
leg that contends beside others is the failure the key exists to stop. The class
`two-answers-to-one-question` is answered by the shared wording: the closing review reads both sites.

## Evidence

Rows, per the row contract:
- tools/run-gates/run-gates.sh · read the manifest program, the reader loop, `EXCL_FROM`, the tail release and the dispatch pass; censused the per-key malformed-value handling of ceiling, signature, doc_reads and reads · seam · extends the RS-field, sort, dispatch, tail-release and serial-retry seams, with one by-design duplicate
- tools/run-gates/leg_factory.py · read KEY_ORDER, the `check_declarations` arms, the fixture cases and the LEG_KEYS render · seam · a new arm on the existing loop and a new member of the one key order
- tools/govkit/govkit.py · read LEG_RENDERED_KEYS, the emitter's travel blocks and LEG_KEY_FLOORS · seam · extends the rendered-key catalog; the floor table is left unused, as declared

Not done: the scout read code only and ran no gate, suite or bar.
