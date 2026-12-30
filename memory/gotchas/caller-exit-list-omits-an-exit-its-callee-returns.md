---
name: caller-exit-list-omits-an-exit-its-callee-returns
description: a caller does its follow-up for the exits it lists, the program it called can return one more, and on that one the follow-up is silently left out
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1#M6
---

# A caller's list of exits omits one its callee returns

## Symptom

A caller handles a stopped callee by name: on exit 2 or 3 it still does the step that must not be lost. The callee returns another
non-zero exit too, from a branch that is rare. On that exit the caller falls through to its plain return, and the step is lost with
no line that says so.

The tell to hand a reviewer: **write the callee's exits down from its code, and find each one in the caller. Which has no row?**

## Where it bit

The closing review of build `dShippedRelease`, area A, round 1, M6. The deploy walk of `tools/loop/deploy_items.py` wrote the landing
record past a stopped `core` for exits 3 and 2. `tools/loop/deploy_items.py#run_core_bar` also answers 4, for a bar past its ceiling
or with no start stamp. A bar that died is never started again on that machine, so every later walk met exit 4 and the landing had
no record there.

## The fix

- Name the exits for which the step is NOT done, so an exit nobody thought of does it.
- Where the list must name the others, drive the caller once for each non-zero exit of the callee, so a new exit owes a row.

## What this does NOT say

- `usage-exit-list-lags-its-function` is the usage text that lags. Here the code itself does the wrong thing.

## The check

No machine gate covers the class. This record is the checklist entry, and a reviewer asks the question above of a diff that
calls a program and branches on its exit.
