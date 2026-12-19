# TOOL-dQuickFold-3 — the agent transcript walk reads a `SubagentHandback` message as the agent's return text

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base dccec423 · streams tooling · order 1 · closes TOOL-dFreeFlow-10

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dQuickFold-3-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dQuickFold-3-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dQuickFold-3-deviation-2.md](../build/2026-12-14-build-TOOL-dQuickFold-3-deviation-2.md) | deviation | — |
| [2026-12-14-prompt-TOOL-dQuickFold-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-brief.md) | research | TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-4 |
| [2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md) | research | TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-4 |
| [2026-12-14-prompt-TOOL-dQuickFold-3-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-3-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dQuickFold-3-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-3-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dQuickFold-3-fold.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-3-fold.md) | research | — |
| [2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md) | diff-review | TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-4 |

<!-- /gen:spec-records -->

## 1. Goal

A role agent spawned in the background hands its return back through the harness's
`SubagentHandback` tool, so its transcript's last assistant record holds a `tool_use` block and no
text. `handoff.py render --framed-by` then refuses with `the prompt writer left no return text`, and
in dFreeFlow and in this build the agent had to be messaged to repeat its return as plain text. This
unit makes the one walk of an agent transcript read a hand-back's `message` as that record's return
text, so `--framed-by`, `agent-return` and every other reader take it the first time. It carries D4
and the roles half of D6 of the build's brief.

## 2. Scope (IN)

- **S1** — `tools/roles/handoff.py#load_agent_transcript` takes each `assistant` record's return
  from a new `derive_record_return(msg)`: the `input.message` of the record's last `tool_use` block
  named `SubagentHandback` whose `message` is a string holding a non-blank character, else the
  record's text as today. `last` is the return of the last assistant record that has one, so a later
  hand-back wins over an earlier text and a later text over an earlier hand-back. Observed by AC1,
  AC2 and AC3.
- **S2** — A hand-back whose `input.message` is no string, or is blank, adds nothing: the record
  falls back to its own text blocks, and with none it does not move `last`. Observed by AC3.
- **S3** — Every reader of the walk's `last` gains S1 with no change of its own: `read_framing`
  behind `--framed-by`, `print_agent_return` behind `agent-return`, and the `check-return` stop
  hook's transcript fallback. The loop kit's `placement.py place --agent` compares a
  return file with `agent-return`'s text, so it binds a hand-back return with no change. Observed by
  AC1 and AC4.
- **S4** — Arm 24 of `tools/roles/render_agents.py --selftest`, the `--framed-by` fixture, gains
  hand-back transcripts: one returning only through a hand-back, one whose hand-back follows a text
  that fails the template, and one whose hand-back `message` is no string, plus one `agent-return`
  call over the first. Observed by AC1, AC2, AC3 and AC4.
- **S5** — The docs: the `handoff.py` module docstring's `--framed-by` and `agent-return` passages
  each say that a `SubagentHandback` message counts as the agent's last assistant text. In
  `tools/roles/README.md`, which held no `agent-return` passage, the paragraph on `--framed-by` gains
  that hand-back rule and a new sentence on `agent-return` printing the same `last`, which
  `placement.py place --agent` binds; the `check-return` passage names the hand-back too. Observed
  by AC5.

## 3. Non-goals (OUT)

- The harness's hand-back tool, and any change to how an agent is told to return.
- The `check-return` hook's payload field `last_assistant_message`, read before the transcript, which
  this unit does not touch.
- The framing grammar, the return templates and `roles_lib.check_return`. A hand-back's message is
  graded exactly as a text return is.
- `tools/roles/adopt-roles.test.sh` and the role descriptions a sibling session edits, which the
  build's brief puts out of scope.
- `help/roles.md`. Its two passages on this, "its last text" for `agent-return` and "reads that
  return from the prompt writer's own transcript" for `--framed-by`, stay true. `TOOL-dQuickFold-4`
  writes that page in the same order, and leaving it to that unit keeps the two write sets apart.
- `tools/loop/placement.py`, which reads `agent-return` and gains S1 through it.

### Edges

none

## 4. Design

### Where the code was read

The code was read at BASE `dccec423`.

