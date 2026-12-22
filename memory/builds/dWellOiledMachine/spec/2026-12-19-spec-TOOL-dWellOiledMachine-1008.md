# TOOL-dWellOiledMachine-1008 — `render_playbook.py --answers worktree_root --user <user>` answers this node's own worktree root, and the workspace allocator asks for it

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base ce47cf6a0 · streams tooling · order 95 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1008-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1008-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1008-deviation-1645.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1008-deviation-1645.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-1008-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-1008-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The workspace allocator asks the playbook kit for the worktree root, and the answer is `null` unless the
repository typed one value for every node. So in this repository every allocation is refused, and a node's
own `[nodes.<tag>]` override is never read. This unit makes the verb answer this node's root, and makes
the allocator say which node it is.

It builds the item the owner-approved ask fold wrote into a spec that was already CLOSED here: spec 11's
S11 and AC9, with the caller half of its S2, at
`memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-11.md@541cc827:116-123`.

## 2. Scope (IN)

- **S1** — The answer. `tools/playbook/render_playbook.py#resolve_answers` gains one arm for the key
  `worktree_root`, matched in any case as its other keys are, and takes `--user`, `--node` and `--fleet`
  from the command line. §4 "The answer" gives the order: this node's override, else the stated answer,
  else the probe. A user or node the fleet registry refuses exits 1 naming the registry, as `--fleet-tag`
  does. With neither given, no override is read. Every other key resolves as it does at base. Observed by
  AC1.
- **S2** — The reader that takes the answer, `tools/runtime/workspace.py#read_worktree_root`. It passes
  `--user` from `USERNAME`, else `USER`, and `--node` from `GOV_NODE`, as
  `tools/unattended/lib-unattended.sh#resolve_fleet_tag` does. Where all three are empty it refuses with
  `workspace — refused · worktree root unread · no USERNAME, USER or GOV_NODE names this node`, so an
  override is never missed unseen. Observed by AC2.
- **S3** — The workspace fixture. `run_workspace_fixture` sets `GOV_NODE` to `a`, a registered tag, so its
  plants hold for a user the fleet does not know, a CI runner's included. A new plant `node-root` observes
  S2. Observed by AC2 and AC3.
- **S4** — The arm in the renderer's own selftest, beside its other `--answers` arms. Observed by AC1.
- **S5** — The budget row. The 'runtime workspace fixtures' row of `tools/run-gates/selftest-budgets.txt`
  prices nine plants, §4 "The budget row". Observed by AC4.
- **S6** — The words. `help/runtime.md`'s paragraph on the worktree root, the override paragraph of
  `tools/playbook/README.md`, and the docstrings of `workspace.py` and `resolve_answers` state the new
  order. Observed by AC5.

## 3. Non-goals (OUT)

- The node table. `derive_node_table` builds the rendered table as before.
- A `primary_tree` answer. No reader asks for one.
- Moving a workspace already allocated. Its record names its own path.
- When the allocator, the integration and the sweep are called, which is the supervisor's.
- A `[nodes.a]` override for this repository. The probe's answer is the root its worktrees already use.
- No edit to a CLOSED spec (P19).

### Edges

- **consumes-from** external — the fleet registry and its one reader, `read_fleet_tag` in the playbook kit, landed
- **hands-off** external — the reading of 'runtime workspace fixtures' that replaces S5's figure, which the main loop takes once at the close

## 4. Design

### What is built already

Read at base ce47cf6a0. `read_worktree_root` runs `--answers worktree_root` as a subprocess, refuses a
`null`, and has three callers: the allocator, the integration and the sweep. `--user`, `--node` and
`--fleet` are parsed and only `--fleet-tag` reads them. `resolve_node_overrides` and
`derive_worktree_root` exist, and `resolve_answers` calls neither. In this repository the verb prints
`{"worktree_root": null}`, with and without `--user` (PINNED 2026-12-19).

### The answer

```python
def resolve_worktree_answer(engine_dir, target, stated, user, node, fleet=None) -> str:
    if user.strip() or node.strip():
        path = fleet or engine_dir / FLEET_NAME
        tag = read_fleet_tag(path, user, node)                       # refuses naming the registry
        own = resolve_node_overrides(target, {r['tag'] for r in read_fleet(path)}).get(tag, {})
        if own.get('worktree_root'):
            return own['worktree_root']
    return stated or derive_worktree_root(target, {})
```

