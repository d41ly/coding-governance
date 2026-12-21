---
name: prefix-allowance-guard-speaks-one-shell
description: a guard on an allow path refuses a command by one shell's operators and is applied to another shell's calls, or its prefix rule ends inside a word, so a command the rule never named is allowed with no person asked
kind: class
universal: false
cause: shell
language: javascript
platform: any
from: 2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1#H1
---

# A prefix allowance whose guard speaks one shell

## Symptom

A rule allows a command by its prefix, and a guard ahead of the match refuses any command that chains
another one behind that prefix. The guard is a set of operators, written for the shell its author had
in mind. The same check then serves a second shell, whose grammar runs a command in places the first
one's does not, and those places hold no operator of the set. The call passes the guard, matches the
prefix and is allowed. Every case the check carries is in the first shell, so each one passes.

The suffix is the second half. A `:*` that compiles to "anything" also matches the rest of a longer
word, so a rule for one subcommand admits every other whose name starts with it.

## Where it bit

dWellOiledMachine, the closing diff review, item H1, 2026-12-19
(`memory/builds/dWellOiledMachine/reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md`).
`checkAllowance` in `tools/runtime/dispatch.js` tested every call against Bash's operators, and the act
binding in `tools/runtime/act-binding.js` calls it for PowerShell too. Under `PowerShell(git log:*)` it
allowed `git log (Remove-Item x)` and `git log @(iex x)`, since PowerShell runs what a bracketed argument
holds, and under `Bash(git log:*)` it allowed `git log-tree`. TOOL-dWellOiledMachine-994 gave PowerShell
its own set, which adds the brackets and the braces, and ended `:*` at a word.

## The fix

- A guard on an allow path names the shell each operator set belongs to, and picks the set by the tool
  the call runs in. A shell with no set of its own gets no prefix rule, never another shell's set.
- A prefix rule ends at a word: its prefix alone, or its prefix and whitespace.
- Each shell a check serves carries its own refused cases, at least one per construct that runs a
  command inside an argument, and one plain call that must still be allowed.
- The check refuses a character rather than parsing the command. On an allow path a misread is an
  allow, where in a refusing guard it only lets one call by.

The instance is held by `run_plant_shell` in `tools/runtime/act_binding.py`, which the `runtime selftest`
leg runs, and by the allowance cases of `tools/runtime/dispatch.test.sh`. The class has no machine gate:
no check can tell which shells an arbitrary guard is applied to.
