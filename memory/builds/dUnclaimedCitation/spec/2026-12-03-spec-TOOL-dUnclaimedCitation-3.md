# TOOL-dUnclaimedCitation-3 — a corpus-ids arm reaches the `CLAIMS_KINDS` name test, and the class is recorded as the gotcha `filter-term-no-fixture-reaches`

**Status:** CLOSED · rev-2 · 2026-12-04 · node d · Tier-2 · base 3cacadbf · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-dUnclaimedCitation-3-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-dUnclaimedCitation-3-1-acceptance-ledger.md) | log | — |
| [2026-12-04-build-TOOL-dUnclaimedCitation-3-override-3.md](../build/2026-12-04-build-TOOL-dUnclaimedCitation-3-override-3.md) | override | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-3-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-3-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-3-2-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-3-2-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-3-brief.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-3-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

Close MEDIUM 1 of the round-2 diff review of TOOL-dUnclaimedCitation-2
(`2026-12-03-review-TOOL-dUnclaimedCitation-2-diff-review-round2`): no persistent arm reaches the name
test that keeps a row outside `CLAIMS_KINDS` from giving check 13 an own-slug home. This unit adds one
corpus-ids self-test arm that only that term turns green, and records the bug class where no gate fits.
TOOL-dUnclaimedCitation-2's spec is CLOSED and stays frozen; this unit is its correction on top.

## 2. Scope (IN)

- **S1** — `tools/memory-tree/corpus_ids.py#cmd_selftest` gains one arm over its own fixture tree. The
  tree's registry holds one row carrying `claims = "own-slug"` and the spec home glob, and its tTwo spec
  mints tOne's unit. Named `spec`, the row must leave the `ARCH-tOne-1` collision reported; named
  `log`, the same row must silence it. Observed by AC1.
- **S2** — The arm is seen red on the staged break of §4, which strips the name test out of
  `tools/memory-tree/record_kinds.py#read_own_slug_homes`, and green once it is restored. This unit's acceptance
  ledger files that seen-red under the `corpus-ids selftest` leg only from a run of that suite under the
  break, naming the arm's label. A probe P1 reading is filed as a probe reading. Observed by AC1.
- **S3** — The class is recorded as the gotcha `filter-term-no-fixture-reaches` under `memory/gotchas/`,
  anchored on `tools/memory-tree/record_kinds.py`, with `memory/gotchas/INDEX.md` re-rendered.
  Observed by AC2.
- **S4** — The `memory-tree-hygiene` dossier's `gotcha-classes` list gains the record's file name, and
  the map is re-rendered. Observed by AC3.

## 3. Non-goals (OUT)

- No edit of TOOL-dUnclaimedCitation-1's or -2's spec, acceptance ledger or any dispatched record.
- No change to `read_own_slug_homes`, `check_row`, `CLAIMS_KINDS`, `read_claim_homes`, `walk` or any
  other behaviour. AC4 observes that `tools/memory-tree/record_kinds.py` is not in the diff.
- No unit assertion in `tools/memory-tree/record_kinds.py#run_selftest`. §4 says what it would add.
- No change to any existing arm of `cmd_selftest`, and no edit of the `cite` tree the AC6 arms share.
- No general gate over every row filter's terms. The review's left-shift gate is recorded in the gotcha's
  own section as having no machine gate.
- No second anchor on the gotcha. A selector term in another module is the class too, and a later
  instance adds its anchor where it bit.

### Edges

none

## 4. Design

### What the term guards, and what reaches it today

Read at `tools/memory-tree/record_kinds.py@0c56370f:421`: `read_own_slug_homes` keeps a row only where
`r.get("name") in CLAIMS_KINDS` and its `claims` is `OWN_SLUG`, and `CLAIMS_KINDS` is `("log",)` at
`tools/memory-tree/record_kinds.py@0c56370f:195`. Read at `tools/memory-tree/corpus_ids.py#read_claim_homes`:
check 13's home globs come from that one reader. The review names every arm that misses the term, and
each was re-read at `tools/memory-tree/corpus_ids.py@f197d2d4`. The `cite` tree writes `claims` on its
`log` row only, at line 1492. The AC6 arms rewrite that row or remove the registry, at lines 1516
through 1526. The `--offenders` arm writes an unparseable registry, at line 1533.

### The arm's home: the corpus-ids self-test

Both homes the review names are sound. The pick follows from which suite runs each and what each reaches.

