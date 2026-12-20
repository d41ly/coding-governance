# TOOL-dWellOiledMachine-975 — the roles kit's two read verbs: `handoff.py stage-rows <harness>` and `handoff.py agents --run <run-id> --json`

**Status:** CLOSED · rev-1 · 2026-12-13 · node a · Tier-2 · base 0cd1cefe · streams tooling · order 32 · closes TOOL-dBoundRoles-112
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-975-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-975-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-975-deviation-1618.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-975-deviation-1618.md) | deviation | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-975-1-prompt-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-975-1-prompt-writer.md) | log | — |
| [2026-12-13-prompt-TOOL-dWellOiledMachine-975-2-spec-writer.md](../prompts/2026-12-13-prompt-TOOL-dWellOiledMachine-975-2-spec-writer.md) | log | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

Units 7, 9, 19, 30, 43, 45 and 54 read a harness's stage rows and a Workflow run's started agents
through two roles-kit verbs this build asked of dBoundRoles, and neither exists at the base. Unit 7's
builder handed its spec back for that reason (run wf_e18ec9c8-e01). This unit builds both, as thin
CLIs over the functions that already return the data. `handoff.py stage-rows <harness>` answers
TOOL-dBoundRoles-112's accept line, the verb TOOL-dWellOiledMachine-43 §8 F3 and F6 resolved to ask
for. `handoff.py agents --run <run-id> --session <file> --json` answers TOOL-dWellOiledMachine-30 §8
F3 (b), an ask that was never filed in dBoundRoles' BACKLOG.

## 2. Scope (IN)

- **S1** — The harness selector. The predicate `print_harness_args` holds inline, a workflow whose
  `harness` value carries a `/`-bearing token whose file name without extension is `harness`, moves to
  the new `derive_harness_workflows(workflows, harness)` in `tools/roles/handoff.py`. It returns the
  matching composed workflow entries in table order, and raises `RolesError` with the existing text
  `no workflow's harness is the script <harness>` when none matches. `print_harness_args` calls it
  and keeps its union and its two-role refusal. Observed by AC3, AC4.
- **S2** — The verb `handoff.py stage-rows <harness>`, `print_stage_rows(harness, root)`. It reads
  `load_composition(root)`'s workflows through `derive_harness_workflows`, and prints one line of
  sorted JSON through `write_json_line`, keyed by workflow name (§4 "The stage-rows line"). Each
  entry's `driver` is the entry's own. Its `order` is `roles_lib.read_workflow_order(KIT_DIR)`'s
  value for the name, or `null` where the loop definition places none. Its `keys` map each stage key
  to its `role`, `fan` and `cap` from `roles_lib.derive_stage_rows(entry,
  roles_lib.load_workflow_kinds(KIT_DIR))`, so a row's kind default applies. The verb joins `main`'s
  `harness-args` branch: the same root, exit 1 on a `RolesError` naming it. Observed by AC1, AC2, AC3.
