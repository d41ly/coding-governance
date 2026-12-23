# TOOL-dUncutBrief-2 — a `text` field of a `key: value` return is read with every line it was written with

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base de682d1f · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dUncutBrief-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dUncutBrief-1-agent-ledger.md) | log | TOOL-dUncutBrief-1 TOOL-dUncutBrief-3 |
| [2026-12-24-build-TOOL-dUncutBrief-1-seen-red.md](../build/2026-12-24-build-TOOL-dUncutBrief-1-seen-red.md) | log | TOOL-dUncutBrief-1 |
| [2026-12-24-build-TOOL-dUncutBrief-2-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dUncutBrief-2-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dUncutBrief-2-deviation-2.md](../build/2026-12-24-build-TOOL-dUncutBrief-2-deviation-2.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dUncutBrief-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dUncutBrief-1-brief.md) | research | TOOL-dUncutBrief-1 |
| [2026-12-23-prompt-TOOL-dUncutBrief-2-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dUncutBrief-2-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dUncutBrief-2-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dUncutBrief-2-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dUncutBrief-2-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dUncutBrief-2-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dUncutBrief-2-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dUncutBrief-2-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dUncutBrief-2-fold.md](../prompts/2026-12-24-prompt-TOOL-dUncutBrief-2-fold.md) | research | — |
| [2026-12-24-review-TOOL-dUncutBrief-1-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dUncutBrief-1-diff-review-round1.md) | diff-review | TOOL-dUncutBrief-1 |

<!-- /gen:spec-records -->

## 1. Goal

`tools/roles/roles_lib.py#extract_return_object` keeps one line per field of a return written as
`key: value` lines and drops the rest in silence, so a framing's stop list reaches the role as its
opening words. After this unit a `text` field holds every line up to the next field, and a framing
that would still lose a line is refused with the line named.

## 2. Scope (IN)

- **S1** — On its `key: value` path `tools/roles/roles_lib.py#extract_return_object` reads a `text`
  field as its opening line plus the lines that follow it, by the walk §4 "The walk" gives. The JSON
  paths and the one-line fields read as today. Observed by AC1 and AC3.
- **S2** — The second item the function returns, empty today beside an object, names the non-blank
  lines that belong to no field. Observed by AC2.
- **S3** — `tools/roles/handoff.py#read_framing` reads a framing under the prompt writer's own fields
  and `answers`, reads the refusal arm's fields only for a return that is not `framed`, and refuses a
  framing whose read left a line out. Observed by AC1, AC2 and AC4.
- **S4** — `tools/roles/roles_lib.py#check_return`, given a work order, reads `answers` beside the
  template on its first read, so a lines return naming another work order is refused as its JSON twin
  is. Observed by AC4.
- **S5** — The authored-line rule reaches continuation lines: a heading, a fact line, a marker line, a
  `Framed by:` line or a never-closed fence inside a framing field refuses the render. No line of
  `tools/roles/roles_lib.py#check_authored_lines` changes. Observed by AC2.
- **S6** — The self-test arm for framings gains the four plants §7 declares, and the return arm gains
  one. Observed by AC1, AC2 and AC3, whose probe stages the same returns.
- **S7** — The docstrings of the three functions, the module docstring of `tools/roles/handoff.py`,
  `tools/roles/README.md` and `help/roles.md` say the new rule. Observed by AC5.

## 3. Non-goals (OUT)

- No change to a JSON return. A `key: value` return that quotes a fenced `json` block is still read
  from that block alone.
- No `list` field from lines. A template holding one is still read from JSON alone, or under the
  refusal arm, whose shape holds none.
- No refusal by `check_return` of a line that belongs to no field. 3 of the 4 reuse scout returns of
  this form on node d hold such lines (PINNED 2026-12-24), and refusing them would send each back.
- No change to `tools/loop/placement.py#read_scout_return`, which reads lines with its own loop.
- No new option, policy key or field type, and no edit to a role's `return` template.
- No kit version bump; the lander mints it. The held `tools/roles/adopt-roles.test.sh` is not edited.

### Edges

none

## 4. Design

### The walk

The loop over unfenced lines becomes a loop over every line, which knows which lines sit in a fence:

