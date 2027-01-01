# Unit brief — TOOL-aFullMint-1: one mint run raises every kit its own writes moved

**Serves:** research TOOL-aFullMint-1
**Caused-by:** TOOL-aFullMint-1

The build's brief is `2026-12-29-prompt-TOOL-aFullMint-1-brief.md` in this folder. It holds the goal, the acceptance and the limits. This file adds what the main
loop measured at b917efc76f on 2026-12-29, so the writer need not measure it again.

## What happens today

`cmd_mint` in `tools/govkit/govkit.py` grades every entry once against the range, raises the owed ones, calls
`write_version_carriers`, then runs each raised entry's `[[regenerate]]` argvs. Nothing grades an entry again after those
writes, so an entry whose measured bytes they moved stays at its old version.

- Reproduced over a clean checkout of 3d96e5444d with `mint --base f995d2c6ff`: run 1 raised nine kits, `agent-cap` among them;
  committed, run 2 raised `review-harness` 1.87 to 1.88; committed, run 3 raised nothing.
- Three files are measured for one entry and carry another entry's marker today: `tools/workflows/spec-audit-optin.js`
  (review-harness ships it, agent-cap marks it), `tools/workflows/drift-audit-code.template.js` and
  `tools/workflows/drift-audit-state.template.js` (review-harness ships them, drift-audit marks them). No measured file belongs
  to two entries: 556 files, none shared (PINNED 2026-12-29).

## Why repeating the verb is not the fix

- `--prepare` passes `--head <the branch tip>`, which never holds the raised versions. Three runs over that one head raised
  `check-wiring`, `playbook-render` and `policy` three times each. A loop in the lander, or one that grades the range again,
  does not end.
- Under `--prepare` the writes are folded into the merge commit, and `epoch` reads `--no-merges`. So there a kit left
  unraised lands with no red at all, and an adopter then holds two contents under one version. The closure must be inside
  `mint`, where both landing paths get it, and be judged by bytes, not by commits.

## The design the main loop recommends

Judge the closure by the measured bytes of each entry before the first write against its bytes after the writes. An entry
that declares a version, was not raised in this run and whose measured bytes differ is owed one: raise it, write the carriers,
run its regenerate argvs, and look again. Each round raises at least one entry not raised before and no entry is raised twice,
so the rounds are bounded by the number of entries. The set of measured paths is the one `derive_epoch_state` uses, shipped
sources in `EPOCH_ROLES` with the declared delegates; take it from one function both use, never a second copy.

Points to settle in the spec:

- The raise itself, the write on the `version_from` line, is inline in `cmd_mint` today and is now needed in two rounds.
- What a raise caused by the mint's own writes prints, so a reader of the lander's output sees why that kit moved. The
  lander filters lines ending ` · clean` and lines holding ` · skip · ` and shows the rest.
- An entry already printed `clean` in round one and raised in round two: the output must not contradict itself.
- A failed raise or regenerate in a later round keeps today's exit 1.
- What stays unseen: a regenerate output of a kit raised in round one that stamps a version raised in round two. The lander's
  own regeneration runs after the mint. State it as a limit, and check whether any regenerate argv does so today.

## Tests and texts

- Extend `check_mint_verb` in `tools/govkit/selftest.py`, which already builds a fixture registry: two more fixture kits, one
  whose marker sits in a file the other ships, by `marker_carriers` as `spec-audit-optin.js` does. One case with the
  default head and one with `--head` at the old tip, and a chain of two hops so a single extra pass cannot pass the test. Also hold that no kit is
  raised twice. Say how the arm is run alone, since `govkit selftest` is a slow suite that only the owner's typed opt-in starts.
- The docstrings of `cmd_mint` and `cmd_epoch`, and the `mint` entry of the usage text, state what now holds.
- This unit does not edit `tools/push-main.sh`: KICK-aFullMint-2 owns that file's header, and the two units then share no file.
- `TOOL-aSmoothedDispatch-23` is the ask this unit closes.
