# TOOL-dGradedGrowth-2 — one test finds a role's cited policy keys for the checker and the render, and an overlay's citation is noted against the overlay

**Status:** CLOSED · rev-2 · 2026-12-20 · node d · Tier-2 · base 4ee3c011 · streams tooling · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-20-build-TOOL-dGradedGrowth-11-seen-red.md](../build/2026-12-20-build-TOOL-dGradedGrowth-11-seen-red.md) | log | TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-5 |
| [2026-12-20-build-TOOL-dGradedGrowth-2-1-acceptance-ledger.md](../build/2026-12-20-build-TOOL-dGradedGrowth-2-1-acceptance-ledger.md) | log | — |
| [2026-12-20-build-TOOL-dGradedGrowth-2-deviation-3.md](../build/2026-12-20-build-TOOL-dGradedGrowth-2-deviation-3.md) | deviation | — |
| [2026-12-20-build-TOOL-dGradedGrowth-2-red-fix-3.md](../build/2026-12-20-build-TOOL-dGradedGrowth-2-red-fix-3.md) | red-fix | — |
| [2026-12-20-build-TOOL-dGradedGrowth-2-widen-2.md](../build/2026-12-20-build-TOOL-dGradedGrowth-2-widen-2.md) | widen | — |
| [2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md](../build/2026-12-21-build-TOOL-dGradedGrowth-1-runlog-22304a41.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 TOOL-dGradedGrowth-10 TOOL-dGradedGrowth-11 TOOL-dGradedGrowth-12 TOOL-dGradedGrowth-17 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-brief.md) | research | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-prompt-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-prompt-writer.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-spec-writer.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-fold-spec-writer.md) | log | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-fold.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-fold.md) | research | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-prompt-TOOL-dGradedGrowth-1-spec-brief.md](../prompts/2026-12-20-prompt-TOOL-dGradedGrowth-1-spec-brief.md) | research | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |
| [2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1.md](../reviews/2026-12-20-review-TOOL-dGradedGrowth-1-closing-diff-review-round1.md) | diff-review | TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5 |

<!-- /gen:spec-records -->

## 1. Goal

R17 of `tools/roles/check_roles.py` and `handoff.py render` answer "which policy keys does this role's
text cite" with one function, so a key cited after a wrapped code span is found by both. A key cited in
an adopter's own overlay unit becomes a note naming that unit, and no adopter's overlay or exclusion reds
R17 against one of gov's vendored files. This closes M1, M2 and M6 of the review at `31e9098a4d`.

## 2. Scope (IN)

All three findings hold at BASE; §4 "What holds at BASE" gives the evidence. None is dropped.

- **S1** — `scan_cited_keys(text, keys)` in `tools/roles/roles_lib.py`: the members of `keys`, in the
  order given, whose backticked spelling `text` holds. It is the one citation test. Observed by AC1.
- **S2** — `render_policy_blocks` in `tools/roles/handoff.py` takes its keys from S1 over
  `HANDED_POLICY_KEYS`, and R17 takes its citations from S1 over the catalogue's keys, in place of the
  inline one-line regex it pairs backticks with. Observed by AC1, AC4 and AC9.
- **S3** — `read_role_parts(kit_dir, name, memory_root, gates=())` in `tools/roles/roles_lib.py`
  returns the three parts `render_role` joins, held apart: the base body, the overlay units and the
  closing sections. `render_role` joins what it returns, and its output does not change by a byte.
  Observed by AC2.
- **S4** — R17 grades gov's own text, the base body and the closing sections, as it does today. A
  key an overlay unit cites is never a defect. Where a route that spawns the role does not hand it, it
  is one `roles: note:` line per unit and key, naming the unit's tag and each such route. It counts for
  neither the harness half, the tuple's uncited half, nor the summary's counts. Observed by AC3 and AC8.
- **S5** — The uncited half of the tuple check reads the citations of every role file gov ships, not
  of the composed roles alone, so an adopter that excludes `role.gov-builder` gets no defect against
  `roles_lib.py`. Observed by AC5.
- **S6** — Arm 54 of `tools/roles/adopt-roles.test.sh` covers every R17 outcome: its `uncited` case
  gains a tuple member naming no catalogue key, and four cases join it, `wrapped`, `unarmed`, `overlay`
  and `excluded`. `FLOOR_ASSERTIONS` rises by four over the value TOOL-dGradedGrowth-1 leaves, with a
  comment line naming this unit. NOT OBSERVED by a criterion as a suite: the arms are observed red, then
  green, by the main loop at the close. AC3 to AC7 observe the same outcomes directly.