```python
    unfenced = {n for n, line in read_unfenced_lines(text) if line is not None}
    found, held, left = {}, None, []
    for n, line in enumerate(text.split("\n"), 1):
        m = RETURN_LINE_RE.match(line.strip()) if n in unfenced else None
        name = m.group(1) if m and m.group(1) in kinds else None
        if name and name not in found:
            value = m.group(2)
            found[name] = int(value) if kinds[name] == "int" and re.fullmatch(r"-?[0-9]+", value) else value
            held = name if kinds[name] == "text" and name != "answers" else None
        elif held and not name:
            found[held] += "\n" + line
        else:
            held = None
            left += [n] if line.strip() else []
```

`held` names the `text` field that is open. After the loop, blank lines at either end of a string value
are cut by one new pattern, `RETURN_EDGE_RE`, beside `RETURN_LINE_RE`. A value on one line holds no
newline, so the pattern never touches it. Every other byte of a continuation line is kept, its indent
included. The function returns `found` and either an empty string or
`line(s) <n>, <n> of the reply belong to no field`.

What each kind of line does:

| Line | Inside an open `text` field | With no `text` field open |
|---|---|---|
| names a field of the shape not yet found, outside a fence | ends the value and opens that field | opens that field |
| names a field already found, outside a fence | ends the value; the line is left out and named | left out and named |
| blank | kept, and cut only at the value's ends | ignored |
| fence line, or a line inside a fence | kept whole, and names no field | left out and named |
| a word and a colon naming no field of the shape | kept | left out and named |
| any other prose | kept | left out and named |

`answers` is typed `text` by its callers and is one line by its grammar, `ANSWERS_VALUE_RE`, so it never
opens a value. Without that rule a refusal carrying `answers` above `rule` would read, in
`check_return_file`, as a work order name three lines long.

### The two callers that change

`check_return` hands its first read `template` plus `("answers", "text", True)` when `work_order` is
given. Its defect code already grades `answers` when the object holds one. The second read, under the
refusal arm's shape, is unchanged and already names `answers`.

`read_framing` makes its read under the template and `answers`. It keeps today's read, the template
plus the arm's fields, for a return whose `outcome` is not `framed`, where it wants `remedy`. When the
framed read names left-out lines it raises `RolesError` with that text, before `job` and `nostop` are
looked for.

### Every reader, and what it sees

The direct callers are the six rows naming a call, found by
`git grep -n extract_return_object -- tools skills` at base `de682d1f`.

| Reader | After the change |
|---|---|
| `tools/roles/roles_lib.py#check_return`, first read | whole `text` values, and `answers` when a work order is given. A field whose text starts on the next line passes, where today it is refused as empty |
| `tools/roles/roles_lib.py#check_return`, refusal read | `rule`, `remedy` and `actor` with their continuation lines, so `check_refusal_arm` refuses a wrapped one, naming the field. Today the tail is lost and the refusal passes |
| `tools/roles/handoff.py#read_framing` | whole framing fields, or a refusal naming the left-out lines |
| `tools/roles/handoff.py#check_return_file` | the same `answers` value as today; its defects are `check_return`'s |
| `tools/roles/handoff.py#print_refusal_route` | as the refusal read above: a wrapped arm field exits 1 naming it, and is not routed |
| `tools/roles/handoff.py`, `check-return-file --object` | no change: its shape is empty, so only a JSON return reads as an object |
| `tools/roles/handoff.py#render_framing_blocks`, through `read_framing` | each field verbatim. A `population` of lines is now counted against `FRAME_LIST_BOUND`, and its overflow line says what it cut |
| the stop hook `tools/roles/return-check.sh`, through `check_return` | the verdicts of the first two rows. The record keeps defects, never values |
| `tools/loop/placement.py#check_scout_return`, through `check-return-file` | the verdict alone. For lines it then reads the file itself, and `read_scout_return` refuses any line that is no `key: value` of its keys |

### Measured over real returns

A prototype of this design was run beside today's code over every role agent transcript on node d.
PINNED 2026-12-24 by a scratch comparison, 176 returns are `key: value` lines:

- 98 are framings. 95 read to the same object, and 3 gain lines they lost: two in `nostop`, one in
  `added`. None of the 98 is refused by S3. The brief counted two on 2026-12-23.
- `check_return`'s defects are the same for 173. The other 3 are reuse scout returns whose fields open
  on the line below their name; they go from refused to valid.
- No refusal and no `answers` line changes its verdict.

One of the three regained tails is a sign-off, not a condition: "(This is the same report as the
earlier hand-back call". F1 weighs that.

### What this does not check

- A continuation line that opens with a field's name and a colon, such as `reason: the bar is red`
  inside an orientation's `evidence`, still ends the value and opens that field. In a framing the four
  names are `job`, `population`, `added` and `nostop`.
