# TOOL-dFreeFlow-13 — the render route hands `build.divergence` to every role whose text cites it, and the catalogue checker reds a cited policy key that a route does not hand

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 71ac11eeb · streams tooling · order 5

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md) | log | TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15 |
| [2026-12-14-build-TOOL-dFreeFlow-13-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dFreeFlow-13-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dFreeFlow-13-deviation-6.md](../build/2026-12-14-build-TOOL-dFreeFlow-13-deviation-6.md) | deviation | — |
| [2026-12-14-build-TOOL-dFreeFlow-13-deviation-7.md](../build/2026-12-14-build-TOOL-dFreeFlow-13-deviation-7.md) | deviation | — |
| [2026-12-14-build-TOOL-dFreeFlow-13-red-fix-3.md](../build/2026-12-14-build-TOOL-dFreeFlow-13-red-fix-3.md) | red-fix | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-13-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-13-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-13-3-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-13-4-builder.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-4-builder.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-13-5-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-5-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-13-6-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-6-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-13-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-brief.md) | research | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-13-fold.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-fold.md) | research | — |
| [2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md](../reviews/2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md) | diff-review | TOOL-dFreeFlow-14 TOOL-dFreeFlow-15 |
| [2026-12-20-build-TOOL-dGradedGrowth-5-seen-red.md](../../dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-5-seen-red.md) | log | TOOL-dGradedGrowth-5 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15 |

<!-- /gen:spec-records -->

## 1. Goal

A builder spawned through `handoff.py render --role gov-builder` finds the value of `build.divergence`
in its task, so a repository set to `hand-back` gets a builder that hands back. This closes H1 of the
closing diff review, round 1 (review id 4). The catalogue checker gains R17, which reds a policy key a
role's text cites when the render route or a harness that spawns the role does not hand it.

## 2. Scope (IN)

- **S1** — `roles_lib.HANDED_POLICY_KEYS`, a column-0 tuple constant in `tools/roles/roles_lib.py`
  holding the one member `"build.divergence"`: the policy keys the render route hands to a role whose
  text cites them. Observed by AC3 and AC7.
- **S2** — `render_policy_blocks(root, role_text)` in `tools/roles/handoff.py`, and one call of it in
  `render_handoff`, as §4 "The hand" states. The block is `### <key>`, a blank line and the value
  `roles_lib.read_policy_setting` answers with its catalogue default. Observed by AC1, AC2 and AC3.
- **S3** — R17 in `tools/roles/check_roles.py`, its three halves as §4 "R17" states: the render half, the
  harness half and the both-ways half, an unarmed note where no catalogue reads, and an `R17` segment
  in the summary line. Observed by AC4, AC5, AC6, AC7 and AC8.
- **S4** — `read_register_field(home, name, table, field, kit_dir)` in `tools/roles/check_roles.py`,
  the factory of a sibling kit's TOML register read. `read_layer_tags` is deleted, and its one call
  becomes a call of the factory. R17's catalogue read is the factory's second call. Observed by AC9.
  **Readers:**
  by name: `tools/roles/check_roles.py`, the R2 layer join's call that spells `read_layer_tags`.
  by value: `tools/roles/check_roles.py`, the R2 layer join, which compares each role's `layer` with
  the set the read returns.
- **S5** — The `build.divergence` row of `tools/policy/unscanned-readers.txt` keeps its key and its
  path, and its reason is rewritten to be true: beside the main loop's read, it names the render's
  read through `roles_lib.HANDED_POLICY_KEYS`, a tuple no reader shape binds. Observed by AC10.
- **S6** — Two new arms in `tools/roles/adopt-roles.test.sh`, the `New arm:` lines of §7, with
  `FLOOR_ASSERTIONS` raised by six and its comment line naming this unit. NOT OBSERVED by a criterion
  of §6: the arms are suite arms, observed red and then green by the main loop at the close.
- **S7** — The docs: R17 in the docstring of `tools/roles/check_roles.py` with what it does not check;
  the hand in the docstring of `tools/roles/handoff.py`; the divergence paragraph and the rules
  paragraph of `tools/roles/README.md`; and the section "When a builder's spec and the code disagree"
  of `help/roles.md`. Observed by AC10.

## 3. Non-goals (OUT)