- **S7** — The docs: the R17 entry and its not-checked paragraph in the docstring of
  `tools/roles/check_roles.py`; the handed-keys paragraph in the docstring of `tools/roles/handoff.py`;
  the divergence and rules paragraphs of `tools/roles/README.md`; and the section "When a builder's
  spec and the code disagree" of `help/roles.md`. Observed by AC10.

## 3. Non-goals (OUT)

- No new member of `HANDED_POLICY_KEYS`, and no handing of a key because an overlay unit cites it.
- No change to what `handoff.py render` hands: it still tests the whole rendered text, so a handed key an
  overlay unit cites is handed, as today.
- No edit of a role file, a workflow harness, the policy kit, the loop kit or the playbook kit.
- R17's defect against a tuple member naming no catalogue key stays a defect.
- No fix of `read_cap_answer`, which raises `FileNotFoundError` over a policy kit that lost its
  `catalogue.toml` (§4 "The arms"). No install produces that state.
- R5, its growth rule and arm 55 are TOOL-dGradedGrowth-1's.

### Edges

none

## 4. Design

### What holds at BASE

`tools/` and `help/` at the writing commit equal BASE. Each fact was probed with the library's own
readers over a clone of that commit. The checker itself was not run: a hook refuses that leg to the role
that wrote this spec, so what the checker prints is read from its code.

- **M2.** Over a text whose first line ends inside a code span and whose second line closes it and then
  cites `build.divergence`, R17's regex found only the prose between the two spans. The render's
  substring test found the key.
- **M1.** An overlay unit selecting `role.gov-builder` and `role.gov-tester`, citing `build.worktree` and
  `build.divergence`, put both keys in both roles' `render_role` output. Gov's own text cites one key in
  one role. `read_role_units` returned the unit apart, with its tag.
- **M1's second route, not in the review.** With `instructions.exclude` holding `role.gov-builder`
  committed, `build_roles` returned the composition without that role and with no refusal. R17's
  `cited_keys` is built from the composition, so its `elif key not in cited_keys` branch reports
  `build.divergence` against `roles_lib.py`, a file the adopter cannot edit. It is the same defect: an
  adopter's own configuration reds a vendored file. S5 closes it.
- **M6.** No test file under `tools/` spells `R17 unarmed` or `names no key of the policy`.

### The citation test

```python
def scan_cited_keys(text, keys):
    return [key for key in keys if "`%s`" % key in text]
```

This is the test `render_policy_blocks` makes today, which the skeptic judged sound. It pairs nothing, so
no wrapped span can shift it. The render calls it with `HANDED_POLICY_KEYS` and keeps the tuple's order.
R17 calls it with the sorted catalogue names.

It is wider than the regex in one way: a bare key in prose exactly between two code spans, with no space
on either side, reads as cited. The checker and the render then agree that it is.

### The parts

`render_role` already holds its three parts apart before it joins them: `body`, `units` from
`read_role_units`, and `render_role_fields`' sections. `read_role_parts` is that first half moved out: the
front-matter parse, the two render-token refusals and the overlay read. It returns
`(body, units, fields)`, `units` being the `((unit, text), ...)` tuple `read_role_units` returns, with
`{{MEMORY_ROOT}}` substituted in each text. `render_role` calls it, wraps the units in the marked pair
and joins. The refusals keep their wording and their order.

R17 therefore never parses the `gov:repo` marks back out of a render, and a body line that spells a mark
cannot move text from one owner to the other. No key holds a newline, so no citation can span a join, and
the keys found in the parts are exactly the keys the render finds in the whole.

### R17

For each slot of `parsed`, gov's own role files in file order, R17 reads the parts once. A slot whose
read raises `RolesError` is skipped, as today.

1. **Gov's citations.** `scan_cited_keys` over the body and the fields, joined by a blank line. Every key
   found joins `cited_keys`, which the uncited half reads (S5).
2. A slot absent from `roles`, the composition, stops here: no route spawns it.
3. **The routes.** Each gov citation is graded on the render route and on each held harness, with the
   defects and the wording they have today.
4. **The overlay's citations.** `scan_cited_keys` over each unit's text. Each `(tag, key)` pair collects
   the routes that do not hand the key to the role: `handoff.py render to <slot>` where the tuple lacks
   the key, and `the workflow <name> to <slot>` for each held harness that spawns the slot and never
   spells it. A pair that collected at least one route is one note:

```
roles: note: .governance/instructions.toml#<tag> cites the policy key `<key>`, whose value is not handed by <route>[, <route>...]; state the value in the unit's own text
```