- `check_return` does not report left-out lines, so a stop hook passes a framing that `read_framing`
  then refuses. The driver sees the refusal at the render.
- Whether a joined line was meant for the field it follows.
- Prose outside the `json` block of a JSON return, which is dropped as today.

### Migration

None. No stored file holds an object this function read; `.git/return-check/` holds defect lines.

### Rollout

No switch. A revert of the unit's commit restores the old read.

### Inventory

- `RETURN_EDGE_RE`, a module constant of `tools/roles/roles_lib.py`, beside `RETURN_LINE_RE`.
- Plant names in `tools/roles/render_agents.py`: `framed-lines`, `framed-lines-mixed`,
  `framed-lines-forged`, `framed-lines-left` and `return-one-line`.

No function, flag, policy key or record kind is minted.

### Files touched (estimate)

- `tools/roles/roles_lib.py`
- `tools/roles/handoff.py`
- `tools/roles/render_agents.py`
- `tools/roles/README.md`
- `help/roles.md`
- `memory/builds/dUncutBrief/build/2026-12-24-build-TOOL-dUncutBrief-2-1-acceptance-ledger.md`, the
  acceptance ledger, which the pass writes
- `memory/builds/dUncutBrief/README.md` and
  `memory/builds/dUncutBrief/spec/2026-12-23-spec-TOOL-dUncutBrief-2.md`, this spec, whose generated
  blocks the pass re-renders
- `memory/LIVE.md`, generated, which drops the build's row

In the README, the return check's paragraph gains the continuation rule, and the framing paragraph
gains the left-out refusal. In `help/roles.md`, step 5 gains one sentence naming both. Unit
`TOOL-dUncutBrief-1` edits other lines of the first and fourth file and is built first.

### Alternatives rejected

- Asking the prompt writer for JSON alone. It moves the loss to whoever forgets, and 98 framings came
  as lines.
- A second reader for framings. It would be a second answer to what a return says; `check_return` and
  `read_framing` must read one object.

## 5. Production-readiness checklist

- security — a framing field is placed unfenced in a task. More of the author's lines now reach it, and
  `check_authored_lines` grades every one before it is placed (S5).
- perf / scale — one pass over the reply, as today.
- error / empty / loading states — an empty value stays an empty string and is refused as today. A
  reply naming no field returns the same reason.
- observability — a render refusal names the line numbers of the reply.
- risks — a refusal with prose after its `actor` line passes today and is sent back after. No return
  on node d is one (PINNED 2026-12-24).
- testing — five plants in the render self-test, a leg of the bar.
- migration — N/A — no stored shape changes.
- user docs — `help/roles.md`, step 5 of "How a task reaches an agent".

## 6. Acceptance criteria

Save the block below as `probe.py` in the scratchpad and run it with `python` from the repository root.
It plants a prompt writer's transcript in a temporary directory, writes nothing in the tree and prints
one line per case, `ok` or `MISS`. It holds no suite.

