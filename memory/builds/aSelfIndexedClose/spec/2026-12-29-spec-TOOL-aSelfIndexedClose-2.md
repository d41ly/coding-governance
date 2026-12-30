# TOOL-aSelfIndexedClose-2 — the fold and revision instructions order a brief the renderer takes

**Status:** CLOSED · rev-2 · 2026-12-30 · node a · Tier-2 · base 609c8f78 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-30-build-TOOL-aSelfIndexedClose-1-agent-ledger.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-1-agent-ledger.md) | log | TOOL-aSelfIndexedClose-1 |
| [2026-12-30-build-TOOL-aSelfIndexedClose-1-role-metrics.tsv](../build/2026-12-30-build-TOOL-aSelfIndexedClose-1-role-metrics.tsv) | log | TOOL-aSelfIndexedClose-1 |
| [2026-12-30-build-TOOL-aSelfIndexedClose-2-acceptance-ledger.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-2-acceptance-ledger.md) | log | — |
| [2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-1.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-1.md) | deviation | — |
| [2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-3.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-3.md) | deviation | — |
| [2026-12-30-build-TOOL-aSelfIndexedClose-2-red-fix-1.md](../build/2026-12-30-build-TOOL-aSelfIndexedClose-2-red-fix-1.md) | red-fix | — |
| [2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md](../prompts/2026-12-29-prompt-TOOL-aSelfIndexedClose-1-brief.md) | research | TOOL-aSelfIndexedClose-1 |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-1-fold.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-1-fold.md) | research | TOOL-aSelfIndexedClose-1 |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-2-1-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-2-2-builder.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-2-builder.md) | log | — |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-2-3-prompt-writer.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-3-prompt-writer.md) | log | — |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-2-4-builder.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-4-builder.md) | log | — |
| [2026-12-30-prompt-TOOL-aSelfIndexedClose-2-fix-round1.md](../prompts/2026-12-30-prompt-TOOL-aSelfIndexedClose-2-fix-round1.md) | journal | — |
| [2026-12-30-review-TOOL-aSelfIndexedClose-1-diff-review-round1.md](../reviews/2026-12-30-review-TOOL-aSelfIndexedClose-1-diff-review-round1.md) | diff-review | TOOL-aSelfIndexedClose-1 |

<!-- /gen:spec-records -->

## 1. Goal

A fold record or a revision record written as the instructions say renders for `gov-spec-writer` on the
first try. Today both instructions order a record with no `## The prompt` and name no other sub-head, and
the renderer refuses it, because the role's `reads` need more than that.

## 2. Scope (IN)

- **S1** — The `fold` text of `tools/workflows/unattended-unit.js` orders a `## The prompt` section quoting
  the lines the fold command printed. Under `## The brief` it orders the `### Goal` as today and every other
  sub-head copied from the build's brief, naming the ones the renderer requires. The count "four" goes.
  It also states the rule for later renders: every later render of the build passes
  `--input prompt=<the build's own brief>`, never that record, and only a later fold's or revision's own render
  passes the record it names. Observed by AC1 and AC2.
- **S2** — Step 6 of the hosted build in `tools/roles/SKILL.template.md` orders the same record for a
  revision, its `## The prompt` quoting the builder's `why`. It also states S1's rule for later renders, in
  the same words. `.claude/skills/build/SKILL.md` is its render. Observed by AC1, AC2 and AC3.
- **S3** — `QF5_ROUTE` in `tools/workflows/unattended-build.test.sh` pins the new wording of the fold text,
  and the `FF3 AC6` row on the record's Goal reads it. Observed by AC4.
- **S4** — A new arm in the self-test of `tools/roles/render_agents.py`, `check_brief_texts_arm`, joins both
  texts to the renderer: each names every `brief:` key the role requires, a brief built from the sections it
  names renders, and both state one rule for later renders. The keys come from the role file. Observed by AC1
  and AC2.
- **S5** — `help/deviation-close.md` and `tools/workflows/README.md` say what the fold record holds
  and what a later render passes. Observed by AC5.

## 3. Non-goals (OUT)

