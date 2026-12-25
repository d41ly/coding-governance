# TOOL-dUncutBrief-1 — a brief's limitations join the `reads` vocabulary, and each role that reads a brief is handed them

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base de682d1f · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dUncutBrief-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dUncutBrief-1-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dUncutBrief-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dUncutBrief-1-agent-ledger.md) | log | TOOL-dUncutBrief-2 TOOL-dUncutBrief-3 |
| [2026-12-24-build-TOOL-dUncutBrief-1-deviation-1.md](../build/2026-12-24-build-TOOL-dUncutBrief-1-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-dUncutBrief-1-seen-red.md](../build/2026-12-24-build-TOOL-dUncutBrief-1-seen-red.md) | log | TOOL-dUncutBrief-2 |
| [2026-12-24-build-TOOL-dUncutBrief-1-widen-1.md](../build/2026-12-24-build-TOOL-dUncutBrief-1-widen-1.md) | widen | — |
| [2026-12-23-prompt-TOOL-dUncutBrief-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dUncutBrief-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dUncutBrief-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dUncutBrief-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dUncutBrief-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dUncutBrief-1-brief.md) | research | TOOL-dUncutBrief-2 |
| [2026-12-24-prompt-TOOL-dUncutBrief-1-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dUncutBrief-1-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dUncutBrief-1-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dUncutBrief-1-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dUncutBrief-1-fold.md](../prompts/2026-12-24-prompt-TOOL-dUncutBrief-1-fold.md) | research | — |
| [2026-12-24-review-TOOL-dUncutBrief-1-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dUncutBrief-1-diff-review-round1.md) | diff-review | TOOL-dUncutBrief-2 |

<!-- /gen:spec-records -->

## 1. Goal

The kickoff's brief skeleton writes a `### Limitations` section that no role's `reads` can name, so
`handoff.py render` drops the owner's limits without a word. After this unit every role that reads a
brief is handed that section verbatim, or is told on its `Not supplied, optional:` line that the brief
has none.

## 2. Scope (IN)

- **S1** — `limitations` joins the `brief` family of `tools/roles/roles_lib.py#READ_FAMILIES`, after
  `non-goals`. Observed by AC1.
- **S2** — Each role file whose `reads` names a `field.brief.` key gains `field.brief.limitations?`,
  optional, directly after its `field.brief.non-goals` entry: `gov-architect`, `gov-builder`,
  `gov-planner`, `gov-researcher`, `gov-reviewer` and `gov-spec-writer`. Observed by AC1, AC2 and AC3.
- **S3** — The catalogue region of `tools/roles/README.md` is re-rendered, so the `reads` cell of those
  six rows holds the new key. Observed by AC1.
- **S4** — The `readers` list of the `log` row of `tools/memory-tree/record-kinds.toml` gains
  `brief:limitations` after `brief:non-goals`. Observed by AC1.
- **S5** — `tools/roles/adopt-roles.test.sh` gains arm 56, three assertions over every role that reads a
  brief, and its floor rises by three. Observed by AC4 for its presence; its red and green runs are the
  main loop's, on §7's `New arm:` line.
- **S6** — `help/roles.md` says which roles are handed the limitations and what a brief without them
  prints. Observed by AC5.

## 3. Non-goals (OUT)

- No edit to `tools/roles/handoff.py`. It already reads any sub-head by name (§4).
- No other sub-head of the brief. `### Reuse` already reaches a role through `task:reuse`.
- No check that a brief's sub-heads and the vocabulary agree. The next sub-head the kickoff adds can be
  dropped the same way, and nothing here reds on it.
- No change to the kickoff kit, its brief skeleton, or the prompts the workflow harnesses compose. A
  builder spawned by `tools/workflows/unattended-unit.js` is handed what that harness writes.
- No change to a role's body, `budget` or `return`.
- No kit version bump: the lander mints it. No merge and no push without the owner's explicit ask.

### Edges

none

## 4. Design

### The vocabulary

`READ_FAMILIES` is the closed vocabulary and stays one literal, because the tag index reads that
assignment from the committed blob (`tools/roles/roles_lib.py@3dadfa6d:44`). The `brief` row becomes:

