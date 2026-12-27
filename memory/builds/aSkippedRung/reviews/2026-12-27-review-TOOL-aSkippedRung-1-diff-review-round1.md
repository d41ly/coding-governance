**Serves:** diff-review TOOL-aSkippedRung-1 TOOL-aSkippedRung-2
**Caused-by:** TOOL-aSkippedRung-2

# aSkippedRung — Tier-2 closing diff review, round 1

*2026-12-27. Subject: both units of build aSkippedRung, `tools/govkit/`, `tools/runtime/kit.toml`, `tools/check-wiring.sh`, its
suite and two help pages. Roles: one gov-reviewer over all of it, correctness first, and one gov-skeptic over its finding,
each spawned directly. The main loop wrote this record from their returns: no synthesizer ran, since there was one finding.*

**Range reviewed: `444ea8d955...ff05716b37637fa9652a765dcead65f8c00220a4`**

**Round: 1.**

## Verdict: CLEAN WITH FIXES

No finding is a BLOCKER or a HIGH. One MEDIUM finding was confirmed, and f3f23df5fd closes it.

## Findings

**M1 — a sibling's quoted text spells another script's rule** (`wiring-sibling-spells-rule`, unit 2). At ff05716b37 a declared
rule counted as spelled in any composing source of its directory. `tools/runtime/breaker.py` composes a line only in a fixture
string and quotes `breaker-open` as a journal kind, so the loss of the rule line of `breaker-gate.js` went unseen, where the
check of 444ea8d955 reports it. `act_binding.py` hid the loss of any deny of `act-binding.js` the same way.

- Reproduced by the main loop over the real tree: with that line removed, one UNWIRED line at 444ea8d955 and none at ff05716b37.
- Skeptic: confirmed, medium, real beyond cost 2 of the spec.
- Fix: a quoted rule counts only in a source the command of a pack declaring it names. Built at f3f23df5fd with two cases in
  the real-pack arm, each red on the check of ff05716b37.
- The fix was judged by the skeptic: sound for the 13 refusing packs gov ships, no false UNWIRED, each planted loss reported.
  The main loop saw the same over gov, a default install and a clone of SDR.

## Read and clean

- Every receipt shape and call site of `derive_pending_steps`, `derive_reverse_steps` and `read_steps`: no owed step dropped.
- An adopter that added or removed the unattended kit.
- Every new arm: each asserts a positive count or a named line.

The reviewer ran no fixture of unit 1 and judged it by reading. The main loop ran them, as the acceptance ledger says.
