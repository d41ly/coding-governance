# Spec brief — dQuickFold: the shared design every unit's spec is written against

**Serves:** research TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 TOOL-dQuickFold-4
**Caused-by:** TOOL-dQuickFold-1

The build's brief is `2026-12-14-prompt-TOOL-dQuickFold-1-brief.md` beside this file: its Goal, Items,
Acceptance (D1 to D6), Gates and Non-goals bind every unit. This record carries what orientation found
at BASE `dccec423`, so each writer starts from the seam instead of re-deriving it. Every claim here is
background to re-verify against the code before a spec cites it.

## The units, in order

| order | unit | writes |
|---|---|---|
| 1 | `TOOL-dQuickFold-1` | `tools/memory-tree/build_records.py`, `tools/memory-tree/README.md`, the `help/` page that documents folds |
| 1 | `TOOL-dQuickFold-3` | `tools/roles/handoff.py`, the `tools/roles/README.md` paragraph on `--framed-by` and `agent-return` |
| 1 | `TOOL-dQuickFold-4` | `tools/roles/agents/gov-spec-writer.agent.md` (and its rendered `.claude/agents/gov-spec-writer.md` and `.claude/roles.json`), `tools/hooks/scratch-guard.js` only if its observation needs it, `help/roles.md` |
| 2 | `TOOL-dQuickFold-2` | `tools/workflows/unattended-unit.js`, `tools/workflows/README.md` |

Units 1, 3 and 4 have disjoint write sets and build in parallel; unit 2 invokes unit 1's verb and follows it.
No unit writes `tools/roles/adopt-roles.test.sh`, any other role description, `tools/unattended/` or
`tools/gate-legs.json`: four sibling sessions own disjoint files, and those are another session's or
no one's to move here.

## Unit 1 — `build_records.py fold <record>…`

**The flaw.** dFreeFlow's fold of `memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-3-deviation-15.md`
(Risk editorial, Hand-off spec-revised, Departs from `TOOL-dFreeFlow-3@rev-4 [§5 §9]`) into
`memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md` changed exactly two authored lines:
the status header `rev-4` → `rev-5`, and one appended §9 line, at commit `103e3e831`. The generated
`gen:spec-records` region also moved, which `gen_build_index.py --write` renders and no folder writes.
It took a fold record, a prompt writer, a spec writer and a retry
(`prompts/2026-12-14-prompt-TOOL-dFreeFlow-3-fold-3.md`, `-3-7-prompt-writer.md`, `-3-8-spec-writer.md`).

**The mechanism.** A new verb beside `new`, `read` and `join` in `build_records.py`'s argparse
(`sub.add_parser`, near line 2286): it reads each record through the kit's own reader of the `deviation`
kind, finds the one spec whose status header carries the record's unit under the record's build's
`spec/`, and writes the header rev bump and one §9 revision-log line naming every record by its file
stem. It writes no section body, commits nothing and regenerates no index: its caller does both.

