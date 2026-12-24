---
name: stray-spacing-edit-rides-along
description: a spacing-only edit unrelated to the change rides in its diff, since every gate reads the code's meaning and none its operator spacing
kind: class
universal: false
cause: method
language: any
platform: any
from: 2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1#L5
---

# A stray spacing edit rides along

## Symptom

A line near the change, or in another function of the same file, differs from its old text by a space alone. Nothing
fails, the reader of the diff has to work out that the line changed nothing, and the line's blame now names a unit that
never touched it.

## Where it bit

The closing review of aSharpLatch, 2026-12-23
(`memory/builds/aSharpLatch/reviews/2026-12-23-review-TOOL-aSharpLatch-1-diff-review-round1.md`, item L5):
`root / "mem"` became `root /"mem"` in `tools/roles/render_agents.py`, and `used = [int(` lost a space in
`tools/roles/handoff.py`. The builder's own reading and the main loop's reading of the diff both let the second pass.

## The fix

Restore the old text. Do not reformat the lines around it.

## The check

Before the commit, compare `git diff --stat` with `git diff -w --stat`: a file or a line count that shrinks under `-w`
holds a spacing-only edit, which is either a re-indent the change needs or one to restore. No gate covers the class,
since a re-indent looks the same to a machine.