| | corpus-ids self-test arm (picked) | `run_selftest` unit assertion |
|---|---|---|
| Suite that runs it | `corpus_ids.py --selftest`, the `corpus-ids selftest` leg's own argv, `tools/gate-legs.json@9aabf6fd:1188` | `record_kinds.py --selftest`, run only inside the `memory-hygiene self-test` leg, `tools/memory-tree/check-memory-hygiene.test.sh@cbd2451a:4147` |
| Its declared budget | 165.1 s, `tools/run-gates/selftest-budgets.txt@1127ec3c:51` | 1970.5 s for the whole leg, `tools/run-gates/selftest-budgets.txt@1127ec3c:110` |
| Leg a `New arm:` line resolves to | `corpus-ids selftest`, which runs the arm | `record-kinds`, whose argv is `record_kinds.py --check` (`tools/gate-legs.json@9aabf6fd:5642`), which never runs the selftest |
| What it reaches | the term, through `read_claim_homes`, `walk` and check 13's collision line | the term alone, one call on one row |

Both budgets are PINNED, measured 2026-09-24 as that file's header says. The leg resolution is
`tools/memory-tree/seen_red.py#derive_owed_gates`, which maps a `New arm:` suite path to every leg
whose argv holds each of its words.

The corpus-ids arm is picked for three reasons. A seen-red filed under its leg names the suite that ran
the arm. Its suite costs about a twelfth of the other on the owner's `slow suites:` opt-in. And it
observes the consequence the review named, the collision check 13 would drop, so it also reds if
`read_claim_homes` stopped reading through `read_own_slug_homes`.

What the unit assertion would add: it reds on the term with no fixture tree and no git, it sits in the
module that owns `CLAIMS_KINDS`, and a diff to that module meets it in that module's own self-test. It
does not observe check 13, and its seen-red would be filed under a leg that does not run it.

### The arm

It goes in `tools/memory-tree/corpus_ids.py#cmd_selftest` after the `...and says so once` arm and before
the `--offenders` block, both in `tools/memory-tree/corpus_ids.py@f197d2d4`, at lines 1526 and 1528. It
reuses that block's `reg_rel` and `readme_u`, and `_scratch`, `_w`, `checks` and `walk` unchanged.

- A comment of two or three lines opens it, naming TOOL-dUnclaimedCitation-3 and saying that only the
  name test keeps the `spec` row's anchor a claim.
- Its own tree is built with `_scratch` under `base`, in a directory named `cite-spec`. Its extra files:

| Path | Content |
|---|---|
| `reg_rel` | the row template below, formatted with `spec` |
| `memory/builds/tTwo/README.md` | `readme_u` formatted with `tTwo` |
| `memory/builds/tTwo/spec/2026-08-02-spec-tTwo-1.md` | `# ARCH-tOne-1 — the same id`, a blank line, `body` |

- The row template is the four lines `[[record-kind]]`, `name = "{n}"`,
  `home = "memory/builds/*/spec/*.md"` and `claims = "own-slug"`. The README is `readme_u`'s so its
  `ids:` names tTwo's own unit. The README the existing collision tree uses names `ARCH-tOne-1`.
- A nested function `read_row_collisions` reads both names in turn. For `spec` and then `log`, it
  rewrites `reg_rel` with `_w` from the template and walks the tree. It records `PRESENT` where the
  joined `checks` output holds `ARCH-tOne-1 is claimed by 2 build folders`, and `ABSENT` where it does
  not. It returns `spec row <verdict> · log row <verdict>`. The registry is read from disk, so no
  re-commit is needed, as the `cite` block's own comment says.
- The arm call is the fenced line below. Its label carries no backtick, so the ledger can quote it
  whole. The `log` half is the control. Where the fixture's registry is not read or its glob misses,
  the `log` row reads `PRESENT` too and the arm reds, so a pass cannot mean nothing was read.

```python
arm("check 13: claims on a row outside CLAIMS_KINDS gives no own-slug home, so a foreign-slug spec anchor still collides",
    "spec row PRESENT · log row ABSENT", read_row_collisions)
```

### The staged break

The break removes the text `r.get("name") in CLAIMS_KINDS and ` from `read_own_slug_homes`, which
holds it once. The suite run that files the seen-red stages it as a source edit in a scratch worktree of
the build head. The arm then prints `arm FAIL` with `spec row ABSENT · log row ABSENT`, the
break is restored, and the arm prints `arm ok`. Probe P1 stages it without touching any tree: a copy of
`record_kinds.py` with the text removed, put first on `sys.path`.

### Probes

Each probe runs from the repository root with `python - <<'EOF'`, its body below.