```python
                 "brief": ("prompt", "goal", "items", "acceptance", "gates", "non-goals", "limitations"),
```

`READ_KEYS` derives from it, so the catalogue checker admits the key and the tag
`field.brief.limitations` resolves with no second edit. The key goes last because the brief skeleton
puts `### Limitations` after `### Non-goals` (`skills/session-kickoff/manifest-check.sh@1004ec15:170`).
A role's blocks render in the order of its `reads`, so a reader meets the limits right after the cut-line.

### Why the renderer needs no change

- `tools/roles/handoff.py#extract_brief_section` takes the first `### <sub-head>` under `## The brief`
  whose lowercase name is the key's field, up to the next `### ` or `## ` line, blank edges trimmed.
- `tools/roles/handoff.py#render_handoff` calls it for every wanted `brief:` key but `brief:prompt`. It
  writes the value under `### brief:limitations`, below its fact line and inside a fence longer than any
  backtick run the value holds. A `brief:` value is copied under both values of `roles.handoff-inputs`.
- An optional key that resolves to nothing joins the `Not supplied, optional:` line, and the render
  still succeeds.

### The key is optional in all six roles

`gov-spec-writer` requires its other six brief keys. It reads this one as optional, since many tracked
briefs hold no such section and a render over one of them must still exit 0.

### What an unfilled section reads as

| The section's body | Rendered as |
|---|---|
| any other text, `None.` included | the `### brief:limitations` block |
| the skeleton's `<every constraint the build must respect>`, untouched | not supplied |
| empty, or one bare placeholder word such as `none`, `n/a` or `tbd` | not supplied |
| no `### Limitations` heading | not supplied |

`tools/roles/handoff.py#check_placeholder` decides the middle rows. It ran over the live skeleton's own
section and answered true, and over `None.` and answered false (observed 2026-12-24). An unfilled
section and an absent one print the same line, so the line does not say which it was.

### The declarations and the generated files

| File | Edit | Written by |
|---|---|---|
| the six role files | `, field.brief.limitations?` after the `field.brief.non-goals` entry | hand |
| `README.md` of the roles kit | the `reads` cell of six rows | `python tools/roles/check_roles.py --write` |
| `record-kinds.toml` | one entry in the `log` row's `readers` | hand |
| the agent types and the role index under `.claude/` | none expected | `python tools/roles/render_agents.py --write` |

`tools/memory-tree/record_kinds.py#check_readers` refuses a reader key that is outside `READ_KEYS` or
that no role reads, so S1, S2 and S4 land in one commit.

The agent files do not move. `tools/roles/roles_lib.py#render_static_block` rendered the same bytes for
each of the six roles with the key added in memory (observed 2026-12-24), and an agent file carries no
`reads` line. So no role's `budget` is touched, which matters for `gov-builder` and `gov-spec-writer`,
whose agent files sit close under theirs. The builder still runs `render_agents.py --write`, and AC1
checks that it moved nothing.

### Arm 56

It is the next free number: the last arm at base is 55. The arm follows arm 22's shape: `build_fixture`,
then one Python block that imports the fixture kit and calls `render_handoff` in process. It uses only
what the prologue defines, so the prologue and this block run alone as a slice.

1. **The population is read, not typed.** The block walks `lib.load_roles` and keeps each role whose
   `reads` names any `brief:` key other than `brief:limitations`. Each kept role renders with its own
   `reads` filtered to the `brief:` family, as arm 22 filters them. An empty population fails all three
   assertions. A role added later that reads a brief and omits the limitations fails the arm by name.
2. **Filled.** The brief holds all seven sub-heads. The limitations value has a list, a nested item, a
   blank line and a three-backtick fence. Each task must hold a `### brief:limitations` block whose
   content is the value's exact bytes between two four-backtick lines. The block spells that fence
   itself and does not call `render_handed_fence`, so the arm shares nothing with what it checks.
3. **Absent.** The same brief without the section. Each render returns, holds no
   `### brief:limitations` heading, and names the key on its `Not supplied, optional:` line.
