---
name: verdict-reads-unpinned-git-settings
description: a git call whose output decides a verdict reads attributes or configuration that the graded party, or the machine, can set, so the verdict changes with a line the graded party wrote or with what is checked out
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1#H1, 2026-12-24-review-TOOL-aProvenMerge-1-diff-review-round1#M1
---

# A verdict that reads git settings nobody pinned

## Symptom

A check asks git a question and refuses or passes on the answer. The same commit gets another answer from another
checkout, or after its author adds a line to `.gitattributes`.

## Ask

Does a git call whose output decides a verdict read attributes or configuration that the graded party, or the
machine, can set?

## Where it bit

`check_merge_content` in `tools/push-main.sh` compares a merge with the tree git makes of its two parents.

- `git merge-tree` reads merge attributes from the checked-out worktree. A build marked a file `merge=ours` in a
  commit that had not landed, so its merge dropped another build's landed edit. The re-merge dropped it too, and the
  two trees were equal.
- `git diff` honours `ignore = all` in `.gitmodules` and `diff.ignoreSubmodules`. A merge that put a submodule
  pointer back listed no path.

## The fix

Name the source of every setting that can move the answer.

| Call | Pin |
|---|---|
| `git merge-tree` | `git --attr-source=<landed commit>`, before the subcommand |
| `git check-attr` | `--source=<landed commit>` |
| `git diff` for a list of paths | `--no-renames --ignore-submodules=none` |
| any list of paths | `-c core.quotePath=false` |

A git too old for an option exits with an error. Read that as a refusal, never as an empty answer.

## Gate

No machine gate covers the class. The two instances are held by arms of `tools/push-main.test.sh`: F7aa and F7ab for the
attributes, F7ac for the submodule setting and F7ae for renames.

Two things are not held:

- Attributes in `.git/info/attributes` or the user's own file still apply beside `--attr-source`.
- `resolve_commit_build` lists a commit's folders with `git show --name-only`, which follows renames. A commit that
  moves a file out of another build's folder shows only the new place.
