# Spec brief — TOOL-dSettledFork-3: at item none, the actions.free arm admits a red fix and the run's own records

**Serves:** research TOOL-dSettledFork-3
**Caused-by:** TOOL-dEarlyVerdict-12

The unit's `order` verb is 1. Its ask is TOOL-dEarlyVerdict-12 in `memory/builds/dEarlyVerdict/BACKLOG.md`; the build's brief is `memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md`.

## The brief

### Goal
A run whose position names no item, HELD ones included, can still fix a red landing bar and commit its own records. Every other write at `item — none` stays refused.

### Items
- `tools/hooks/scratch-guard.js#checkFreeAction`, under the default value `read-only-probes` and `item — none`, admits two more acts and nothing else:
  - the red fix: a `write` or a `commit` while the red-fix lane is open, by the lane's own predicate (`checkRedLane` over `readOpenReds`, the role index and `bar.inline-red-fixes`), the one that admits the product write itself, so the two arms cannot disagree. It witnesses in one line which red leg opened it;
  - the run's own records: a `write` whose every target lies under the memory root's `builds/<routed build>/`, and a `commit` whose every staged path lies there or is a generated index the memory-tree generator writes beside a build change (read the list from its declaration, not typed here). A commit that stages in the same command (`-a`, `--all`, a pathspec, a `git add` in the line) cannot be judged by the index, so it is refused with the remedy: stage first, then commit in a call of its own.
- A command that both writes and commits is judged on both. A push, a spawn and any write whose targets are not all admitted stay refused.
- Nothing new runs where the item names a key or the act is a read, so the hot path costs what it costs today; the new reads run only where the arm would refuse.
- A HELD run: read what else refuses a fix after `--handoff`, in `tools/unattended/gate-guard.js`, the pre-commit hook and the driver's own `--handoff`/`--settle`/`--resume` path, and say in the spec whether a red-fix commit on a HELD record keeps the hand-off valid. If the driver breaks on it, name the follow-up as an ask; the driver is another unit's file in this group.
- The refusal text names the two admitted routes as its remedy.
- Docs: `help/orientation-card.md`'s account of `item — none` and `actions.free`, `help/red-fix-lane.md` where it says when the lane opens, `tools/hooks/README.md`.

### Acceptance
- RED on the base, GREEN after, by feeding the hook a payload on stdin in a scratch repository with a card reading `item — none`: with an open red in the worktree's gate ledger a product write and a `Red-fix:` commit exit 0 where the base exits 2; with no red the product write exits 2 on both; a write under the routed build's folder and a commit staging only such paths exit 0 where the base exits 2; a write in another build's folder exits 2 on both.
- The values `item-reads-only` and `recorded-anything` behave as on the base.
- The arms join `tools/hooks/scratch-guard.test.sh`, a slow suite: observed by the direct check and named OWED.

### Notes
- Seen at BASE: the arm's evaluation order is in the comment over `checkFreeAction`; `runFreeAction` prints the refusal; `deriveActClass` ranks push, commit, write, spawn, read; `scanWriteTargets` lists a command's targets; `readPolicyValue`; `extractRouteUnits`.
- This unit runs beside TOOL-dSettledFork-1, so its files are disjoint from that one's: it edits nothing under `tools/unattended/`, `tools/loop/` or `help/loop.md`.
- Prior records: KICK-dKeptSession-8, KICK-aKeptRoute-2, TOOL-aNimbleMend-8, TOOL-aNimbleMend-14, TOOL-aNimbleMend-15, TOOL-dBlankedReceipt-3 (the same stop met through a stale remote tip, which this unit also covers).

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