- No edit of the `gov-builder` role text, its `budget`, `.claude/agents/gov-builder.md` or
  `.claude/roles.json`. The role's sentence becomes true on the render route; its wording stays.
- No change to `tools/workflows/unattended-unit.js`, `tools/workflows/unattended-build.js` or the
  main loop's read: the harness route keeps its `divergence` argument.
- The value is authored text with no fact line, so no change to `tools/roles/spawn-guard.js`, and a
  policy edit after a render does not refuse the rendered handoff at the spawn.
- The `facts` verb hands no policy key: the unit harness carries the value itself.
- No catalogue row, preset or new policy key. No hand for a key other than `build.divergence`: R17
  grades every cited key, and today only `build.divergence` is cited.
- No grading of a repository key the overlay declares outside gov's catalogue.
- No edit of `tools/roles/render_agents.py` or of its `roles render selftest` leg (§4 "Alternatives
  rejected").
- Removing the hand-back route: it stays reachable under `build.divergence: hand-back`.
- The review's eight mediums and its low: TOOL-dFreeFlow-14's.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### What the render route hands today

The role text says, with no condition, "your task names the rule `build.divergence` selects"
(`tools/roles/agents/gov-builder.agent.md@6d8793fd:27`). The unit harness reads the value as its
`divergence` argument and refuses a typed call without it
(`tools/workflows/unattended-unit.js@3abb6488:306-323`). The other documented builder route is
`python <prefix>/roles/handoff.py render --role gov-builder --build <slug> --unit <id>`
(`AGENTS.md@9a9e5e25:216`). `tools/roles/handoff.py` and `tools/roles/roles_lib.py` spell
`divergence` nowhere: `git grep -c divergence 71634bc75 -- tools/roles/handoff.py
tools/roles/roles_lib.py` prints nothing. `git diff --stat 71634bc75 a16aceacb -- tools/ help/`
prints nothing, so HEAD's tools are the base the review read.

`render_handoff` (`tools/roles/handoff.py#render_handoff`) reads other policy keys through
`lib.read_policy_setting` (`tools/roles/roles_lib.py#read_policy_setting`), as `read_handoff_mode`
reads `roles.handoff-inputs` (`tools/roles/handoff.py#read_handoff_mode`). It renders the role's text
once, `role_text = lib.render_role(...)` (`tools/roles/handoff.py@1de36e6d:1229`), the composition
`tools/roles/roles_lib.py#render_role` returns: the base body, the overlay's level-5 units selecting the
role, and its `## Never`, `## Ceiling` and `## Return` sections. An authored block with no fact line is
already a block shape the render writes and the spawn guard admits: TOOL-dFreeFlow-4's route and
pointer lines (`tools/roles/handoff.py@1de36e6d:1377`).

### The hand

`HANDED_POLICY_KEYS = ("build.divergence",)` sits in `tools/roles/roles_lib.py` beside
`RETRIES_KEY` (`tools/roles/roles_lib.py@87e5a419:1897`), a comment above it naming this unit.

`render_policy_blocks(root, role_text)` returns a list of block strings. It takes each member of
`lib.HANDED_POLICY_KEYS` in order whose backticked spelling, `` `<key>` ``, occurs in `role_text`.
For each, it reads `lib.read_policy_setting(key, root, with_default=True)`. A value of None, which
no policy kit answers, adds no block. Any other value adds `"### %s\n\n%s" % (key, value)`. A refused
read raises `RolesError`, as the reader raises it.

`render_handoff` calls it once, with the `role_text` it already renders, after its `reads` loop and
before `if declaration is not None:` (`tools/roles/handoff.py@1de36e6d:1405`). It appends each block to
`blocks` as `("material", block, None)`: slot `material`, authored, no fence. The frame sort places
it with the other material blocks. Its heading carries no fact line, so `handed_keys` does not grow
and `lib.check_anchors` is unchanged. Under `--for` and `--stand-in` the destination's render goes
through `render_handoff` (`tools/roles/handoff.py#render_for_work_order`), so both carry the block.

This repository sets no `build.divergence`, so its builder renders read `proceed-recorded`, the
catalogue default. A fixture that commits `[build]` with `divergence = "hand-back"` renders
`hand-back`.

### R17

R17 runs after R16 in `check_roles` (`tools/roles/check_roles.py@9559d38b:999`).

- **The catalogue.** `read_register_field("policy", "catalogue.toml", "key", "name", kit_dir)`
  returns the set of catalogue key names. Where it returns None, R17 adds one note,
  `roles: note: R17 unarmed — <why>`, grades nothing, and the summary segment reads `R17 unarmed`.
- **A citation.** For each composed role whose `origin` is `gov`, the text is
  `lib.render_role(kit_dir, slot, memory_root, granted.get(slot, ()))`. Every backticked span of it whose
  whole content is a catalogue key name is a citation `(slot, key)`, counted once per pair. A role whose
  render raises `RolesError` is skipped, as R5 skips it. A repository row carries no body and cites
  nothing.
- **The render half.** One defect per citation whose key is not in `lib.HANDED_POLICY_KEYS`, read
  at call time: `roles: <role file>: R17 — cites the policy key `<key>`, which handoff.py render does
  not hand: roles_lib.HANDED_POLICY_KEYS does not hold it`.
- **The harness half.** For each composed workflow whose `driver` is `workflow`, whose `harness`
  matches `JS_HARNESS_RE` and resolves held through `lib.resolve_harness_path`, and that has a stage
  row whose `role` is a citing slot: one defect per citation whose key the harness file's text does not
  contain, at most one per workflow and citation: `roles: <harness>: R17 — the workflow <name> spawns
  <slot> as stage <key>, whose text cites the policy key `<k>`, and this harness never spells it`. An
  unheld harness is R9's note and is not graded here.
- **The both-ways half.** One defect per member of `lib.HANDED_POLICY_KEYS` that names no catalogue
  key, and, for a member that names one, one defect where no citation names it, each against
  `tools/roles/roles_lib.py`. The uncited arm is an `elif` after the catalogue arm: a member naming no
  catalogue key is uncited by construction, so it takes the one defect, not two.
- **The summary.** The segment `R17 <c> citation(s) over <r> route(s)`, where `c` is the citation
  count and `r` is the number of routes graded: one render route per citation, plus each graded
  workflow per citation.

At writing, the candidate predicate over the real tree finds one citation, `gov-builder` citing
`build.divergence`, out of 279 catalogue key rows (PINNED, measured 2026-12-14 at `a16aceacb`). The
role is spawned by the `spec-write` stage `builder` through `unattended-build.js`, and by the `build`
stage `builder` through `unattended-unit.js` (`tools/roles/workflows.toml@402150f9:107-137`,
`tools/roles/workflows.toml@402150f9:213-225`). Each harness spells the key. Over HEAD's tree, the
render half would name `gov-builder` and the harness half nothing. Once the tuple lands, the summary
reads `R17 1 citation(s) over 3 route(s)`.

### The factory

`read_layer_tags` (`tools/roles/check_roles.py#read_layer_tags`) is the first instance: it resolves
the playbook kit's `layers.toml` through `lib.resolve_kit_dir`, reads it with `tomllib`, and returns
`(set of each row's tag, "")` or `(None, why)`. R17's catalogue read is the second, so the factory is
extracted (`[reuse]`). `read_register_field(home, name, table, field, kit_dir)` resolves `<name>` of
the kit homed at `<home>`, reads every `[[<table>]]` row, and returns `(set of each row's string
<field>, "")`. A `LookupError` returns `(None, <its text>)`, and an unreadable file returns `(None, "the
<table> register does not read: <error>")`, which for the layer register is today's text. The call at
`tools/roles/check_roles.py@9559d38b:445` becomes `read_register_field("playbook", "layers.toml", "layer",
"tag", kit_dir)`.

### What this does not check

- The hand: that the role reads or obeys the block. The role text states both values.
- The hand: a repository with no policy kit. No block is written, and the role falls back to its
  stated default, `proceed-recorded`.
- R17's harness half grades spelling only: not that the harness reads the key, hands its value, or
  hands it on the right branch.
- R17's render half grades the tuple, not that `render_handoff` honours it; the roles suite's arm
  observes that.
- R17 does not see a citation outside backticks, a key the overlay declares outside gov's catalogue,
  or a route that is neither `handoff.py render` nor a stage row's harness, such as the build Skill's
  steps.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `HANDED_POLICY_KEYS` | Python module constant | ungraded: the lexicon declares no `py.constant` cell |
| `render_policy_blocks` | Python function | `lexicon naming predicates` |
| `read_register_field` | Python function | `lexicon naming predicates` |
| R17 | rule of `tools/roles/check_roles.py` | `roles catalogue` |

Each function name was graded by `python tools/lexicon/lexicon.py --suggest <name> --as py.function`,
which printed `OK` for both.

### Migration

None for records. Every render for a citing role gains one block. Rendered prompt records already
committed are not touched, and R16 grades their markers as before.

### Files touched (estimate)

- `tools/roles/roles_lib.py`
- `tools/roles/handoff.py`
- `tools/roles/check_roles.py`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/README.md`
- `tools/policy/unscanned-readers.txt`
- `help/roles.md`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator with
  `read_register_field` and `render_policy_blocks` added and `read_layer_tags` removed: the freshness
  assertion of the `codebase-map coverage + freshness` leg, which the pre-commit hook runs, reds a
  stale one.

### Alternatives rejected

- Rewording the role so it names the default only where the task carries no value. A repository set
  to `hand-back` would still get a builder that proceeds on this route, which the brief's goal closes.
- The render deriving every handed key from the role text against the catalogue, with no tuple. The
  render half of R17 would then re-run the render's own scan, a guard sharing state with what it
  guards (`[class]`). Every render of every role would also read a sibling kit's catalogue.
- A front-matter field declaring the keys a role reads. It needs a `role-schema.toml` row, a
  `role-row-schema.toml` field row and a tag-index change for one key (`[yagni]`).
- The fact key `record:.governance/policy.toml@<sha12>` over the value. A default value has no line
  in that file, and any policy edit would refuse every rendered builder handoff at the spawn.
- R17 in the `roles render selftest` leg the finding names. That leg runs
  `render_agents.py --selftest`, its subject `kit`, over fixtures of the agent-type render, and reads
  no repository's roles or harnesses (`tools/gate-legs.json`). The repository's role files are graded
  by `roles catalogue`, `check_roles.py`, subject `repo`, which already joins roles to harnesses as R9.
- Making the read visible to the policy kit's reader scan and deleting the unscanned row. The scan
  binds a name only to a one-string literal or a one-line literal tuple in the same file
  (`tools/policy/check_policy.py#scan_reader_keys`), so a declared tuple read in a loop would need a
  per-key literal beside it, a second spelling of the one fact.

## 5. Production-readiness checklist

- security — no new write path or surface. The block is a policy value the renderer reads at the
  landed revision and writes as authored text.
- perf / scale — the render adds one policy read per handed key a role cites, and none for any other
  role. R17 renders each gov role's text once more; `roles catalogue` has a ceiling of
  120 seconds, declared at tools/gate-legs.json@efb03a53:1657.
- error / empty / loading states — no policy kit: no block, and R17 unarmed with a note. A refused
  policy read: `RolesError`, as today. A tuple member naming no catalogue key: an R17 defect.
- observability — the block's heading names the key; R17's summary segment counts citations and
  routes, and reads `unarmed` where nothing was graded.
- risks — the suite's arms that render `gov-builder` with a policy kit in their fixture now see one
  more block (arms 37 and 40 commit a policy file and render it); an arm pinning the whole task's
  blocks adapts at the close.
- testing — two new arms in `tools/roles/adopt-roles.test.sh`; the probes of §6 run the unit's own
  functions directly.
- migration — none.
- user docs — `help/roles.md`, `tools/roles/README.md`.

## 6. Acceptance criteria

The probes run from the repository root at the unit's commit. `<spec4>` is
`memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-4.md` and `<brief>` is
`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md`. `R` is `python
tools/roles/handoff.py render --role gov-builder --build dFreeFlow --unit TOOL-dFreeFlow-4 --input
spec=<spec4> --input prompt=<brief> --part task --stdout`. `C` is a `python -c` that puts
`tools/roles` on `sys.path`, imports `check_roles`, applies the stated patch to `check_roles.lib`,
and prints each defect holding `R17`, each note holding `R17`, and the summary line of
`check_roles.check_roles(<repo root>, <repo root>/tools/roles)`.

- **AC1** — When `R` runs, `grep -A2 '^### build.divergence$'` over its output prints the heading, a
  blank line and `proceed-recorded`.
  Red when: the render hands no key, so the grep prints nothing, as the same command prints at
  `71634bc75`, observed at writing.
- **AC2** — When the fixture below runs `R`, `grep -A2 '^### build.divergence$'` over its output
  prints the heading, a blank line and `hand-back`.
  Red when: the render ignores the policy file and hands the default, or hands nothing.
  fixture: a clone of the unit's commit under `%TEMP%/ff13fx`, its `origin` removed, `main` checked
  out at that commit, and one commit appending `[build]` and `divergence = "hand-back"` to
  `.governance/policy.toml`, so `policy.py get` reads the local `main` as the landed revision. The tree
  holds no such fixture today.
  cost: one clone of the repository.
- **AC3** — When `python -c` imports `handoff` and `roles_lib` from `tools/roles` and prints
  `handoff.render_policy_blocks(root, roles_lib.render_role(handoff.KIT_DIR, slot, "memory"))` for
  `slot` `gov-builder` and then `gov-tester`, it prints `['### build.divergence\n\nproceed-recorded']`
  and then `[]`.
  Red when: the hand ignores the citation, so `gov-tester` gains the block, or the tuple is empty, so
  `gov-builder` gets none.
- **AC4** — When `C` runs with no patch, it prints no R17 defect and no R17 note, and the summary
  carries `R17 1 citation(s) over 3 route(s)`.
  Red when: the citation scan finds nothing, so the summary reads `R17 0 citation(s)` and an empty
  population passes as coverage.
  figure: the 1 and the 3 are PINNED, measured at writing over `a16aceacb`; the run re-derives both.
- **AC5** — When `C` runs with `check_roles.lib.HANDED_POLICY_KEYS = ()`, it prints exactly one R17
  defect, naming `gov-builder.agent.md` and `build.divergence`. This is the render route as it stood
  at `71634bc75`.
  Red when: R17's render half reads no tuple, or reads a copy taken at import.
- **AC6** — When `C` runs with `check_roles.lib.resolve_harness_path` wrapped so that the harness of
  the workflow `build`, `tools/workflows/unattended-unit.js`, resolves held to a scratch copy of it
  with every `build.divergence` replaced by `build.elsewhere`, it prints exactly one R17 defect, naming
  the scratch path, the workflow `build` and the stage `builder`.
  Red when: the harness half is not graded, or grades a harness no stage row maps to the citing role.
- **AC7** — When `C` runs with `check_roles.lib.HANDED_POLICY_KEYS = ("build.divergence",
  "roles.no-spawn", "no.such-key")`, it prints exactly two R17 defects, each naming `roles_lib.py`:
  one saying no citation names `roles.no-spawn`, one saying `no.such-key` names no catalogue key.
  Red when: the tuple is checked one way only.
- **AC8** — When `C` runs with `check_roles.lib.HANDED_POLICY_KEYS = ()` and
  `check_roles.lib.resolve_kit_dir` wrapped to raise `LookupError` for the home `policy`, it prints no
  R17 defect, one note opening `roles: note: R17 unarmed — `, and a summary carrying `R17 unarmed`.
  Red when: an unread catalogue grades zero citations and reads as a pass.
- **AC9** — When `git grep -n 'read_layer_tags' -- tools/roles/check_roles.py` runs, it prints
  nothing; `git grep -n 'def read_register_field' -- tools/roles/check_roles.py` prints one line;
  `git grep -n 'read_register_field("' -- tools/roles/check_roles.py` prints two lines, one naming
  `layers.toml` and one `catalogue.toml`; and `C` with no patch prints a summary carrying
  `roles by layer layer.roles=12, layer.runtime=1`.
  Red when: a second register reader is copied beside the first, or the layer join moves.
  figure: the layer counts are PINNED, read from the live check's summary at writing.
- **AC10** — When `git grep -n 'HANDED_POLICY_KEYS' -- tools/policy/unscanned-readers.txt
  tools/roles/README.md tools/roles/check_roles.py tools/roles/handoff.py` runs, each file prints at
  least one line; `git grep -n 'R17' -- tools/roles/README.md help/roles.md` and
  `git grep -n '### build.divergence' -- help/roles.md` each print at least one line;
  `git grep -c 'no tracked code calls the reader' --
  tools/policy/unscanned-readers.txt` prints nothing; and a `python -c` printing `'build.divergence' in
  check_policy.scan_reader_keys(<repo root>)`, with `tools/policy` on `sys.path`, prints `False`.
  Red when: a page does not state the hand or R17, the row's reason still says no code reads the key,
  or the scan reads the key and the row becomes a finding.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `roles catalogue` · `roles adopter self-test` · `spawn-guard self-test` · `policy fixtures` · `unattended-build self-test` · `policy check` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

`roles catalogue` runs R17 over the repository. `roles adopter self-test` holds the new arms.
`spawn-guard self-test`, `policy fixtures` and `unattended-build self-test` are the legs whose guards
name `tools/roles/handoff.py`, `tools/roles/roles_lib.py`, `tools/roles/check_roles.py` or
`tools/policy/`. All four self-test legs run outside any pass. The close runs the suites of the roles
and policy kits directly, as the brief's gates say, and `spawn-guard self-test` is a slow suite, run
only on the owner's typed opt-in. `policy check` grades the unscanned row. `docs` grades the pages.
`codebase-map coverage + freshness` grades the re-rendered `memory/map/generated/symbols.json`, and
`recall floor` and `recall floor arms` are the legs whose guards name it.

New arm: tools/roles/adopt-roles.test.sh · covers AC2 AC3 · a fixture committing `build.divergence = "hand-back"` whose `gov-builder` render carries the block naming `hand-back` and whose `gov-tester` render carries none; red with the `render_policy_blocks` call removed from `render_handoff` · FLOOR_ASSERTIONS +2
New arm: tools/roles/adopt-roles.test.sh · covers AC4 AC5 AC6 AC7 · `check_roles.py` over a fixture holding the policy kit and a stub harness at each of the two harness paths, each spelling the key: clean, then the fixture's tuple emptied, then one stub's spelling removed, then an uncited member added; red with R17's halves removed · FLOOR_ASSERTIONS +4

The arm numbers are the next free ones after arm 52 when the pass runs.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the promotion brief
  `2026-12-14-prompt-TOOL-dFreeFlow-13-brief`, item H1 (review id 4), grounded at `a16aceacb`, whose
  tools equal `71634bc75`.
- rev-2 · 2026-12-14 · §4 Files touched · folds `2026-12-14-build-TOOL-dFreeFlow-13-deviation-6`
  (additive): the list gains `memory/map/generated/symbols.json`, which the pass re-renders, and §7
  gains the three legs that grade or guard it; and §5 pins the `roles catalogue` ceiling to the leg
  manifest's line, for the pinned-facts arm.
- rev-2 · 2026-12-14 · §4 "R17" · folds `2026-12-14-build-TOOL-dFreeFlow-13-deviation-7`
  (editorial): the both-ways half reads the uncited arm only for a member that names a catalogue key,
  so AC7's tuple prints exactly two defects. No criterion's observation moves.

## 10. Reuse audit

The seams this unit extends: `tools/roles/roles_lib.py#read_policy_setting`, the policy read every
render already makes; the authored block with no fact line that `render_handoff` writes for a route
or pointer line; `tools/roles/roles_lib.py#render_role`, the role's one composition; and
`tools/roles/roles_lib.py#resolve_harness_path` with `JS_HARNESS_RE`, R9's harness resolution. The
sibling-register read `tools/roles/check_roles.py#read_layer_tags` is the kind's first instance, so
R17's catalogue read extracts its factory instead of copying it. `python
tools/codebase-map/reuse_lookup.py "hand a policy key value to a spawned role in its rendered task"`
ranked generic `key` names and other kits' policy readers, `read_policy_value` and
`read_policy_kit`, which a kit importing no sibling kit cannot call; `python
tools/codebase-map/reuse_lookup.py "check role text cites policy catalogue key read register rows
sibling kit"` ranked generic `rows`, `read` and `resolve_kit_dir` names. Neither found a reader of the
catalogue's key names inside the roles kit, which is why the factory is new.
Recall terms used: hand a policy key value to a spawned role in its rendered task; check role text
cites policy catalogue key read register rows sibling kit.