- No change to `tools/roles/handoff.py`, to what it requires of a brief, or to any role's `reads`.
- No change to the brief skeleton that `manifest-check.sh --brief-skeleton` prints.
- No change to the fold verb, or to when the fold falls to the spec writer.
- No rewrite of a fold or revision record already committed.
- No text that names the optional sub-heads. "Every other sub-head" covers them.
- No kit version is raised here. The lander does that at the push.

### Edges

none

## 4. Design

### The defect, observed

`gov-spec-writer` reads `brief.prompt`, `goal`, `items`, `acceptance`, `gates` and `non-goals` with no `?`,
so a render refuses where one is not filled. `brief:prompt` is the record's own `## The prompt` section and
every other key a sub-head of `## The brief` (`tools/roles/handoff.py#extract_brief_section`). A record
holding `## The brief` with Goal, Acceptance, Gates, Non-goals and Limitations was refused for `brief:prompt`
and `brief:items`, and the same record with the two added rendered, both on 2026-12-29 over the base.

The heading was left out on purpose. `KICK-aOrientedCast-2` §8 F4 kept it out so that the default lookup,
`tools/roles/handoff.py#resolve_brief_record`, would find one record holding both headings. The role has
required `brief:prompt` since `TOOL-dPavedRoad-3`, so that record cannot render at all. The price of the
heading is that a render with no `--input prompt=` refuses over two such records and names both. Both texts
already pass the option on the record's own render, and S1 and S2 say what every later render passes.

### The two texts

The fold text, from `It holds` to `When it returns, the spec`:

> It holds `**Serves:** research <unit>`, `**Caused-by:** <unit>`, a `## The prompt` section quoting the lines
> the fold command printed, and `## The brief`. Its `### Goal` opens `FOLD:` and names each listed record by
> its path; every other sub-head of the build's brief is copied from it, `### Items`, `### Acceptance`,
> `### Gates` and `### Non-goals` among them, since the render refuses a record without them. Render the spec
> writer on it as a revision's is rendered, with `--input spec=<path> --input prompt=<that record>`, and spawn it
> in the background, beside the next dispatch. Every later render of the build passes
> `--input prompt=<the build's own brief>`, never that record, since a render without the option refuses once two
> records hold both headings, and only a later fold's or revision's own render passes the record it names.

Step 6 of the Skill, from its start to the second dispatch:

> on `diverged: true`, write a revision record under the build's `prompts/` holding a `## The prompt` section
> quoting the builder's `why`, and `## The brief`: its `### Goal` is that `why` verbatim, and every other
> sub-head of the build's brief is copied from it, `### Items`, `### Acceptance`, `### Gates` and
> `### Non-goals` among them, since the render refuses a record without them; spawn `gov-spec-writer` on it
> with `--input spec=<path> --input prompt=<that record>`; every later render of the build passes
> `--input prompt=<the build's own brief>`, never that record, since a render without the option refuses once two
> records hold both headings, and only a later fold's or revision's own render passes the record it names; then
> dispatch the unit again.

- "The lines the fold command printed" covers each way in: exit 1, exit 2, and a kit with no `fold` verb,
  whose own usage line is what it printed.
- The Goal still opens `FOLD:` or `DIVERGENCE:`, which the deviation join reads. That join reads the Goal
  alone (`tools/memory-tree/deviation_join.py`), so the added section moves nothing there.
- The rule for later renders carries its value. With a bare option a session could pass the record on, and
  nothing would report it.
- The sub-heads are typed in the two texts, a copy of the role's keys. The arm is what holds the copy.

### The arm

`check_brief_texts_arm(state)` stands beside `check_brief_heads_arm` and is called after it, as arm 31.

1. Read the required keys from `lib.load_roles(KIT_DIR)["gov-spec-writer"]["keys"]["reads"]` through
   `lib.parse_read_key`: each `brief:` key that is not optional. None at all is a failure.
2. Cut the fold text out of `unattended-unit.js`, found by `lib.resolve_kit_dir("workflows", …)`, after joining
   the literals that `' +` and a line break split and reading each escaped quote as a quote. Cut step 6 out of
   `SKILL.template.md`. Each cut runs between the two phrases quoted above. A phrase that is not there is a failure that names it.
3. Collect each backticked `## <name>` and `### <name>` of a cut, leaving out one that follows the word `no`.
   A required key with no such name is a failure that names the text and the key.