| Fact | Where |
|---|---|
| The one walk: `first` is the first `user` record's text, `last` the last `assistant` record's text, a record's text its string content or its `text` blocks joined | `tools/roles/handoff.py#load_agent_transcript` |
| `--framed-by` refuses a transcript whose `last` is None | `tools/roles/handoff.py@aa6000e4:1056` |
| `agent-return` prints `last` as `text` | `tools/roles/handoff.py@aa6000e4:1955` |
| The stop hook's route reads `first` and `last` from the same walk | `tools/roles/handoff.py@aa6000e4:2075` |
| `placement.py place --agent` runs `agent-return` and compares the file with its `text` | `tools/loop/placement.py#check_agent_return` |
| Arm 24 writes each fixture agent's transcript, its last record one `text` block | `tools/roles/render_agents.py#write_agent_transcript` |
| Arm 24's refusal cases, the last of them `framed-wrong-role` | `tools/roles/render_agents.py#check_framing_arm`, `tools/roles/render_agents.py@fac7ad78:913` |
| The leg running the render self-test | `roles render selftest`, `python {prefix}/roles/render_agents.py --selftest` in `tools/gate-legs.json` |

### The record shape, observed

A gov-orienter transcript of 2026-12-14 under this machine's session store (PINNED, 2026-12-14, read
by a probe of `~/.claude/projects/*/*/subagents/agent-*.jsonl`) holds the hand-back as an `assistant`
record whose `message.content` is one block,
`{"type": "tool_use", "name": "SubagentHandback", "input": {"message": "<the return>"}}`, followed by a
`user` record carrying its `tool_result`. Copies of the same block also sit in records typed
`api-request-blob`, which the walk does not read as assistant records. In that transcript a
coordinator's message asked for a plain-text repeat, the agent wrote it as a `text` record, and then
handed back again, so the hand-back was the later record.

### The walk (S1, S2)

```python
HANDBACK_TOOL = "SubagentHandback"   # the harness's hand-back tool; its `input.message` is the return


def derive_record_return(msg):
    """The return one `assistant` record's `message` carries, or None (TOOL-dQuickFold-3 S1): the
    `input.message` of its last `tool_use` block named HANDBACK_TOOL holding a string with a non-blank
    character, else its text, the string content or its `text` blocks joined by newlines."""
```

In `load_agent_transcript`, the branch setting `out["last"]` reads
`derive_record_return(msg)` for a record typed `assistant` and sets `last` to it where it is a string
with a non-blank character. The `first` branch, the `user` record's text, is unchanged. The token,
model, effort and files reads below it are unchanged.

### The arm (S4)

`write_agent_transcript(sub, aid, kind, task, ret, before=None, handback=None)` gains two keywords.
With `handback` given, its last record is an `assistant` record whose content is one `tool_use` block
named `SubagentHandback` with `input.message` set to `handback`, and no `text` block. With `before`
given, an `assistant` record holding that text sits between the task and the last record.

| Agent | Transcript | Asserted |
|---|---|---|
| `pw6` | the valid return only as a hand-back's fenced json message | `--framed-by pw6` exits 0 with the job and no-stop blocks and one `Framed by:` line, as `framed-valid` |
| `pw7` | a text return lacking `nostop`, then the valid return as a hand-back | `--framed-by pw7` exits 0: the later hand-back wins |
| `pw8` | a hand-back whose `message` is a json object, no text | `--framed-by pw8` exits 1 naming `left no return text` |
| `pw6` again | `handoff.main(["agent-return", "--agent", "pw6"])` in process | its printed `text` equals the hand-back's message |

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `derive_record_return` | python function in `handoff.py` | the lexicon's `py.function` cell, `derive` verb (checked with `--suggest`, OK) |
| `HANDBACK_TOOL` | module constant | none |
| `before`, `handback` | keywords of `write_agent_transcript` | none |
| `framed-handback`, `framed-handback-later`, `framed-handback-nonstring`, `agent-return-handback` | arm 24 case names in its failure text | none |

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `tools/roles/README.md`

### Alternatives rejected

- **Read the hand-back in `read_framing` alone.** The brief's item names `--framed-by`, but
  `agent-return` and the placement it serves miss the same return; the walk is the one place every
  reader takes `last` from.
- **Prefer a hand-back over any text, whatever their order.** An agent messaged after its hand-back
  may write a corrected text; the transcript's order is the only fact about which return is the
  agent's last word.
- **Read the session transcript's `tool_result` or the harness's delivery record.** The agent's own
  transcript already holds the message the agent wrote, and the session layout is spelled once, in
  `resolve_agent_transcript`.
- **A new arm in `tools/roles/spawn-guard.test.sh`.** It builds no agent transcript and runs no
  render; arm 24 already writes the session, the transcripts and the render this needs.

## 5. Production-readiness checklist

- **security** — The hand-back's message is graded by `roles_lib.check_return` and the framing's
  authored-line rule exactly as a text return is, so no new content reaches a task ungraded. A
  non-string message is ignored rather than coerced.
- **perf / scale** — One more look at each assistant record's content blocks, which the walk
  already iterates for write tools.
- **error / empty / loading states** — A transcript with neither text nor a usable hand-back keeps
  today's refusal, `left no return text`, and `agent-return` prints `text: null` as today.
