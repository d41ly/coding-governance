# Brief — dFullSatchel: every fixture that copies the policy kit copies the modules its reader imports

**Serves:** research TOOL-dFullSatchel-1 TOOL-dFullSatchel-2
**Caused-by:** TOOL-dKeptSession-11

## The prompt

> Find every hand-typed list of policy-kit files that omits `presets.py` or `presets.toml`, and make each one complete.
>
> Known places to check: `tools/roles/adopt-roles.test.sh` (the copy loop near line 461), `tools/loop/review_bounds.py` (`POLICY_FILES`, near line 75), `tools/roles/spawn-guard.test.sh` (near line 517) and `tools/unattended/check-pass-order.test.sh` (near line 952). Confirm each really fails or misreads before changing it: some code paths may never import `presets`. Grep the rest of `tools/` and `.githooks/` for the same pattern.
>
> Open the work with `/session-kickoff`, file the ask, and follow the repository's charter: a spec from `gov-spec-writer`, then a build by `gov-builder`. Prefer copying by pattern (`*.py`, `*.toml`), as dSteadyBar did in `.githooks/pre-push.test.sh`, to typing a longer list. Weigh whether a check should refuse a typed list that misses an imported module, and run that check over the real tree first. The kits ship separately, so a shared library file is not available to all of them.
>
> Done means: each affected fixture passes with a break seen failing first, and the merge bar is green apart from reds that main already has. Do not run the slow held suites without the owner's typed `slow suites:`. Do not merge or push without the owner's explicit ask.

## The brief

### Goal
Every fixture that copies the policy kit beside a committed policy file carries each module `policy.py` imports, and a check refuses the next typed list that leaves one behind.

### Items
1. The copies in `tools/loop/review_bounds.py`, `tools/roles/adopt-roles.test.sh`, `tools/roles/spawn-guard.test.sh`, `tools/unattended/check-pass-order.test.sh`, `tools/unattended/check-unattended.test.sh` and `tools/unattended/unattended.test.sh` are taken by pattern.
2. An arm of `tools/policy/check_policy.py` reds a tracked statement that names `policy.py` and some, not all, of the kit modules it imports.

### Acceptance
Item 1: each copied kit answers a read of its fixture's committed policy file, and the same read refuses, naming `presets.py`, over the list as it stood; the `adopt-roles` copy holds both modules. `python tools/loop/review_bounds.py --fixture` misses no plant. Item 2: a planted short list reds the arm naming its file and line, the plant removed is green, and the arm is green over this tree once dSteadyBar has landed.

### Gates
policy check, loop review bounds fixtures, memory hygiene, spec tokens, writing practice, lexicon, shell hygiene; the full bar at the push. The held suites `spawn-guard self-test`, `roles adopter self-test` and the unattended suites only on the owner's typed `slow suites:`.

### Non-goals
The run-gates, pre-push and line-length copies, which dSteadyBar mended on its own branch; every other red of those held suites, which dRedeemedHarness and dMendedShelf carry; a shared library file for the copy; a change to how `policy.py` reads a missing module; landing on main.

### Limitations
- The copy in arm 6 of `tools/roles/adopt-roles.test.sh` is short and does not fail today: its fixture commits no policy file, so its read takes the catalogue's default and imports neither module. It is completed all the same, since item 2's check reads the list and not the fixture.
- No suite runs whole without the owner's typed `slow suites:`; a unit verifies by a hermetic probe built from the suite's own setup lines. Units run no gate.
- The kits ship separately, so no kit's fixture may lean on another kit's library.
- Two copies name `policy.py` and `catalogue.toml` alone and commit no policy file, `build_layout` in `tools/workflows/unattended-build.test.sh` and `seed_pv_policy` in `tools/govkit/selftest.py`. Their reads answer the catalogue's default without importing either module, observed 2026-12-24, so they stay as they are.
- Item 2 builds only after dSteadyBar is on origin/main and merged here, since its predicate reds that build's files until then.
- A unit that grows a shell file widens its `shell-role` row in the same commit, through `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`. It adds no spawn idiom.
- Every unit's Files touched also holds its acceptance ledger under the build's `build/` folder and the index generator's renders.

### Reuse
`.githooks/pre-push.test.sh` and `tools/check-line-length.test.sh` as dSteadyBar leaves them take the kit's files by pattern. `arm_single_reader` and `derive_code_files` in `tools/policy/check_policy.py` already scan the tracked code outside the kit, and `READER_FILES` there names the reader's modules. The recall query named TOOL-dSteadyHold-9 and KICK-dKeptSession-49, which closed the same gap inside the policy kit's own fixtures.

## Drawn from the session

> the copies of the review bounds, spawn-guard, pass-order, check-unattended and unattended suites, probed 2026-12-24 as a scratch repository with that suite's own policy file, exit 2 naming `presets.py` as listed and exit 0 with the one file added; `adopt-roles.test.sh`'s copy, with no policy file, exits 0 either way
— agent, this session, 2026-12-24

> the candidate predicate, a statement naming `policy.py` and `budgets.py` without `presets.py`, hits every short copy at 45493d9c and no line that is not a copy; the looser form, any second kit file, also hits a probe in `tools/push-main.test.sh` and a stub in `tools/runtime/supervise.py`
— agent, this session, 2026-12-24

## Owner confirmation

Asked: none in this session; the work was handed over by the session that started it, with the spec and the build ordered in the prompt.
Answer: the prompt's own order, "a spec from `gov-spec-writer`, then a build by `gov-builder`", relayed 2026-12-24. No spec audit was declared.
