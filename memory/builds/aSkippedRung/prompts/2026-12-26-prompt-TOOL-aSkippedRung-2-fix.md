# Fix pass — aSkippedRung: a sibling's text spells another script's rule

**Serves:** research TOOL-aSkippedRung-2
**Caused-by:** TOOL-aSkippedRung-2

## The prompt

> Remove `\nrule — breaker-open` from the deny in tools/runtime/breaker-gate.js. No UNWIRED line. The base check reds it.

— the closing reviewer's one finding, `wiring-sibling-spells-rule`, medium, 2026-12-26

## The brief

### Goal

End the regression the closing review of 444ea8d955..ff05716b37 found in unit 2, in one commit. The main loop reproduced it over
gov's real tree: with that rule line removed, the check of 444ea8d955 prints an UNWIRED line for `breaker-open` and the check
of ff05716b37 prints none.

### Items

1. **TOOL-aSkippedRung-2** — `held` counts a declared rule in ANY composing source of the directory. `breaker.py` composes a
   line only inside a fixture string and quotes `"breaker-open"` as a journal kind, so it spells the rule of `breaker-gate.js`.
   `act_binding.py` quotes all seven `act-binding` rules in its self-test, so it hides the loss of any deny of `act-binding.js`.
   Count a rule as held only in a source the command of a pack that declares THAT rule names, as a whole path segment or word:
   `act-binding.js` by its script, `inflight.py` as the argument of `pyrun.sh`. The two literal readings, `RULE_LIT` and
   `REFUSAL_CALL`, and the other direction do not move.
2. The comment above the join and the paragraph of `help/runtime.md` say so. The `shape` cost stays, since `act-binding.js`
   itself returns `["shape"]`.

### Acceptance

- In the real-pack arm of `tools/check-wiring.test.sh`, with `act_binding.py`, `breaker.py`, `breaker-gate.js` and the breaker
  fragment added: the unedited fixture reads ok with every rule counted; without the rule line of `breaker-gate.js` one UNWIRED
  line names `breaker-open`; with one `buildDeny(` rule of `act-binding.js` renamed, UNWIRED lines name that rule.
- Both new cases are RED on the check of ff05716b37, by a probe of the unit's own in a scratch repository.
- Every arm the unit added before stays green.

### Gates

The pass legs after the commit, run by the main loop. No suite runs without the owner's typed opt-in.

### Non-goals

- Those of the build's brief stand. Unit 1 does not move, and no runtime source does.

### Limitations

- A departure from the spec is a deviation record, and so is this narrowing of §4's predicate. The spec's revision is folded
  after the pass by the main loop.
- `C:/projects/sdr` is never written, and nothing is pushed.
