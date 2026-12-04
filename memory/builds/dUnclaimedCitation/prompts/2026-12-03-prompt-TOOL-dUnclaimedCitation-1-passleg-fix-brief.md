**Serves:** research TOOL-dUnclaimedCitation-1
**Caused-by:** TOOL-dUnclaimedCitation-1

# Pass-leg fix brief — dUnclaimedCitation: TOOL-dUnclaimedCitation-1 rev-2 reds two pass legs at its build commit

## The prompt

> Go

— the owner, 2026-12-03, answering the READY question for this build.

## The brief

### Goal
The pass legs over the build commit `70cd73525` (base `fc19436e4`) read two legs red on this unit's spec:

- `writing practice (records and units)`, its pinned-facts check: four unpinned facts in the spec, at its
  lines 84 (`21 files`), 186 (`4 seconds`), 220 (`5 seconds`) and 295 (`17 seconds`). Each needs a pin on
  its own line: an id, a path:line, PINNED or DERIVED.
- `positional (the citation check alone)`: AC4's command greps the literal check-13 prefix of
  `corpus_ids.py --check` output, which the leg reads as a positional citation of the hygiene check and
  wants as the alias row's tag. Rewrite AC4's command so it counts the same lines without that literal,
  for example `python tools/memory-tree/corpus_ids.py --check | grep -c 'is claimed by'`, since check 13
  is the one check whose line carries those words.

Revise the spec to rev-3 with exactly those changes and a revision-log line naming this record. The status
header stays CLOSED: the code is built and committed, and this is a record correction of the spec, not a
design change.

### Items
1. Pin the four facts on their lines.
2. Rewrite AC4's command as above and keep its red-when and its pinned figure.

### Acceptance
- `python tools/playbook/writing_practice.py check pinned-facts` names no line of this spec.
- `python tools/playbook/positional.py check` names no line of this spec.
- The spec's own three gates read clean.

### Gates
writing practice (records and units) · positional (the citation check alone) · the spec writer's three gates.

### Non-goals
- No change to scope, design, any other acceptance criterion or the gates line.
- No edit of any record outside this spec.
