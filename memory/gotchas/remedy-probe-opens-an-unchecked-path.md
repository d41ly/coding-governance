---
name: remedy-probe-opens-an-unchecked-path
description: a refusal decides whether to offer a remedy by opening a path taken from the input it refuses, with no containment or shape check first, so the probe reads outside the tree, blocks on a FIFO, or offers a command for a path the remedy cannot fix
kind: class
universal: false
cause: paths
language: any
platform: any
from: 2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1#1
---

# The remedy's probe opens a path nobody checked

## Symptom

A check refuses an input and, to be helpful, offers the command that fixes it, but only where the
fix would work, so it first looks: it opens the path the input names. The path came from the input
being refused, and nothing checked it before the open. A `../` path reads a file outside the tree,
a FIFO blocks the refusal, a directory answers differently from one awk to the next, and the
printed command names a path the remedy cannot admit, or carries a shell metacharacter unquoted
into a line an agent will paste.

## The instance

dReboundCard's closing diff review, round 1, item M1, review id 1
(`2026-12-14-review-KICK-dReboundCard-1-closing-diff-review-round1`): route R5 in
`skills/session-kickoff/manifest-check.sh` opened `root "/" brief` with awk's `getline` for any
untracked brief the route grammar admitted, and offered `git add -- <brief>` unquoted when the open
returned 0 or more. A brief of `../card-wt/AGENTS.md` read a file in another worktree and was
offered a `git add` that cannot stage it.

## The fix

Check containment and shape before any open: the input passes the later checks it must clear, is
relative, holds only allow-listed characters and no `.`, `..` or empty segment. Then test the file
type with `-f`, which neither blocks on a FIFO nor reads the file, and quote what is printed.
KICK-dReboundCard-5 S1 moved R5 to that: the awk hands back a candidate it never opens, and bash
tests `[ -f "$ROOT/<candidate>" ]` before printing `git add -- '<candidate>'`.

## Related

[[unvalidated-arg-reaches-an-agent-shell-line]] is the printing half on its own: a caller's value
pasted into a command an agent runs. [[remedy-offered-before-the-check-that-refuses-it]] is the
ordering half: a remedy offered for input a later check still refuses.
- It coexists-with TOOL-aUnmannedHelm-9, the adopter path that refuses a foreign repo before it adopts: that unit checks its input first, and this class is the remedy probe that opens the input before any check.

## Gating

The instance is gated by the two M1 R5 arms in `skills/session-kickoff/manifest-check.test.sh`, a
path out of the tree and one reached through a dot segment, each the bare refusal with no `git add`.
The class has no machine gate: no line predicate tells a path read from input apart from one the
program built, so a probe of either kind reads the same to a lint.
