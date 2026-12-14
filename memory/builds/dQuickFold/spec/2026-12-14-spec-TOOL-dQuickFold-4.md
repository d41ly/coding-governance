# TOOL-dQuickFold-4 — pinned-facts joins the spec writer's gates and the role-gate arm's allowlist for it

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base dccec423 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dQuickFold-4-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dQuickFold-4-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dQuickFold-4-deviation-3.md](../build/2026-12-14-build-TOOL-dQuickFold-4-deviation-3.md) | deviation | — |
| [2026-12-14-prompt-TOOL-dQuickFold-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-brief.md) | research | TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 |
| [2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md) | research | TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 |
| [2026-12-14-prompt-TOOL-dQuickFold-4-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-4-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dQuickFold-4-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-4-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dQuickFold-4-fold.md](../prompts/2026-12-14-prompt-TOOL-dQuickFold-4-fold.md) | research | — |
| [2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dQuickFold-1-closing-diff-review-round1.md) | diff-review | TOOL-dQuickFold-1 TOOL-dQuickFold-2 TOOL-dQuickFold-3 |

<!-- /gen:spec-records -->

## 1. Goal

The spec writer's folds redded the pinned-facts check twice in dFreeFlow, after the spec was
committed, because pinned-facts is not among the gates the spec writer may run or is told to run.
This unit grants it the manifest leg pinned-facts runs in, tells it to run that leg, and keeps the
role inside its byte budget. The role-gate arm reads the grant from the role index, so the same
command it refuses for the spec writer today it admits after. It carries D5 and the roles-help half
of D6 of the build's brief.

## 2. Scope (IN)

- **S1** — The role's `gates:` field in `tools/roles/agents/gov-spec-writer.agent.md` gains
  `writing practice (records and units)?`, the manifest leg whose argv is
  `python {prefix}/playbook/writing_practice.py check` and whose arms include pinned-facts. The `?`
  marks it optional, as the role's other two grants beyond memory hygiene are. Observed by AC1 and
  AC4.
- **S2** — The role body's gates bullet is replaced by the text in §4, naming four gates and the
  pinned-facts arm, and the `never` entry `runs a gate beyond its three` reads `its four`. Observed by
  AC2.
- **S3** — The role's rendered static block stays within its `budget: 9306` (PINNED:
  tools/roles/agents/gov-spec-writer.agent.md@57ba6756:19), so no ceiling moves. Observed by AC3.
- **S4** — The renders: `python tools/roles/render_agents.py --write` rewrites
  `.claude/agents/gov-spec-writer.md` and `.claude/roles.json`, whose `gov-spec-writer` row gains the
  leg in `gates` and a new `role-sha`, and no other row moves. Observed by AC1 and AC4.
- **S5** — The role-gate arm, `tools/hooks/scratch-guard.js#checkRoleGate`, needs no code change: it
  admits a G1 leg its type's index `gates` list names. After S4 it admits the leg's argv for
  `gov-spec-writer` and still refuses it for every type not granted it. Observed by AC4.
- **S6** — A fold that leaves an unpinned figure in a tracked spec is red under the leg the spec
  writer now runs. Observed by AC5.
- **S7** — `help/roles.md` says the spec writer runs the writing-practice leg and what its
  pinned-facts arm does and does not see. Observed by AC6.

## 3. Non-goals (OUT)

- A new gate manifest row, which the build's brief forbids: pinned-facts reaches the spec writer
  through the leg the manifest already has.
- A change to `tools/hooks/scratch-guard.js`. The arm's G1 row matches a leg by its exact argv and
  admits an allowlisted one whole (§4); its observation needs no new code.
- Narrowing pinned-facts to one spec, or making it read untracked files. The leg reads tracked files
  only, so it grades a fold of a committed spec and not a spec the writer has just created; S7 says so.
- Any other role's gates, and `tools/roles/adopt-roles.test.sh`, which a sibling session edits.
- `tools/roles/README.md`. Its grants paragraph says gov's two grants live on `gov-spec-writer` and
  `gov-builder`, which stays true, and `TOOL-dQuickFold-3` writes that file in the same order.
- Raising the role's `budget:`. The text change fits under it (§4).

### Edges

none

## 4. Design

### Where the code was read

The code was read at BASE `dccec423`.