4. **Placeholder.** The section holds only the skeleton's `<…>` slot. The outcome is the absent one.

Each case prints one line, the case name, then `1`, or `0` and the roles that failed. One `check_arm`
reads each line. All three are red at base: no role there renders the block or names the key. The
suite's header paragraph gains a clause for arm 56, and the floor's comment block gains
`# +3 for arm 56 (TOOL-dUncutBrief-1).` above `FLOOR_ASSERTIONS`, which goes from 292 to 295 (PINNED at
base; if another unit moved it first, add three to the value found).

The arm's header comment states what it does not check: a limitations section holding a line that
starts with `### ` or `## `, which ends the section there, even inside a fence; the second of two
`### Limitations` headings, which is never read; and whether an agent obeys what it is handed.

### What the existing arms print after the change

| Arm | Its brief | After the change |
|---|---|---|
| 35 | none in its build | Unchanged. The builder's new key joins the `Not supplied, optional:` line, which the arm does not print. Its `gov-spec-writer` reads are replaced by `field.input.spec?`. |
| 51, first render | `### Non-goals` only | Unchanged: ``Handed above: `input:spec`, `card:route`, `brief:non-goals`.`` The key was not handed, so the item loop does not list it above. |
| 51, second render | `### Goal` only | The above line is unchanged. The not-supplied line reads `brief:non-goals` and then `brief:limitations`, and the arm matches the first with a glob on both sides. |
| 51, `item.build.tstrict` | `### Goal` only | Unchanged: it still refuses, naming `field.brief.non-goals`. |

This is read from the code, not run: the skip tests `handed_reads`, the keys whose block was handed
(`tools/roles/handoff.py@f1dfa650:1589`). Neither arm is edited. Arms 22 and 34 render the shipped spec
writer over briefs with no limitations and assert nothing about that line. Arm 36 replaces the role's
`reads` with its own list.

### The help page

In the handoff renderer's item of `help/roles.md`, after the sentence on `brief:prompt`, add: a role
that reads the brief is also handed its `### Limitations`, as its `brief:limitations` block, and when the
brief has none, or leaves the skeleton's placeholder there, the task names the key as not supplied.

### Files touched (estimate)

- `tools/roles/roles_lib.py`
- `tools/roles/agents/gov-architect.agent.md`
- `tools/roles/agents/gov-builder.agent.md`
- `tools/roles/agents/gov-planner.agent.md`
- `tools/roles/agents/gov-researcher.agent.md`
- `tools/roles/agents/gov-reviewer.agent.md`
- `tools/roles/agents/gov-spec-writer.agent.md`
- `tools/roles/README.md`
- `tools/roles/adopt-roles.test.sh`
- `tools/memory-tree/record-kinds.toml`
- `help/roles.md`
- `memory/project/shell-role.txt`
- `memory/builds/dUncutBrief/build/2026-12-24-build-TOOL-dUncutBrief-1-widen-1.md`
- `memory/builds/dUncutBrief/build/2026-12-24-build-TOOL-dUncutBrief-1-1-acceptance-ledger.md`
- `memory/builds/dUncutBrief/README.md`

No path here is in the kickoff manifest's `watch:` line, so no manifest re-stamp is owed.

### Alternatives rejected

- **Append the limitations to `brief:non-goals`.** One key would hand two sections, and its fact line
  would name neither.
- **Hand every sub-head the brief holds.** The vocabulary is closed on purpose, and a role would be
  handed sections its `reads` does not declare.

## 5. Production-readiness checklist

- security — The section is owner prose from a tracked brief, handed inside a fence, so a heading, fact
  or marker line it quotes is read as content. It now reaches six roles, so a secret written there would
  too; the charter's security rule guards the brief, and nothing here scans it.
- perf / scale — Each of the six tasks grows by the section's length. The render does no new read.
- error / empty / loading states — Absent, empty and placeholder sections all print the not-supplied
  line and exit 0 (AC3, arm 56).
