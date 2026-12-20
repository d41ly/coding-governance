# Spec brief — TOOL-dSettledFork-4: the close lands a held leg a red fix names as OWED, named in the record

**Serves:** research TOOL-dSettledFork-4
**Caused-by:** TOOL-dEarlyVerdict-12

The unit's `order` verb is 3. Its ask is TOOL-dEarlyVerdict-12 in `memory/builds/dEarlyVerdict/BACKLOG.md`; the build's brief is `memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md`.

## The brief

### Goal
A red fix that names a held leg no longer sends the run to a hand-off. Where that leg has no green at or after the fix, the close says so, records it by name as the run's own pick, and lands.

### Items
- `tools/unattended/unattended.sh#check_red_fixes_seen`: where `build_records.py seen red-fix` answers 1 and every unseen line reads `OWED · held`, the item is met. It prints each such leg as OWED. Any `RED` line, any `OWED · bar` line and any reading that could not be made block exactly as today.
- The record: one `decision` row per held OWED leg, its item naming the leg and the red-fix record, its reason saying no run was allowed or made, ending ` · pick land with the leg OWED`, through `park()` and the tail of TOOL-dSettledFork-1. Re-running the close writes no second row (`check_row_recorded`). Write it where the close already writes the record, not from a report-only caller: `print_red_fixes_seen` at VERIFYING stays report only. A leg paid later, before the landing, must not leave a record claiming it OWED at the landing: say how.
- Messages: at VERIFYING the report says a held OWED leg can be paid by its own granted run (TOOL-dSettledFork-5) or the close lands it OWED; no message tells the run to hand off.
- The three callers of `check_red_fixes_seen` at the MET returns of the gates-green arm, and the header comment `TOOL-dLinkedLibrary-114 S3`, agree.
- Docs: `help/red-fix-lane.md` is TOOL-dSettledFork-3's file and has landed by now, so this unit may add its passage; the definition-of-done row of the protocol that describes `gates-green`, where it speaks of red fixes; `help/slow-suites.md` where it says the close needs the owner's line; the protocol's or the verbs guide's account of the flagged bar.
- A typed owner refusal still binds: landing OWED runs nothing, so it never overrides one.

### Acceptance
- RED on the base, GREEN after: a direct check builds a scratch repository with a red-fix record naming a held leg and no ledger row, sources the driver the way its suite does, and calls the check: the base returns 1 with the hand-off text, the unit returns 0 naming the leg OWED and the record holds one picked row after two runs. A RED ledger row and an OWED bar leg return 1 on both.
- The arms join `tools/unattended/unattended.test.sh`, a slow suite, named OWED.

### Notes
- Seen at BASE: the verb's line grammar is `<say> · <record id> · <leg> · <state> · held|bar · <why>` in `tools/memory-tree/build_records.py#check_red_fix_seen`.
- Prior records: TOOL-dLinkedLibrary-112, TOOL-dLinkedLibrary-114, TOOL-dUnstuckLanding-3.
- consumes-from TOOL-dSettledFork-1.

## Shared design, one answer for the whole build

Every unit of this build reads these the same way. A sibling spec that needs one cites the unit that owns it.

- **The decision row's tail**, owned by TOOL-dSettledFork-1. A `decision` row of the run-state file's parked region ends in one of two tails, appended to the line-final reason: ` · pick <text>`, the run's own resolution, or ` · withheld <class>`, the reason the run may not resolve it. A row with neither is a legacy row, written before this build.
- **The withheld classes**, a closed set, owned by TOOL-dSettledFork-1 and stated in prose by TOOL-dSettledFork-2: `owner-refusal` (the owner typed a refusal that binds), `safety` (the act would weaken a check, hook or gate that grades this run, bypass one, or widen a security surface), `permission` (an access, credential or approval only the owner can give), `spending` (money or a paid resource), `others-work` (deleting or overwriting work this run did not make). A sixth, `policy`, is written by the driver alone, where the owner's own key `run.on-owner-question` or `flow.on-exhausted` says the owner decides.
- **Everything else is the run's.** Under a mandate the run picks the most beneficial resolution, records it with its reason, and goes on. It never asks.
- **A picked row settles itself.** It stops nothing. A disposition record of its tag holding a word other than `answered` re-opens it, which is how an owner overrules a pick.
- **An open row**, withheld or legacy and not yet answered, waits for the owner and stops only the unit it names; it never stops the rest of the build.

## Rules for the spec

- Follow `memory/TEMPLATE-SPEC.md`. The H1 is `# <unit id> — <title>` with an em dash. The status line reads `**Status:** OPEN · rev-1 · 2026-12-20 · node d · Tier-2 · base 21816741 · streams tooling · order <N>`.
- Read the code at BASE before designing; name each seam by `path#symbol`. The design facts in this brief are leads: verify each, and where the code says otherwise, the code wins and the spec says so in its section on forks.
- Settle every fork in the spec yourself, by the most feature-rich option the core admits, with the fork record the template asks for. Leave none open.
- Every figure in the spec carries a `PINNED`, `DERIVED` or record id on its own line, red-when clauses included. Cite by tag or symbol, never by ordinal position.
- Each acceptance criterion names a direct command a builder can run in under about a minute, never the merge bar, a `GATE_*=` prefix, a `*.test.sh` suite or a `--selftest` run. At least one criterion is an arm RED on the base and GREEN after, and it names how both readings are made. Where the arm's home is a slow suite, the arm is added there on a `New arm:` line and observed by a direct check of its own, and the suite is named OWED.
- Files touched lists every file the pass writes: the code, the arms, the docs, the kit version file where a shipped kit changes, the rendered copies their renderer writes, and the render command.
- A rendered copy (`memory/guides/UNATTENDED-*.md`, `memory/guides/BUILD-METHOD.md`, `.claude/skills/unattended/SKILL.md`) is never edited by hand: the template is edited and the kit's adopter renders it.
- Never edited by any unit: `tools/roles/`, `tools/playbook/`, `tools/gate-lint/sh_hygiene.py`, `tools/run-gates/run-gates.sh`, `tools/push-main.sh`, `.githooks/pre-push`, the `check_suite_grant` block.
- Shipped files name no adopter and hard-code no kit path under the tool root; the install-prefix check reds both.
- `memory/HYGIENE.md` governs records; a retired name owes a `**Readers:**` clause.
- Before returning run `python tools/playbook/writing_practice.py check pinned-facts`, `python tools/playbook/positional.py check` and `python tools/check-spec-tokens.py` over the spec, and fix every line of yours they name.
