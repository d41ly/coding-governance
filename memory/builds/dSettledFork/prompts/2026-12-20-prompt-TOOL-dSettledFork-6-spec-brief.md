# Spec brief — TOOL-dSettledFork-6: a fixture run that parks a delegated decision reaches landing with no owner turn

**Serves:** research TOOL-dSettledFork-6
**Caused-by:** TOOL-dEarlyVerdict-12

The unit's `order` verb is 5. Its ask is TOOL-dEarlyVerdict-12 in `memory/builds/dEarlyVerdict/BACKLOG.md`; the build's brief is `memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md`.

## The brief

### Goal
One fixture carries a whole unattended run, from preflight to LANDED, through the three stops that held dEarlyVerdict, and no step of it is an owner's: no hand-off, no hold, no disposition record and no typed line.

### Items
- A fixture in the unattended kit that builds a throwaway repository with a local bare remote, the kits the run needs, and one small build. It runs the shipped verbs in order: preflight; a delegated decision parked with `--park --pick`; the position read, answering `act`; the unit built and closed; a red fix of a held leg with its record; a write and a commit at `item — none` or HELD through the scratch-guard hook, if the fixture can carry the card at a fair cost; VERIFYING; the close, landing the held leg OWED; the landing through the fixture's lander; `--landed`.
- It asserts the record's terminal phase LANDED, no `handoff`, `hold` or disposition record, one `pick —` line per picked row from `--landed`, and that a run on the BASE driver stops where dEarlyVerdict did.
- Reuse before building: read how `unattended.test.sh`, `runlog-writer.test.sh` and `cross-component.test.sh` build a closing and landing run, and take their helpers or the cheapest of their shapes. Prefer a script of its own that finishes in about a minute on node d and is no slow suite, so an agent may run it directly. Register it as a leg: on the bar if it is cheap enough for every push, else held with a ceiling of at most 300 seconds (PINNED, `DIRECT_CHECK_BOUND` in `tools/check-spec-tokens.py`). A leg row owes its tag, purpose, guard, ceiling, stage and the feature it tests, and the kit descriptor and docs-leg pages name it where their gates ask.
- Spawning processes is the cost on this node: say how many full driver runs the fixture makes and what each is for.

### Acceptance
- RED on the base, GREEN after: the fixture run against the BASE copy of the driver and position engine (`git show 21816741:<path>` into the throwaway repository) fails at the parked decision, and against the tree reaches LANDED. Both readings come from one command with a switch or an environment key naming the kit source.
- The fixture's wall time is measured on node d and recorded.

### Notes
- Prior records: TOOL-dUnstuckLanding-14 and the in-place landing it describes; `tools/unattended/fixture-records/`.
- consumes-from TOOL-dSettledFork-1, TOOL-dSettledFork-4 and, where the fixture pays or refuses a suite, TOOL-dSettledFork-5.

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