- observability — The not-supplied line replaces today's silence.
- risks — The remote branch of build dFurnishedOrders rewrites much of this kit. Every edit is one
  entry in an existing list, one sentence or one appended arm, so a conflict stays small.
- testing — Arm 56, seen red at base and green at the unit as a slice. The whole suite is held and runs
  only on the owner's typed `slow suites:`, else it is named owed.
- migration — N/A: the key is additive and optional. An adopter's own role is unchanged until it names
  the key.
- user docs — `help/roles.md` (S6).

## 6. Acceptance criteria

- **AC1** — When the probe below runs from the repository root at the unit's head, it prints `ok []`;
  and after `python tools/roles/render_agents.py --write`, `git status --porcelain .claude/agents
  .claude/roles.json` prints nothing.
  Red when: the vocabulary, a role, a README row or the `log` row's `readers` lacks the key, holds it
  out of place, or a role holds it as required. At base it prints `red`, naming the vocabulary, the six
  roles and `record-kinds`.

  ```sh
  python -B - <<'PROBE'
  import pathlib, sys, tomllib
  sys.path.insert(0, "tools/roles")
  import handoff, roles_lib as lib
  key, before = "brief:limitations", "brief:non-goals"
  bad = [] if lib.READ_FAMILIES["brief"][-2:] == ("non-goals", "limitations") else ["vocabulary"]
  readme = pathlib.Path("tools/roles/README.md").read_text(encoding="utf-8").split("\n")
  for slot, role in lib.load_roles(handoff.KIT_DIR).items():
      line = role["keys"].get("reads", "")
      reads = [lib.parse_read_key(k) for k in line.split(",") if k.strip()]
      names = [k for k, _optional in reads]
      if any(k.startswith("brief:") for k in names):
          good = (key, True) in reads and names[names.index(key) - 1] == before
          shown = any(l.startswith("| `%s` |" % slot) and "| %s |" % line in l for l in readme)
          bad += ([] if good else [slot]) + ([] if shown else ["README " + slot])
  rows = tomllib.loads(pathlib.Path("tools/memory-tree/record-kinds.toml").read_text(encoding="utf-8"))["record-kind"]
  log = next(r["readers"] for r in rows if r["name"] == "log")
  bad += [] if key in log and log[log.index(key) - 1] == before else ["record-kinds"]
  print("ok" if not bad else "red", bad)
  PROBE
  ```

- **AC2** — When the render probe below runs with `BRIEF` set to this build's own brief,
  `memory/builds/dUncutBrief/prompts/2026-12-23-prompt-TOOL-dUncutBrief-1-brief.md`, and `WANT=handed`,
  it prints `handed ok []`: every role that reads a brief is handed the section's bytes, fenced.
  Red when: a role that reads a brief renders no `### brief:limitations` block, or one whose bytes differ
  from the brief's. At base it prints `handed red` and the six roles.
  cost: minutes, not seconds, for the six in-process renders. Run it in the background.

  ```sh
  BRIEF=<path> WANT=<handed|absent> python -B - 2>/dev/null <<'PROBE'
  import os, pathlib, sys
  sys.path.insert(0, "tools/roles")
  import handoff, roles_lib as lib
  root, brief, want = pathlib.Path(".").resolve(), os.environ["BRIEF"], os.environ["WANT"]
  text = lib.load_text(root / brief)
  body = text.split("\n### Limitations\n", 1)[1].split("\n### ", 1)[0].strip("\n") if want == "handed" else ""
  bad, seen = [], 0
  for slot, role in lib.load_roles(handoff.KIT_DIR).items():
      reads = [k.strip() for k in role["keys"].get("reads", "").split(",") if k.strip()]
      keys = [k for k in reads if lib.parse_read_key(k)[0].startswith("brief:")]
      if not keys:
          continue
      seen += 1
      task = handoff.render_handoff(root, "memory", lib.resolve_charter_path(root), slot, {"reads": ", ".join(keys)},
                                    "dUncutBrief", "TOOL-dUncutBrief-1", None, {"prompt": brief}, None)[2]
      parts = task.split("\n### brief:limitations\n\n", 1)
      block = parts[1].split("\n### ", 1)[0] if len(parts) == 2 else ""
      line = next((l for l in task.split("\n") if l.startswith("Not supplied, optional: ")), "")
      good = "\n\n```\n%s\n```" % body in block if want == "handed" else not block and "`brief:limitations`" in line
      bad += [] if good else [slot]
  print(want, "ok" if seen and not bad else "red", bad)
  PROBE
  ```

