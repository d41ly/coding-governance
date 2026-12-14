# kit suites swept for literal counts of tree facts, each member disposed

**Serves:** research TOOL-dEarlyRed-3
**Made-by:** lease-dEarlyRed
**Caused-by:** TOOL-dEarlyRed-3

## What this is

The sweep the spec's S1 names, run at `feb399f483e8ab9d04274aa356839916d50aefe6`, the commit this
unit's pass started from. A suite that asserts a typed count of something the shipped tree holds reds
the day the tree grows by one. Predicate P finds the candidates; each hit's arm was read whole and
placed by the spec's classification rule.

## The population and the predicate

The population is `git ls-files '*.test.sh' '*selftest.py'`: 81 files at the commit above, DERIVED by the sweep, 72 suite
files and 9 selftest modules (DERIVED). P, verbatim from the spec's §4, is a line outside a `#` comment
line that matches

```text
['"*][^'"]{0,40}\b[0-9]+ (unit tag|role|leg|file|row|tag|kit|workflow|entry|entries|record|spec|key|unit|harness|page|carrier|stage)(s|\(s\))?\b
```

and does not carry `FLOOR`. Re-run it at the commit this record names:

```bash
git grep -nE $'[\'"*][^\'"]{0,40}\\b[0-9]+ (unit tag|role|leg|file|row|tag|kit|workflow|entry|entries|record|spec|key|unit|harness|page|carrier|stage)(s|\\(s\\))?\\b' \
  feb399f483e8ab9d04274aa356839916d50aefe6 -- '*.test.sh' '*selftest.py' \
  | grep -v FLOOR | grep -cvE '^[^:]+:[^:]+:[0-9]+:[[:space:]]*#'
```

It prints 222: 222 hits in 29 files (DERIVED). Of them 1 is a class member, the row below, and 221 are
non-members, placed per suite in the last table. At `0ce348c9`, the spec's base, the same command over
`'*.test.sh'` alone prints 160 hits in 21 suites, where the spec pinned 162 (deviation record
`2026-12-14-build-TOOL-dEarlyRed-3-deviation-15`). After this unit's commit the member's line no longer matches P, so the same command at that
commit prints 221, every one of them a non-member below.

## Members

| Suite | Line | Literal | Source | Disposition |
|---|---|---|---|---|
| tools/process-monitor/adopt-process-monitor.test.sh | 484 at the sweep commit, 486 after | `[ "$_n" = 2 ]`, `(2 entries)` | the kit's tracked hook fragments, `git ls-files -- "$KIT_REL/*.fragment.json"`, one wired entry each in `.claude/settings.json` | fixed |
| tools/roles/adopt-roles.test.sh | 1731 at `0ce348c9` (arm 31, `ac6b`) | `4 unit tag(s) resolved` | the roles catalogue the arm grades | fixed by TOOL-dEarlyRed-2 at `187a42c7`, listed and not edited here |

The `ac6b` row is no hit of P at the sweep commit: unit 2 derived it before this pass started, so it is
outside the 222 and listed because the spec's edge names it.

The member at `:484` counted `procmon-hook` lines in this repository's own `.claude/settings.json` and
typed 2, one per fragment the kit ships today (`procmon-hook.fragment.json` for PostToolUse,
`procmon-session.fragment.json` for SessionStart). A kit that ships a third fragment, and an adopter run
that wires it, made the arm red on a correct tree. The arm now counts the kit's tracked fragment files
with its own reader, `git ls-files`, never through the adopter it grades, and passes only when that
count is above zero and equals the wired entries.

## Sibling ownership

