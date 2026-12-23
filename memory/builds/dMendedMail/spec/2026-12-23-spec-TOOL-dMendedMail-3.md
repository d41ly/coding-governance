# TOOL-dMendedMail-3 — the claim and transition fixtures bind their session before the driver's first door write

**Status:** CLOSED · rev-4 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling · order 3 · closes TOOL-aTetheredBrood-31 TOOL-dBoundRoles-99 TOOL-aTetheredBrood-27 TOOL-dBoundRoles-98

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-3-deviation-5.md](../build/2026-12-23-build-TOOL-dMendedMail-3-deviation-5.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedMail-3-deviation-8.md](../build/2026-12-23-build-TOOL-dMendedMail-3-deviation-8.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-3-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-3-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-3-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-3-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-3-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-3-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-3-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-3-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-3-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-3-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-3-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-3-6-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

The claim fixture runs the unattended driver's `--entry-claim` under session `s-fx`, and the
transition fixture's notice and ack plants post mail under session `s-notice`. Neither has a
session binding in its scratch clone, so the record door refuses their lease, request and mail writes `no-binding`.
This unit binds each session the way a real session is bound before the driver runs, so each plant
exercises the door's real writer route. It lifts the binding step `budget.py` already carries into
one loop-kit factory that all three fixtures call.

## 2. Scope (IN)

- **S1** — `tools/loop/placement.py` gains `write_fixture_binding(root, env)`, beside `read_fleet_user`.
  It binds the session `env` names in `CLAUDE_CODE_SESSION_ID` in the clone at `root`, through the
  runtime kit's `session_binding.py set`, with `node` the fleet tag of the node row `read_fleet_user`
  reads and `owner` `machine`. Observed by AC1 through AC11, AC13, and AC15 through AC23.
- **S2** — `tools/loop/claim.py#check_claim_plant` calls `write_fixture_binding(root, env)` once, after
  it builds `env` and before its first `run_entry`. Observed by AC1 through AC12 and AC14.
- **S3** — `tools/loop/budget.py#run_request_draw_plant` replaces its inline binding loop with the same
  call, so the loop kit holds one binding step. Observed by AC13 and AC14.
- **S4** — `tools/loop/loop_transition.py#write_transition_plant` calls `write_fixture_binding` once
  for every notice plant and every ack plant, after it creates the scratch's bare remote. The notice
  plants are `deps-notices` and each `notices-` case. The ack plants are each `acks-` case and
  `chain-two-dependents`, the population the function's own `acks` flag names. The env it passes
  names `FX_SESSION` and the fleet user the plants run as. Added by the driver's ruling on
  TOOL-dMendedMail-2 F1, option (b), and widened to the ack plants by the driver. Observed by AC14
  through AC24.

## 3. Non-goals (OUT)

- No change to the door: `tools/memory-tree/gov_record.py#check_writer_binding` and
  `tools/memory-tree/gov_record.py#run_door` keep every rule, and `no-binding` stays the answer for an
  unbound session.
- No change to the driver's door wiring, `resolve_gov_door` in `tools/unattended/unattended.sh`, and no
  `--node` route for a fixture that carries a session id.
- No rename of the fixture's foreign build `fy`. That is TOOL-dMendedMail-1's, in the `mail-held` branch
  of `check_claim_plant` and in `render_fixture_mail`; this unit edits neither.
- No edit to `tools/loop/budget.py#run_budget_plant`, where TOOL-dMendedMail-4 repairs the
  `driver-exhausted-by` plant, and none to the placement suite's own plants or bound, which are
  TOOL-dMendedMail-8's.
- No binding added to any other loop fixture or plant. That includes the position plants and the
  transition fixture's `mail-open`, `mail-disposed` and `mail-expired` plants, which share the
  bare-remote block but post nothing as `FX_SESSION`.
- No fix to the notice plants' other causes. The KeyError in `render_edges` is TOOL-dMendedMail-2's,
  and the non-grammar dependents `dA` and `dB` go to TOOL-dMendedMail-1 under the same ruling. The ack
  plants' foreign senders `fy` and `fz` are TOOL-dMendedMail-1's too.

### Edges

- **consumes-from** `TOOL-dMendedMail-1` — the `mail-held` plant holds only once its planted sender is
  a grammar slug that `read_mailbox` keeps; without that rename the bound claim passes the mail guard
  and records a transition, so AC11 stays red for that unit's cause. The `notices-` plants also need
  that unit's rename of `dA` and `dB`, so AC16 stays red without it. Every ack plant reads no mail rows
  while its senders are `fy` and `fz`, so it posts no ack and AC17 to AC24 cannot be observed without
  that rename. That unit's criteria observe the ack plants reading their rows; this unit's observe the
  seven that post a real ack holding, and `acks-no-session` keeping its refusal.
- **consumes-from** `TOOL-dMendedMail-2` — every notice plant raises a KeyError in `render_edges` before
  its first post until that unit lands, so AC15 and AC16 cannot be observed without it.

## 4. Design

### The defect, as read at the base

The fixture's environment sets `CLAUDE_CODE_SESSION_ID` to `s-fx` (`tools/loop/claim.py#check_claim_plant`).
The driver's door call then takes the session arm of `tools/memory-tree/gov_record.py#run_door`, which
reads the I17 binding through `read_writer_binding`. The scratch clone holds no
`<git-common-dir>/gov/session-bindings/s-fx.md`, so `session_binding.py read` exits 2, the binding is
None, and `check_writer_binding` answers `no-binding` (`tools/memory-tree/gov_record.py@b3e569c7:690`).
The `--node` tag the driver appends is read only when the session id is unset, empty or `absent`
(`tools/memory-tree/gov_record.py@b3e569c7:870`).

The claim ref itself lives under `refs/gov/claims/`, which `DOOR_NAMESPACES` does not hold, so it is
only scanned and its create passes. The first refused write is the build lease, or the request draw
on the `slug-taken` path.

### The route chosen: a session binding, as a real session has

The production caller of this write path is `tools/unattended/unattended.sh#run_entry_claim`, the verb a
session runs from the unattended skill (`tools/unattended/SKILL.template.md` lists
`unattended.sh --entry-claim`). It refuses before any remote write when no session id is set:
`claim not written — no session` (`tools/unattended/unattended.sh@7de7ef2f:6030`). The node tick is
therefore never this path's writer, and the node-writer route would make every plant exit 2 at that
line instead of exercising the door.

A real session's binding is written at session start by the runtime kit's SessionStart hook,
`tools/runtime/session-binding.fragment.json`, which runs `tools/runtime/session-binding.sh bind`,
which runs `tools/runtime/session_binding.py#run_bind`. That is the one writer of the record. The
fixture writes the same record through the same writer's `set` verb
(`tools/runtime/session_binding.py#run_set`), which creates the record where it is absent and then sets
one header field. TOOL-dWellOiledMachine-1011 S5 bound the budget kit's request plants this way, and the
unattended suite's `write_writer_binding` does the same for its lease arms.

### The factory

`write_fixture_binding(root, env)` in `tools/loop/placement.py`:

1. Reads the session from `env["CLAUDE_CODE_SESSION_ID"]`, so the bound session is always the one the
   driver runs under.
2. Reads the node tag from the same fleet row whose `user` `read_fleet_user` returns. The row read is
   split out of `read_fleet_user` as `read_fleet_row`, returning that first `[[node]]` row, so the
   user and the tag come from one read. `read_fleet_user` keeps its signature and its `LookupError`.
3. Runs `session_binding.py set <session> node <tag>`, then `set <session> owner machine`, each with
   `cwd` `root`, `env` `env`, `check=True` and the 120-second timeout `budget.py` uses today. The
   binder is found by `resolve_kit_dir("runtime", "session_binding.py", KIT)`.

`owner machine` is carried from the budget plant, whose request writes would otherwise publish the
owner's text (TOOL-dWellOiledMachine-1011, "The seven request plants"). The door reads `owner` only on
a mail-ref delete (`check_writer_binding`'s prune rule). None of the claim, notice or ack plants
deletes a mail ref, so their observations do not depend on it.

A failed `set` raises `subprocess.CalledProcessError`. `run_claim_plant` already catches that class and
prints the plant `MISSED` with `the plant could not run`. `run_transition_fixture` catches nothing
there, so the plant ends in a traceback with no `held` line. In neither fixture is a binder that does
not resolve or refuses read as held.

### The cases this moves

DERIVED by reading `tools/loop/claim.py#PLANTS` against `run_entry_claim` and the lease column of
`check_claim_writable` in `tools/unattended/unattended.sh` at the base. Ten plants reach a build-lease
write through the door. One, `slug-taken`, reaches the request draw's write on `refs/gov/requests/`
first. That is the eleven the framing observed at `e0f261ed`.

| Plant | Its first door write |
|---|---|
| `patch-owner-unratified` | the build lease, acquire |
| `patch-owner-ratified` | the build lease, acquire |
| `patch-owner-rejected` | the build lease, acquire |
| `refusals` | the build lease, on the `stray staged` step |
| `claim-twice` | the build lease, acquire |
| `slug-taken` | the request ref, the `route-back` draw |
| `stale-holder` | the build lease, take-over |
| `overlap-warn` | the build lease, acquire under `leases warn` |
| `first-record` | the build lease, acquire |
| `first-record-patch` | the build lease, acquire |
| `mail-held` | the build lease, acquire |

The other four plants write nothing through a session arm, and stay held unchanged. `repeat-no-pieces`
and `slug-minted-locally` refuse before any remote write. `tombstone-warn` and `live-holder` are
refused by `check_claim_writable` from the lease read, before a write is built.

### The transition fixture's notice and ack plants

The second instance of the class, carried here by the driver's ruling on TOOL-dMendedMail-2 F1 and
widened by the driver to the ack plants. Read at the base, blob `548c1061` of
`tools/loop/loop_transition.py`:

- `run_notice_plant`, the `deps-notices` plant, sets `CLAUDE_CODE_SESSION_ID` to `FX_SESSION`,
  `s-notice`, in `os.environ` and drives the moves whose notices the driver posts through
  `--mail post` (`tools/loop/loop_transition.py@548c1061:1508`).
- The `notices-` branch of `run_transition_fixture` sets the same session
  (`tools/loop/loop_transition.py@548c1061:1632`). Its recording launcher passes each `--mail post`
  to the real one, except the first post to `dA` under `notices-refused` and `notices-reposted`,
  which it answers itself.
- The ack branch sets the same session (`tools/loop/loop_transition.py@548c1061:1818`). Its
  recording launcher passes each `--mail ack` to the real driver, except a call naming a failing id
  and every call under `acks-later-key`, which it answers itself.
- None writes a binding in the scratch `top`. A mail post or ack writes
  `refs/gov/mail/<slug>/<tag>/<segment>`, which `DOOR_NAMESPACES` holds, so the door takes the session
  arm and answers `no-binding`. TOOL-dMendedMail-2 F1 records that line, observed for `deps-notices`:
  `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`.

| Plant | Its real writes that reach the door |
|---|---|
| `deps-notices` | each Design exit's notice to `tDep` |
| `notices-two-dependents` | every post to `dA` and `dB` |
| `notices-refused` | the post to `dB`; the first post to `dA` is answered by the plant |
| `notices-repeat-key` | every post to `dA` |
| `notices-reposted` | B5's post to `dB` and B7's post to `dA` |
| `acks-landed`, `acks-confirmed`, `acks-superseded`, `acks-withdrawn` | each ack of the mail its move consumed |
| `acks-takeover` | the ack of both take-over messages |
| `acks-failed` | the first landed's ack; the lost and the raised ids are answered by the plant |
| `chain-two-dependents` | each dependent's acks, on `tFix` and on `tTwo` |

Five ack plants reach no door write, so the binding does not move them: `acks-later-key`,
`acks-withdrawn-question` and the three `acks-refused-` plants. Their criteria are TOOL-dMendedMail-1's.

`acks-no-session` keeps testing the no-session case with the binding in place. The plant pops
`CLAUDE_CODE_SESSION_ID` from the environment before its move
(`tools/loop/loop_transition.py@548c1061:1820`). The driver's mail writer then refuses the ack
`no session id` before it calls the door, and the door reads a binding only by that session id. A
binding of `s-notice` in the clone is therefore never read on that run.

The binding goes in `write_transition_plant`, once, inside the block that creates the bare remote,
guarded by `notices or acks`, the two flags the function already derives. The env passed is
`read_clean_env(USERNAME=read_fleet_user(), CLAUDE_CODE_SESSION_ID=FX_SESSION)`, the values each
branch sets in `os.environ` later, with `read_clean_env` imported from `loop_witness` as `claim.py`
imports it. One call covers all eighteen plants.

The mail ref's checks then hold for the bound writer. The ref's `<tag>` is the fleet tag the driver
resolves for the user, `a` in the observed line, which is the node the factory binds. Its segment is
`derive_ref_segment` of `s-notice`, the bound session.

### The probe

Run on a scratch copy of `e63f57de` outside the repository, every plant singly and at most three at
a time, never the suite (PINNED, node d, 2026-12-23). The copy carried all three fixes: unit 1's
renames of `fy`, `fz`, `dA` and `dB` to `fYew`, `fZed`, `dAnt` and `dBee`, unit 2's two relation keys,
and this binding, guarded by `notices or acks`.

- **Held.** All 44 plants of `PLANTS` ran. Every one of the 115 rows of `run_selftest` (PINNED, node d, 2026-12-23)
  that reads a plant held against its plant's exit and output. The suite's two other rows, `definition` and
  `progress unknown event`, held when run alone. So no row of the suite stays red once the three
  units land.
- **Red without the binding.** With the renames alone, `acks-landed`, `acks-confirmed`,
  `acks-withdrawn`, `acks-takeover` and `chain-two-dependents` printed
  `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding` and MISSED. With the renames and the
  relation keys but no binding, `acks-superseded`, `acks-failed` and the four `notices-` plants each
  printed a `no-binding` refusal and exited 1, `notices-repeat-key` closing `not held` and the rest MISSED. `deps-notices` printed the
  same refusal in TOOL-dMendedMail-2 F1's probe.
- **`acks-no-session`.** It held both with and without the binding, and with it printed
  `mail ack not posted: a1a2a3a4a5a6 · mail — not written: no session id`.

### Files touched (estimate)

- `tools/loop/placement.py`
- `tools/loop/claim.py`
- `tools/loop/budget.py`
- `tools/loop/loop_transition.py`
- `memory/map/generated/symbols.json`, regenerated by `gen_map.py --write`, with the two rows of
  `read_fleet_row` and `write_fixture_binding`; the pass commit carries it

`tools/loop/claim.py` is shared with TOOL-dMendedMail-1, which lands first by order. This unit's edit is
the one call after `env` is built in `check_claim_plant` and its import, and it does not touch the
`mail-held` branch. No path here is on the kickoff manifest's `watch:` line, so no `last-audit`
re-stamp is owed.

`tools/loop/loop_transition.py#write_transition_plant` is also edited by TOOL-dMendedMail-2, which
lands first by order. That unit's edit is the `render_edges` call above the commit. This unit's is one call
inside the later bare-remote block, so the two hunks do not overlap. TOOL-dMendedMail-1's rename of
`FX_DEPENDENTS` is a third hunk, at the module's constants.

### Alternatives rejected

- **The node writer, `door --node <tag>`.** Rejected because `run_entry_claim` refuses an unset session
  id before its first write, so this route cannot reach the door from `--entry-claim` at all.
- **`session_binding.py bind` with a SessionStart payload.** It is the hook's own verb, but it derives
  `node` from `GOV_NODE` or the clone's fleet resolution (`tools/runtime/session_binding.py#derive_node_tag`),
  which the scratch clone does not pin. `set` names the node the driver's `resolve_fleet_tag` will
  stamp on the lease record. Whether `bind` would resolve the same tag in the scratch clone is
  UNVERIFIED.
- **Copying `budget.py`'s loop into `claim.py`.** That is a second copy of one step, which the charter's
  `[reuse]` rule turns into a factory at its second instance.
- **The factory in `tools/loop/loop_witness.py`.** That module holds git and file primitives; the fleet
  row both values come from is read in `placement.py`, and both callers already import from it.

## 5. Acceptance criteria

Each plant criterion is observed RED first, at the base, by the same command: its line reads `MISSED`
and names `no-binding`.

- **AC1** — When `python tools/loop/claim.py --fixture --plant patch-owner-unratified` runs, it exits 0
  and prints `claim: patch-owner-unratified · ... · held`.
  Red when: the `write_fixture_binding` call is deleted from `check_claim_plant`, and the line reads
  `MISSED` naming `no-binding`.
- **AC2** — When `python tools/loop/claim.py --fixture --plant patch-owner-ratified` runs, it exits 0
  and prints `claim: patch-owner-ratified · ... · held`.
  Red when: the binding call is deleted, and the ratified run exits 2 at the lease, not 0.
- **AC3** — When `python tools/loop/claim.py --fixture --plant patch-owner-rejected` runs, it exits 0
  and prints `claim: patch-owner-rejected · ... · held`.
  Red when: the binding call is deleted, and the line reads `MISSED` naming `no-binding`.
- **AC4** — When `python tools/loop/claim.py --fixture --plant refusals` runs, it exits 0 and prints
  `claim: refusals · ... · held`.
  Red when: the binding call is deleted, and the `stray staged` step exits 2 at the lease instead of 1
  at the scaffold.
- **AC5** — When `python tools/loop/claim.py --fixture --plant claim-twice` runs, it exits 0 and prints
  `claim: claim-twice · ... · held`.
  Red when: the binding call is deleted, and the first claim exits 2 naming `no-binding`.
- **AC6** — When `python tools/loop/claim.py --fixture --plant slug-taken` runs, it exits 0 and prints
  `claim: slug-taken · ... · held`, its request ref holding one `route-back · item.entry.claim` row.
  Red when: the binding call is deleted, and the draw is refused `no-binding`, so no row is written and
  the exit is 2, not 5.
- **AC7** — When `python tools/loop/claim.py --fixture --plant stale-holder` runs, it exits 0 and prints
  `claim: stale-holder · ... · held`.
  Red when: the factory binds a node other than the fleet tag the driver stamps, and the take-over is
  refused `cross-session`.
- **AC8** — When `python tools/loop/claim.py --fixture --plant overlap-warn` runs, it exits 0 and prints
  `claim: overlap-warn · ... · held`.
  Red when: the binding call is deleted, and the line reads `MISSED` naming `no-binding`.
- **AC9** — When `python tools/loop/claim.py --fixture --plant first-record` runs, it exits 0 and prints
  `claim: first-record · ... · held`.
  Red when: the binding call is deleted, and no scaffold commit is made because the lease was refused.
- **AC10** — When `python tools/loop/claim.py --fixture --plant first-record-patch` runs, it exits 0 and
  prints `claim: first-record-patch · ... · held`.
  Red when: the binding call is deleted, and the line reads `MISSED` naming `no-binding`.
- **AC11** — When `python tools/loop/claim.py --fixture --plant mail-held` runs, it exits 0 and prints
  `claim: mail-held · ... · held`, the claim held naming the open message id.
  Red when: the binding call is deleted, and the run exits 2 at the lease before the mail guard reads.
  fixture: TOOL-dMendedMail-1's rename of `fy` landed first; without it this plant reds for that cause.
- **AC12** — When `python tools/loop/claim.py --fixture` runs, it exits 0 and every case of `PLANTS`
  prints `held`.
  Red when: any plant above, or one of the four that held at the base, prints `MISSED`.
  permission: this is the `loop claim fixtures` held suite, run only on the owner's typed
  `slow suites:` line; otherwise it is named OWED.
  cost: the leg's ceiling is the `ceiling` value in `tools/gate-legs.json`; each plant drives the
  driver against a bare remote.
- **AC13** — When `python tools/loop/budget.py --fixture --plant placement-loop` runs, and the same for
  each other key of `REQUEST_PLANTS` in `tools/loop/budget.py`, each prints `held`.
  Red when: the factory drops the `owner machine` step, and a request plant's commit count moves by the
  published text.
- **AC14** — When
  `grep -n "write_fixture_binding\|session_binding.py" tools/loop/claim.py tools/loop/budget.py tools/loop/loop_transition.py`
  runs, it prints one `write_fixture_binding` call in each file and no `session_binding.py` resolve in
  any of them.
  Red when: `budget.py` keeps its inline `set` loop beside the factory call.
- **AC15** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant deps-notices` runs, it exits 0 and prints
  `loop: fixture · deps-notices · held`, with no `no-binding` line in its output.
  Red when: the `write_fixture_binding` call is deleted from `write_transition_plant`, and each notice
  post prints `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`.
  fixture: TOOL-dMendedMail-2's render fix landed first. Without it the plant raises a KeyError
  before any post, so this criterion has no red to observe.
- **AC16** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant <case>` runs for each `<case>` of
  `notices-two-dependents`, `notices-refused`, `notices-repeat-key` and `notices-reposted`, its output
  carries no `no-binding` line and it prints `loop: fixture · <case> · held`.
  Red when: the binding call is deleted, and a real post of the plant is refused `no-binding`.
  fixture: TOOL-dMendedMail-2's render fix and TOOL-dMendedMail-1's rename of `dA` and `dB` landed
  first. The probe under section 4 observed both the red and the held line.
- **AC17** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant acks-landed` runs, it exits 0 and prints
  `loop: fixture · acks-landed · held` and its `state` line ending `· acked`, with no `no-binding` line in its output.
  Red when: the binding call is deleted, and its real ack post is refused
  `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`, the move exiting 1.
- **AC18** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant acks-confirmed` runs, it exits 0 and prints
  `loop: fixture · acks-confirmed · held`, with no `no-binding` line in its output.
  Red when: the binding call is deleted, and its real ack post is refused
  `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`, the move exiting 1.
- **AC19** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant acks-superseded` runs, it exits 0 and prints
  `loop: fixture · acks-superseded · held` and `refused — tFix · mail open `, with no `no-binding` line in its output.
  Red when: the binding call is deleted, and its real ack post is refused
  `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`, the move exiting 1.
- **AC20** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant acks-failed` runs, it exits 0 and prints
  `loop: fixture · acks-failed · held` and its `stderr · mail — ack not posted ` line, with no `no-binding` line in its output.
  Red when: the binding call is deleted, and its real ack post is refused
  `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`, the move exiting 1.
- **AC21** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant acks-takeover` runs, it exits 0 and prints
  `loop: fixture · acks-takeover · held` and `loop: fixture · record · exit 0`, with no `no-binding` line in its output.
  Red when: the binding call is deleted, and its real ack post is refused
  `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`, the move exiting 1.
- **AC22** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant acks-withdrawn` runs, it exits 0 and prints
  `loop: fixture · acks-withdrawn · held` and its `stderr · mail — acked withdrawn ` line, with no `no-binding` line in its output.
  Red when: the binding call is deleted, and its real ack post is refused
  `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`, the move exiting 1.
- **AC23** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant chain-two-dependents` runs, it exits 0 and prints
  `loop: fixture · chain-two-dependents · held` and `loop: fixture · record · exit 0`, with no `no-binding` line in its output.
  Red when: the binding call is deleted, and its real ack post is refused
  `door — refused · refs/gov/mail/tFix/a/s-notice · no-binding`, the move exiting 1.
- **AC24** — Once units 1 and 2 are built, when
  `python tools/loop/loop_transition.py --fixture --plant acks-no-session` runs with the binding in
  place, it exits 0, prints `loop: fixture · acks-no-session · held`, and prints
  `mail ack not posted: a1a2a3a4a5a6 · mail — not written: no session id`.
  Red when: the plant stops unsetting `CLAUDE_CODE_SESSION_ID`, so the bound session's ack posts and
  the owed refusal does not print.

## 6. Gates

`loop claim fixtures` · `loop budget fixtures` · `loop placement fixtures` · `loop transition record` · `recall floor` · `recall floor arms`

The first four are held loop suites: they run on the owner's typed `slow suites:` line, else they are named
OWED. No new arm: the plants above are existing cases of `tools/loop/claim.py#PLANTS`,
`REQUEST_PLANTS` in `tools/loop/budget.py` and `PLANTS` in `tools/loop/loop_transition.py`.

The guard join over Files touched owes `recall floor` and `recall floor arms`, from the regenerated
`symbols.json` under `memory/`.

The header closes the two asks of the `loop claim fixtures` suite and the two of the
`loop transition record` suite. Each accept line is its suite green on the daily held job at the
default branch's tip. No pass observes that: it is observed on the next daily held job after landing,
and the suites themselves are OWED here. The transition pair closes here because this unit lands
last of the three that fix that suite, after TOOL-dMendedMail-1 and TOOL-dMendedMail-2, and the probe
under section 4 found no row the three leave red.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §3 · §4 · §6 · the header moves to order 3 after TOOL-dMendedMail-2 and closes
  the claim suite's asks, TOOL-aTetheredBrood-31 and TOOL-dBoundRoles-99. The `acks-` non-goal states
  the scratch probe's result, and §6 states where the closed asks' green is observed.
- rev-3 · 2026-12-23 · §1 · S1 · S4 · §3 · §4 · AC16 · AC17 · AC18 · AC19 · AC20 · AC21 · AC22 · AC23 ·
  AC24 · §6 · the driver widened S4 to the ack plants, each `acks-` case and `chain-two-dependents`.
  The goal, the non-goal that excluded them, the design and the edges match it, and AC17 to AC24 are
  new. The header closes TOOL-aTetheredBrood-27 and TOOL-dBoundRoles-98, after a probe of every
  transition plant with the three units' fixes applied.
- rev-4 · 2026-12-23 · §4 · §6 · folds `2026-12-23-build-TOOL-dMendedMail-3-deviation-5`, Files
  touched naming the regenerated `symbols.json` and §6 the two legs its guard join then owes, and
  `2026-12-23-build-TOOL-dMendedMail-3-deviation-8`, the pin on the probe's row count.

## 9. Reuse audit

The seam extended is `tools/loop/budget.py#run_request_draw_plant`'s binding step, which
TOOL-dWellOiledMachine-1011 S5 added: this unit lifts it into `tools/loop/placement.py` as
`write_fixture_binding` and calls it from the claim, budget and transition fixtures. No reuse scout record of dMendedMail names this
unit; the seam was found by the recall query below and by `grep` for `session_binding` over
`tools/loop/`, whose one hit is that step.

Recall terms used: `--terms "session binding fixture record door no-binding lease write session_binding set node owner machine scratch"`,
with the question "how does a loop fixture bind its session so the record door admits a lease write".