`stated` is what the key answers at base: the `[answers]` value, else the top-level one. §8 F1 says why it
stays. `resolve_answers` gains `user=''`, `node=''` and `fleet=None`, so its callers in the renderer's
selftest and in `tools/govkit/selftest.py` do not change.

| `[nodes.<tag>]` override | stated answer | Verb answers |
|---|---|---|
| set for this node | any | the override |
| none for this node | set | the stated answer |
| none | none | `<primary tree>/.claude/worktrees` |

### What turns on

A repository that stated no root refused every allocation and now allocates under
`<primary tree>/.claude/worktrees/gov/`. That is what the folded S2 asks for. Nothing but the runtime kit
writes under `gov/`, so a worktree made by hand beside it stays out of the sweep.

### The plant

`node-root` makes one repository, writes its `.governance/deploy.toml`, and calls `read_worktree_root` five
times, putting the environment back in a `finally` block:

| `GOV_NODE` | `deploy.toml` holds | Expected |
|---|---|---|
| `b` | a stated root and `[nodes.b]` with another | the override |
| `a` | the same | the stated root |
| `a` | neither | `<repository>/.claude/worktrees` |
| `zz` | neither | refused, naming `fleet.toml` |
| unset, with `USERNAME` and `USER` unset | neither | refused, S2's line |

### The budget row

The row reads an ESTIMATE of 64.6 s over eight plants, and 97, at base. The builder runs `node-root` alone
by direct CLI, adds its reading to 64.6, multiplies by 1.5 and rounds up. The reason then names nine plants,
this unit, the reading and its date, and keeps its MEASUREMENT OWED clause. One call of the verb took
0.2 s on node a (PINNED 2026-12-19), so the plant should read about 2 s.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `resolve_worktree_answer` | Python function, `tools/playbook/render_playbook.py` | `py.function`, OK |
| `run_plant_node_root` | Python function, `tools/runtime/workspace.py` | `py.function`, OK |
| `node-root` | a `PLANTS` member, a `--plant` value | none |

The verdicts are `python tools/lexicon/lexicon.py --suggest <name> --as py.function`, 2026-12-19.

### Files touched (estimate)

- S1, S4: `tools/playbook/render_playbook.py`
- S2, S3: `tools/runtime/workspace.py`
- S5: `tools/run-gates/selftest-budgets.txt`
- S6: `help/runtime.md`, `tools/playbook/README.md`
- the new functions' render: `memory/map/generated/symbols.json`, by the map generator's `--write`

No leg is added and no guard moves: the workspace leg's guard already holds the playbook kit. So the leg
table is not rendered and the kickoff manifest is not re-stamped.

### Alternatives rejected

- **The runtime kit reads `deploy.toml` itself**, or loads the renderer's functions in process. The folded
  §8 F4 refused both.
- **A user the fleet does not know answers the probe.** An unknown name may be a typing error over a node
  that has an override, and the folded item refuses it.

## 5. Production-readiness checklist

- security — no new write path. The root comes from the repository's own committed file, as at base.
- perf / scale — the same one subprocess per allocation, about 0.2 s.
- error / empty / loading states — an unknown user, an unknown node and a node with no name each refuse,
  naming the cause.
- observability — the refusal is the existing `worktree root unread` line, with the verb's own reason.
- risks — a user outside the fleet who relied on a stated root is now refused. That user could take no
  lease either, since `resolve_fleet_tag` refuses the same name. A clone that does not ignore
  `.claude/worktrees/` shows `gov/` as untracked, as it shows hand-made worktrees today.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — a stated root answers as before wherever the node has no override.
- user docs — `help/runtime.md`, S6.

## 6. Acceptance criteria