- **S3** — The run's agents, read once. The journal branch of `print_agent_lines` reads its run
  through the new `load_run_agents(session_dir, run_id)`, which holds what that branch holds inline
  today: the journal path beside the run's transcripts, the refusal `run <id> has no journal: <path>
  is absent`, `load_run_journal`, and each started agent's transcript. The nested `load_resolved`
  moves to module level as `load_agent_record(session_dir, agent_id, run_id=None)`, which the
  `--handoff` branch and `load_run_agents` both call. It returns `[(journal entry, transcript record)]`
  in journal order. Observed by AC5, AC7.
- **S4** — The flag `handoff.py agents --run <run-id> --json`, `print_agent_objects(root, session_arg,
  run_id)`. For each pair `load_run_agents` returns it prints one line of sorted JSON through
  `write_json_line`: `id`, the journal's `label`, the transcript's `type`, `effort` and `tokens`, as
  read and unrendered (§4 "The agents object"). `main` runs it beside `agent-return`, before the conf,
  charter and role index are read, since it reads none of them. `--json` with `--handoff` or with
  `--write` is a usage refusal, exit 2. No session file exits 2 and no run journal exits 1, as the
  text form does. Observed by AC5, AC6.
- **S5** — The kit's words. The usage block of `tools/roles/handoff.py`'s docstring gains both forms.
  Its verb paragraphs, its exit-code paragraph and its WHAT THIS DOES NOT CHECK paragraph state each,
  and `help/roles.md` names both verbs (§4 "The help page"). Observed by AC8.
- **S6** — The fixture cases. `tools/roles/adopt-roles.test.sh` arm 30 gains the stage-rows case and
  arm 9 the agents `--json` case (§7). Observed by AC1, AC5.

## 3. Non-goals (OUT)

- No new reader of `tools/roles/workflows.toml`, of the loop definition or of a run journal. S2 calls
  `load_composition`, `load_workflow_kinds` and `read_workflow_order`, and S3 moves the existing
  calls of `load_run_journal` and `load_agent_transcript`; none of them is copied.
- No `stage` field. `tools/roles/workflows.toml` refuses a `stage` key as unknown, and the order is
  the loop definition's (TOOL-dWellOiledMachine-43 §8 F6).
- No `--json` form for `--handoff`. Every reader the brief names reads a harness run.
- No fallback for an absent effort or type. A transcript that records none prints `null`.
- No edit to specs 30, 43 and 54. Each one's builder finds the verbs built and folds the citation by
  `doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`. Spec 7's revision to rev-7 is a separate pass of the same brief.
- No hands-off edge to a reader whose spec does not yet name this unit. The reciprocity join reds an
  edge whose sibling declares no mirror, so each of units 9, 19, 30, 43, 45 and 54 declares its
  consumes-from edge when its spec folds the citation, and this spec gains the mirror in that fold.
- No write in dBoundRoles' folder. TOOL-dBoundRoles-112 is closed by this spec's `closes` verb.

### Edges

- **hands-off** `TOOL-dWellOiledMachine-7` — `handoff.py stage-rows`, which its S1 and S6 run, and `handoff.py agents --run <run-id> --session <file> --json`, which its S7 runs, each as a bounded subprocess
- **consumes-from** external — the roles kit's landed `derive_stage_rows`, `load_workflow_kinds`, `read_workflow_order`, `load_run_journal` and `load_agent_transcript` (TOOL-dBoundRoles-16, TOOL-dBoundRoles-22, TOOL-dDeclaredLoop-1, TOOL-aOrientedCast-25)

## 4. Design

### Evidence

- `print_harness_args` matches a workflow by the file-name stem of each `/`-bearing token of its
  `harness` value, unions `derive_stage_map` over the matches, and raises `RolesError` naming the
  script when none matches (`tools/roles/handoff.py#print_harness_args`). `main` runs it, with
  `stage-efforts` and `role-efforts`, from the working directory's git toplevel, and prints a
  `RolesError` as `handoff: <text>` with exit 1 (`tools/roles/handoff.py#main`).
