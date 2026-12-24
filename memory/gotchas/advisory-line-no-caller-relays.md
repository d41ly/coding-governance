---
name: advisory-line-no-caller-relays
description: a verb gains a line printed at exit 0, and its callers pass its output on only at a non-zero exit, so nobody who acts on the line ever sees it
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1#1
---

# An advisory line no caller relays

## Symptom

A verb learns to name something that is allowed and still worth knowing, so it prints a line and keeps its exit at 0. Its
callers were written when exit 0 meant there was nothing to say. They read the output only when the exit is not 0, or
their return has no field for it. The verb is right, its arms are green, and the line reaches no one.

The tell to hand a reviewer: **for each new line a verb prints at exit 0, name the caller that passes it on and the
reader who acts on it.** A person at a terminal is one reader. A harness is a caller too.

## Where it bit

TOOL-aPunctualDriver-6 gave `--check-specs` in `tools/unattended/unattended.sh` one line for each FORKED and each DEFERRED
spec, at exit 0. The commit prompt of `tools/workflows/unattended-build.js` asks for the output only at a non-zero exit, and
its return schema has no field for the lines. The harness therefore commits such a spec and says nothing.

## The fix

Give the caller a field for the line, fill it at exit 0 too, and log it. Where no caller can act on the line, print it at the
verb that will refuse later.

## Related

[[filter-term-no-fixture-reaches]] — there a term changes nothing any arm sees; here a line changes nothing any caller sees.

- It coexists-with `usage-exit-list-lags-its-function`: there a verb's usage line misstates an exit it takes; here the exit is right and
  the line printed beside it reaches no reader.

## Its gate

No machine gate. Whether a caller passes a line on is a fact of its prompt or its schema, and nothing in the tree joins a
verb's printed lines to them. It is a documented check: a reviewer asks the tell above of each new line.