- **AC1** — When `python tools/playbook/render_playbook.py --target <fx> --answers worktree_root --user <user> --fleet <registry>`
  runs over a fixture target whose `deploy.toml` holds `[nodes.<tag>]` `worktree_root = "D:/w"` for that
  user's fleet row, it prints `{"worktree_root": "D:/w"}`. For a user whose tag has no override it prints
  the stated answer where one is set, and the primary tree's `/.claude/worktrees` where none is. With
  `--user nobody-here` it exits 1 naming the registry. Over this repository, with `--target .` and
  `--user daily-agent`, the answer ends `/.claude/worktrees`.
  Red when: the override is not read, the answer is `null`, or an unknown user answers the probe.
- **AC2** — When `python tools/runtime/workspace.py --fixture --plant node-root` runs, it prints a line
  opening `PASS node-root` whose detail shows the five answers of §4's table.
  Red when: the allocator passes no `--user` and no `--node`, so node `b` gets the stated root, or a
  nameless node is given a root.
- **AC3** — When `USERNAME=nobody-here USER=nobody-here python tools/runtime/workspace.py --fixture --plant values`
  runs, it prints `PASS values`.
  Red when: the fixture names no node, so a user outside the fleet refuses every allocation in it.
- **AC4** — When
  `awk -F'\t' '$1 == "runtime workspace fixtures" {print ($2 >= 97), ($4 ~ /nine plants/), ($4 ~ /TOOL-dWellOiledMachine-1008/)}' tools/run-gates/selftest-budgets.txt`
  runs, it prints `1 1 1`.
  Red when: the row still prices eight plants. Before this unit it prints `1 0 0`.
  figure: 97 is PINNED 2026-12-19 at base ce47cf6a0, the row's budget before this unit.
- **AC5** — When `grep -c "nodes.<tag>" help/runtime.md` runs, it prints at least 1, and
  `grep -c -e "--answers worktree_root" tools/playbook/README.md` prints at least 1.
  Red when: the page still says the root is the `[answers]` value alone. Before this unit both print 0.

## 7. Gates

`runtime workspace fixtures` · `playbook render selftest` · `policy fixtures` · `runtime selftest` · `runtime session-binding fixtures` · `commit-keys selftest` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `lexicon naming predicates`

New arm: tools/playbook/render_playbook.py · covers AC1 · a fixture registry, a `[nodes.<tag>]` override and a stated root, red against a `resolve_answers` that keeps the base read for `worktree_root` · none
New arm: tools/runtime/workspace.py · covers AC2 · the `node-root` plant, red against a `read_worktree_root` that passes neither `--user` nor `--node` · none

What these gates do not check: nothing compares the verb's answer with the row `derive_node_table` renders
for the same node. The two share the override, and differ where a repository states one root for all nodes.

## 8. Open questions

- **F1 — What does the verb answer where the repository states `worktree_root` and this node has no
  override?** The owner settled the fork that created this item on 2026-10-29, as option (a) of spec 11's
  §8 F4 at the folded blob: the playbook kit's verb answers this node's override, else the probe. That
  ruling is carried as settled. It was made over a verb that printed `null`, and it does not name a stated
  answer, which `help/runtime.md` has since documented and two fixtures set.
  (a) The stated answer, between the override and the probe. It is the renderer's own rule that an
  explicit answer outranks a probe, and no repository's root moves.
  (b) The probe, so a stated answer is ignored. A repository that set one would find its workspaces
  under a new root, with the old ones out of the sweep's sight, and both fixtures would be rewritten.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-19, delegated): (a), which keeps every answer the ruling names.
  widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-1008-adopt-brief.

## 10. Reuse audit

The seams extended are `resolve_answers` in `tools/playbook/render_playbook.py`, over its own
`read_fleet_tag`, `resolve_node_overrides` and `derive_worktree_root`, and `read_worktree_root` in
`tools/runtime/workspace.py` with its fixture's `PLANTS`. The scout record
2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c named the probe and the per-node override. The user
and node come from the environment as the unattended kit's `resolve_fleet_tag` reads them. The folded text
says the verb prints `null` at its base, and it does at this one wherever no root is stated.

Recall terms used: `python tools/memory-recall/query.py "how does the runtime kit learn this node's own worktree root" --terms "worktree_root render_playbook --answers resolve_node_overrides fleet tag GOV_NODE deploy.toml nodes override workspace scratch root"`