4. Build a brief from those names alone, one line of filler in each, in a git fixture. Render it with
   `handoff.render_handoff` for `gov-spec-writer`, its `reads` filtered to the required keys and `prompt` handed
   as the input. A refusal is a failure that prints it.
5. Then, for each required key, take its name out of the cut and assert that step 3 reports that key and that
   step 4 refuses it. That is the arm's proof that it can fail.
6. Read the rule for later renders out of each cut, its value `<the build's own brief>`. A cut that states none,
   or leaves an `--input prompt=` bare, is a failure that names the text, and two texts that state it in different
   words are a failure too. The rule taken out, its option left bare and its value turned to `<that record>` must
   each read as no rule.

The policy reader is bound to answer None for the fixture and restored, as the arms beside it do. With no
workflows kit beside this one, the arm prints one note and grades the Skill's text alone.

What it does not check, and its docstring says so: whether a session writes the record as told, whether the
copied sub-heads hold anything, and a third text that would state the same rule. A search of `tools/`, `help/`,
`skills/` and `memory/guides/` for the fold and revision records found these places:

| Place | What it says | What it owes |
|---|---|---|
| `tools/workflows/unattended-unit.js` | the whole record | S1 |
| `tools/roles/SKILL.template.md` and its render | the whole record | S2 |
| `tools/workflows/unattended-build.test.sh` | the fold text, whole | S3 |
| `help/deviation-close.md` | a fold record with its Goal opening `FOLD:` | S5 |
| `tools/workflows/README.md` | the same | S5 |
| `tools/unattended/VERBS.template.md` | act on `fold` as it says | nothing |
| `tools/memory-tree/deviation_join.py` | a fixture revision record, read for its Goal | nothing |

### Inventory

One function, `check_brief_texts_arm`, graded by the `py.function` cell of `.lexicon.conf`.

### Files touched (estimate)

- `tools/workflows/unattended-unit.js` — the fold text
- `tools/workflows/unattended-build.test.sh` — `QF5_ROUTE` and the `FF3 AC6` row on the Goal, no line added
- `tools/workflows/README.md` — the bullet on the fold order
- `tools/roles/SKILL.template.md` — step 6
- `.claude/skills/build/SKILL.md` — rendered by the roles kit's adopter
- `tools/roles/render_agents.py` — the arm and its call
- `help/deviation-close.md` — the paragraph on the fold record
- `memory/map/generated/symbols.json` — rendered
- `memory/LIVE.md` — rendered by the index generator, since the arm's docstring names this unit in product source
  and that moves the build's Landed-unclosed count. The same render moves the build's README and this spec's
  record table

The last two are rendered files that unit 1 moves as well. Whichever lands second renders it again.

### Bug classes

- `two-answers-to-one-question` — two texts and one role file state the same list, which is this defect.
- `fixture-passes-by-finding-nothing` — a cut that matches nothing names no key, so a missing phrase fails.
- `vacuous-any-over-an-empty-input` — a role with no required `brief:` key would pass every text.

### Alternatives rejected

- `brief.prompt` and `brief.items` made optional for the role — lost to the design: the quoted reason tells the
  spec writer why it was called · `tools/roles/agents/gov-spec-writer.agent.md`
- The arm in the roles adopter's shell suite — lost to cost: that suite waits for the owner's typed opt-in and
  its shell lines may only shrink, while this self-test runs on every bar · `memory/project/shell-role.txt`
- The list of sub-heads generated into both texts from the role file — lost to size: two texts and one arm do
  not earn a generator · `tools/roles/render_agents.py`

## 5. Production-readiness checklist

- security — the builder's `why` is quoted into a record the spec writer reads, as its Goal already is. The
  renderer fences each handed block. No grant moves.
- perf / scale — the arm renders a brief once per text and once per required key and text, each over a small
  fixture.
- error / empty / loading states — a build whose brief lacks a required sub-head still refuses by name.
- observability — a failure names the text and the key or the rule it lacks.
- risks — a prompt-mode build's first preflight grades every record holding `## The prompt` as the owner's
  request, at checks 112 and 119. A build hosted with no run, whose fold record landed first, would meet that.
  Records committed with the heading already carry the same risk, and this unit does not widen the check.
- testing — the probe of AC1, and the arm called alone. The build harness suite waits for the owner's typed
  opt-in.
