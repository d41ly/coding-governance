# Spec brief — TOOL-dSettledFork-1: a parked decision carries the run's own pick, and an open one waits without stopping the build

**Serves:** research TOOL-dSettledFork-1
**Caused-by:** TOOL-dEarlyVerdict-12

The unit's `order` verb is 1. Its ask is TOOL-dEarlyVerdict-12 in `memory/builds/dEarlyVerdict/BACKLOG.md`; the build's brief is `memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md`.

## The brief

### Goal
A parked `decision` row stops nothing it need not stop. A decision the mandate delegates carries the run's own pick and is settled by it. One the mandate withholds names its class, waits for the owner, and holds only the unit it names.

### Items
- `--park` in `tools/unattended/unattended.sh#verb_park` takes exactly one of `--pick "<resolution>"` and `--withheld <class>`, written as the row's tail. Neither and both are refused, each refusal naming the two flags and the classes. A reason, pick or item spelling ` · pick ` or ` · withheld ` is refused, as ` · ` in an item is today. The tail is line-final, beside the reason, so the readers that cut at ` · reason ` keep working; the precedent is the typed tail of a `refusal` row, `REFUSAL_TAIL_RE` in `tools/loop/position.py`.
- The owner's key binds. Where `run.on-owner-question`, read by `tools/unattended/unattended.sh#read_owner_question`, answers anything but `resolve`, a `--pick` is refused naming the key, and a bare `--park` is admitted and written ` · withheld policy`. Under `resolve`, its default, a bare `--park` is refused and told to pick.
- The driver's own writers get a tail: the fork rows `--dispatch` writes under `park-item` and `park-build` end ` · withheld policy`; `tools/unattended/unattended.sh#run_exhausted` ends its row ` · pick <ending>` for `close-incomplete`, `land-green`, `descope` and any other ending the run takes itself, and ` · withheld policy` for `park-for-owner`. `read_exhausted_row` and the loop kit's budget reader must still parse the row.
- A re-park of the same item with the same reason and tail writes nothing, as today. A picked row for an item settles every earlier LEGACY row of that item, so a run resumed over an old bare row can settle it; it never settles a withheld row.
- `tools/loop/position.py#read_open_decisions` reads the tail: a picked row is settled unless the newest disposition record of its tag holds another word than `answered`; a withheld or legacy row is open until `answered`. An unknown class reads open.
- `tools/loop/position.py#derive_answer`: an open decision row no longer outranks an item that can run. A live hold still answers `awaiting` first, then `blocked` as today, then `act`, then `awaiting` on an open decision, then the undecided ask. An open row whose item's first word is a unit id of the build holds that unit: `next` and the frontier skip it, and where nothing else can run the answer is `awaiting`. Every open row stays listed as an `owner-decision` interrupt, and each picked row is listed as a `read` or note line so a reader sees it.
- `--status` counts a picked row as a note and not as an unanswered decision, and prints one `pick — <item> · <pick> · <reason>` line per picked row; `--landed` prints the same lines, so the wrap-up has its source. One function prints both.
- `tools/runlog/` parses parked rows: confirm the tail survives its parse and its record shows the pick; change it only if it loses it.
- The existing `--park` calls in the kit's suites (`unattended.test.sh`, `runlog-writer.test.sh` and any other) get the flag the new grammar needs, so no arm is left red.
- Docs: the docstring of `position.py` (THE OWNER DECISION), `help/loop.md` "An owner decision and its answer" and the passages near its `awaiting` answer, the driver's header usage line for `--park`.

### Acceptance
- RED on the base, GREEN after: a fixture build with one decision row carrying the run's pick answers `act` with a next item, where the base answers `awaiting`. `python tools/loop/position.py --fixture --plant <case>` is fast and direct; extend `FX_PARKED` with a picked, a withheld, an overruled pick, a legacy-settled-by-pick, a withheld-naming-a-unit and an unknown-class variant, and change the owed answers the new order moves (`unanswered` and its siblings now answer `act` with the tag still listed open).
- A direct check sources or runs the driver in a scratch repository and shows each refusal of `--park` and the written tails.

### Notes
- Seen at BASE: `DECISION_ROW`, `FX_DECISION`, `FX_PARKED`, `derive_interrupts`, `derive_position_into` in `tools/loop/position.py`; `park`, `verb_park`, `run_exhausted`, `read_exhausted_row`, `check_row_recorded`, `PARK_KINDS_OWED`, `history_exclude_re`, `print_progress` in the driver; `tools/loop/loop_table.py` also spells `owner-decision`.
- Prior records: TOOL-aAnsweredPark-1, TOOL-aAnsweredPark-5, TOOL-aAnsweredPark-6, TOOL-dBoundRoles-11, TOOL-dBoundRoles-92.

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
