---
name: refusal-counted-as-a-finding
description: a check that has to see a rule fail accepts any failure exit, so a run that stopped before the rule passes for it
kind: class
universal: false
cause: logic
language: any
platform: any
coexists-with: rule-stated-with-no-check-that-fails
from: 2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1#H1
---

# A gate that could not read its input is not a gate seen red

## Symptom

A proof wants to see a gate fail once, so that a green one means something. It breaks a file and accepts
any exit that is not zero. The gate stops at the broken file with its refusal exit, and the rule in question never ran.

## Where it bit

`check_planted_red` of `tools/improve/prove.py`, at `8f3fbd1e36`. For four commits of a trial each recorded red tree was
a deleted or halved config file with exit 2, which the gates document as "a refusal" beside 1 for "a finding". A commit
that loosened the rule would have passed.

The review: `memory/builds/aHonedEdge/reviews/2026-12-28-review-TOOL-aHonedEdge-1-diff-review-round1.md`, H1.

## The fix

- Ask for the finding exit, and for output that differs from the refusal's.
- Break the content of the input and not its presence.
- Ask that the lines of the rule in question ran on the tree that went red.
- Exit 1 alone is no proof: some gates refuse with it too.

Related: `fixture-passes-by-finding-nothing` is the same silence where the arm never triggers the rule.