P1, the fixture probe. It builds the arm's tree and reads both rows, about 3 seconds, PINNED 2026-12-04:

```python
import os, sys, tempfile
sys.path.insert(0, "tools/memory-tree")
import corpus_ids as ci, record_kinds as rk
os.environ.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t.test", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t.test")
README = "---\nslug: {s}\nnode: a\nopened: 2026-08-01\nstreams: arch\nroster: ARCH\nids: ARCH-{s}-1\nstatus: OPEN\n---\n\n# {s}\n"
ROW = '[[record-kind]]\nname = "{n}"\nhome = "memory/builds/*/spec/*.md"\nclaims = "own-slug"\n'
reg = rk.derive_kit_rel() + "/" + rk.REGISTRY
with tempfile.TemporaryDirectory() as t:
    c = ci._scratch(t, extra={reg: ROW.format(n="spec"), "memory/builds/tTwo/README.md": README.format(s="tTwo"),
                              "memory/builds/tTwo/spec/2026-08-02-spec-tTwo-1.md": "# ARCH-tOne-1 — the same id\n\nbody\n"})
    said = []
    for n in ("spec", "log"):
        ci._w(t, reg, ROW.format(n=n))
        hit = "ARCH-tOne-1 is claimed by 2 build folders" in "\n".join(ci.checks(ci.walk(t, c)))
        said.append(f"{n} row {'PRESENT' if hit else 'ABSENT'}")
    print(" · ".join(said))
EOF
```

For the break, the body is saved to a scratch file, the module copy is written to a scratch directory,
and the body is run after `sys.path[:0] = [<that directory>, "tools/memory-tree"]`.

At `3cacadbf0` it printed `spec row PRESENT · log row ABSENT`, and under the break
`spec row ABSENT · log row ABSENT`, both PINNED 2026-12-04.

P2 is TOOL-dUnclaimedCitation-1's tree probe, at
`memory/builds/dUnclaimedCitation/spec/2026-12-03-spec-TOOL-dUnclaimedCitation-1.md@82811c9f:224`.

### The gotcha record

`memory/gotchas/filter-term-no-fixture-reaches.md`, a class record in the shape the catalogue's records
share, read at `tools/memory-tree/gotchas.py@2f3ca910:65` and line 74:

- Front matter: `name: filter-term-no-fixture-reaches`, `kind: class`, `universal: false`, and a
  `description` of one line. It says that a selector term added to a row filter has no arm feeding
  the filter a row that the term alone excludes, so the term can be dropped with every arm green.
- `## Symptom`. A row filter is a conjunction, and a new term narrows it. The arms that existed feed it
  rows every other term already excludes, or only rows the new term admits. The term prints nothing of
  its own: its effect is an element missing from a list, so a grep for a printed line finds nothing. The
  tell: for each term, name the row only it excludes, and find the arm that feeds that row.
- `## Where it bit`. TOOL-dUnclaimedCitation-2 added the `CLAIMS_KINDS` name test to
  `read_own_slug_homes` in `tools/memory-tree/record_kinds.py`. The review record is
  memory/builds/dUnclaimedCitation/reviews/2026-12-03-review-TOOL-dUnclaimedCitation-2-diff-review-round2.md,
  MEDIUM 1, written unbackticked. Every arm stayed green with the term reverted, because the `check_row`
  plant greps a red and the corpus-ids fixtures put `claims` on the `log` row only.
  TOOL-dUnclaimedCitation-3 added the corpus-ids self-test arm whose `spec` row only that term excludes.
- `## The fix`. Add one arm per term, fed a row that passes every other term and fails this one, with a
  control row that passes them all. Stage the term's removal and watch the arm red.
- `## Related`. Links to `[[refusal-branch-with-no-arm]]`: there the missing arm is a branch that
  prints a line of its own. Links to `[[fixture-passes-by-finding-nothing]]`: there the arm reads the
  right surface and finds an empty population.
- `## Its gate`. Opens `No machine gate.` and says why: a check that every term of every row filter has
  an arm feeding it a row that term alone excludes needs a join from a predicate's conjuncts to the
  fixtures that reach each, and nothing in the tree builds one. It is a documented check.

Its one backticked path token is `tools/memory-tree/record_kinds.py`, so `--for-diff` selects it for a
diff touching that file on the path tier. Any other path in its body is written unbackticked, so it
derives no anchor. `python tools/memory-tree/gotchas.py --write` re-renders `memory/gotchas/INDEX.md`,
whose table gains the row.

### The map claim