The note names the overlay, which the adopter owns, and no vendored file as a thing to edit. The path is
`roles_lib.OVERLAY_FILE`, in the `<file>#<tag>` form `render_role`'s R10 refusal already uses. A unit
selecting several roles still gives one line per key. A pair every route hands gives no line.

The note covers the harness routes as well as the render, because a unit for `gov-reviewer` that cites
`build.divergence` is handed the value by the render and by no review harness. Today that is a defect
against the harness file; silence would hide that the role reads a name with no value.

The summary segment keeps its form and its meaning: gov's citations over the routes graded for them.
The two tuple defects keep their wording. The unarmed branch is unchanged: with no catalogue, nothing is
graded and no overlay note prints.

### The arms

All are in arm 54, inside its existing Python slice, which prints one `<case> <0|1>` line per case. One
`check_arm` line is added per new case.

| Case | Staged state | Asserted |
|---|---|---|
| `uncited` (changed) | the tuple holds `build.divergence`, `roles.no-spawn` and `no.such-key` | two R17 lines, both naming `roles_lib.py`: `roles.no-spawn` with "no citation names", `no.such-key` with "names no key of the policy catalogue" |
| `wrapped` | `gov-tester.agent.md` gains a code span wrapped over two lines, then a citation of `roles.no-spawn` | one R17 line, naming `gov-tester.agent.md` and the key |
| `unarmed` | the fixture's policy kit directory renamed aside | no R17 defect, one `roles: note: R17 unarmed` line, `R17 unarmed` in the summary |
| `overlay` | a committed level-5 unit selecting `role.gov-builder` cites `build.worktree` | no R17 defect, one note naming the unit's tag and the key, no `gov-builder.agent.md` in it, and the clean case's summary segment |
| `excluded` | `role.gov-builder` committed in `instructions.exclude` | no R17 defect, and `R17 0 citation(s) over 0 route(s)` in the summary |

`gov-tester` is used for `wrapped` because no stage row of `tools/roles/workflows.toml` spawns it, so the
render half alone can answer, with one line.

`unarmed` moves the kit directory and not `catalogue.toml` alone, which departs from the review's
wording. With only the catalogue gone, `read_policy_setting` refuses and `read_cap_answer` raises an
uncaught `FileNotFoundError`, both observed over the clone, so a fixture role over its budget would end
the run in a traceback. With the kit gone both answer as they do for an adopter without it.

`overlay` and `excluded` need the whole playbook and loop kits, since the overlay read and the
composition run through them. The slice copies the homes arm 46 copies that the fixture lacks, after the
other cases, and commits. Each of the two resets to that commit afterwards. The `excluded` summary is its
liveness: with the composition unarmed, `gov-builder` would stay and the segment would count it.

Each planted file is restored before the next case. The loop's `len(got) == 1` becomes an expected count
per case. No new fork idiom is written: the new cases are Python in the one existing slice, and each
`check_arm` line repeats the form of the four beside it.

The comment above the arm is rewritten to state the cases, their staged breaks and what stays unchecked.

### What this does not check

- That a role obeys a handed value, or that a harness that spells a key hands it.
- A citation outside backticks, or of a key the overlay declares outside gov's catalogue.
- A citation inside a repository's own role row, which carries no body.
- A tuple member whose catalogue row is missing because the adopter updated the roles kit and not the
  policy kit: that stays a defect naming `roles_lib.py`.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `scan_cited_keys` | Python function | `lexicon naming predicates` |
| `read_role_parts` | Python function | `lexicon naming predicates` |

`python tools/lexicon/lexicon.py --suggest <name> --as py.function` printed `OK` for both.

### Migration

None. A rendered handoff does not change by a byte. An adopter whose bar is red on an overlay citation
turns green with a note at the update.

### Files touched (estimate)

- `tools/roles/roles_lib.py`
- `tools/roles/check_roles.py`
- `tools/roles/handoff.py`
- `tools/roles/adopt-roles.test.sh`
- `tools/roles/README.md`
- `help/roles.md`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator for the two new
  functions
- `memory/project/shell-role.txt`, the row of `tools/roles/adopt-roles.test.sh`
- `memory/builds/dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-2-widen-2.md`, the widen record
  of that row

