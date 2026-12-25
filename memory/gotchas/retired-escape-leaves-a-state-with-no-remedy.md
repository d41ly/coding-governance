---
name: retired-escape-leaves-a-state-with-no-remedy
description: a waiver, an override or a flag is removed for the case that prompted it, and another state that relied on it is left refused for good
kind: class
universal: false
cause: method
language: none
platform: any
from: 2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1#4, 2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1#25, 2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round2#1, 2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round2#16
---

# A retired escape leaves a state with no remedy

## Symptom

An escape hatch goes because its main use is solved. A state that nobody listed still needs it. There the check refuses, and the
remedy that it prints changes nothing.

## Where it bit

The waiver key that aLapsedWaiver retires, found twice by the audit of its specs (`memory/builds/aLapsedWaiver/reviews/2026-12-25-review-TOOL-aLapsedWaiver-1-spec-audit-round1.md`, H3, and
round 2, H1 and M1). A repository with no remote, and then one with a new remote, would have been blocked by its old history.

## The fix

- Before an escape goes, list every state that used it, and name the way out that each one has afterwards.
- Follow each printed remedy in a fixture, and see the refusal end.

## Its gate

No machine gate. An arm that runs the remedy a check prints, and then the check, holds one instance.

## What this does NOT say

It coexists-with `route-names-an-output-its-actor-never-emits`: there the route is wrong from the start, and here it was cut off.
