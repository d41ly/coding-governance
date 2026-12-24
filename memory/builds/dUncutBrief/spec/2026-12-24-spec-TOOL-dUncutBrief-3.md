# TOOL-dUncutBrief-3 — committed plants hold the return reader's `answers` and refusal reads, and a refusal prints its remedy alone

**Status:** CLOSED · rev-1 · 2026-12-24 · node d · Tier-2 · base 55f16d93 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dUncutBrief-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dUncutBrief-1-agent-ledger.md) | log | TOOL-dUncutBrief-1 TOOL-dUncutBrief-2 |
| [2026-12-24-build-TOOL-dUncutBrief-3-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dUncutBrief-3-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dUncutBrief-3-seen-red.md](../build/2026-12-24-build-TOOL-dUncutBrief-3-seen-red.md) | log | — |
| [2026-12-24-prompt-TOOL-dUncutBrief-3-brief.md](../prompts/2026-12-24-prompt-TOOL-dUncutBrief-3-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dUncutBrief-2 changed how a return written as `key: value` lines is read, and the closing review
found three of its guards and its refusal branch held by no committed test. After this unit a plant of
the render self-test reds when any of them is taken out, and a prompt writer's refusal prints its remedy
with no other line joined to it.

## 2. Scope (IN)

- **S1** — Two plants in arm 22, `tools/roles/render_agents.py#check_return_arm`, and one in arm 24,
  `tools/roles/render_agents.py#check_framing_arm`, each a lines return holding an `answers:` line, hold
  the three guards of the review's item M1. §4 "The plants" says which plant each guard's removal reds.
  Observed by AC1.
- **S2** — Arm 24 compares a framing's no-stop block with the wanted text exactly, up to the next
  heading, for its lines-form plants. Observed by AC1.
- **S3** — Two plants in arm 24 hand back a prompt writer's refusal, one plain and one whose `remedy`
  wraps onto a second line, for item M2. Observed by AC2.
- **S4** — The second read of `tools/roles/handoff.py#read_framing` also names `answers` and the refusal
  arm's optional fields, so no such line joins `remedy`, for item L1. Two plants in arm 24 hold it, one
  per half. Observed by AC3.
- **S5** — The docstrings of `read_framing` and of the two arms say the new read and name the new plants.
  NOT OBSERVED: prose beside the code, which the closing review reads.

## 3. Non-goals (OUT)

- The review's class-level suggestions: a spec-time rule on criteria with no committed arm, and a
  checklist question.
- No change to what a return may hold, to how a `text` field is read, or to `tools/roles/roles_lib.py`.
- No shared helper for the refusal reads. The fix needs only the two field lists `load_refusal_arm` and
  the first read already give.
- No edit to the held `tools/roles/adopt-roles.test.sh`, nor to the specs of units 1 and 2.
- No edit to `tools/roles/README.md` or `help/roles.md`. Neither describes this message, and what each
  says of a refused framing stays true.
- No kit version bump; the lander mints it.

### Edges

- **consumes-from** external — the reader and the arm 24 loops that unit 2 of this build landed at the
  base commit. Its spec is CLOSED and is not edited here, so it can carry no reciprocal line.

## 4. Design

### The second read

`read_framing` reads a return that is not `framed` a second time, for its `remedy`. That read becomes:

```python
        fields, _why = lib.extract_return_object(last, [t for t in template if t[0] not in arm["fields"]]
                                                 + [(f, "text", True) for f in arm["fields"]]
                                                 + arm["optional"] + [("answers", "text", True)])
```

`arm["optional"]` holds ready triples for `breaker` and `count`
(`tools/roles/roles_lib.py#load_refusal_arm`). `extract_return_object` ends an open `text` value at a line
naming any field of its shape, so each of the three now ends `remedy`. The message, the exit code and
every other read stay as they are.

### The plants

`<answers>` is an `answers:` line naming the work order the agent was handed. In arm 22 that is
`order`. In arm 24 it is `framed_by` with its lead `Framed by:` put as `answers:`.

| Plant | Arm | The return, one field per line | What it asserts |
|---|---|---|---|
| `answers-other-order` | 22 | `outcome: framed`, `job`, `nostop: Stop.`, then `answers:` with another task-sha | one defect, opening `answers — ` |
| `answers-one-line` | 22 | `outcome: refused`, `<answers>`, a prose line of no field, `rule`, `remedy`, `actor` | no defect |
| `framed-lines-answers` | 24, `pw15` | `outcome: framed`, `job`, `nostop: Stop.`, `<answers>` | exit 0, the no-stop block exactly `Stop.` |
| `refused-lines` | 24, `pw16` | `outcome: refused`, `rule: r`, `actor: driver`, `remedy: do x` | exit 1, the message ending `not framed: do x` |
| `refused-lines-wrapped` | 24, `pw17` | as `refused-lines`, then the line `and y` | exit 1, the message naming `remedy — ` |
| `refused-lines-answers` | 24, `pw18` | as `refused-lines`, then `<answers>` | as `refused-lines` |
| `refused-lines-breaker` | 24, `pw19` | as `refused-lines`, then `breaker: open` and `count: 2` | as `refused-lines` |

Arm 22's two plants call `check_return("gov-prompt-writer", text, root, order)` in a loop of their own,
after `return-one-line`. The arm's `plants` table reads for `gov-builder`, whose template holds a `list`
field and so is never read from lines.

In arm 24, `framed-lines-answers` joins the loop of `framed-lines` and `framed-lines-mixed`, and
`refused-lines-wrapped` joins the loop of `framed-lines-forged`. The other three get one loop.

Two assertions need care, because a loose one passes over the defect it is there to catch:

- The loop of `framed-lines` asks today whether `### framing:no-stop`, the text and a newline occur in
  the task. A joined `answers` line follows that newline, so the test still holds. It becomes
  `out.split("\n### framing:no-stop\n\n", 1)[-1].split("\n### ", 1)[0].rstrip("\n") == want`. A scratch
  render over the arm's fixture with the framed read cut gave the old test true and this one false; with
  the read whole, all three plants pass it (PINNED 2026-12-24).
- `not framed: do x` also occurs in a message whose remedy gained a line. The three refusal plants
  assert `said.rstrip().endswith("not framed: do x")`.

### Which plant each guard's removal reds

A cut is one replacement in the shipped source, and the probe of §6 makes each in memory under the name
given here.

| Cut | The guard taken out | Plant that reds |
|---|---|---|
| `first-read` | `answers` in the first read of `roles_lib.py#check_return` | `answers-other-order` |
| `one-line` | `name != "answers"` in `roles_lib.py#extract_return_object` | `answers-one-line` |
| `framed-read` | `answers` in the first read of `read_framing` | `framed-lines-answers` |
| `second-read` | the result of the second read of `read_framing` | `refused-lines`, and the two plants below it |
| `join` | the line of `extract_return_object` that joins a continuation line to the open value | `refused-lines-wrapped` |
| `remedy-answers` | `answers` in the second read | `refused-lines-answers` |
| `remedy-optional` | the arm's optional fields in the second read | `refused-lines-breaker` |

One set serves both fixes of item M1. The review's arm 24 plant naming another work order is left out:
it holds the `first-read` guard, which `answers-other-order` holds with no render. A matching `answers`
line giving no defect is held by `framed-lines-answers`, whose render runs `check_return` first.

### What this does not check

- A return in JSON. Its reader does no joining, and arms 22 and 24 hold its cases already.
- A role other than the prompt writer whose refusal is written as lines. The two arm 22 plants run the
  same shared functions.

### Rollout

No switch. A revert of the unit's commit restores the old message and removes the plants.

### Inventory

No function, flag, constant, policy key or record kind is minted. The seven plant names above are strings
of the self-test, which no naming cell grades.

### Files touched (estimate)

- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `memory/builds/dUncutBrief/build/2026-12-24-build-TOOL-dUncutBrief-3-1-acceptance-ledger.md`, the
  acceptance ledger, which the pass writes
- `memory/builds/dUncutBrief/README.md`, whose generated blocks the pass re-renders
- `memory/builds/dUncutBrief/spec/2026-12-24-spec-TOOL-dUncutBrief-3.md`, this spec: its status and its
  generated records table
- `memory/LIVE.md`, generated, which drops the build's row when this unit closes

No path here is in the kickoff manifest's `watch:` line, so no manifest re-stamp is owed.

### Alternatives rejected

- One plant for both halves of S4. A `breaker` line after `answers` never joins `remedy`, since the
  `answers` line has already closed it, so the optional half would be held by nothing.
- Staging every guard by putting back the whole reader of `0696757dd3`. It reds many plants at once and
  cannot show that one plant holds one guard.

## 5. Production-readiness checklist

- security — N/A — no write path or input is added. A refused render still writes nothing.
- perf / scale — five more in-process renders and two more function calls in the render self-test.
- error / empty / loading states — a refusal with an empty `remedy` is refused by the return check
  before this read, as today.
- observability — the driver reads the remedy alone on the refusal line.
- risks — the remote branch of build dFurnishedOrders rewrites much of this kit. The product edit is one
  expression and the plants are added rows and two short loops, so a conflict stays small.
- testing — seven plants in the render self-test, a leg of the bar, each with the cut that reds it.
- migration — N/A — no stored shape changes.
- user docs — N/A — no help page describes this message.

## 6. Acceptance criteria

Save the block below as `probe.py` in the scratchpad and run it from the repository root with
`python -B <scratchpad>/probe.py <scratchpad>`. It loads the two shipped modules, makes each cut of §4 in
memory, and reads the same returns as the plants. It writes one transcript under the directory it is
given and nothing in the tree. It runs no suite. Its line `plants:` says whether
`tools/roles/render_agents.py` holds a row for each case, and every other line names the cases that fail
under that cut.

```python
import json, pathlib, sys, tempfile, types
kit = pathlib.Path("tools/roles").resolve()
sys.path.insert(0, str(kit))
ORDER = ("memory/builds/fxFix/prompts/p.md", "b" * 12)
MARK = ("<!-- gov:handoff role=gov-prompt-writer build=fxFix unit=U-1 item=- path=%s role-sha=%s task-sha=%s -->"
        % (ORDER[0], "a" * 12, ORDER[1]))
ANSWERS, OPT = "answers: %s task-sha=%s" % ORDER, '("answers", "text", True)'
CUTS = {"none": None,
        "first-read": ("roles_lib", "template + ([%s] if work_order is not None else [])" % OPT, "template"),
        "one-line": ("roles_lib", ' and name != "answers"', ""),
        "framed-read": ("handoff", "template + [%s])" % OPT, "template)"),
        "second-read": ("handoff", "fields, _why = lib.extract_return_object(last",
                        "_none, _why = lib.extract_return_object(last"),
        "join": ("roles_lib", 'found[held] += "\\n" + line', "pass"),
        "remedy-answers": ("handoff", 'arm["optional"] + [%s]' % OPT, 'arm["optional"]'),
        "remedy-optional": ("handoff", '+ arm["optional"] + [', "+ [")}
def load_cut(cut):
    for name in ("roles_lib", "handoff"):
        text = (kit / (name + ".py")).read_text(encoding="utf-8")
        if cut and cut[0] == name:
            if text.count(cut[1]) != 1:
                return None, None
            text = text.replace(cut[1], cut[2])
        mod = sys.modules[name] = types.ModuleType(name)
        mod.__file__ = str(kit / (name + ".py"))
        exec(compile(text, mod.__file__, "exec"), mod.__dict__)
    return sys.modules["roles_lib"], sys.modules["handoff"]
def read_cases(lib, handoff, log):
    handoff.resolve_session_file = lambda root, sid: (log, "")
    handoff.resolve_agent_transcript = lambda folder, aid: log
    def frame(said):
        turns = ({"type": "user", "message": {"role": "user", "content": MARK + "\n\nFrame it."}},
                 {"type": "assistant", "message": {"content": [{"type": "text", "text": said}]}})
        log.write_text("\n".join(map(json.dumps, turns)) + "\n", encoding="utf-8")
        try:
            return handoff.render_framing_blocks(*handoff.read_framing(".", "fxFix", "pw"))[-1]
        except lib.RolesError as e:
            return str(e)
    framed = "outcome: framed\njob: Build it.\nnostop: Stop.\n"
    refused = "outcome: refused\nrule: r\nactor: driver\nremedy: do x"
    got = lib.check_return("gov-prompt-writer", framed + ANSWERS[:-12] + "c" * 12, ".", ORDER)
    yield "answers-other-order", len(got) == 1 and got[0].startswith("answers — ")
    yield "answers-one-line", lib.check_return("gov-prompt-writer", "outcome: refused\n" + ANSWERS + "\nProse of no field."
                                                "\nrule: r\nremedy: do x\nactor: driver", ".", ORDER) == []
    yield "framed-lines-answers", frame(framed + ANSWERS) == "### framing:no-stop\n\nStop."
    yield "refused-lines", frame(refused).endswith("not framed: do x")
    yield "refused-lines-wrapped", "remedy — " in frame(refused + "\nand y")
    yield "refused-lines-answers", frame(refused + "\n" + ANSWERS).endswith("not framed: do x")
    yield "refused-lines-breaker", frame(refused + "\nbreaker: open\ncount: 2").endswith("not framed: do x")
log = pathlib.Path(tempfile.mkdtemp(dir=sys.argv[1])) / "agent-pw.jsonl"
log.with_suffix(".meta.json").write_text('{"agentType": "gov-prompt-writer"}', encoding="utf-8")
suite = (kit / "render_agents.py").read_text(encoding="utf-8")
for name, cut in CUTS.items():
    lib, handoff = load_cut(cut)
    if cut is None:
        gone = [case for case, _ok in read_cases(lib, handoff, log) if '"%s"' % case not in suite]
        print("plants: %s" % (", ".join(gone) or "all held"))
    miss = ["CUT NOT FOUND"] if lib is None else [case for case, ok in read_cases(lib, handoff, log) if not ok]
    print("%s: %s" % (name, ", ".join(miss) or "all ok"))
```

With the edit of §4 the probe prints these eight lines after its `plants:` line. At base `55f16d93` it
prints `none: refused-lines-answers, refused-lines-breaker`, says `CUT NOT FOUND` for the last two cuts,
and its `plants:` line names all seven cases (both PINNED 2026-12-24, the first from a scratch copy of the
kit holding the edit).

```
none: all ok
first-read: answers-other-order
one-line: answers-one-line
framed-read: framed-lines-answers
second-read: refused-lines, refused-lines-answers, refused-lines-breaker
join: refused-lines-wrapped
remedy-answers: refused-lines-answers
remedy-optional: refused-lines-breaker
```

- **AC1** — When `probe.py` runs, it prints `plants: all held` and `none: all ok`, and its `first-read`,
  `one-line` and `framed-read` lines read as above. The committed plants that hold it are
  `answers-other-order`, `answers-one-line` and `framed-lines-answers`.
  Red when: one of the three guards can be cut and its line reads `all ok`, or a plant has no row.
- **AC2** — When `probe.py` runs, its `second-read` and `join` lines read as above: a plain refusal gives
  its remedy, and a wrapped `remedy` is refused naming the field. The committed plants that hold it are
  `refused-lines` and `refused-lines-wrapped`.
  Red when: the second read is dropped and the message says `it gave no remedy`, or a wrapped tail is
  lost with no word.
- **AC3** — When `probe.py` runs, its `none` line reads `all ok` and its `remedy-answers` and
  `remedy-optional` lines read as above: a refusal whose `remedy` line is followed by its `answers` line,
  or by `breaker` and `count`, is refused with a message ending `not framed: do x`. The committed plants
  that hold it are `refused-lines-answers` and `refused-lines-breaker`.
  Red when: the second read leaves out either half, as it does at `55f16d93`, and the line joins `remedy`.

## 7. Gates

`roles render selftest` · `roles catalogue` · `roles render wiring` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `lexicon naming predicates` · `docs` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `memory hygiene` · `recall floor` · `recall floor arms`

New arm: tools/roles/render_agents.py · covers AC1 · arm 22's `answers-other-order` and `answers-one-line` and arm 24's `framed-lines-answers`, staged by the cuts `first-read`, `one-line` and `framed-read` · none
New arm: tools/roles/render_agents.py · covers AC2 · arm 24's `refused-lines` and `refused-lines-wrapped`, staged by the cuts `second-read` and `join` · none
New arm: tools/roles/render_agents.py · covers AC3 · arm 24's `refused-lines-answers` and `refused-lines-breaker`, staged by the cuts `remedy-answers` and `remedy-optional`, and both red on the base's `handoff.py` · none

The arms sit in the self-test the `roles render selftest` leg runs, which no role agent may run. The main
loop observes each plant red on its cut and green restored, in a clone, and records both. The self-test
then counts seven assertions more than at the base, DERIVED from its closing line. `recall floor` and
`recall floor arms` are named because their guards hold `memory/`. The bar runs once, at the push boundary.
The roles adopter self-test is held and no criterion here rests on it. No leg checks that a cut and its
plant stay paired after this unit.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.

## 10. Reuse audit

No reuse scout record names this unit, and no existing seam fits beyond the ones it extends in place:
`tools/roles/render_agents.py#check_return_arm` and `tools/roles/render_agents.py#check_framing_arm`, with
their helpers `write_agent_transcript` and `run_handoff_render`, and
`tools/roles/roles_lib.py#load_refusal_arm`, which already gives the arm's `fields` and `optional`. The
evidence is `git grep` for `read_framing` and `not framed` over `tools`, `help` and `skills`: one product
caller, one raise site, and arms 24 and 25 the self-test's renders through it, arm 25 only over framed
returns. The probe carries over the cases `answers`,
`other-order`, `refused` and `wrapped` of the spec of TOOL-dUncutBrief-2. The recall query returned the
review record, that spec and the ask `TOOL-dBoundRoles-113` on the breaker's fields, and no earlier plant.
The bug class to watch is `fixture-passes-by-finding-nothing`, which the two exact assertions of §4 answer.

Recall terms used: `python tools/memory-recall/query.py "Which committed plants hold the answers line and the refusal read of a prompt writer's key: value return?" --terms "read_framing extract_return_object load_refusal_arm answers-line work-order render-selftest framed-by plant seen-red refusal-arm remedy observed-by-claim"`
