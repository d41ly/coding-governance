---
name: fixture-value-equals-the-fallback-it-must-tell-apart
description: an arm that must tell a carried value from a fallback stages a row equal to the fallback in some promised field, so a carry that loses that field passes
kind: class
universal: false
cause: method
language: any
platform: any
from: 2026-12-22-review-TOOL-dHeldStamp-1-closing-diff-round1#M1
---

# A fixture row that equals the fallback it must tell apart

## Symptom

An arm must tell a value carried from a source apart from the value a fallback writes when the source
is missing. Its fixture row holds the fallback's value in some field the carry promises, so a carry
that loses that field, and writes the fallback's value there instead, still passes. The arm reads
green, and it observes only the fields where the fixture and the fallback happen to differ.

The tell is an expected tuple spelled with the fallback's constants beside one varying field: every
assertion reads `(1, <sha>, "seeded")` and only the sha moves.

## Where it bit

The `held` plant of `tools/playbook/code_enrich.py`, TOOL-dHeldStamp-1's closing review (M1 of
`memory/builds/dHeldStamp/reviews/2026-12-22-review-TOOL-dHeldStamp-1-closing-diff-round1.md`). The
writer, `write_list` in `tools/playbook/positional.py`, gives a key the working list lacks the
count, sha and disposition its compare base holds, and falls back to the count 1, HEAD's sha and
`seeded`. The base row the plant carried was itself written by a render, so it was count 1 and
`seeded`: the arm told base from fallback by the sha alone. A mutant carrying only the base's sha,
`(1, (base[k][1][0], "seeded"))`, passed every arm. The held row had the same blind spot.
TOOL-dHeldStamp-2 staged the count 2 and `widened:x` on the base row, and 3 and `keep:y` on the held
row, and saw each mutant red.

## The fix

Stage a row whose every promised field differs from the fallback's value, then assert the whole
tuple. Before calling the arm done, stage the mutant that keeps one field and writes the fallback's
value in the rest, and see the arm red on it.

## Related

[[fallback-fabricates-the-passing-value]] — the substitute itself is the passing value; here the
substitute is honest, and the fixture is what matches it.
[[fixture-passes-by-finding-nothing]] — a fixture that never triggers the rule; here the rule fires,
and the fixture cannot see what it wrote.

## Its gate

None: a reviewer stages the mutant. No check reads whether a fixture's expected values differ from a
fallback's, since which constants are the fallback is the code's own fact.
