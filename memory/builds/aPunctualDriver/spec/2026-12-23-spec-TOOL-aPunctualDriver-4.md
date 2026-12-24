# TOOL-aPunctualDriver-4 — a new policy key is graded for its reader before its build lands, and preflight lists the owner-only writes

**Status:** CLOSED · rev-4 · 2026-12-24 · node a · Tier-2 · base 2199c446a0 · streams tooling · order 4 · closes TOOL-aCountedHours-12

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-1-agent-ledger.md) | log | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-23-build-TOOL-aPunctualDriver-4-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-aPunctualDriver-4-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-aPunctualDriver-4-deviation-10.md](../build/2026-12-23-build-TOOL-aPunctualDriver-4-deviation-10.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-4-deviation-7.md](../build/2026-12-23-build-TOOL-aPunctualDriver-4-deviation-7.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-4-deviation-8.md](../build/2026-12-23-build-TOOL-aPunctualDriver-4-deviation-8.md) | deviation | — |
| [2026-12-23-build-TOOL-aPunctualDriver-4-research-owner-only-keys.md](../build/2026-12-23-build-TOOL-aPunctualDriver-4-research-owner-only-keys.md) | research | TOOL-aPunctualDriver-5 |
| [2026-12-23-build-TOOL-aPunctualDriver-4-widen-4.md](../build/2026-12-23-build-TOOL-aPunctualDriver-4-widen-4.md) | widen | — |
| [2026-12-23-build-TOOL-aPunctualDriver-4-widen-8.md](../build/2026-12-23-build-TOOL-aPunctualDriver-4-widen-8.md) | widen | — |
| [2026-12-24-build-TOOL-aPunctualDriver-4-deviation-11.md](../build/2026-12-24-build-TOOL-aPunctualDriver-4-deviation-11.md) | deviation | — |
| [2026-12-24-build-TOOL-aPunctualDriver-4-deviation-12.md](../build/2026-12-24-build-TOOL-aPunctualDriver-4-deviation-12.md) | deviation | — |
| [2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-2.md](../build/2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-2.md) | red-fix | — |
| [2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-3.md](../build/2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-3.md) | red-fix | — |
| [2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-4.md](../build/2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-4.md) | red-fix | — |
| [2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-5.md](../build/2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-5.md) | red-fix | — |
| [2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-6.md](../build/2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-6.md) | red-fix | — |
| [2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-7.md](../build/2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-7.md) | red-fix | — |
| [2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-8.md](../build/2026-12-24-build-TOOL-aPunctualDriver-4-red-fix-8.md) | red-fix | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-brief.md) | research | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-1-fold.md) | research | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-5 |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-2-researcher.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-2-researcher.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-6-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-6-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-7-builder.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-7-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-8-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-8-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-9-builder.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-9-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-fix-brief.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-fix-brief.md) | research | — |
| [2026-12-23-prompt-TOOL-aPunctualDriver-4-question.md](../prompts/2026-12-23-prompt-TOOL-aPunctualDriver-4-question.md) | research | TOOL-aPunctualDriver-5 |
| [2026-12-24-prompt-TOOL-aPunctualDriver-4-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aPunctualDriver-4-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aPunctualDriver-4-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aPunctualDriver-4-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aPunctualDriver-4-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aPunctualDriver-4-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aPunctualDriver-4-4-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aPunctualDriver-4-4-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aPunctualDriver-4-fold-2.md](../prompts/2026-12-24-prompt-TOOL-aPunctualDriver-4-fold-2.md) | research | — |
| [2026-12-24-prompt-TOOL-aPunctualDriver-4-fold.md](../prompts/2026-12-24-prompt-TOOL-aPunctualDriver-4-fold.md) | research | — |
| [2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-aPunctualDriver-1-diff-review-round1.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |
| [2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md](../reviews/2026-12-24-review-TOOL-aPunctualDriver-1-diff-review-round2.md) | diff-review | TOOL-aPunctualDriver-1 TOOL-aPunctualDriver-2 TOOL-aPunctualDriver-3 TOOL-aPunctualDriver-5 TOOL-aPunctualDriver-6 |

<!-- /gen:spec-records -->

## 1. Goal

A key added to the policy catalogue with no reader turns the bar red only after its build has landed. This unit grades the key at
the bar that runs before the build lands. It does not yet grade it at the pass that adds it, and TOOL-aPunctualDriver-8 carries that.
It also makes `--preflight` list the units whose specs need a write only the owner may make.

## 2. Scope (IN)

- **S1** — `check_reader_coverage` also grades each key the branch adds over its compare base, landed or not. A finding on such a
  key names the three ways out. Observed by AC1 and AC2.
- **S2** — An added key that another live unit of the owner build will read is announced and is no finding. The spec that adds the
  key never disposes it. Observed by AC1.
- **S3** — `policy check` becomes a fast leg. Observed by AC3. Not met: it is no fast leg yet, and TOOL-aPunctualDriver-8 carries it.
- **S4** — `--preflight` lists each live unit whose spec declares `.governance/policy.toml`, with the keys its Scope names, in one
  call over all specs. Observed by AC4. Where the build has no live unit it lists the `DEFERRED` ones the same way. AC4 stages no such
  build, and the acceptance ledger records that case.
- **S5** — No other output changes: a landed key's grading, `--plan` and its `start:` line stay. Observed by AC5.
- **S6** — The policy kit's README, `help/policy.md` and the verbs guide say it. Observed by AC6.

## 3. Non-goals (OUT)

- Any write of an owner-only value. `guard.py`, `policy_edit.py` and everything under `.governance/` stay as they are.
- A line in `--plan`. See F2.
- A new header field, or a gate over what a spec says about the policy file.
- A new refusal in `tools/unattended/unattended.sh`. The list prints and refuses nothing.
- Settling a run while a value is owed. That is `TOOL-aPunctualDriver-5`.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| A key is graded only where its owner build has landed | `tools/policy/check_policy.py#check_reader_coverage` |
| A key whose every carrying spec is `DEFERRED` is disposed, and any other carrier leaves the finding | `tools/policy/check_policy.py#check_reader_coverage` |
| Carriers are the owner build's tracked specs with a `**Carries:** node:policy-key.<key>` line | `tools/policy/check_policy.py#read_key_carriers` |
| The compare base is the merge-base with the remote default branch, else that branch's tip | `tools/policy/policy.py#resolve_compare_base` |
| The words a spec declares under Files touched | `tools/memory-tree/design_lib.py#read_spec_writes` |
| The same words for many specs, in one python call | `tools/unattended/unattended.sh#read_start_writes` |
| A leg with no row in `ceiling-evidence.txt` is `unevidenced` and never a fast leg | `tools/run-gates/pass_legs.py#read_ceilings` |
| The kit ships `catalogue.toml` and the `policy check` leg to every adopter | `tools/policy/kit.toml` |

### The added keys

`read_added_keys(repo, kit)` returns the added rows, the base and the reason. A key is added where all of these hold:

1. `resolve_compare_base(repo)` answers a base, and the catalogue at the kit's own path exists there.
2. The working catalogue holds the key and the base's does not.
3. The `owner` build has at least one tracked spec in this repository.

Point 3 is for adopters. A kit update brings new keys whose owners are gov builds, and their readers may sit in kits the adopter does
not have. Without the point such an update would be red. A key whose owner name is misspelled is therefore not graded either.

The graded set becomes the landed keys and the added ones. Every run prints one more line after the summary:
`reader coverage: <n> key(s) added since <base8>`, or `reader coverage: no added key was graded: <why>`. A catalogue at the base
that does not parse takes the second form.

### What disposes an added key

A key is asked in this order, and the first answer stands:

| Case | Answer |
|---|---|
| The scan reads it, or `unscanned-readers.txt` declares it | as today |
| Every carrier is `DEFERRED` | disposed, as today |
| The owner has not landed, and `derive_live_readers` names a carrier | announced: `<key> (owner <o>, added since <base8>) has no reader yet, and a live unit carries it: <paths>` |
| Anything else | a finding |

`derive_live_readers(repo, held, kit)` keeps a carrier where its token is `OPEN`, `SPECCED`, `INPROGRESS` or `BLOCKED`, and its Files
touched declares paths but not the catalogue, nor a directory above it. A pass that adds a key must declare the catalogue. So its own
spec never counts, and neither does a spec that declares no path.

A closed spec that carries the key beside a `DEFERRED` one stays a finding. That is what the landed grade answers today, so the bar
before the merge now says what the bar after it would say. The announcement ends when the reader's unit closes or is deferred.

The finding reads:

```text
reader coverage: <key> (owner <o>, added since <base8>) has no reader: ship its reader in this unit, or leave the row out and file an ask, or let a DEFERRED unit alone carry the key
```

A landed key keeps its text, `<key> (owner <o>, landed at <sha8>) has no reader`, whether or not the branch added it.

### The fast leg

`policy check` is no fast leg yet. It runs at the bar and at no unit's pass, so S3 and AC3 are not met, and TOOL-aPunctualDriver-8
carries them.

`pass_leg` is derived and never typed. The leg has 10 recorded reds (PINNED 2026-12-23) and lacked only its cost row. The pass
commit holds neither that row nor the field, because the scratch guard refuses the leg's command to a builder. The main session times
the command alone over that commit, records it with `GOV_NODE=a python tools/run-gates/derive-ceilings.py --write --observed 'policy check=<seconds>' --how '<how>'`,
runs `python tools/run-gates/pass_legs.py --apply`, and stamps the kickoff manifest again.

The cost row holds 171.0 s (PINNED 2026-12-24), the slowest of the 25 completed runs (PINNED 2026-12-24). The fastest took
46.8 s (PINNED 2026-12-24), and the row first held that one because it fitted the limit. The file holds the recorded maximum.
The pass-leg rule answers `over-cap` for the row, because it is above `PASS_LEG_CAP_SECONDS` in `tools/run-gates/pass_legs.py`.

The main session also raises the leg's `ceiling` to 342 s (PINNED 2026-12-24), in `tools/gate-legs.json` and `tools/policy/kit.toml`.
A leg with a cost row needs a ceiling that clears its worst reading by the margin in `tools/run-gates/ceiling-margin.txt`: its floor
in seconds, or its fraction of that reading where that is more. Under a ceiling of 180 s (PINNED 2026-12-24)
`derive-ceilings.py --check` refuses the row.

The 28 fast legs, without this one, sum to 551.3 s of a 600 s budget (PINNED 2026-12-24). At 13, 33 and 48 s the rule would select the
leg and drop none. At 60 s it would select the leg and drop `hook destinations` (PINNED 2026-12-23). A reading above 48.7 s is recorded
as a deviation, and the row's is.

### The list at preflight

`print_owner_writes <slug>` runs in `verb_preflight`, right before the `preflight OK` line, after every write.

1. It takes the build's tracked specs that are not `CLOSED`, `WONTDO` or `DEFERRED`, by `load_spec_facts`. Where the build has none,
   it takes the `DEFERRED` ones, because a spec run leaves every unit so for the build run after it. A `DEFERRED` spec beside a live
   one is left out.
2. It hands them all to one `read_start_writes` call, and keeps those whose words hold `.governance/policy.toml`.
3. One awk over the kept specs reads the backticked words of the Scope section that are shaped as a key: lower-case segments joined
   by dots, a segment free to be `*` or `<name>`, and the last one no file suffix.

```text
unattended: preflight — owner-only write: <unit> declares .governance/policy.toml and names <key> <key>
unattended: preflight — owner-only writes: the owner commits that file from a terminal, unless policy-file.guard as landed opens it to a run
unattended: preflight — owner-only writes: none of <n> live spec(s) declares .governance/policy.toml
unattended: preflight — owner-only writes: none of <n> DEFERRED spec(s), none being live, declares .governance/policy.toml
unattended: preflight — owner-only writes: unreadable: <why>
```

The second line follows the first kind. The count line has two forms, and the one that says `DEFERRED` is printed where no spec is live
and the `DEFERRED` ones were read. A unit that names no key prints `names no key`. No form moves the exit code.

A probe read the 91 specs of dLinkedLibrary at `1f80ac2362`, all of them `DEFERRED`, in 1.1 s (PINNED 2026-12-23). It listed
unit 52 alone, with both keys of the case and three more words shaped as a key.

It does not see a unit with no spec yet, a spec that leaves the file undeclared or declares only a directory above it, or a key named
outside the Scope section. It may name a dotted word that is no key. S1 catches what the list misses.

### Why this holds the line

S1 only adds findings and one announcement. The announcement covers no landed key, so the bar on main reads as today. S4 prints. No
part writes a policy file, reads a red as green or changes who may commit.

### Inventory

| Name | Kind | Cell | Lexicon answer |
|---|---|---|---|
| `read_added_keys` | function in `tools/policy/check_policy.py` | `py.function` | OK |
| `derive_live_readers` | function in `tools/policy/check_policy.py` | `py.function` | OK |
| `print_owner_writes` | function in `tools/unattended/unattended.sh` | `sh.function` | OK |
| `reader-coverage-added` | fixture case of `check_policy.py` | none declared | not graded |

### Files touched (estimate)

- `tools/policy/check_policy.py`
- `tools/policy/kit.toml`
- `tools/policy/README.md`
- `help/policy.md`
- `tools/run-gates/ceiling-evidence.txt`
- `tools/gate-legs.json`
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `memory/guides/SESSION-KICKOFF.md`
- `memory/project/shell-role.txt`
- `memory/project/code-purpose-pending.txt`
- `memory/map/generated/symbols.json`

The kickoff manifest watches `tools/gate-legs.json`, so its `last-audit` is stamped again. The verbs guide is rendered from its template.

### Alternatives rejected

- **Grade in the commit hook.** It catches nothing more and costs each commit, and `.githooks/` is a sibling session's.
- **Name the adding unit from the commit subject.** An uncommitted key has no subject, and a merge has another.
- **Let any live carrier dispose the key.** The pass's own spec is live while it is built, so it would pass itself.

## 5. Production-readiness checklist

- security — No new write path. The guard over the policy file is untouched, and AC5 observes it.
- perf / scale — One git read and one listing more per run of the leg. Specs are read only for an unread key. Preflight gains one
  python call.
- error / empty / loading states — No base, an absent catalogue at the base and an unreadable spec each print a line with the reason.
- observability — Each run prints how many keys it saw added.
- risks — A branch that already holds an added key with no reader turns red at its next bar. The finding names the ways out.
- testing — One fixture case with a repository per sub-case, a replay of the real commit, and new driver arms.
- migration — N/A: no stored shape changes, and a revert of the commit restores the old grade.
- user docs — `help/policy.md` and the verbs guide.

## 6. Acceptance criteria

Every probe runs in a scratch repository under `%TEMP%` with a short path.

- **AC1** — When `python tools/policy/check_policy.py --fixture reader-coverage-added` runs, each sub-case below prints the answer
  beside it. Each has a catalogue pushed to the remote's main and a key added on a branch.
  Red when: the added keys are not graded, or any one rule of the table is dropped.

| Sub-case | Answer |
|---|---|
| The key has no reader and no carrier | red, and the text holds all three ways out |
| Tracked code reads the key | green |
| A live spec carries it and declares the catalogue | red |
| A live spec carries it and declares other paths | green, with the announcement |
| A live spec carries it and declares no path | red |
| The one carrier is `DEFERRED` | green, with today's disposition line |
| A `CLOSED` spec and a `DEFERRED` one carry it | red |
| The owner build has no spec here | green, and 0 keys are graded |
| The key is on main already and its owner has not landed | green, and 0 keys are graded |

- **AC2** — When `check_reader_coverage` of this unit runs over a scratch clone at `7ff956656d`, with the remote's main at
  `1f80ac2362`, it finds exactly `memory.library-views` and `gotchas.fields`. At the parent commit it finds neither.
  Red when: the unit that added the two keys still learns nothing.
  cost: about a minute for each run on a loaded machine.
- **AC3** — When `python tools/run-gates/pass_legs.py --report` runs, the row of `policy check` reads `selected`. `--check` and
  `--budget` of the same tool exit 0.
  Red when: the cost row is missing, or the field was typed by hand.
  Not met: the row reads `over-cap`, so `policy check` is no fast leg yet. `--check` and `--budget` exit 0. TOOL-aPunctualDriver-8
  carries the criterion.
- **AC4** — When `unattended.sh --preflight` runs over a fixture build with three specs, one that declares the policy file and names two
  keys, one that declares it and is `DEFERRED`, and one that does not, it names the first unit alone, with both keys, and ends with
  `preflight OK`. With the first spec's declaration removed it prints the `none of 2 live spec(s)` line.
  Red when: the list reads one spec per call and misses one, a parked unit is listed, or the list moves the exit code.
- **AC5** — When `unattended.sh --plan <slug>` and `--plan <slug> --paths` run before and after over the same fixture, the outputs are
  equal. `git diff --name-only 2199c446a0 -- tools/policy/guard.py tools/policy/guarded-paths.txt tools/loop/policy_edit.py .governance/`
  prints nothing over this unit's commit.
  Red when: a reader of `--plan` meets a new line, or the guard changed.
- **AC6** — When `grep -c "added since"` runs over `tools/policy/README.md` and `help/policy.md`, and `grep -c "owner-only write"` over
  `tools/unattended/VERBS.template.md` and `memory/guides/UNATTENDED-VERBS.md`, each prints at least 1. `help/policy.md` names the ways out.
  Red when: a page still says that only a landed build's key is graded.

## 7. Gates

The bar runs once, at the close. No pass runs a suite.

`memory hygiene` · `lexicon naming predicates` · `policy check` · `policy fixtures` · `docs` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `scratch-guard self-test` · `tier2-review self-test`

New arm: tools/policy/check_policy.py · covers AC1 · the `reader-coverage-added` case, each rule of its table dropped in turn · none
New arm: tools/unattended/unattended.test.sh · covers AC4 AC5 · the three-spec fixture, with the list's status filter and its one call cut in turn · FLOOR_ASSERTIONS up by the added assertions

## 8. Open questions

- **F1 — which carrier disposes an added key?** (a) A live spec that declares paths and not the catalogue. (b) A `DEFERRED` one alone.
  (c) Any live spec.
  RESOLVED (agent, 2026-12-23, delegated): (a). The brief wants another live unit's key announced, and the pass's own spec kept out. The
  catalogue among the declared paths is what marks the pass that adds a key.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — does `--plan` print the owner-only list too?** (a) No. (b) Under `--paths`.
  RESOLVED (agent, 2026-12-23, delegated): (a). A run reads `--plan --paths` before every dispatch, and each read would pay one more python
  call for a list that preflight has printed. S1 tells the build at its bar.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from `2026-12-23-build-TOOL-aPunctualDriver-4-research-owner-only-keys`.
- rev-2 · 2026-12-23 · §2 S4, §4 The fast leg, The list at preflight · folds three deviation records, with no design change of its own:
  `2026-12-23-build-TOOL-aPunctualDriver-4-deviation-7` (with no live spec the list reads the `DEFERRED` ones),
  `2026-12-23-build-TOOL-aPunctualDriver-4-deviation-8` (the main session writes the cost row and the field),
  `2026-12-23-build-TOOL-aPunctualDriver-4-deviation-10` (the second form of the count line).
  The first one also made S4 false, since S4 named live units alone, and S4 is corrected.
- rev-3 · 2026-12-24 · §4 The fast leg, Files touched · folds one deviation record, with no design change of its own:
  `2026-12-24-build-TOOL-aPunctualDriver-4-deviation-11` (the main session also raises the ceiling of the leg).
  The record makes no sentence elsewhere in the spec false.
- rev-4 · 2026-12-24 · §2 S3, §4 The fast leg, §6 AC3 · folds one deviation record, with no design change of its own:
  `2026-12-24-build-TOOL-aPunctualDriver-4-deviation-12` (the cost row holds the slowest run, so `policy check` is no fast leg).
  The record cites AC3 under section 7, and it stands in section 6. The record also made false the sentences that put the grade at a
  unit's pass, and they now name the bar: the title, §1, §4 What disposes an added key, the risks line of §5 and the reason of F2 in §8.
  The pick of F2 stands.

## 10. Reuse audit

No reuse scout record names this unit, and no existing seam fits the grade of a key before its build lands: `check_reader_coverage`
filters by landed owner. So that function is the seam extended, with `read_key_carriers`, `resolve_compare_base` and `read_blob_at` as they
stand. The list reuses `read_start_writes`, `load_spec_facts` and `drop_working_specs`. The fixture reuses
`build_reader_coverage_repo` and `read_import_state`.

`gotchas.py --for-paths` over the touched files selects `two-answers-to-one-question`, answered by one grading function for landed and added
keys. It selects `fixture-passes-by-finding-nothing`, answered by the count each sub-case checks. It selects
`a-merge-of-the-default-branch-read-as-additions`, answered by the merge-base, which a merge of main moves.

Recall terms used: reader coverage catalogue key owner-only policy.toml unscanned-readers DEFERRED carrier settle handoff landed-derived attended work-landed