- migration — none. A record already written is read as before.
- user docs — `help/deviation-close.md`.

## 6. Acceptance criteria

`<arm>` is this command, run at the repository's root, which calls the arm alone:

```bash
python -B -c 'import sys; sys.path.insert(0, "tools/roles"); import render_agents as r; s = {"n": 0, "fail": []}; r.check_brief_texts_arm(s); print(s)'
```

- **AC1** — When `<arm>` runs, `python -B -c` prints `'fail': []` and an `n` above 0.
  Red when: `tools/workflows/unattended-unit.js` and `tools/roles/SKILL.template.md` stand as at 609c8f78. Each
  is then named as lacking `prompt`, `goal`, `items`, `acceptance`, `gates` and `non-goals`, and refused.
- **AC2** — When a required `brief:` key is added to `reads` in `tools/roles/agents/gov-spec-writer.agent.md`
  in a scratch clone, `limitations` with its `?` taken off for one, `<arm>` there names both texts and that key.
  Red when: the arm types the keys instead of reading the role file.
- **AC3** — When `sed -n '/^6\. on /,/^### /p'` cuts step 6 out of `tools/roles/SKILL.template.md` and out of
  `.claude/skills/build/SKILL.md`, the two cuts are equal. `grep -c 'and no .## The prompt'` over the second file
  prints 0, where the base prints 1, and `grep -c 'later render'` over it prints 1.
  Red when: the template moved and its render did not.
- **AC4** — When `git grep -l 'other four sub-heads' -- tools/ .claude/ help/ skills/` runs, it prints nothing.
  At the base it prints the unit harness, its suite, and the Skill's template and render. The `QF5_ROUTE` value, with its fixture's unit and paths put in, is the text the harness returns, byte for byte.
  Red when: one of the two moved without the other.
  permission: the comparison is the suite's `QF5` rows, seen by a direct run of their block at the close.
- **AC5** — When `grep -c 'The prompt' help/deviation-close.md tools/workflows/README.md` runs, it prints 1 or
  more for each, where the base prints 0 for each. Read whole, each says that the fold record holds both
  sections, what the first one quotes and where the sub-heads come from.
  Red when: a page still describes a record by its Goal alone.

## 7. Gates

`roles catalogue` · `roles render wiring` · `roles render selftest` · `workflow script syntax` · `unattended-build self-test` · `govkit selftest` · `policy fixtures` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test` · `check-wiring self-test` · `runtime selftest` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `docs` · `memory hygiene`

New arm: tools/roles/render_agents.py · covers AC1 AC2 · each text put back to its base wording, one at a time, each required name taken out of a cut by the arm itself, and in each text the rule for later renders taken out, its option left bare and its value turned to the record · none

The moved rows are `QF5_ROUTE` and the `FF3 AC6` row on the Goal, both in the build harness suite. No assertion is added
there, so its floor stays.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-29 · initial draft.
- rev-2 · 2026-12-30 · §2 · §4 The defect, observed · §4 The two texts · §4 The arm · §4 Files touched (estimate) ·
  §5 · §7 · folds `2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-1` and
  `2026-12-30-build-TOOL-aSelfIndexedClose-2-deviation-3`: the pass commit holds the rendered live index, and both
  texts state one rule for later renders, with its value, which the arm holds. The second moved row is named.

## 10. Reuse audit

The seam is the self-test of `tools/roles/render_agents.py`. `check_brief_heads_arm` already joins the brief
skeleton to the `brief` read family, and `check_spawn_commands_arm` already reads the Skill's text and fails on
an empty read. `handoff.render_handoff` over a brief built in a fixture, its `reads` filtered to the `brief:`
family, is arm 22 of the roles adopter's suite. No reuse scout ran for this unit, so the finding rests on reading
those arms and on the search in §4. No existing seam fits
the join itself: no arm reads either text against the role's keys.

Recall terms used: fold, revision, prompt, brief, spec-writer, handoff, DIVERGENCE, FOLD, resolve_brief_record,
sub-heads, kickoff. The query and a search of the specs returned `KICK-aOrientedCast-2` §8 F4, which left the
heading out, and `TOOL-dFreeFlow-3`, which copied that wording into the fold text.