- **AC3** — When the same probe runs with `WANT=absent` and `BRIEF` set to
  `memory/builds/dWitnessedBar/prompts/2026-11-22-prompt-TOOL-dWitnessedBar-1-check25-brief.md`, a tracked
  brief that holds the other six sections and no `### Limitations`, it prints `absent ok []`: every
  render returns, holds no block and names `brief:limitations` on its `Not supplied, optional:` line.
  Red when: a role requires the key, so its render raises, or leaves it unnamed. At base it prints
  `absent red` and the six roles.
  cost: as AC2.

- **AC4** — When `grep -c 'check_arm "arm 56 ' tools/roles/adopt-roles.test.sh` runs, it prints 3, and
  the `FLOOR_ASSERTIONS=` line is three above the value the unit's parent commit holds.
  Red when: an assertion is missing, or the arm lands without raising the floor, so a skipped arm would
  pass unseen.

- **AC5** — When `grep -c 'brief:limitations' help/roles.md` runs, it prints at least 1, and the
  sentence says both what is handed and what an absent or unfilled section prints.
  Red when: the page still names `brief:prompt` as the brief's one described block.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `record-kinds` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `memory hygiene` · `lexicon naming predicates` · `docs` · `spawn-guard self-test` · `unattended-build self-test` · `policy fixtures` · `recall floor` · `recall floor arms` · `roles adopter self-test`

The full bar runs once, at the push boundary. `roles adopter self-test` is held: it runs only on the
owner's typed `slow suites:`, else it is named owed. `spawn-guard self-test`, `unattended-build
self-test` and `policy fixtures` are named because their guards hold `tools/roles/roles_lib.py`; none
of them reads the new key. `recall floor` and `recall floor arms` are named because their guards hold
`memory/`, where the shell-role ledger lies. No leg but the adopter self-test renders a brief's limitations.

New arm: tools/roles/adopt-roles.test.sh · covers AC2 AC3 · the unit's base, where no role reads the key, so all three assertions fail; run as a slice of the prologue plus arm 56 · FLOOR_ASSERTIONS, plus 3

## 8. Open questions

none. The brief fixes the key's name, the six roles and that it is optional. The task fixes its place
after `non-goals`.

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-24 · §4 Files touched (estimate) · §7 · folds `2026-12-24-build-TOOL-dUncutBrief-1-deviation-1`
  by the fold record `2026-12-24-prompt-TOOL-dUncutBrief-1-fold`: the list gains the four paths the build
  also moved under `memory/`, and the leg line gains the two legs whose guards the ledger path trips. No
  scope item, criterion or fork moves.

## 10. Reuse audit

No reuse scout record names this unit. The seam is the closed vocabulary,
`tools/roles/roles_lib.py#READ_FAMILIES`, with the reader that already takes any sub-head by name,
`tools/roles/handoff.py#extract_brief_section`. TOOL-dPavedRoad-3 added `brief:prompt` through the same
vocabulary, and arm 22, its arm, is the shape arm 56 follows. A tree-wide grep for `brief:non-goals` and
`brief.non-goals` outside the build folders found the sibling key in the six role files, the roles README,
`record-kinds.toml` and the adopter suite, and nowhere else; `READ_FAMILIES` holds it as a bare name. That
is the edit set of §4. No existing seam fits the arm better than a new one: arm 22 reads one role.
KICK-aRoutedQuill-1 gave the brief its `### Limitations` sub-head.

Recall terms used: `python tools/memory-recall/query.py "why does a brief's limitations section never reach a role's rendered work order" --terms "brief limitations reads handoff render role spec-writer builder non-goals parse_read_key READ_FAMILIES sub-head optional" --k 12`
