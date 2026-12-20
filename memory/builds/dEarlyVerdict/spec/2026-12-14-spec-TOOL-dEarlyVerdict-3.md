# TOOL-dEarlyVerdict-3 — the deviation join reads a spec edit that only re-pins a citation, every figure kept, as no revision

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 527e0c25 · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-build-TOOL-dEarlyVerdict-3-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-3-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-3-deviation-5.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-3-deviation-5.md) | deviation | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 TOOL-dEarlyVerdict-10 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md) | research | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-3-fold.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-3-fold.md) | research | — |
| [2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md) | diff-review | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |

<!-- /gen:spec-records -->

## 1. Goal

The deviation join reads a spec revision as material unless only its status line and generated
regions moved. An edit that only re-pins a figure's citation, adding a `PINNED` mark or moving a
`path@oid:n`, therefore reads as a revision that owes a deviation record, though no value moved.
This unit adds a citation-form normalisation to the join's one materiality test, so such an edit is
no revision. A changed figure, and every other changed word, stays material.

## 2. Scope (IN)

- **S1** — A normalisation, `derive_cited_form(text)` over the compiled `CITATION_FORM`, in
  `tools/memory-tree/deviation_join.py`, exactly as §4 defines it. Observed by AC1.
- **S2** — `check_material(before, after)` compares the normal forms of the two authored texts. It
  is the one materiality test of both revision arms and of `TOOL-dEarlyVerdict-2`'s staged verb.
  Observed by AC2, AC4 and AC5.
- **S3** — Two plants, `cite-only` and `cite-figure`, each a revision after its unit's first pass:
  the first re-pins one figure's citation and reads no member, the second changes the figure and
  reads one. Observed by AC3.
- **S4** — The docs: the module docstring's population paragraph, the `deviation_join.py` row of
  `tools/memory-tree/README.md`, and a section of `help/deviation-close.md` say which citation
  forms the normal form ignores and that a changed figure stays material. Observed by AC6.

## 3. Non-goals (OUT)

- No change to the generated-region strip, `GEN_REGION_AWK`, or to the unattended kit's
  `check_gen_region_only`, which answers another question for check 23 and is a sibling session's.
- No immateriality for a changed word, a changed figure or a dropped figure, wherever it sits, the
  revision log included (F1).
- No change to the records, their grammar, the join, the host's exit or the audit-fold exemption.
- No fold of dFreeFlow's spec 3 or rewrite of deviation-15; both are landed records.
- No edit under `tools/roles/`, `tools/hooks/scratch-guard.js`, `tools/memory-tree/build_records.py`,
  `tools/workflows/`, `skills/session-kickoff/`, `tools/run-gates/`, `tools/unattended/` or
  `tools/push-main.sh`.

### Edges

- **consumes-from** `TOOL-dEarlyVerdict-2` — the staged verb, whose admission of a citation-only
  edit AC5 observes. Without it the normalisation still holds for both revision arms.

## 4. Design

### Where the code was read

Every citation was read at BASE `527e0c25`.

| Fact | Where |
|---|---|
| Material means a difference once the status line and generated regions are stripped | `tools/memory-tree/deviation_join.py#check_material` |
| The strip removes the `**Status:**` line in python and runs `GEN_REGION_AWK` over the rest | `tools/memory-tree/deviation_join.py#extract_authored` |
| A set of texts is stripped through one awk process and cached by text | `tools/memory-tree/deviation_join.py#extract_authored_set` |
| The revision loop skips a creation and an immaterial revision before it reads the header | `tools/memory-tree/deviation_join.py@6d1fff4c:792` |
| The plants, their exits and their needles | `tools/memory-tree/deviation_join.py@6d1fff4c:1102`, `tools/memory-tree/deviation_join.py@6d1fff4c:1668`, `tools/memory-tree/deviation_join.py#derive_plant_needle` |
| The pinned-facts arm's pin shapes: a hex id, a `path[@oid]:n` citation, `PINNED` or `DERIVED` | `tools/playbook/writing_practice.py@7368fc4d:94`, `tools/playbook/writing_practice.py#derive_facts` |

