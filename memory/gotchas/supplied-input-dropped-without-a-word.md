---
name: supplied-input-dropped-without-a-word
description: a verb keeps the inputs it asks for and drops the others a caller typed, so a misspelled or unasked key changes nothing and the verb exits 0 on its default
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1#H3
---

# A supplied input dropped without a word

## Symptom

A verb takes free keys, `--answer <key>=<value>` say, and builds its result from the keys it needs. A key that it does not need, or
that has a default, is left out of the result. Nothing refuses it and no line names it. The caller believes the value was taken, and
the work is done on the default.

The tell to hand a reviewer: **pass the verb a key nobody reads. What says so?**

## Where it bit

The closing review of build `dShippedRelease`, area B, round 1, H3. `tools/govkit/govkit.py#cmd_intake` wrote the answers that
`tools/govkit/govkit.py#needed_answers` returned. That list leaves `memory_root` out, because it has a default. So an install with
`--answer memory_root=docs/mem` put every memory file under `memory/`, in the same pass, and exited 0.

## The fix

- Record each supplied value that anything reads, a key with a default among them.
- Refuse a key that nothing reads, by its name, before the first write.
- Arm both: the value that must arrive, and the key that must be refused.

## What this does NOT say

- `parser-drops-rows-it-cannot-place` is a reader of a file that skips a row. Here the caller typed the value a moment ago.

## The check

No machine gate covers the class. This record is the checklist entry, and a reviewer asks the question above of a diff that
takes free keys from its caller.
