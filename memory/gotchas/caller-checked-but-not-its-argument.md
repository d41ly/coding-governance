---
name: caller-checked-but-not-its-argument
description: a guard grades who runs a command and never the file the command is given, where that file carries the authority
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-22-review-TOOL-aCountedHours-25-diff-review-round1#1
---

# The caller is checked and the file it names is not

## Symptom

A command is reserved to one role, and the guard reads the caller's type and stops there. The command takes its
authority from a file named on its own line. A permitted caller then names a file made for someone else, or one it
made itself, and the output is genuine, so no later check can tell.

## The instance

The closing review of units 25 to 27, round 1, item H1: `checkFrameCaller` in `tools/hooks/scratch-guard.js` admitted
`handoff.py frame` from any `gov-prompt-writer`, over any prompt writer's work order in the repository, so the role, unit
and write allowance rendered could be ones no driver recorded.

## The fix

Bind the argument to the caller. Read which work order the calling agent was started with, from its own transcript, and
refuse any other. An unreadable transcript refuses.

## Gating

The rows of the `scratch-guard self-test` leg over another writer's work order hold the instance. The class has no
machine gate: which argument carries authority is the command's own meaning.