| Fact | Where |
|---|---|
| The role's grant, three legs, two of them optional | `tools/roles/agents/gov-spec-writer.agent.md@57ba6756:18` |
| The gates bullet the body carries today | `tools/roles/agents/gov-spec-writer.agent.md@57ba6756:43` |
| A grant name must be a manifest leg name; a trailing `?` makes a missing leg a note | `tools/roles/roles_lib.py#check_gate_names` |
| The leg: name, argv `python {prefix}/playbook/writing_practice.py check`, a pass leg | `tools/gate-legs.json@8a75d72e:4373` |
| `check` with no arm runs one-subject, pinned-facts, one-door and rationale-apart | `tools/playbook/writing_practice.py#run_check` |
| pinned-facts reads every tracked `*.md` under the memory root, from the working copy | `tools/playbook/writing_practice.py#read_records` |
| G1 matches a leg by its exact argv, paths resolved | `tools/hooks/scratch-guard.js#checkGateLeg` |
| The arm admits a G1 leg the type's index `gates` list names | `tools/hooks/scratch-guard.js@e5467b2f:2885` |
| R5 measures the rendered static block against `budget`, and reds growth over it | `tools/roles/check_roles.py@caddc14d:1008` |

### What the arm does today, probed

A probe piped a `PreToolUse` payload, `agent_type` `gov-spec-writer`, `tool_name` `Bash`, `cwd` this
worktree, into `node tools/hooks/scratch-guard.js` on 2026-12-14 at BASE. The leg's own argv,
`python tools/playbook/writing_practice.py check`, exited 2, `BLOCKED by scratch-guard`, naming row
G1 leg and the leg `writing practice (records and units)`. The scoped
`python tools/playbook/writing_practice.py check pinned-facts` exited 0: its argv equals no leg's, so
G1 has nothing to match, for this role and every other. The command the spec writer is told to run
is therefore the leg's own argv, which the arm refuses today and admits once the grant lands; the
scoped form is no observation of the change.

### The role text (S2, S3)

The bullet, replacing the `- Your three gates:` bullet whole:

```text
- Your four gates, every finding fixed before you return: the lexicon; memory hygiene as
  `check-memory-hygiene.sh --only 12 --spec <path>`, the whole gate reading tracked files only;
  `check-spec-tokens.py --spec <path>` where this repository has it; and the writing-practice leg,
  whose pinned-facts arm reds an unpinned figure in a spec you fold.
```

The `gates:` line becomes
`gates: memory hygiene, lexicon naming predicates?, spec tokens (a spec's own names resolve)?, writing practice (records and units)?`,
and the `never` entry `runs a gate beyond its three — scratch-guard.js role-gate arm` becomes
`runs a gate beyond its four — scratch-guard.js role-gate arm`.

The rendered block measured 9306 bytes at BASE (PINNED: .claude/agents/gov-spec-writer.md@3b14677a,
the bytes after its front matter), equal to the budget. A probe applying the three edits to that
rendered body measured 9290 bytes (PINNED, 2026-12-14): the bullet shrinks by 53 bytes (PINNED, same
probe), the ceiling's gate-leg line grows by 38 (PINNED, same probe) and the `never` line loses one.
The `roles catalogue` leg's R5 re-measures it at the close. The bullet keeps every fact the old one
stated except that the whole hygiene gate grades every other spec for minutes, which the `--spec`
form already implies.

### Inventory

N/A — the unit mints no identifier: the grant names an existing leg, and the arm reads it by name.

### Files touched (estimate)

- `tools/roles/agents/gov-spec-writer.agent.md`
- `.claude/agents/gov-spec-writer.md`
- `.claude/roles.json`, the `gov-spec-writer` row's `gates` and `role-sha` alone
- `help/roles.md`

### Alternatives rejected

- **Tell the spec writer to run the scoped `check pinned-facts`.** It is faster, but the arm admits it
  for every role today, so the grant would change nothing the arm does and D5's red on main could not
  be observed. A leg per sub-check is a new manifest row, which the brief forbids.
- **Make G1 match a leg's argv as a prefix.** Every role's scoped run of a granted leg, the spec
  writer's own `--only 12 --spec` and `--spec` forms included, would become a leg match, and every
  other role's scoped probes of any leg would turn into refusals. That is a change to every role's
  surface for one role's grant.
- **Raise the budget to fit the longer bullet.** A declared ceiling is the owner's to move; the
  shorter bullet fits under it.

## 5. Production-readiness checklist

- **security** — The grant widens what one role agent may run by one read-only leg, which writes
  nothing under the default arm. Every other role's allowlist is unchanged.
- **perf / scale** — The leg runs four arms over the tracked tree. Its pinned-facts arm alone took
  26 s at BASE (PINNED: memory/builds/dQuickFold/prompts/2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief.md@f3f55d80:103),
  against the leg's manifest `ceiling` of 180. It runs once per spec-writer task.
- **error / empty / loading states** — Where the repository holds no such leg, the `?` makes the
  grant a note and no defect. The leg's other three arms may red on files the spec writer did not
  write; the bullet's "every finding fixed" reads with the role's rule that it writes only its spec
  folder, so such a finding is named in its return.
- **observability** — The rendered `## Ceiling` names the leg among the granted gate legs.
- **risks** — The leg is blind to an untracked spec, so a spec writer's first draft is not graded by
  it, only its folds of committed specs; that is the reds dFreeFlow saw. A sibling session renders
  the same two generated files, which are re-rendered at reconcile and never merged.
