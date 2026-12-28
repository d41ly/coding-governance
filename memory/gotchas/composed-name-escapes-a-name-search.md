---
name: composed-name-escapes-a-name-search
description: a search for a whole word decides that code is unused, while the caller builds the name at run time
kind: class
universal: false
cause: method
language: python
platform: any
from: 2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1#H5
---

# A handler that nobody names is still called

## Symptom

A tool looks for a definition's name across the tree, finds none and calls the definition dead. The caller composes the
name: `getattr(self, 'visit_' + kind)`, `globals()[f'cmd_{verb}']`, a decorator that registers it, a method a framework
calls.

## Where it bit

`measure_reach` of `tools/improve/prove.py`, at `8f3fbd1e36`, excused a removed definition that no run had reached once
its name stood nowhere else, and so could call the removal of a live handler proven. `tools/improve/measure.py` stated
the limit for its own list, where it decides nothing.

The review: `memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`, H5.

## The fix

- A name search may suggest dead code. It may not decide that a removal is safe.
- Where it has to decide, admit only an undecorated function or class at module level, and only where no file composes a
  lookup that could reach its module.
- Say what the search cannot see where its answer is used, and not only where it is made.

Related: `fixture-passes-by-finding-nothing` is the same reading of an empty search as an answer.