- `derive_stage_rows(entry, kinds)` is the one place a stage row's `fan` and `cap` default from its
  kind row; with `kinds` `{}` it applies none (`tools/roles/roles_lib.py#derive_stage_rows`).
  `derive_stage_map` passes `{}`, so the key-to-role map carries no `fan` or `cap`
  (`tools/roles/roles_lib.py#derive_stage_map`). `check_roles.py` passes
  `load_workflow_kinds(kit_dir)` (`tools/roles/check_roles.py`, R9's stage-row walk).
- `read_workflow_order(kit_dir)` returns `{workflow name: order}` from the loop definition, 0 for an
  any-time workflow, and raises `RolesError` when no loop kit reads
  (`tools/roles/roles_lib.py#read_workflow_order`). The header of `tools/roles/workflows.toml` says R6
  refuses a `stage` or a `step` key there.
- `load_run_journal(path)` returns one `{"id", "label", "returned", "failed", "result"}` per `started`
  entry in journal order (`tools/roles/handoff.py#load_run_journal`). `load_agent_transcript(path)`
  returns `type` from the meta, `effort` from the last assistant record carrying one, and `tokens` as
  an integer, the sum over distinct message ids of the largest `output_tokens`, each `None` when
  nothing records it (`tools/roles/handoff.py#load_agent_transcript`).
- `print_agent_lines` holds the journal read inline in its `--run` branch, and the transcript read in
  the nested `load_resolved` both branches call (`tools/roles/handoff.py#print_agent_lines`). It
  needs the charter's `agent` and `returned` shapes and the role index, which `main` requires before
  the `agents` branch runs (`tools/roles/handoff.py#main`).
- The rendered line no longer falls back to the role file's `effort:`. TOOL-dWellOiledMachine-30 §8
  F3 cites a fallback at `tools/roles/handoff.py@abd0bd83:902-906`. At the base, `print_agent_lines` sets the level from
  `tr["effort"]` alone, and the docstring says an unrecorded effort prints `unknown`, never the agent
  type's `effort:` line (TOOL-aProfiledEffort-4). The `--json` form's `null` is the same answer,
  unrendered.
- Probed at the base: `python tools/roles/handoff.py harness-args nosuch` prints `handoff: no
  workflow's harness is the script nosuch` and exits 1 (PINNED, 2026-12-13).

### The stage-rows line

```text
$ python tools/roles/handoff.py stage-rows tier2-review
{"closing-review":{"driver":"workflow","keys":{"diffFinder":{"cap":5,"fan":5,"role":"gov-reviewer"},"skeptic":{"cap":5,"fan":5,"role":"gov-skeptic"},"synthesis":{"cap":1,"fan":1,"role":"gov-synthesizer"}},"order":6},"spec-review":{"driver":"workflow","keys":{"skeptic":{"cap":5,"fan":5,"role":"gov-skeptic"},"specFinder":{"cap":5,"fan":5,"role":"gov-reviewer"},"synthesis":{"cap":1,"fan":1,"role":"gov-synthesizer"}},"order":4}}
```

The values are this tree's tables at the base (PINNED, 2026-12-13). The shape is TOOL-dWellOiledMachine-43
§8 F3's, with F6's `order` in place of `stage`. The workflows are not unioned, as `harness-args`
unions them: two workflows sharing one harness keep their own keys. A stage row whose `key` or `role`
is not a string is skipped, and a repeated key keeps its first row, as `derive_stage_map` does. A
`fan` or `cap` that neither the row nor its kind gives prints `null`, for R9 to name. A matching
workflow with no stage rows prints `"keys":{}`.

### The agents object

```text
$ python tools/roles/handoff.py agents --run wf_1 --session <scratch>/s.jsonl --json
{"effort":"xhigh","id":"a1","label":"unit:TOOL-tFix-1","tokens":700,"type":"gov-builder"}
{"effort":null,"id":"a2","label":null,"tokens":10,"type":"gov-skeptic"}
```

One line per started agent, in journal order, from §6's fixture. Each field is `null` where its
record holds none. `tokens` is `load_agent_transcript`'s integer, never `render_tokens`' text. A run
that started no agent prints nothing, exit 0, with the text form's `run <id> has started no agent
yet` note on stderr.

### The help page

`help/roles.md` gains two passages, each naming its verb as a bare `handoff.py` span, as the page
already names `handoff.py agents --run <run-id>`. Under "What each agent line tells you", a bullet:
a script reading a run's agents passes `--json` with `--run`, and gets one JSON object per started
agent with its id, label, type, effort and token count, `null` where nothing recorded it. Under step 6
of "How a task reaches an agent", after the `stage-efforts` sentence: `handoff.py stage-rows
<harness>` prints, for every workflow whose harness is that script, its driver, its build order and
each stage's role, fan and cap. Neither passage opens a span with `python`, so the docs leg's verb
rows, which declare only `render` and `roster` for this file, test neither (`tools/govkit/usage.toml`).

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `derive_harness_workflows` | function, `handoff.py` | `derive`, OK |
| `print_stage_rows` | function, `handoff.py` | `print`, OK |
| `load_run_agents` | function, `handoff.py` | `load`, OK |
| `load_agent_record` | function, `handoff.py`, moved from the nested `load_resolved` | `load`, OK |
| `print_agent_objects` | function, `handoff.py` | `print`, OK |
| `stage-rows` | verb of `handoff.py` | none |
| `--json` | flag of `handoff.py agents` | none |

Each lexicon verdict is `python tools/lexicon/lexicon.py --suggest <name> --as py.function` at the
base.

### Migration

None. Both are new read paths. `harness-args` prints the same line, and `agents` without `--json`
prints the same lines.

### Files touched (estimate)

- `tools/roles/handoff.py` — S1 to S5
- `help/roles.md` — S5
- `tools/roles/adopt-roles.test.sh` — S6, arms 9 and 30

### Alternatives rejected

- **`--json` on `harness-args`.** Its line is a stage map a harness call passes as `roles`, and
  TOOL-dWellOiledMachine-19's shape digest hashes it; a second shape behind a flag changes neither
  reader's contract but makes one verb print two contracts.
- **The JSON objects from `print_agent_lines`.** That function needs the charter's shapes and the
  role index before it reads a journal, and the JSON form reads neither.
- **One JSON array for the agents.** One object per line is the per-agent shape the brief asks for,
  and a reader takes the lines as they come.

## 5. Production-readiness checklist

- security — two read-only paths. `--run` is held to `PATH_ID_RE` before it reaches a path, as today,
  and `<harness>` is compared, never joined to a path. Nothing is written.
- perf / scale — one composition read per `stage-rows` call, as `harness-args` makes; one journal and
  one transcript read per started agent, as the text form makes.
- error / empty / loading states — no matching workflow exits 1 naming the script; no loop kit exits
  1 naming it; no session file exits 2; no journal exits 1; an empty run prints nothing, exit 0, with
  its note.
- observability — each refusal is one `handoff: ` stderr line naming its cause.
- risks — the transcript format is no contract: a renamed field reads `null`, which the docstring's
  WHAT THIS DOES NOT CHECK paragraph already states for the text form, and S5 extends to `--json`.
- testing — the two fixture cases of S6, and the direct probes of §6.
- migration — none, §4 "Migration".
- user docs — `help/roles.md`, §4 "The help page".

## 6. Acceptance criteria

The agents criteria read one scratch session tree. A builder writes it from the repository root with this
script, passing a fresh directory under the scratchpad as `<scratch>`:

```python
import json, pathlib, sys
s = pathlib.Path(sys.argv[1]); run = s / "s" / "subagents" / "workflows" / "wf_1"
run.mkdir(parents=True); (s / "s.jsonl").write_text("", encoding="utf-8")
def put(p, rows): p.write_text("".join(json.dumps(r) + "\n" for r in rows), encoding="utf-8")
def turn(mid, n, effort=None):
    return dict({"type": "assistant", "message": {"id": mid, "usage": {"output_tokens": n}}},
                **({"effort": effort} if effort else {}))
put(run / "journal.jsonl", [{"type": "started", "agentId": "a1", "label": "unit:TOOL-tFix-1"},
                            {"type": "started", "agentId": "a2"},
                            {"type": "result", "agentId": "a1", "result": None}])
put(run / "agent-a1.jsonl", [turn("m1", 300, "xhigh"), turn("m1", 700, "xhigh")])
put(run / "agent-a2.jsonl", [turn("m2", 10)])
(run / "agent-a1.meta.json").write_text('{"agentType": "gov-builder"}', encoding="utf-8")
(run / "agent-a2.meta.json").write_text('{"agentType": "gov-skeptic"}', encoding="utf-8")
```

- **AC1** — When `python tools/roles/handoff.py stage-rows unattended-unit` runs at the repository
  root, it prints exactly
  `{"build":{"driver":"workflow","keys":{"builder":{"cap":1,"fan":1,"role":"gov-builder"}},"order":5}}`
  and exits 0.
  Red when: the verb prints `harness-args`' `{"builder":"gov-builder"}`, or omits `order`.
  figure: PINNED — the line is this tree's tables at base 0cd1cefe, measured 2026-12-13; an edit to
  the `build` workflow's rows or its loop order moves it.
- **AC2** — When `python tools/roles/handoff.py stage-rows tier2-review` runs, it prints §4's line:
  two top-level keys, `closing-review` with `"order":6` and three stage keys, and `spec-review` with
  `"order":4` and three stage keys.
  Red when: the two workflows are unioned into one stage map, as `harness-args` unions them.
  figure: PINNED — as AC1.
- **AC3** — When `python tools/roles/handoff.py stage-rows handoff` runs, it prints
  `{"handoff":{"driver":"program","keys":{},"order":0}}`; and when `python tools/roles/handoff.py
  stage-rows nosuch` runs, stdout is empty, stderr reads `handoff: no workflow's harness is the script
  nosuch`, and it exits 1.
  Red when: a workflow with no stage rows is dropped, or the miss prints a different line from
  `harness-args nosuch`'s.
- **AC4** — When `python tools/roles/handoff.py harness-args tier2-review` runs, it prints
  `{"diffFinder":"gov-reviewer","skeptic":"gov-skeptic","specFinder":"gov-reviewer","synthesis":"gov-synthesizer"}`,
  the line it prints at the base.
  Red when: the moved selector changes which workflows `harness-args` unions.
- **AC5** — When `python tools/roles/handoff.py agents --run wf_1 --session <scratch>/s.jsonl --json`
  runs at the repository root over the scratch tree, it prints §4's two lines, in that order, and
  exits 0.
  Red when: `tokens` prints `0.7k` or `1000`, a field is dropped, or `a2`'s `effort` prints
  `gov-skeptic`'s `effort:` value in place of `null`.
  fixture: the scratch tree above; the repository holds none.
- **AC6** — When `python tools/roles/handoff.py agents --handoff x --json` runs, it exits 2 naming
  `--run`; when `python tools/roles/handoff.py agents --run wf_1 --session
  <scratch>/s.jsonl --json --write` runs, it exits 2 naming `--write`; and when the scratch run is
  named `wf_9`, `--json` exits 1 with `run wf_9 has no journal`.
  Red when: `--json --write` writes a ledger line, or a missing journal exits 0.
- **AC7** — When `python tools/roles/handoff.py agents --run wf_1 --session <scratch>/s.jsonl` runs
  without `--json` over the same tree, stdout holds a line opening `- agent — gov-builder · effort
  xhigh`, a line opening `- agent — gov-skeptic · effort unknown`, and one `- returned — gov-builder`
  line holding `700 out`.
  Red when: the journal branch, read through `load_run_agents`, loses an agent, its order or its
  returned line.
- **AC8** — When `grep -n "handoff.py stage-rows <harness>" help/roles.md tools/roles/handoff.py` and
  `grep -n -e "--json" help/roles.md` run, each file prints at least one line; and `python
  tools/roles/handoff.py agents --help` lists `--json`.
  Red when: the page or the docstring omits either verb.

## 7. Gates

`memory hygiene` · `lexicon naming predicates` · `roles adopter self-test` · `docs` · `spawn-guard self-test` · `policy fixtures` · `unattended-build self-test`

New arm: tools/roles/adopt-roles.test.sh, arm 30's stage-rows case · covers AC1 AC2 AC3 · the scratch workflow's `judge` row planted with no `fan` or `cap` under kind `panel`, and the verb staged with `kinds` `{}`, so it prints `null` where the kind gives 5 · none
New arm: tools/roles/adopt-roles.test.sh, arm 9's `--json` case · covers AC5 AC6 · the verb staged printing `render_tokens`' text, so `a0000000000000002` reads `1.5k` where the object holds 1500 · none

The suite's leg ceiling is 300 s (PINNED 2026-12-13, `tools/gate-legs.json`, `roles adopter self-test`). The two cases add
four subprocess calls to fixtures the arms already build; the builder observes each RED and then
GREEN by a direct run of the arm, and the suite runs whole only on the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-13 · initial draft, by the brief 2026-12-13-prompt-TOOL-dWellOiledMachine-7-handback-brief
  item 1, after unit 7's builder handed rev-6 back in run wf_e18ec9c8-e01 at base 0cd1cefe5.

## 10. Reuse audit

The seams extended: `print_harness_args`' harness predicate, moved into `derive_harness_workflows`
for its second caller; `write_json_line`, the one sorted-JSON printer of every read verb in
`handoff.py`; `derive_stage_rows` with `load_workflow_kinds`, R9's own pair; `read_workflow_order`;
and the journal branch of `print_agent_lines`, moved into `load_run_agents` so the text and JSON forms
read one walk. The reuse-scout record
`2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a` already names `print_harness_args` and
`print_stage_efforts` as the sorted-JSON seam for unit 19's shape. The probe `python
tools/codebase-map/reuse_lookup.py "a read verb printing a harness's stage rows and a run's started
agents as JSON"` ranked generic names (`rows`, `row`, `read_text`, `run`, `read`), none of which
prints stage rows or a run's agents, so no seam outside `handoff.py` fits. The recall query below
raised at `tools/playbook/instruction_units.py` line 279 before ranking anything, at this base.

Recall terms used: `python tools/memory-recall/query.py "which roles verb prints a harness's stage
rows and a run's started agents" --terms "stage-rows harness-args derive_stage_rows
read_workflow_order load_run_journal load_agent_transcript agents --json fan cap effort tokens"`