- **testing** — The probes of §6, each seen red at BASE and green after. No suite arm moves: the
  hooks kit's suite grades the arm over a fixture index, which this unit does not change.
- **migration** — None. An adopter receives the role with the grant marked optional.
- **user docs** — `help/roles.md` (S7).

## 6. Acceptance criteria

- **AC1** — When `python tools/roles/render_agents.py --check` runs after `--write`, it exits 0, and
  `python -c` reading `.claude/roles.json` prints `gov-spec-writer`'s `gates` as the three legs it held
  plus `writing practice (records and units)`.
  Red when: the role source moved and its renders did not.
- **AC2** — When `grep` reads `.claude/agents/gov-spec-writer.md`, it holds `Your four gates`,
  `pinned-facts`, `runs a gate beyond its four` and a `gate legs:` line naming
  `writing practice (records and units)`.
  Red when: the bullet or the ceiling line was not re-rendered.
- **AC3** — When `python tools/roles/check_roles.py` runs, it prints no R5 defect and no
  `BUDGET WARN` naming `gov-spec-writer`, and the role's source still reads `budget: 9306`.
  Red when: the bullet is longer than §4's text and the block passes the role's `budget`.
- **AC4** — When the `PreToolUse` payload of §4 for `gov-spec-writer` running
  `python tools/playbook/writing_practice.py check` is piped into `node tools/hooks/scratch-guard.js`,
  it exits 0; the same payload with `agent_type` `gov-builder` exits 2 naming row G1 leg. At BASE, in a
  scratch worktree at `dccec423`, the `gov-spec-writer` payload exits 2.
  Red when: the index's row for `gov-spec-writer` does not carry the leg.
  fixture: the BASE worktree goes under the host temp folder, at a short path.
- **AC5** — When, in a scratch clone of the unit's commit, the `PreToolUse` payload of §4 for
  `gov-spec-writer`, its `cwd` the clone, running `python tools/playbook/writing_practice.py check` is
  piped into `node tools/hooks/scratch-guard.js`, it exits 0 (the guard half). When, in the same
  clone, one line `- rev-6 · 2026-12-14 · §5 · fold: the old budget was 8660 bytes.` is appended to
  the Revision log of the tracked `memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md`,
  that leg's command exits 1 printing a `pinned-facts: red` line naming that spec and `8660 bytes`
  (the leg half). At BASE the guard half exits 2; the leg half exits 1 there too, its pinned-facts arm
  predating this unit.
  Red when: the spec writer may not run the leg that grades a tracked spec's fold.
  fixture: the clone goes under the host temp folder, at a short path, and is removed after.
  figure: the planted figure is the probe's own literal, unpinned on purpose.
- **AC6** — When `grep` reads `help/roles.md`, it names `writing practice (records and units)` as a
  spec-writer grant, `pinned-facts`, and that the leg reads tracked files only.
  Red when: the page does not mention the new grant.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `writing practice (records and units)` · `check-wiring self-test` · `spawn-guard self-test` · `lexicon naming predicates` · `docs` · `memory hygiene`

No arm is added or moved: AC4 and AC5 are direct probes the main loop observes. AC4 and AC5's guard
half are each red at BASE and green after. AC5's leg half was red before the unit, since the
pinned-facts arm predates it, so it shows only that the leg the guard now admits grades the fold.
The close runs the merge bar once, after every unit is terminal.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dQuickFold-1-spec-brief`, its unit 4, grounded at `dccec423`.
- rev-2 · 2026-12-14 · §6 AC5 §7 · fold: AC5 gains a guard half, the spec writer's payload for the
  leg's argv admitted by scratch-guard.js, beside its leg half, which was red before the unit; §7
  says AC4 and AC5's guard half are each red at BASE, per
  2026-12-14-build-TOOL-dQuickFold-4-deviation-3 (editorial, review id 15); no design change.

## 10. Reuse audit

The seam extended is the role's `gates` field in `tools/roles/agents/gov-spec-writer.agent.md`,
graded by `tools/roles/roles_lib.py#check_gate_names` and rendered into `.claude/roles.json`, the
allowlist `tools/hooks/scratch-guard.js#checkRoleGate` already reads; no code is added. The leg is the
existing `writing practice (records and units)` row of `tools/gate-legs.json`. `reuse_lookup.py
"grant a role agent a gate leg it may run"` ranked generic runners (`run`, `legs`, `run_git`) and no
grant writer, since the grant is data and not a symbol. The recall query's top hits were
`TOOL-aScouredKit-27` on the manifest's pinned key set, this build's spec brief, and
`TOOL-aOrientedCast-11`'s brief, which set the per-role exceptions the arm still applies.

Recall terms used: spec writer gates pinned-facts role-gate allowlist roles.json gates field budget writing practice leg
