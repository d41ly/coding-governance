---
name: commit-time-diff-blind-to-amend
description: a commit-time check reads only the index against HEAD, so a message-only `git commit --amend` of the commit that made the change stages nothing and the check passes what the push refuses
kind: class
universal: false
cause: logic
language: any
platform: any
from: 2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1#M4
---

# A commit-time diff is blind to an amend

## Symptom

A check moved from the push to the commit reads what the commit changes as `git diff --cached`
against HEAD. That is the commit's change on a fresh commit and nothing on a message-only
`git commit --amend -m <text>`: the amend replaces HEAD, but the index equals HEAD, so the check reads
an empty change and admits a commit whose content the push then refuses. Git hands neither
`pre-commit` nor `commit-msg` any signal that the commit is an amend; the environment of an amend is
the environment of a fresh commit, and `GIT_AUTHOR_DATE`, the one variable that differs, also holds
HEAD's date on a fresh commit made in the same second or under `-c` and `-C`. Nothing errors: the
early verdict is green, and the push reds.

## Where it bit

The closing diff review of dEarlyVerdict,
`memory/builds/dEarlyVerdict/reviews/2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md`,
finding M4, confirmed it in two commit-time checks the build added: the `Red-fix:` trailer grade of
`tools/memory-tree/routed_commits.py` read only the index's names, so amending a routed commit's
message to an unknown leg skipped it as unrouted; and the frozen-spec grade of
`tools/memory-tree/deviation_join.py` compared `HEAD:<p>` with `:<p>`, so a message-only amend of an
unrecorded frozen edit read `0 spec(s)`. The selector in `.githooks/pre-commit` read the staged names
alone, so the frozen-spec verb did not even start. `TOOL-dEarlyVerdict-10` closed all three.

## The fix

- Read HEAD's own change against its first parent beside the index's, every time: one
  `rev-list --parents -n 1 HEAD` and one `diff-tree`, `routed_commits.read_head_change`. A merge and
  an unborn HEAD contribute nothing, and a root commit's change is read against the empty tree.
- Where the check compares two texts, grade each path against both bases, HEAD for the index's change
  and the first parent for HEAD's, and refuse where either refuses: the check cannot tell which base
  the commit will have.
- A hook selector that starts the check by the staged names must also read HEAD's change, or the
  check never runs on the amend.
- Accept the cost of the union: a fresh commit over a HEAD that made the change is graded too. Name
  that in the check's help page, with its remedy.

## Its gate

Gated by the two message-only-amend arms and the hook selector's arm:

- the `rfamend` case of `tools/memory-tree/routed_commits.py --selftest`, a message-only amend of a
  routed commit graded by HEAD's own change;
- the `amend` and `amend-record` cases of `tools/memory-tree/deviation_join.py`'s staged arms, which
  the routed-commits self-test runs: refused against HEAD's first parent, admitted with the record;
- the `10 AC7` arm of `.githooks/pre-commit.test.sh`, where `git commit --amend -m again` with nothing
  staged must start the frozen-spec stand-in and, at exit 1, leave HEAD unmoved.

A new commit-time check owes the same arm: a message-only amend of the commit that made the change.

One check is a stated exception: since `TOOL-aLapsedWaiver-2` the `commit-msg` hook asks
`tools/memory-tree/routed_commits.py` of every commit, and that verb reads HEAD's own change for a red fix
that names no specced unit and for no other message. Three amends pass it, and the push refuses each:

- one of the message alone, which drops the unit id. Reading HEAD's change as well would refuse every records
  commit that names no unit and stands on a product commit;
- one that adds product code to the commit that holds the spec. Refusing on HEAD's change would refuse the first
  product commit after a spec commit, the normal case;
- one that grows a red fix past a limit, since the verb counts what the index adds to HEAD.

Block F12 of `tools/memory-tree/transition-audit.test.sh` holds the three, each passed by the hook and refused by
`--grade-commits`.

The same blindness can refuse too much. An amend of a merge reads as a commit with one parent, so its message was
refused for naming no unit, where no rule grades a merge. The verb now reads a message that keeps the subject of a merge
at HEAD as that amend, and a refusal under another subject names the two steps that do it. The `mergeamend` arm of
`tools/memory-tree/routed_commits.py --selftest` holds both. A new commit-time check that grades messages owes it too: an
amend of a merge, with a change staged that the check grades.

## Related

[[failed-stage-reads-as-nothing-staged]] — another early verdict that reads an empty staged set as
nothing to grade.
