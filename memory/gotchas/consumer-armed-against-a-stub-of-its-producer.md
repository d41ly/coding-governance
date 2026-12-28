---
name: consumer-armed-against-a-stub-of-its-producer
description: a suite stands a stub in for another kit's program and no arm anywhere runs the real one for the shape the stub prints, so the producer's output can move with both suites green
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1#M6, 2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1#M7, 2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1#H1
---

# A consumer armed against a stub of its producer

## Symptom

A kit reads another kit's program by subprocess. Its suite replaces that program with a stub, which is right for
staging states the real one is slow to reach. The stub's author typed the output shape from the producer as it stood
that day. Nothing holds the two together: rename a key in the producer, and the consumer's suite still meets the
stub's key, and the producer's suite, if it has an arm for the verb at all, never compares the shape.

## Where it bit

The closing review of dFurnishedOrders (`memory/builds/dFurnishedOrders/reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md`,
M6 and M7), twice in one consumer. The work order slots of `tools/roles/roles_lib.py` read
`registrations --json` of `tools/memory-tree/legacy_ledger.py` and `namespaces --json` of `tools/playbook/gov_tag.py`.
Arms 68 and 69 of `tools/roles/adopt-roles.test.sh` stub both, and no arm ran either verb for real.

The aSparedStart closing review of 2026-12-27 (`memory/builds/aSparedStart/reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md`, H1) found it in a copied row. The fixture of `tools/runtime/breaker.py`
typed the breaker's pack row from the shipped fragment and left out `needs-env`, the field that decides whether the pack
starts. A wrong variable name there admitted an ended act's calls, and every suite stayed green.

## The fix

- For each stub of another kit's program, one arm in the producer's own suite runs the real verb and compares the
  same keys and types the stub prints. `tools/lib/resolve-python.test.sh` and the self-test of
  `tools/playbook/adopt-playbook.sh` now do.
- The consumer keeps its stub for the states: absent, refusing, silent, garbled, slow.
- See the producer's arm red by renaming one key in a copy of the program.

## Its gate

No machine gate: nothing joins a stub to the program it stands in for. The question for a reviewer of any diff that
plants a script under another kit's name: which arm runs the real one?

## What this does NOT say

It coexists-with `fixture-plants-a-state-no-writer-makes`: there the planted state is one no writer makes; here the
stub's output was true on the day it was typed, and nothing says when it stops being.