### The normal form (S1)

`derive_cited_form(text)` takes `extract_authored`'s bytes, decoded as UTF-8 with `replace`, and
returns a string:

1. Remove each match of `CITATION_FORM`, with the whole whitespace run before it, line breaks
   included: the pattern opens with `\s*`.
2. Squeeze every whitespace run, line breaks included, to one space, and strip both ends.

Step 1 takes the line break too because a citation wrapped onto its own line otherwise leaves that
break, which step 2 squeezes to a space before the closing full stop: the cite-only plant's text
would read `12 rows .` against `12 rows.`, material, and AC3 could not hold. The wider run differs
from spaces and tabs alone only where a dropped match is followed directly by a non-space character.

`CITATION_FORM` is the alternation of five forms, tried in the table's order, `PATH` being
`[A-Za-z0-9_./-]+\.[A-Za-z0-9]+`, the path shape of the pinned-facts arm, and `HEX` being
`[0-9a-f]{7,40}`:

| Form | Pattern | Drops |
|---|---|---|
| a mark's parenthesis | `\((?:PINNED\|DERIVED)\b(?:[^()\n]\|\n(?![ \t]*\n))*\)` | `(PINNED, 2026-12-14, the closing review)`: no other parenthesis and no blank line inside, line breaks included |
| a citation's parenthesis | `` \([ \t]*`PATH(?:(?:@HEX)?:\d+(?:-\d+)?\|#[A-Za-z_][A-Za-z0-9_.]*)`[ \t]*\) `` | a parenthesis holding one backticked `path:n`, `path@oid:n` or `path#symbol` and nothing else |
| a line citation | `` `PATH(?:@HEX)?:\d+(?:-\d+)?` `` | a backticked `path:n` or `path@oid:n` anywhere |
| a sha | `` (`?)(?<![A-Za-z0-9_])(?=[0-9a-f]*[a-f])(?=[0-9a-f]*[0-9])HEX(?![A-Za-z0-9_])\1 `` | 7 to 40 lowercase hex holding a letter and a digit, bare or backticked |
| a bare mark | `\b(?:PINNED\|DERIVED)\b` | the words alone |

The table's `\|` is the pattern's `|`, escaped for the table.

### The test (S2)

```python
def check_material(before, after):
    """True when a revision changes text outside its `**Status:**` line, every generated region and
    every citation form `derive_cited_form` drops."""
    return derive_cited_form(extract_authored(before)) != derive_cited_form(extract_authored(after))
```

The strip's batching and its cache are unchanged. The normal form costs one regex pass and one
split per text, and no process.

### What it does not cover

A changed figure stays material: a digit run outside a dropped form is kept, and so is every word.
These are the forms it does not see, stated because each is a hole a writer can reach:

- A word inside a dropped parenthesis: `(PINNED, node a)` and `(PINNED, node d)` read alike.
- A sha whose meaning is a design value, written as prose: its change reads as a re-pin.
- A change of whitespace alone, a merged or split line included.
- A sha of digits only, a citation whose path carries no extension, and a `path#symbol` outside a
  parenthesis: each stays material, so a re-pin to or from one of them reads as a revision.

### The evidence it is the class

Over every non-merge revision of a spec under `memory/builds` since 2026-12-01 at BASE, both texts
present, 560 read material under BASE's test (PINNED, 527e0c25, 2026-12-14, a scratch probe over
`git log --no-merges --since=2026-12-01`). Under §4's normal form, 22 of them read immaterial
(PINNED, the same probe), and every one is a revision of one of four records commits that pinned
figures: `0cc9bb8ff`, `0e7b1a1ae`, `295ecad06` and `3154c5765` (PINNED, the same probe). AC4 re-runs it.

### The plants (S3)

Each plant writes one unit of its own into `PLANT_UNITS`, passes it with a routed commit, then
revises its spec in a later commit. The spec's section 5 holds the first line below; `cite-only`
writes the second, wrapped as shown, and `cite-figure` the third:

```
- **risks** — the table is 12 rows (PINNED, measured).
- **risks** — the table is 12 rows
  (PINNED: memory/x.md@0123abc:9).
- **risks** — the table is 13 rows (PINNED, measured).
```

