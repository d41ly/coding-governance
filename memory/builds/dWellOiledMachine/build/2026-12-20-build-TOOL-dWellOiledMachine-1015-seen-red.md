# TOOL-dWellOiledMachine-1015 — more gates this build saw red, then green

**Serves:** journal TOOL-dWellOiledMachine-1015
**Caused-by:** TOOL-dWellOiledMachine-1015

The main loop took these readings on node a, in throwaway clones at the commits each line names. Where a line names
a staged break, the break stood uncommitted in the clone, the gate read red, and it read green with the break taken
back out. No merge bar ran. The first record of this kind is unit 1013's.

Three suites have no line here, because none of them is green yet. The first two went red on a staged break:

- `loop position fixtures` fails four mail cases that main fails too (TOOL-dWellOiledMachine-1018).
- `playbook render selftest` fails a tag-resolver arm that main fails too (TOOL-aCarriedStop-6).
- `roles adopter self-test`, run whole at `5f4b76c4f`, fails arms 31 and 36 alone, as main does (TOOL-dFreeFlow-20, TOOL-dWellOiledMachine-1017). Its
  arms 32, 43 and 50 were seen red and then green by cut blocks, in unit 1016's acceptance ledger.

Every other gate the reader still lists is a suite that runs only on the owner's typed `slow suites:` opt-in, which
this run does not hold, so its red stays unobserved here.

**Evidences:** TOOL-dWellOiledMachine-1015
- seen-red — `gate-leg conformance` — red `f5138af7a` — green `f5138af7a` — the `runtime waits fixtures` row taken out of `tools/govkit/registry.toml` and the manifest re-rendered
- seen-red — `policy check` — red `f5138af7a` — green `f5138af7a` — `roles.auth.builder` listing `api-key` first
- seen-red — `loop definition fixtures` — red `f5138af7a` — green `f5138af7a` — the refusal of an `allow` that is no list taken out, read by `allow-not-list`
- seen-red — `roles render selftest` — red `ac570e79b` — green `ac570e79b` — `### allow` dropped from the work order's blocks
- seen-red — `branch-guard self-test` — red `ac570e79b` — green `ac570e79b` — the TERM trap taken out of `.githooks/pre-commit`
- seen-red — `spec-audit opt-in pack self-test` — red `ac570e79b` — green `ac570e79b` — the guard on an absent `slug` taken out
- seen-red — `straggler-guard arms` — red `ac570e79b` — green `ac570e79b` — the line saying no secret scan ran reworded in `.githooks/pre-push`
- seen-red — `leg-factory selftest` — red `ac570e79b` — green `ac570e79b` — the `fixture population` finding named by another word
- seen-red — `help reference pages` — red `ac570e79b` — green `ac570e79b` — a heading of `help/reference/drive.md` edited by hand
- seen-red — `playbook render wiring` — red `ac570e79b` — green `ac570e79b` — a heading of `AGENTS.md` edited by hand
- seen-red — `settings-merge selftest` — red `60c8b7807` — green `eb0af3bde` — no staged break: the fourteenth case shared its folder at the red commit, and unit 1015 gave it one of its own
- seen-red — `spec-tokens self-test` — red `d45cc7b66` — green `b267236f2` — no staged break: the parity arm named eight legs until unit 1016; observed by that arm cut out and run alone, the suite itself not run