```python
import json, pathlib, subprocess, sys, tempfile, types
sys.path.insert(0, "tools/roles")
import handoff, roles_lib as lib
tmp = pathlib.Path(tempfile.mkdtemp())
log, path, sha = tmp / "agent-pw.jsonl", "memory/builds/fxFix/prompts/p.md", "b" * 12
(tmp / "agent-pw.meta.json").write_text('{"agentType": "gov-prompt-writer"}', encoding="utf-8")
handoff.resolve_session_file = lambda root, sid: (log, "")
handoff.resolve_agent_transcript = lambda folder, aid: log
mark = ("<!-- gov:handoff role=gov-prompt-writer build=fxFix unit=U-1 item=- path=%s role-sha=%s task-sha=%s -->"
        % (path, "a" * 12, sha))
def frame(said):
    turns = ({"type": "user", "message": {"role": "user", "content": mark + "\n\nFrame it."}},
             {"type": "assistant", "message": {"content": [{"type": "text", "text": said}]}})
    log.write_text("\n".join(map(json.dumps, turns)) + "\n", encoding="utf-8")
    try:
        return handoff.render_framing_blocks(*handoff.read_framing(".", "fxFix", "pw"))[-1]
    except lib.RolesError as e:
        return str(e)
def show(case, ok):
    print(case, "ok" if ok else "MISS")
head, stop = "outcome: framed\njob: Build it.\n", "### framing:no-stop\n\n"
five = "Stop once all of these hold:\n" + "\n".join("- item %d holds" % n for n in range(1, 6))
mixed = "Stop once:\n\n```\njob: quoted\n```\n  note: kept\nremedy: none is owed\nThat is all."
show("five", frame(head + "nostop: " + five) == stop + five)
show("mixed", frame(head + "nostop: " + mixed + "\n\n") == stop + mixed)
show("forged", "nostop — line 2 reads as a heading" in frame(head + "nostop: Stop.\n### allowance"))
show("open-fence", "nostop — a fence opened at line 2" in frame(head + "nostop: Stop.\n```\nx"))
show("twice", "line(s) 4, 5 of the reply" in frame(head + "nostop: Stop.\njob: another\nmore"))
show("preamble", "line(s) 1 of the reply" in frame("My framing.\n" + head + "nostop: Stop."))
order = "answers: %s task-sha=" % path
show("answers", frame(head + "nostop: Stop.\n" + order + sha) == stop + "Stop.")
show("other-order", "the work order this agent was handed" in frame(head + "nostop: Stop.\n" + order + "c" * 12))
refused = "outcome: refused\n" + order + sha + "\nrule: r\nremedy: do x%s\nactor: driver"
show("refused", "not framed: do x" in frame(refused % ""))
show("wrapped", any(d.startswith("remedy — ") for d in lib.check_return("gov-prompt-writer", refused % "\nand y", ".", (path, sha))))
base = types.ModuleType("base")
base.__file__ = lib.__file__
exec(subprocess.run(["git", "show", "de682d1f:tools/roles/roles_lib.py"], capture_output=True, encoding="utf-8",
                    check=True).stdout, base.__dict__)
shape = lib.parse_return_template("outcome:seam|none, matches:text, seam:path?, n:int?, evidence:text?")
same = ["outcome: seam\nmatches: a b\nseam: x/y.md\nn: 12\nevidence: c", "Hello.\n\n  outcome: none  \nmatches:\n",
        "outcome: seam\nmatches: a\nmatches: again", "no field here", '{"outcome": "seam"}',
        'matches: z\n```json\n{"outcome": "seam"}\n```\nmore']
show("one-line", all(lib.extract_return_object(t, shape)[0] == base.extract_return_object(t, shape)[0] for t in same))
```

At base `de682d1f` the cases `answers`, `refused` and `one-line` print `ok` and the other eight print
`MISS`. With the prototype of §4 all eleven print `ok` (both PINNED 2026-12-24).

- **AC1** — When `probe.py` runs, `five` and `mixed` print `ok`: `### framing:no-stop` holds the opening
  words and all five items, and a second value keeps its blank line, its closed fence quoting a `job:`
  line, an indented `note:` line, a `remedy:` line and closing prose.
  Red when: the reader keeps the opening line alone, or a fenced or refusal-arm line ends the value.
- **AC2** — When `probe.py` runs, `forged`, `open-fence`, `twice` and `preamble` print `ok`: the render
  is refused naming `nostop` and line 2 for the first two, and the reply's left-out lines for the others.
  Red when: a continuation line skips the authored-line rule, or a line is dropped with no word.
- **AC3** — When `probe.py` runs, `one-line` prints `ok`: six returns with no continuation line, two of
  them JSON, read to the object the function at `de682d1f` reads.
  Red when: a one-line value is trimmed, joined or retyped, or a repeated field's second line wins.
- **AC4** — When `probe.py` runs, `answers`, `other-order`, `refused` and `wrapped` print `ok`: an
  `answers` line stays out of `nostop`, one naming another work order is refused, a refusal in lines
  gives its `remedy`, and a wrapped `remedy` is a defect naming the field.
  Red when: `answers` opens a value, or `read_framing` stops reading the arm's fields.
- **AC5** — When `grep -c 'belong to no field' tools/roles/README.md help/roles.md` runs, it prints a
  count of at least 1 for each file. Both print 0 at `de682d1f`.
  Red when: either page is left stating the old read.
  figure: the counts are DERIVED at observation time.

## 7. Gates

`roles render selftest` · `roles catalogue` · `roles render wiring` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `lexicon naming predicates` · `docs` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `writing practice (records and units)` · `recall floor` · `recall floor arms`

