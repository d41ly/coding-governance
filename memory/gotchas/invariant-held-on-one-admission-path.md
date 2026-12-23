---
name: invariant-held-on-one-admission-path
description: a rule is attached to the usual way a thing arrives, and a thing that arrives by the recovery route escapes it
kind: class
universal: false
cause: method
language: any
platform: any
from: 2026-12-23-review-TOOL-aCountedHours-36-diff-review-round2#13
---

# An invariant is held on one admission path

## Symptom

A rule says that every finished piece of work is checked. The order to check it rides on the message that normally
announces the work. Work that comes in another way, such as by recovery after a session died, brings no such message.
It is taken in unchecked, and whatever waits for the check has nothing to wait for.

## The instance

The closing review of units 36 to 39, round 2, item M3: the recovery steps of `tools/unattended/VERBS.template.md` and
of `tools/workflows/unattended-build.template.js` merged a finished pass back and did not say to start its checks.

## The fix

List the ways a thing can arrive, and state the rule at each of them, or at the one place they all go through.

## Gating

The recovery rows of the `unattended-build self-test` leg hold the instance. The class has no machine gate: the ways in
are a fact of the design.