That row holds exactly the suite's code lines, 2607 (PINNED, measured 2026-12-20 at BASE), so it has no
room for an added line, and it rises only by a `widen` record under this build's `build/`.
TOOL-dGradedGrowth-1 widened it in its own pass, to 2694 (DERIVED, that unit's widen record). This unit's
pass writes its own record and raises the row from there to the measured 2741 (DERIVED, the record above).
Neither raise waits for the close: the pass legs grade the row after each pass commit, so a later raise
would leave that leg red between the two.

### Alternatives rejected

- Pairing code spans across newlines in a paragraph. It is a second, harder test, and the render would
  have to adopt it too. The substring test has no pairing to get wrong.
- Splitting a rendered text at its `gov:repo` marks. It parses back what the library held apart, loses
  the unit's tag, and trusts marks an overlay or a body could spell.
- A `mark` argument or a second return value on `render_role`. Its other callers read one string.
- Handing every key the text cites, with no tuple. The guard and the act would then share one answer, so
  the render half could never fail (`[class]`). Sharing the test alone keeps the tuple the thing graded.
- A silent overlay citation. The role would read a policy key's name and never learn it has no value.
- Grading the uncited half only where nothing is excluded. Reading gov's own files answers the question
  the half asks, whether gov's tuple matches gov's roles, with no special case.

## 5. Production-readiness checklist

- security — no new write path or surface. The note prints a unit's tag and a catalogue key name, never
  the unit's text.
- perf / scale — R17 reads each gov role's parts once, as it renders each once today, and an excluded
  role once more. Each key test is a substring search over one role's text.
- error / empty / loading states — no catalogue: the unarmed note. A role that does not render: skipped,
  its defect named by R5 or R10. No overlay: `units` is empty and no note prints.
- observability — one note per overlay unit and key, naming the routes; the summary segment is unchanged.
- risks — the suite runs the checker four more times and copies more kits. The `roles adopter self-test`
  ceiling is 300 seconds (PINNED, read from `tools/gate-legs.json` 2026-12-20), so the close reads its
  wall. TOOL-dGradedGrowth-1 edits the same checker, suite and README first, so this unit builds on its
  commit.
- testing — five cases in arm 54; the probes of §6 run the unit's own functions over a fixture.
- migration — none.
- user docs — `help/roles.md` and `tools/roles/README.md`.

## 6. Acceptance criteria

`FX` is a clone of the unit's commit under `%TEMP%/gg2fx`, its `origin` removed and `main` checked out at
that commit, so the landed revision is the local `main`. The tree holds no such fixture today. Each
criterion commits what it plants in `FX` and resets after. `C` is a `python -B -c` that puts
`FX/tools/roles` on `sys.path`, imports `check_roles`, applies the stated patch to `check_roles.lib`,
calls `check_roles.check_roles(FX, FX/tools/roles)`, and prints each defect and note holding `R17` or
`cites the policy key`, then the summary line. It grades the fixture and never this repository's tree.

- **AC1** — When `python -B -c` prints `roles_lib.scan_cited_keys(t, ("roles.no-spawn",
  "build.divergence"))` for `t` a text in the shape of §4's M2 fact, it prints `['build.divergence']`; and
  `handoff.render_policy_blocks` over that text prints one block opening `### build.divergence`.
  Red when: the test pairs backticks within a line, so the wrapped span hides the key.
- **AC2** — When `python -B -c` renders every gov role through `roles_lib.render_role`, once from a clone
  of the unit's parent commit and once from `FX`, each holding the same committed overlay unit that
  selects `role.gov-builder`, the two texts are equal for every slot, and the one for `gov-builder` holds
  the unit's text between `<!-- gov:repo -->` and `<!-- /gov:repo -->`.
  Red when: a part is joined in another order, loses a blank line or keeps `{{MEMORY_ROOT}}`.
  cost: two clones of the repository.
- **AC3** — When `C` runs over a committed level-5 unit that selects `role.gov-builder` and cites
  `build.worktree`, it prints no R17 defect and one note, which names the unit's tag, the key,
  `handoff.py render`, and the workflows `spec-write` and `build`, and holds no `.agent.md`; the summary
  carries the same R17 segment `C` prints over `FX` with nothing planted.
  Red when: the unit's text joins gov's, as on main's code, which prints one defect naming
  `gov-builder.agent.md` and one per harness.
- **AC4** — When `C` runs over `gov-tester.agent.md` with a wrapped code span and then a citation of
  `roles.no-spawn` appended, it prints one R17 defect, naming that file and the key.
  Red when: R17 keeps the regex, as on main's code, which prints none.
- **AC5** — When `C` runs over `instructions.exclude` holding `role.gov-builder`, it prints no R17 defect,
  and the summary carries `R17 0 citation(s) over 0 route(s)`.
  Red when: the uncited half reads the composition, as on main's code, which blames `roles_lib.py`.
- **AC6** — When `C` runs with `check_roles.lib.HANDED_POLICY_KEYS` set to `build.divergence`,
  `roles.no-spawn` and `no.such-key`, it prints two R17 defects, one saying no citation names
  `roles.no-spawn` and one saying `no.such-key` names no key of the policy catalogue.
  Red when: either branch of the tuple check is removed.
- **AC7** — When `C` runs with `FX/tools/policy` renamed aside, it prints no R17 defect, one note opening
  `roles: note: R17 unarmed`, and a summary carrying `R17 unarmed`.
  Red when: the note's line is removed, so a skipped R17 reads as a pass.
- **AC8** — When `C` runs over AC3's unit with `check_roles.lib.HANDED_POLICY_KEYS` set to
  `build.divergence` and `build.worktree`, it prints one R17 defect, saying no citation names
  `build.worktree`; and over a unit that selects `role.gov-reviewer` and cites `build.divergence`, it
  prints no R17 defect and one note naming the workflows `spec-review` and `closing-review`.
  Red when: an overlay citation counts for the uncited half, or reds the review harness.
- **AC9** — When `git grep -n 'scan_cited_keys' -- tools/roles/*.py` runs, it prints the definition in
  `roles_lib.py` and a call in each of `check_roles.py` and `handoff.py`; and `git grep -n
  'read_role_parts(' -- tools/roles/*.py` prints the definition, the call in `render_role` and the call in
  `check_roles.py`.
  Red when: a caller keeps its own citation test or its own split of the text.
- **AC10** — When `git grep -n 'overlay unit' -- help/roles.md tools/roles/README.md` is read beside each
  page's R17 paragraph, each states that an overlay unit's citation is a note naming the unit and never a
  defect; and the R17 entry of `check_roles.__doc__` states the same.
  Red when: a page still says every cited key the render does not hand is red.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `roles catalogue` · `roles render wiring` · `roles adopter self-test` · `spawn-guard self-test` · `policy fixtures` · `unattended-build self-test` · `portability (shell lines only shrink)` · `docs` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms`

`roles render wiring` re-renders every agent type, so it reds if `render_role` moved by a byte. The
self-test legs run outside any pass.

New arm: tools/roles/adopt-roles.test.sh · covers AC6 · the `uncited` case's tuple gains `no.such-key`; green on main's code, red with R17's catalogue branch removed · none, its assertion exists
New arm: tools/roles/adopt-roles.test.sh · covers AC4 · the `wrapped` case; red on main's code as it stands · FLOOR_ASSERTIONS +1
New arm: tools/roles/adopt-roles.test.sh · covers AC7 · the `unarmed` case; green on main's code, red with the unarmed note's append removed · FLOOR_ASSERTIONS +1
New arm: tools/roles/adopt-roles.test.sh · covers AC3 · the `overlay` case; red on main's code as it stands · FLOOR_ASSERTIONS +1
New arm: tools/roles/adopt-roles.test.sh · covers AC5 · the `excluded` case; red on main's code as it stands · FLOOR_ASSERTIONS +1

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft from `2026-12-20-prompt-TOOL-dGradedGrowth-1-spec-brief`, unit 2.
- rev-2 · 2026-12-20 · §4 Files touched · folds `2026-12-20-build-TOOL-dGradedGrowth-2-deviation-3`
  (editorial): the pass writes its own widen record and raises the suite's row itself, in place of one
  record at the close for units 1 and 2. No criterion's observation moves.

## 10. Reuse audit

This unit extends three seams: `tools/roles/roles_lib.py#render_role`, whose locals already hold the
parts apart; `tools/roles/roles_lib.py#read_role_units`, which returns each overlay unit with its tag; and
`tools/roles/handoff.py#render_policy_blocks`, whose substring test moves into the library unchanged. The
fixture reuses arm 46's list of copied kits and arm 47's overlay row. For a shared citation test itself
no existing seam fits: `git grep` for functions named after a citation under `tools/` found readers of
record ids, positional references and symbol citations, and none that takes a text and a set of keys. No
reuse scout has run for this unit; the build's brief places that record at the close.

Recall terms used: `R17 HANDED_POLICY_KEYS render_role render_policy_blocks overlay role-unit citation
backtick catalogue adopter gov:repo vendored`, over the question "How do the roles catalogue checker and
the handoff render decide which policy keys a role's text cites, and how is an overlay unit's text kept
apart?". It returned TOOL-dFreeFlow-13, which built R17, and TOOL-dBoundRoles-19, which moved house text
into the overlay. No open ask over the three files touches R17.