- **observability** — None new: the readers' outputs and refusals are unchanged in shape.
- **risks** — The stop hook's transcript fallback now grades a hand-back return where it graded the
  last text before, so an agent whose hand-back fails its template can now be asked to correct it.
  Arm 24 lives in `tools/roles/render_agents.py`, which `TOOL-dQuickFold-4` runs with `--write` in the
  same order; this unit edits only its self-test, which renders nothing, so the two outputs do not
  meet.
- **testing** — Arm 24's four new cases, seen red on main by a direct run of the render self-test.
- **migration** — None. A transcript with no hand-back reads exactly as before.
- **user docs** — The roles README paragraph and the module docstring (S5). `help/roles.md` stays
  true as written (§3).

## 6. Acceptance criteria

- **AC1** — When `python tools/roles/render_agents.py --selftest` runs, arm 24's `pw6` case renders
  the builder with `--framed-by pw6` at exit 0, its task holding `### framing:job`, `### framing:no-stop`
  and one `Framed by:` line, and the self-test prints `PASS`.
  Red when: the walk reads no hand-back, so `--framed-by pw6` exits 1 naming `left no return text`.
- **AC2** — When the same arm runs its `pw7` case, `--framed-by pw7` exits 0 with the hand-back's
  framing, not the earlier text's refusal `lacks nostop`.
  Red when: an earlier text wins over a later hand-back.
- **AC3** — When the same arm runs its `pw8` case, `--framed-by pw8` exits 1 naming
  `left no return text`.
  Red when: a non-string `message` is coerced to text and read as a return.
- **AC4** — When the same arm calls `agent-return --agent pw6` in process, the printed JSON's `text`
  equals the hand-back's message byte for byte, which is the string `placement.py place --agent`
  compares a return file with.
  Red when: `agent-return` prints `text: null` for a hand-back return.
- **AC5** — When `grep` reads `tools/roles/README.md` and `tools/roles/handoff.py`'s docstring, each
  names `SubagentHandback` in its `--framed-by` and `agent-return` passages.
  Red when: either doc still says only the last assistant text is read.

## 7. Gates

`roles render selftest` · `roles catalogue` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `docs` · `lexicon naming predicates`

New arm: `tools/roles/render_agents.py --selftest` · covers AC1 AC2 AC3 AC4 · arm 24's `pw6`, `pw7` and `pw8` transcripts and the `agent-return` call; red on main, where the walk reads text alone · none

The render self-test is run directly by the main loop at the close, outside any pass, and seen red
there on main first. The close runs the merge bar once, after every unit is terminal.

## 8. Open questions

- **F1** — Where does the hand-back arm live? The build README's rules list five files and their
  kits' READMEs, `help/` pages and the build folder, and `--framed-by`'s one fixture is arm 24 of
  `tools/roles/render_agents.py`, which is none of them.
  (a) Extend arm 24, run by the `roles render selftest` leg. It already writes the session, the
  prompt writer's transcripts and the render, and no sibling session owns the file, so the owner's
  exclusivity rule holds; the README rule is read as that rule.
  (b) A fixture inside `tools/roles/handoff.py`. No leg runs `handoff.py` itself, and the build's
  brief forbids a new manifest row, so the arm would be seen once at the close and never again.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-14, delegated): (a), arm 24 of the render self-test carries the cases.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief`, its unit 3, grounded at `dccec423`.
- rev-2 · 2026-12-14 · §2 S5 · folds `2026-12-14-build-TOOL-dQuickFold-3-deviation-2` (additive):
  the roles README held no `agent-return` passage to amend, so its `--framed-by` paragraph gains the
  hand-back rule and a new `agent-return` sentence, and its `check-return` passage names the
  hand-back too. No criterion's observation moves.

## 10. Reuse audit

The seam extended is `tools/roles/handoff.py#load_agent_transcript`, the one walk every transcript
reader takes `first` and `last` from, so `read_framing`, `print_agent_return` and the stop hook's
fallback gain the hand-back at once. The arm extends `tools/roles/render_agents.py#check_framing_arm`
and its `write_agent_transcript`, the existing `--framed-by` fixture. `reuse_lookup.py "read an
agent's return text from its subagent transcript"` ranked generic readers (`read_text`, `read`,
`read_bytes`) and no transcript reader, since the map ranks by name tokens; the walk was found by
reading `read_framing`. The recall query's top hit was the ask this unit closes,
`TOOL-dFreeFlow-10`, then this build's briefs and `TOOL-dFurnishedOrders-2`'s scout notes on
`--framed-by`.

Recall terms used: framed-by prompt writer return transcript SubagentHandback hand-back agent-return load_agent_transcript last text