Under `--policy refuse`, `cite-only` exits 0 and `cite-figure` exits 1, its needle
`at <unit>@rev-1 (spec-revised): recorded by nobody`. Neither is a `STRIP_PLANTS` member: the
normal form is python, and under the identity strip both verdicts hold. The composed run's expected
counts take the one member `cite-figure` adds.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `derive_cited_form` | function | the lexicon's `py.function` cell (`--suggest`: OK) |
| `CITATION_FORM` | compiled pattern | none |
| `cite-only`, `cite-figure` | plant names | none |

### Files touched (estimate)

- `tools/memory-tree/deviation_join.py`
- `tools/memory-tree/README.md`
- `help/deviation-close.md`

The kit README's view rule counts `deviation_join.py` among the as-built view's inputs, so the pass
commit runs `gen_build_index.py --write` and stages the view only where its bytes moved. The view
renders records and the design, not this test, so it is expected unmoved.

### Alternatives rejected

- **Drop every number beside a pin mark.** A changed figure would read immaterial, which the
  framing forbids.
- **Drop the revision log.** Its entries carry figures too, and the brief admits only citation form
  (F1).
- **Normalise inside the awk strip.** `GEN_REGION_AWK` is the unattended kit's and check 23's, and
  answers "generated regions only".
- **A diff-hunk rule.** Comparing normal forms of the whole text needs no diff and reads one way at
  every caller.

## 5. Production-readiness checklist

- **security** — No new input: the same texts, one more pure function.
- **perf / scale** — One regex pass per text the strip already holds; no process and no git call.
- **error / empty / loading states** — An empty authored text normalises to the empty string, as
  its creation is skipped before the test.
- **observability** — None new: a member that no longer exists prints no line, as an immaterial
  revision never did.
- **risks** — §4 "What it does not cover" names the forms a writer can hide a change in. The
  largest is a word inside a dropped parenthesis.
- **testing** — The New arm in §7, seen red before the change.
- **migration** — None. A landed member whose revision was a re-pin stops being a member; a record
  that joined it stays a record, and no host exit counts a record without a member.
- **user docs** — The module docstring, the kit README and `help/deviation-close.md` (S4).

## 6. Acceptance criteria