`memory/map/features/memory-tree-hygiene.md@41452aed:20` opens that dossier's `gotcha-classes` list,
and that dossier holds the `record-kinds` leg the term's module answers to. The list gains
`filter-term-no-fixture-reaches.md` as its last member. Read at `tools/codebase-map/map_extractors.py#EXTRACTORS`:
the `gotcha-classes` inventory is every `*.md` under `memory/gotchas/` but `INDEX.md`, so an
unlisted record is an unclaimed key. `python tools/codebase-map/gen_map.py --write` re-renders
`memory/map/generated/inventories.json` and `memory/map/generated/MAP.md`. The arm adds no module-level
name, so `memory/map/generated/symbols.json` does not move.

### Inventory

| Name | Kind | Home |
|---|---|---|
| `read_row_collisions` | nested function | `tools/memory-tree/corpus_ids.py#cmd_selftest`, cell `py.function`, which `lexicon.py --suggest` reads OK |
| `filter-term-no-fixture-reaches` | gotcha class | `memory/gotchas/`, ungraded: no naming cell declares a markdown surface |
| `cite-spec` | fixture directory | under the self-test's temporary `base` |

### Alternatives rejected

- Reuse the `cite` tree by rewriting its registry after the AC6 arms. Its tTwo brief cites
  `ARCH-tOne-1` under the `log` home, so a row adding a spec home would need a new tracked tTwo spec. That
  spec would flip the first `cite` arm, which wants no `ARCH-tOne-1` collision.
- Reuse the existing collision tree. Its tTwo README's `ids:` names `ARCH-tOne-1`, and the arm must
  not depend on whether that line claims.
- One arm with no `log` control. It would pass on a fixture whose registry is never read.

### Files touched (estimate)

- `tools/memory-tree/corpus_ids.py`
- `memory/gotchas/filter-term-no-fixture-reaches.md`
- `memory/gotchas/INDEX.md`, regenerated by the gotchas module run with its write flag
- `memory/map/features/memory-tree-hygiene.md`
- `memory/map/generated/inventories.json` and `memory/map/generated/MAP.md`, regenerated by the
  codebase map's generator run with its write flag
- `memory/builds/dUnclaimedCitation/build/2026-12-03-build-TOOL-dUnclaimedCitation-3-1-acceptance-ledger.md`,
  the unit's acceptance ledger: a log record whose `**Evidences:** TOOL-dUnclaimedCitation-3` block
  answers AC1 to AC4 and carries the seen-red line of §7

## 5. Production-readiness checklist

- security — N/A: a self-test arm and a markdown record. No write path, no input from outside the
  repository, no new surface.
- perf / scale — The arm adds one `_scratch` tree and two walks to the corpus-ids self-test, about 3
  seconds by P1, PINNED 2026-12-04, against that suite's 165.1 s budget, PINNED 2026-09-24.
- error / empty / loading states — The `log` control row reds the arm where the fixture's registry is
  not read, so an empty read is a red and not a pass.
- observability — The arm prints its label with `arm ok` or `arm FAIL` and the got string, as every
  arm of `cmd_selftest` does.
- risks — The label names `CLAIMS_KINDS`; a rename of that constant leaves the label stale but the arm
  sound. A later member of `CLAIMS_KINDS` named `spec` would turn the arm red, which is the intended
  signal that the fixture needs a row outside the set.
- testing — The arm under §7, seen red on the staged break, plus probes P1 and P2.
- migration — N/A: no data, schema or behaviour changes. Reverting is reverting the commit.
- user docs — N/A: no user-facing change. No page under `help/` names check 13, `CLAIMS_KINDS` or the
  gotcha catalogue's classes: a recursive grep of `help/` for `CLAIMS_KINDS` and `check 13` found none
  on 2026-12-04.

## 6. Acceptance criteria

- **AC1** — When probe P1 of §4 runs at the build head, it prints `spec row PRESENT · log row ABSENT`.
  Run under the staged break of §4, it prints `spec row ABSENT · log row ABSENT`, and once the break is
  restored it prints the head's line again.
  Red when: the fixture does not reach the name test, so the break leaves the `spec` half `PRESENT`, or
  the fixture's registry is not read, so the `log` half reads `PRESENT`.
  figure: both lines are PINNED, measured 2026-12-04 at `3cacadbf0`.