Sibling-owned, per the build README's rules: `skills/session-kickoff/`, `tools/drift-audit/` and
`tools/lexicon/` are never edited; `tools/hooks/scratch-guard.test.sh` and `.githooks/pre-commit.test.sh`
name never-edited files; `tools/memory-tree/check-memory-hygiene.test.sh` and
`tools/workflows/unattended-build.test.sh` are ceded to the spec-writer session (deviation record
`2026-12-14-build-TOOL-dEarlyRed-3-deviation-16`: the spec's rule omits the two ceded files). 37 of the 222 hits sit in those suites, and none
is a member, so no ask is filed: the build's `BACKLOG.md` gains no row from this sweep.

No hit is `undecided`: every arm's own text places its number.

## Non-members, per suite

Each hit counts a population the arm builds itself, or is no count assertion at all.

| Suite | Hits | Owner | Why no hit is a member |
|---|---:|---|---|
| .githooks/pre-push.runlog.test.sh | 1 | build | an arm label, `BYP the $1 kit resolves`; no count is asserted |
| .githooks/pre-push.test.sh | 4 | build | `reused N leg(s)`: the arm plants the verdict record's `reused` and `reused_cache` fields |
| skills/session-kickoff/manifest-check.test.sh | 1 | sibling | the arm writes the 101 files (DERIVED from the arm) into its own fixture repository |
| tools/branch-reconcile/selftest.py | 1 | build | fixture README text a seeded commit writes; no assertion |
| tools/chain-packet.test.sh | 1 | build | `0 files match`: the arm removes the instrument from its scratch tree first |
| tools/check-kit-placeholders.test.sh | 1 | build | `1 kit(s) graded`: the arm's scratch tree lays one demo kit |
| tools/check-spec-tokens.test.sh | 11 | build | each arm's scratch tree carries its own manifest, guards and specs |
| tools/codebase-map/selftest.py | 20 | build | input strings to the typed-count measure, synthetic scan dicts, and docstrings |
| tools/drift-audit/selftest.py | 1 | sibling | a fixture signal line the arm writes |
| tools/govkit/selftest.py | 25 | build | demo kit descriptors, fixture targets and docs fixtures the arms build; a docstring; an arm label |
| tools/hooks/scratch-guard.test.sh | 3 | sibling | run-state rows the arm writes, and arm labels |
| tools/lexicon/selftest.py | 1 | sibling | the two-row stamp fixture the arm builds |
| tools/memory-recall/selftest.py | 6 | build | fixture corpora and alias repositories the arms build, and return labels |
| tools/memory-tree/check-memory-hygiene.test.sh | 12 | sibling | fixtures the arms plant, directly or through a `--fixture --plant` door |
| tools/memory-tree/check-method-carriers.test.sh | 1 | build | the seed writes one carrier row |
| tools/memory-tree/merge-rows.test.sh | 3 | build | the `1` is the wanted exit code argument, not a count |
| tools/process-monitor/adopt-process-monitor.test.sh | 1 | build | the member above; no non-member |
| tools/process-monitor/selftest.py | 1 | build | a fixture record string the arm builds |
| tools/roles/adopt-roles.test.sh | 2 | build | `order-2 workflow` in an arm label, and a fixture roster line |
| tools/run-gates/run-gates.evidence.test.sh | 9 | build | manifests and evidence files the arms write: the 13-leg `sb.json`, the pass-budget lists, a one-leg node file |
| tools/run-gates/run-gates.test.sh | 33 | build | `N/N legs` over manifests each arm writes, three planted temp entries, and the `77` exit label |
| tools/run-gates/run-selftests.test.sh | 5 | build | evidence rows and modules the arm plants |
| tools/runlog/selftest.py | 8 | build | fixture indexes the arms build, and docstrings |
| tools/unattended/check-brief-recorded.test.sh | 8 | build | units of the arm's own fixture |
| tools/unattended/check-unattended.test.sh | 11 | build | fixture READMEs, rows and commits; check 41's `of 2` is the checker's own two-name loop over carriers the arm seeds, a literal of the code under test |
| tools/unattended/unattended.test.sh | 27 | build | fixture build READMEs and records, a three-unit fixture roster, and a stubbed gate line |
| tools/workflows/check-verifier-fanout.test.sh | 1 | build | the fixture lays one harness script |
| tools/workflows/tier2-review.test.sh | 5 | build | review inputs the arm passes: two spec names, fixture checklists |
| tools/workflows/unattended-build.test.sh | 19 | sibling | disposal JSON and fixture runs the arms build |

The hits column sums to 222, and the non-members to 221.

## What the close runs

The rewritten suite's leg is `process-monitor adopter selftest`, chunk `selftests`, kit-held. Its arm,
`test_wiring_is_idempotent`, is the `New arm:` the spec's §7 owes: seen red at the sweep commit by its
literal against a tree grown by one fragment, green at this unit's commit.

## What this sweep does not see

A count P misses: a bare number compared with no noun beside it (`= 13`), a noun outside P's list, or a
count spelled in words. A `--selftest` mode inside a module that is not a suite file, which the spec puts
out of scope. And a member whose source is the code under test's own literal, which grows only when that
code is edited in the same commit.