The commands run from the worktree root, with these names set:

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
S=memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md
```

A probe is `"$PY" -c` with `tools/memory-tree` on `sys.path`, importing `deviation_join`.

- **AC1** — When a probe calls `derive_cited_form` on pairs of texts, these pairs read equal: a
  figure followed by `(PINNED, x)` and by `(PINNED: a.md@0123abc:9)`; ``at `71ac11eeb` `` and
  ``at `0a1b2c3d4` ``; a figure with and without a bare `PINNED`; one sentence on one line and
  wrapped onto two. These read unequal: `of 8660` and `of 8661`; `was trimmed` and `was cut`; `12345678`
  and `12345679`.
  Red when: a changed figure or word reads equal, or a re-pinned citation reads unequal.
- **AC2** — When a probe reads `git show b0faefd01^:$S` and replays its three citation edits alone,
  each span replaced by its `b0faefd01` text and no other word changed, `check_material` over the two
  is False. With `of 8660` then made `of 8661`, it is True. Over the real pair, `b0faefd01^` and
  `b0faefd01`, it is True.
  Red when: the replay reads material, or a figure change or the real edit reads immaterial.
  figure: the three edits are PINNED by `git diff b0faefd01^ b0faefd01 -- $S`, and the real edit's
  extra words by F1's probe.
- **AC3** — When `"$PY" tools/memory-tree/deviation_join.py --fixture --plant cite-only --policy
  refuse` runs, it exits 0 and lists no member of its unit. With `--plant cite-figure`, it exits 1
  and prints its needle.
  Red when: `cite-only` exits 1, as it does with the plant and no normal form.
- **AC4** — When the probe of §4's evidence paragraph, `git log --no-merges --since=2026-12-01
  527e0c25` over the spec folders, runs `check_material` at BASE and after the change over every
  revision it lists, the revisions that flip from material to immaterial are
  exactly those of the four commits named there, and none flips the other way.
  Red when: a revision of any other commit flips.
  cost: two `git show` per revision, about five minutes on node d.
  figure: PINNED at `527e0c25` on 2026-12-14.
- **AC5** — When `$S` is staged in a temporary index, as `TOOL-dEarlyVerdict-2`'s criteria stage it,
  through `sed 's/(PINNED: tools/(DERIVED: tools/'`, one figure's mark changed,
  `deviation_join.py --staged` exits 0.
  Red when: it exits 1, as `TOOL-dEarlyVerdict-2` alone does.
- **AC6** — When `grep -n "derive_cited_form\|citation form" help/deviation-close.md
  tools/memory-tree/README.md tools/memory-tree/deviation_join.py` runs, each file holds a line
  naming the normalisation and that a changed figure stays material.
  Red when: a page does not say what the normal form drops.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `routed-commits selftest` · `policy fixtures` · `docs`

New arm: `tools/memory-tree/deviation_join.py` · covers AC3 · the `cite-only` and `cite-figure` plants, run by `run_plant_arms`, which `routed_commits.py --selftest` runs; its failing case is `cite-only` before `derive_cited_form`, which reads a member · the suite's recorded count, where one is declared

The suite is run directly by the main loop at the close, and, being slow, only on the owner's typed
opt-in.

## 8. Open questions

- **FACT-QUESTION · F1** — Is dFreeFlow's re-pin of spec 3 at `b0faefd01` a citation-only edit, so
  the framing's arm can read the real edit immaterial?
  Probe: §4's normal form over `git show b0faefd01^:$S` and `git show b0faefd01:$S`, then a word
  diff of the two forms. Observation, PINNED at 527e0c25 on 2026-12-14: they differ by the words
  `bytes` and `old` added in §5, and by its §9 rev-4 entry, which replaced the figures `8965 and 9306
  bytes` with `size` and `9306` with `it`. Liveness: the same probe over AC2's replay reads equal,
  so it can answer yes.
  Options. (a) The normal form as §4 defines it: AC2 reads the replay immaterial and the real edit
  material, and `TOOL-dEarlyVerdict-2` refuses the real edit's like at the commit, where its remedy
  is one rev bump. (b) A wider form that drops the revision log and words beside a re-pinned figure,
  so the real edit reads immaterial. Veto 1 discards (b): it reads immaterial an edit that adds words
  and drops figures, and the brief's Non-goals admit a changed acceptance for citation form alone.
  RESOLVED (agent, 2026-12-14, delegated): (a), the observation deciding it.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, from the brief's item 3 and the framing of
  `2026-12-14-prompt-TOOL-dEarlyVerdict-1-5-spec-writer`, grounded at `527e0c25`.
- rev-2 · 2026-12-14 · §4 · S1 · folds `2026-12-14-build-TOOL-dEarlyVerdict-3-deviation-5`
  (additive): the normal form's step 1 drops the whole whitespace run before a `CITATION_FORM`
  match, line breaks included, so a wrapped citation re-pinned leaves no space before its full stop
  and AC3's cite-only plant reads immaterial. No criterion's observation moves.

## 10. Reuse audit

The seam extended: `tools/memory-tree/deviation_join.py#check_material`, the join's one materiality
test, which both revision arms and the staged verb call; `#extract_authored` and its strip stay as
they are. The pin shapes are those of `tools/playbook/writing_practice.py#derive_facts`, the arm
whose re-pins this reads, so a pin that arm accepts is a form this drops. `reuse_lookup.py "treat a
spec edit that only re-pins a citation as immaterial"` ranked `parse_spec_h1`, `derive_unit_pin`,
`read_spec_revisions` and `check_gen_region_only`; none normalises a citation, and the last is the
unattended kit's gen-region test. The recall probe found deviation-15 and the fold of spec 3, the
case this answers, and no earlier citation normalisation.

Recall terms used: commit-msg pre-commit Red-fix trailer leg manifest frozen CLOSED spec deviation join citation re-pin lander mint routed-commits