- **AC2** — When `python tools/memory-tree/gotchas.py --for-diff ec543e4b9..5a6d5e028 | grep -c
  'filter-term-no-fixture-reaches (path)'` runs, it prints 1. At BASE it prints 0. That range is the
  round-2 review's, and it touches `tools/memory-tree/record_kinds.py`. `python
  tools/memory-tree/gotchas.py --check` exits 0.
  Red when: the record carries no backticked `tools/memory-tree/record_kinds.py`, so it is not selected
  on the path tier, or `memory/gotchas/INDEX.md` is stale, or the record names no gate and does not say
  it has none.
- **AC3** — When `grep -c 'filter-term-no-fixture-reaches.md. | memory-tree-hygiene'
  memory/map/generated/MAP.md` runs, it prints 1, and `python tools/codebase-map/gen_map.py --check`
  exits 0.
  Red when: the dossier's `gotcha-classes` list omits the record, or the generated map is not
  re-rendered.
- **AC4** — When probe P2 of TOOL-dUnclaimedCitation-1 §4 runs over the real tree, it prints
  `files 21 foreign 318 claimed 0`. `python tools/memory-tree/corpus_ids.py --check | grep -c 'is
  claimed by'` prints 0. `git diff --stat 3cacadbf HEAD -- tools/memory-tree/record_kinds.py` prints
  nothing.
  Red when: the unit changes the reader or the walk, so a foreign anchor in the
  21 files, PINNED 2026-12-03 at `984cf8f9b`, is credited again, a collision returns, or
  `record_kinds.py` is edited.
  figure: 21 and 318 are PINNED, the re-ground population measured at `d44a3aa46`. Every figure on
  this criterion was re-read on 2026-12-03 at `3cacadbf0`.

## 7. Gates

`memory hygiene` · `corpus-ids selftest` · `policy fixtures` · `code record` · `brief-recorded` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

The corpus-ids self-test is held and runs only on the owner's `slow suites:` opt-in. Without it, AC1
observes the fixture by probe, and the arm's seen-red stays owed in the ledger until that suite runs.
The ledger files the seen-red under the `corpus-ids selftest` leg only from a run of
`corpus_ids.py --selftest` under the staged break, naming the arm's label. A probe P1 reading is filed
as a probe reading.

New arm: tools/memory-tree/corpus_ids.py · covers AC1 · the `CLAIMS_KINDS` name test dropped from `read_own_slug_homes` in a scratch worktree of the build head · none

What these do not check. The arm grades one row outside `CLAIMS_KINDS`, the `spec` row, and every other
row rests on the same name test, not on a row of its own. It grades check 13's collision line, never
the `check_row` red the same misdeclaration earns, which the `claims-on-spec` plant grades. The gotcha
record is graded for shape, selection and its gate declaration, never for whether a later filter term
gets its arm, which is the class it names.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-03 · initial draft.
- rev-2 · 2026-12-04 · AC4 · a record correction of this CLOSED spec under the owner's override
  `2026-12-04-build-TOOL-dUnclaimedCitation-3-override-3`: the `21 files` fact in AC4's red-when is
  pinned on its own line. No scope, design, other AC or gate line moves.

## 10. Reuse audit

`tools/codebase-map/reuse_lookup.py` with "self-test arm feeds a registry row filter a claims row
outside CLAIMS_KINDS fixture collision check 13" ranked `read_record_kinds`, `RecordKindsError` and
`tools/memory-tree/corpus_ids.py#checks` among generic row, arm and fixture helpers. The seams this unit
extends are the AC6 block of `tools/memory-tree/corpus_ids.py#cmd_selftest`, its `arm` helper, its
`reg_rel` and `readme_u`, and the fixture builder `tools/memory-tree/corpus_ids.py#_scratch`. The `log`
row of `tools/memory-tree/record-kinds.toml`, read through
`tools/memory-tree/record_kinds.py#read_record_kinds` and `read_own_slug_homes`, is the reader the arm
observes and is left as it is. The D12-g ask-cutoff carve-out in `tools/memory-tree/corpus_ids.py#walk`
touches `def_builds` only and no registry row, so it is not this arm's path and is left as it is. For
the record, `tools/memory-recall/query.py` with the terms below ranked KICK-aKeptRoute-12, a fallback
line no fixture row reaches, and the existing class `refusal-branch-with-no-arm` covers a branch that
prints its own line. No existing gotcha fits a filter term that prints nothing, so the record is new,
as the review's disposition `new:filter-term-no-fixture-reaches` says.

Recall terms used: `python tools/memory-recall/query.py "selector term in a row filter with no fixture
that reaches it" --terms "filter term fixture reaches arm selftest claims own-slug CLAIMS_KINDS
read_own_slug_homes collision gotcha"`