New arm: tools/roles/render_agents.py · covers AC1 AC2 · arm 24's four plants, each a lines return handed back by a prompt writer: `framed-lines` (five items), `framed-lines-mixed`, `framed-lines-forged` and `framed-lines-left`; each fails on the reader at de682d1f · none
New arm: tools/roles/render_agents.py · covers AC3 · arm 22's `return-one-line`, literal objects for one-line returns; it passes at de682d1f by design, and its failing case is staged by letting a repeated field's line join the open value · none

Both arms sit in the self-test the `roles render selftest` leg runs. This pass could not run it, since
the role guard keeps that leg from a spec writer, so the main loop observes the four framing plants red
on today's reader and green at the unit. The roles adopter self-test runs only on the owner's typed
`slow suites:`, else it is named owed. No leg checks that a joined line belongs to its field.

## 8. Open questions

The owner delegated this build's spec, so each fork is resolved by the decision principles.

- **F1 — Does prose after the last field join that field, or is it refused?**
  (a) It joins. Nothing is lost, and a sign-off becomes visible text in the block. (b) It is refused.
  The reader cannot tell prose from an unmarked list line or a wrapped sentence, so it would refuse
  real conditions too. Recommendation: (a). One framing on node d would carry a stray sign-off, which a
  reader can see and set aside.
  RESOLVED (agent, 2026-12-24, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Does a line naming a refusal-arm field end a value?**
  (a) Only when the return is read as a refusal. `check_return` already reads the arm's shape for
  `outcome: refused` alone, and `read_framing` follows it. (b) Always. Then a stop list line opening
  with `remedy:` leaves the block in silence, unless every reader also refuses it. (c) Never, which
  breaks a refusal written as lines. Recommendation: (a). A wrapped `rule`, `remedy` or `actor` is then
  refused by the arm's one-line rule, which names the field.
  RESOLVED (agent, 2026-12-24, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F3 — What do a blank line, a fenced block and a line opening with a word and a colon each do?**
  (a) Each is kept as written: blank lines are cut at the value's ends only, a fence is kept with its
  own lines and hides field names as today, and a word and a colon end a value only when the word is a
  field of the shape. A fence left open takes the rest of the reply and is refused in a framing.
  (b) A blank line ends the value. Three reuse scout returns and `mixed` show text after one, and it
  would be lost. (c) Any word and a colon ends the value, which loses a `note:` line.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-24, delegated): (a).
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18
- **F4 — What becomes of a line that belongs to no field: one before the first field, one after a
  one-line field, or a field named twice?**
  (a) The object is read as today, the reader names the lines, and `read_framing` refuses on them.
  (b) `check_return` refuses too, which sends back 3 of the 4 reuse scout returns on node d. (c) A second
  naming line joins the open value, which changes the object of a one-line return that repeats a field.
  (d) They are dropped as today, in silence. Recommendation: (a). None of the 98 framings on node d is
  refused by it.
  RESOLVED (agent, 2026-12-24, delegated): (a).
  options: (a) > (b) > (c) > (d) · pick: (a) · admitted-by: principle.p18
- **F5 — Is `answers`, which callers type as `text`, read over several lines?**
  (a) No: it is one line, and `check_return` reads it beside the template when a work order is given.
  (b) Yes, and a refusal with `answers` above `rule` stops resolving its work order.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-24, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · §4 Files touched · §7 · folds
  2026-12-24-build-TOOL-dUncutBrief-2-deviation-2 by the fold record
  2026-12-24-prompt-TOOL-dUncutBrief-2-fold: the list gains the acceptance ledger, the build README,
  this spec and `memory/LIVE.md`, which the closing pass writes, and §7 names `recall floor` and
  `recall floor arms`, whose guards the added paths trip. No mechanism changes.

## 10. Reuse audit

No reuse scout record names this unit, and no existing seam fits beyond the one this unit extends in
place, `tools/roles/roles_lib.py#extract_return_object`. The evidence is `git grep` over `tools` and
`skills`: every reader of a lines return but one goes through that function. The exception,
`tools/loop/placement.py#read_scout_return`, refuses any line that is no `key: value`, so it holds no
continuation rule to share. The unit also reuses `read_unfenced_lines` for fences and
`check_authored_lines` for placed text. The recall query found the asks on hand-back transport,
`TOOL-dReboundCard-2` and `TOOL-dFreeFlow-10`, and none on lost lines.

Recall terms used: `python tools/memory-recall/query.py "How is a prompt writer's key: value return read, and what may a framing field drop or refuse?" --terms "extract_return_object check_return read_framing render_framing_blocks framed-by nostop check_authored_lines refusal-arm SubagentHandback key-value-return continuation-line framing-field"`
