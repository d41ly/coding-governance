# Spec brief — TOOL-dSettledFork-5: a granted suite run pays its held leg, and a typed refusal of slow suites binds every grant

**Serves:** research TOOL-dSettledFork-5
**Caused-by:** TOOL-dEarlyVerdict-12

The unit's `order` verb is 4. Its ask is TOOL-dEarlyVerdict-12 in `memory/builds/dEarlyVerdict/BACKLOG.md`; the build's brief is `memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md`.

## The brief

### Goal
A held leg that a red fix names is paid by one run of its own suite under the run's own grant. An owner who types a refusal of slow suites stops every grant a hook would write, until the owner types the opt-in again.

### Items
- A driver verb that pays one leg at VERIFYING or LANDING: `unattended.sh --pay-leg <slug> --leg "<leg name>"` (settle the name through the lexicon). It refuses a leg that is not held, a leg no red-fix record of the run's range names, another phase, and a tracked tree that is not clean, since the run would then measure something HEAD does not hold. It resolves the leg's argv from the gate manifest as the runner does, runs it bounded by the leg's ceiling under the process ledger the driver already keeps for long commands, and on completion writes the leg's row in the worktree's `gate-ledger.tsv`.
- The ledger row: the runner's nine tab-separated fields, read from its writer in `tools/run-gates/run-gates.sh`, with the status `ok` or `fail`, HEAD as it stood when the run started, and the reuse key blank so no bar reuses it as a proven green. Replace the leg's old row and keep every other row, by a rename. `run-gates.sh` is not edited, so the second writer owes a parity arm: the row reads back through `tools/memory-tree/build_records.py#read_ledger_row` and `tools/hooks/scratch-guard.js#readOpenReds`, and its field count equals what the runner writes. A refused start, exit 77, writes no row and says the leg stays OWED.
- The grant: `tools/unattended/gate-guard.js` already grants one touched kit's suite when the agent's command runs it directly. Extend the same arm to the verb: it reads `--leg`, resolves the suite word from the manifest, and grants on exactly the conditions `writeTouchedSuiteGrants` holds today. Where a suite fails a condition, such as a shared file name, no grant is written and the leg lands OWED.
- The owner's refusal: the `UserPromptSubmit` branch of `tools/hooks/scratch-guard.js` (`extractSuiteGrant`, `writeSuiteGrant`) also reads a typed refusal. Match the plain words an owner uses, `no slow suites`, `without slow suites`, `do not run slow suites`, `don't run any slow suites`, in any case, on a line that is no quotation (`>`); matching too much only withholds a grant. It voids the session's earlier grant lines and records the refusal for the session and for the branch checked out in its worktree, so a resumed run in a new session stays bound. A later `slow suites: <names>` line lifts it. A prompt holding both reads by its last line.
- `gate-guard.js` writes no grant while a refusal stands for the session or the run's branch, and says so in one stderr line. The `check_suite_grant` block in the suites is not changed: with the grant lines voided it refuses by itself.
- Agents still cannot write under `suite-grants/`.
- Docs: `help/slow-suites.md` (the refusal's words, what it voids, how to lift it, the paying verb), `tools/hooks/README.md`, `tools/unattended/README.md`, `tools/unattended/VERBS.template.md` with its verb table and the driver's `VERB_REQUIRES`, and the message at VERIFYING that names the verb.

### Acceptance
- RED on the base, GREEN after, by direct checks in a scratch repository with a manifest holding one fast held leg: the verb runs it and `build_records.py seen red-fix` turns from OWED to SEEN; the base has no such verb. A failing leg turns it RED. The gate-guard hook, fed the verb's command on stdin, writes the grant at VERIFYING and not before it.
- RED on the base, GREEN after: the prompt hook fed `no slow suites` leaves no live grant line for the session, and gate-guard then writes none, where the base writes one; a later phrase line restores it.
- No slow suite of this repository runs in any check.

### Notes
- Seen at BASE: the ledger merge near "THE LEDGER" in `tools/run-gates/run-gates.sh`; `GRANT_AUTHORITY_DIR`, `readGrantAuthority`, `writeTouchedSuiteGrants`, `checkSuiteLeg`, `readSuiteLegs` in gate-guard; `SUITE_PHRASE`, `SUITE_GRANT_DIR` in scratch-guard; `run_bounded` in the driver; `routed-commits selftest` is the leg that stopped dEarlyVerdict, its argv `python3 <root>/memory-tree/routed_commits.py --selftest`.
- A hook edit that a running session loads takes effect at once; the live session's own hooks come from its project directory.
- Prior records: TOOL-aWarnedSuite-1, TOOL-dEarlyRed-4, TOOL-dEarlyRed-12, TOOL-dLinkedLibrary-112, TOOL-dLinkedLibrary-114.
- consumes-from TOOL-dSettledFork-4.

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