Design questions the spec decides, each from evidence, not preference:
- **Which folds it takes.** The brief says editorial and additive. `Risk` and `Hand-off` are closed
  sets (`build_records.py` near line 232). Decide the refusal predicate for "a `Departs from` section
  would need rewriting" by probing the existing deviation records and the folds the spec writer made of
  them (dFreeFlow's `-3-fold.md`, `-3-fold-2.md`, `-3-fold-3.md` and their spec diffs): which field
  values went with a fold that rewrote a section body, and which with a header-and-§9-only fold. If the
  probe does not decide it, it is a fork written per M3, with a recommendation.
- **The §9 line's text.** The spec writer's fold-3 line paraphrases the record's `After`. A
  deterministic verb cannot paraphrase, so D1's "identical" needs either a caller-supplied text
  (an option) or a line derived from the record's fields; the spec states which, and how D1's fixture
  reproduces `103e3e831`'s spec bytes, the generated region apart. Measure the existing revision-log lines'
  wrapping before choosing a wrap rule.
- **The date.** A fixture run on a later day must still reproduce 2026-12-14: derive the date from
  something the record carries, or take it as an option, never from the clock alone.
- **Refusals.** A spec whose header rev is not the record's departed rev; a §9 that already names the
  stem (a retry folds nothing twice: `append-without-an-idempotence-key`); records of two units in one
  call; a record that does not read as a `deviation`; each exits non-zero naming the record, and each
  refusal that means "this needs the spec writer" says so in one stable line unit 2 can key on.
- **The fixture.** The kit's `--fixture --plant <case>` pattern (`PLANTS`, line 323): a throwaway
  repository holding spec 3 at its rev-4 blob and deviation 15, the verb run, the result compared with
  the spec at `103e3e831` outside the generated region. Declare it as a `New arm:` for the main loop
  to see RED on main (no `fold` verb) and GREEN after.

## Unit 2 — the unit harness's fold order calls the verb first

**The seam.** `tools/workflows/unattended-unit.js` lines 629-660 (TOOL-dFreeFlow-3 S4) build the `fold`
order string: list the pass's deviation records, write a fold record, render and spawn the spec writer,
commit spec and fold record. The change: the order first runs unit 1's verb over the listed records
and, on its success, commits the spec alone under the same subject and `Pass: none` trailer, with no
fold record and no agent; only on the verb's refusal line does it fall through to today's spec-writer
route. The order string's wording and the log line are the observation; `tools/workflows/unattended-build.test.sh`
already carries arms over the fold order (dFreeFlow-3 and -14) and is not owned by a sibling.

## Unit 3 — the hand-back's message is the agent's return text

**The flaw, observed live in this build** at BASE `cbfe5ed8`: the prompt writer spawned for this
build's placement returned through the harness's `SubagentHandback` tool, whose last assistant record
holds one `tool_use` block named `SubagentHandback` with `input.message` the return and no `text`
block, and `handoff.py render --framed-by <id>` refused `the prompt writer left no return text`.
Messaging the agent to repeat its return as text was the workaround, as in every dFreeFlow spawn.

**The seam.** `load_agent_transcript` (`tools/roles/handoff.py` near line 1958) is the one walk of an
agent transcript; `read_framing` (`--framed-by`), `agent-return` and `check-return` take `first` and
`last` from it. Its `last` today is the text of the last assistant record carrying `text` blocks.
Decide how a `SubagentHandback` message counts as that text (which of a later hand-back and an earlier
text wins, and what a hand-back whose `message` is not a string does), so every reader gains it at
once rather than `--framed-by` alone. The loop kit's `placement.py place --agent` compares a return
file with `agent-return`'s text, so it moves with this; say so in the spec.

**The arm.** `--framed-by` has no suite arm today (no `framed-by` in `tools/roles/adopt-roles.test.sh`),
and that file is a sibling session's to edit. Find a home this build owns or no sibling touches —
a fixture plant in `handoff.py` itself, or `tools/roles/spawn-guard.test.sh` if it already builds a
session transcript — and say which leg runs it; the main loop observes it RED on main and GREEN after.

## Unit 4 — pinned-facts in the spec writer's gates

**The flaw.** dFreeFlow's spec-writer folds redded the pinned-facts check twice; dUnclaimedCitation's
three specs did too. The role's `gates:` (`tools/roles/agents/gov-spec-writer.agent.md` line 18) names
three legs, and its text tells it to run three, none of them pinned-facts.

**What is already true.** pinned-facts is a sub-check of the manifest leg `writing practice (records
and units)`, argv `python {prefix}/playbook/writing_practice.py check` (`tools/gate-legs.json` near line
4372); `python tools/playbook/writing_practice.py check pinned-facts` alone took 26 s (PINNED, 2026-12-14) over the tree at
BASE and reds a new unpinned figure against its seed list. A role's `gates:` names must be manifest leg
names (`roles_lib.py` `check_gate_names`), and the role index's `gates` list for a type is the
allowlist scratch-guard's role-gate arm reads (`checkRoleGate`, `tools/hooks/scratch-guard.js` near
line 2855). G1 matches a leg by exact argv (`checkGateLeg`), so the scoped `check pinned-facts`
command matches no leg and is admitted for every role today, while the whole leg's argv is refused for
the spec writer. Decide what the arm must change, if anything, from that: the brief's acceptance is a
fold leaving an unpinned figure red under the spec writer's own gates, and an arm observation red on
main and green after.

**The budget.** The role carries `budget: 9306`, the role checker's R5 grades its rendered static
block, and a role over budget whose source grew is a defect. State how the text change fits, or how
the budget moves and by whose authority.

## Shared rules

- Every spec is Tier-2 (a shipped kit edit) with `order` as the table above gives it.
- Each spec names its own `New arm:` lines; no criterion's command is a gate, a suite or the bar.
- Each spec's reuse audit names the reuse probe and the recall terms it used.
- `help/` and the kit README for each changed surface are part of the unit that changes it ([docs]).
- Every figure a spec states carries PINNED, DERIVED or an id on its own line, red-when lines
  included, and each writer runs `python tools/playbook/writing_practice.py check pinned-facts` and
  `python tools/playbook/positional.py check` over its spec before returning (this build's own
  unit 4 is the lesson).
