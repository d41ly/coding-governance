# Spec brief — TOOL-dSettledFork-2: the contract names the few things that wait for the owner, and a decision hand-off needs one of them

**Serves:** research TOOL-dSettledFork-2
**Caused-by:** TOOL-dEarlyVerdict-12

The unit's `order` verb is 2. Its ask is TOOL-dEarlyVerdict-12 in `memory/builds/dEarlyVerdict/BACKLOG.md`; the build's brief is `memory/builds/dSettledFork/prompts/2026-12-20-prompt-TOOL-dSettledFork-1-brief.md`.

## The brief

### Goal
The contract says, in one closed list, which few things a run still leaves to the owner, and that every other fork is the run's to pick, record and land. A hand-off for a decision is refused where no such thing stands open.

### Items
- `tools/unattended/PROTOCOL.template.md` states the list plainly under a heading of its own, "What still waits for the owner": the withheld classes with one line each, the driver-written `policy`, and the sentence that a run never asks and never stops for anything else. It says a typed owner refusal outranks any pick, that the pre-push hook is never bypassed, and that the wrap-up lists every pick. Its passages on parked entries, on the discovery disposition "Trips a veto → PARK", and on the interactive exits that park agree with the list: a discovery that trips a veto is filed as an ask and the run goes on.
- The protocol is at its size cap (`tools/template-size-limits.txt`, `tools/policy/caps.toml`, and the highwater file). Make the room by cutting text the list replaces; raise no cap unless the file that declares it lets a run raise it, and say which.
- `tools/unattended/STOPS.template.md`: the hand-off codes paragraph, what `--hold` and `--handoff` refuse, and the close-decision table. Each row that says HAND OFF `owner-decision` becomes PICK AND LAND with the decision row as its record, except an act in a withheld class, which is the one HAND OFF `owner-decision` left. "A kind this table does not list" becomes the run's own pick. The note that the table supersedes earlier rulings names this unit.
- `tools/unattended/unattended.sh#run_handoff`, fail 91: `--handoff --code owner-decision` needs an OPEN decision row, withheld or legacy, and refuses a record whose every decision row is picked, telling the run to land. The driver must read "open" by the same tail rule TOOL-dSettledFork-1 gives the position engine, disposition records included, through one reader where a seam allows it.
- The mandated-ask check near `_ad_dec` in the driver's definition of done admits a READY ask held with a decision row naming `veto 2` or `veto 3`. It must admit a ` · withheld <class>` row naming the ask, keep admitting a legacy row's veto text, and refuse a picked row as a reason to hold. `tools/unattended/ASKS.template.md` says the same.
- `tools/memory-tree/BUILD-METHOD.template.md` (near its cap in `tools/template-size-limits.txt`): M3 says that under a mandate vetoes 2 and 3 rank an option last instead of parking the fork, that an option in a withheld class is never picked, and that where no option survives the run defers the unit against an ask it files, recorded as its pick. M9's table gains the picks: every picked `decision` row, from `--status`. M10's "derive, ADOPT, park and abort" agrees. With no mandate, forks still go to the owner.
- `tools/unattended/SKILL.template.md` (size-gated router) and `tools/unattended/VERBS.template.md`: the `--park` line with its two flags, the hand-off's narrower use, the wrap-up's picks.
- Any other page a grep finds telling a run to park and wait or to hand off a question: `help/` pages, `tools/unattended/README.md`, `.claude/rules/`. A page outside this build's reach is named in the spec, not edited.

### Acceptance
- RED on the base, GREEN after: a direct check hands off under `owner-decision` a record whose only decision row is picked; the base admits it and the unit refuses it, and a record with an open withheld row is still admitted.
- A grep over the rendered guides shows the closed list once, in the protocol, with every other guide pointing at it by its heading; and the parity check of the rendered copies is green.
- The kit's size checks read within their caps.

### Notes
- Seen at BASE: the close-decision table sits under "The close-decision table" in STOPS; the codes under "The codes"; M3 is "Forks — the decision rule, and the limit of your authority".
- Prior records: TOOL-dUnstuckLanding-14, TOOL-dUnstuckLanding-18, TOOL-dUnstuckLanding-19, TOOL-dUnstuckLanding-23, TOOL-aBoundedVerdict-3.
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
