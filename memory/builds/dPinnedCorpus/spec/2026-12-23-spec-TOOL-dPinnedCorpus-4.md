# TOOL-dPinnedCorpus-4 — the round-1 diff review's two minors: the docstring's stale arm count, and the three asks' filed reds attributed

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-1 · base e0f261ed · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dPinnedCorpus-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-1-agent-ledger.md) | log | TOOL-dPinnedCorpus-1 TOOL-dPinnedCorpus-2 TOOL-dPinnedCorpus-3 |
| [2026-12-23-build-TOOL-dPinnedCorpus-4-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-4-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dPinnedCorpus-4-deviation-3.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-4-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-dPinnedCorpus-4-override-1.md](../build/2026-12-23-build-TOOL-dPinnedCorpus-4-override-1.md) | override | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-4-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-4-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-4-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-4-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-4-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-4-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-4-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-4-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-4-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-4-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dPinnedCorpus-4-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dPinnedCorpus-4-6-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 diff review `2026-12-23-review-TOOL-dPinnedCorpus-1-diff-review-round1` confirmed two
findings and promotes both into this one unit under
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`'s DIFF-exit rule. L1: the
`build_base_dir` docstring says "a dozen arms" while the file registers 26. M1: the build README ties
its three asks to causes younger than the reds they were filed on, and says nothing about those
filed reds. This unit drops the count from the docstring and writes the attribution into the README.

## 2. Scope (IN)

- **S1** — L1 (finding 1). The second paragraph of the `build_base_dir` docstring in
  `tools/memory-recall/test_recall_floor.py` is reworded to the two lines §4 "The docstring" gives,
  which state no count of arms. Nothing else in the file moves. Observed by AC1 and AC2.
- **S2** — M1 (finding 2). The section `## The problem this build exists to solve` in
  `memory/builds/dPinnedCorpus/README.md` gains one paragraph after its existing one. The paragraph
  names each ask's filed sighting, says why this build's cause cannot be the cause of that red, and
  says what closes the ask. §4 "The attribution" gives the text. Observed by AC3 and AC4.
- **S3** — The unit's build commit moves `tools/memory-recall/test_recall_floor.py`, `memory/LIVE.md`
  and paths under `memory/builds/dPinnedCorpus/`, and no other path. Observed by AC5.

## 3. Non-goals (OUT)

- No edit to the ask rows or SCOPE rows in `memory/builds/dCalibratedLens/BACKLOG.md`,
  `memory/builds/dEasedEffort/BACKLOG.md` or `memory/builds/dGroundRules/BACKLOG.md`, and no edit to
  `memory/backlog/TOOL.md`. A SCOPE row has no prose slot. Every field after the id must lead with a
  clause label, or the row is refused (`tools/memory-tree/backlog.py#_extract_scope`). The original
  sightings already stand on the ask rows, beside the SCOPE rows, as the review's skeptic found.
- No change to the `closes` verbs in the headers of `TOOL-dPinnedCorpus-2` and
  `TOOL-dPinnedCorpus-3`. Both units are built. P19 holds that built work is never rewritten in place,
  and the skeptic found that part of the finding overstated: each ask is INPROGRESS, and its own
  accept line is still the observation that closes it.
- No edit to the bodies of the specs of `TOOL-dPinnedCorpus-2` or `TOOL-dPinnedCorpus-3`. Neither
  §1 claims an ask's filed sighting. Spec 3's §1 names its own red, held job run 51049694464, and
  spec 2's §1 names the worktree drift. The misattribution sits in the README sentence and in the
  header verbs, so the README is where it is corrected.
- No search for the cause of the filed reds. It would need the arms and the held memory-recall
  selftest run at revisions from October and November. The selftest's run is owed to the owner's
  `slow suites:` opt-in, so this unit cannot observe it. The README records the cause as unnamed.
- No other prose count in `tools/memory-recall/test_recall_floor.py` moves. The comment above
  `CORPUS_REV` says "all 26 arms are green", and that is a measurement at the pin, written by
  `TOOL-dPinnedCorpus-2`. The comment above the `sys.path` insert says "15 of 16 arms died", and that
  reports one past run.
- No gate and no checklist entry for either finding's class. The review's two left-shift suggestions
  are each a separate mechanism (M2). Each class already has an open gate ask:
  `TOOL-dPlacedRequest-74` for `two-answers-to-one-question` and `TOOL-dPlacedRequest-77` for
  `amendment-leaves-its-other-half-standing`, both in `memory/builds/dPlacedRequest/BACKLOG.md`.

## 4. Design

### The docstring

At `tools/memory-recall/test_recall_floor.py@bbf5ef8a:255` the docstring of
`tools/memory-recall/test_recall_floor.py#build_base_dir` reads:

```
    The base is the corpus as it stood at `CORPUS_REV`, never the worktree. There are a dozen arms;
    extracting per arm would put the whole leg's cost into a step none of them is testing.
```

The unit replaces those two lines with:

```
    The base is the corpus as it stood at `CORPUS_REV`, never the worktree. Extracting once per
    arm would put the whole leg's cost into a step none of the arms is testing.
```

This is the review's class-level fix. A prose count of arms goes stale whenever an arm is added. The
docstring's first line already says that every arm filters a copy of the base. The file registers 26
arms (DERIVED by `grep -c '^@check(' tools/memory-recall/test_recall_floor.py`, which printed 26 at
blob `bbf5ef8a`).

`test_recall_floor.py` is claimed `project-owned` at `tools/memory-recall/kit.toml@962a3034e:36`, so a
docstring edit owes no kit version bump.

### The attribution

The unit adds this paragraph directly after the paragraph that ends at
`memory/builds/dPinnedCorpus/README.md@e6de306f:14`, with one blank line between them:

```
The three asks were filed on earlier reds than the ones this build fixes. TOOL-dCalibratedLens-50 was filed on the memory-recall selftest red at 84acebdc, held job run 41446344406. At that commit `selftest.py` has 86 decorated arms, 86 order entries and `SELFTEST_ARMS = 86`. The order-list gap TOOL-dPinnedCorpus-3 fixes was opened later, at bd6fe04f88 on 2026-11-23 (TOOL-dTotalRecall-21). TOOL-dGroundRules-100 was filed on a floor-arms red at ce13efbe, held job run 39931745897. TOOL-dEasedEffort-3 was filed on a floor-arms red at 529b98a4. Both reds came before the h-drift TOOL-dPinnedCorpus-2 pins against. The build's baseline probe, 2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe, reads h=10 R=12 and 26/26 arms over the corpus at 3d6c1702 (2026-11-24), and reads h=9 first at fe19ac9e (2026-12-21). This build fixes the later reds that each ask's SCOPE row records at e0f261ed. It does not name the cause of the filed reds. Each ask closes on its own accept line, observed at the default branch's tip, and that observation would show any filed cause that still holds.
```

Every figure in it is PINNED 2026-12-23:

| Figure | Source |
|---|---|
| 86, 86, 86 at `84acebdc` | the AC3 probe over `git show 84acebdc:tools/memory-recall/selftest.py` |
| 81, 80, 81 at `bd6fe04f88`, dated 2026-11-23 | the same probe, and `git log -1 --format=%ad --date=short bd6fe04f88` |
| h=10 R=12 and 26/26 at `3d6c1702`, h=9 at `fe19ac9e` | the baseline-probe record's table, `memory/builds/dPinnedCorpus/build/2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe.md@1673b1f43e` |
| the sightings and their runs | each ask row, at `memory/builds/dCalibratedLens/BACKLOG.md`, `memory/builds/dEasedEffort/BACKLOG.md` and `memory/builds/dGroundRules/BACKLOG.md` |

The 26/26 at `3d6c1702` is the record's `arms_at.py` probe run over that revision's corpus. The probe
takes the arm file as an argument, and the record does not say which revision of it ran (UNVERIFIED).
The arm file at the three sightings is blob `c2de6ea5a0`, and at `3d6c1702` it is blob `650aa56041`
(`git rev-parse <sha>:tools/memory-recall/test_recall_floor.py`, read 2026-12-23). So the probe
shows the h-drift was absent at `3d6c1702`. It does not show that the arms of the sightings went
green. That is why the paragraph says "came before" and never "were cleared".

### What this does not check

- No criterion observes that the filed reds' causes are gone. Each ask's accept line does that, after
  landing.
- AC2 compares syntax trees, and a comment is not in the tree. A comment edit elsewhere in the file
  passes AC2. AC1's count of `2` holds the two comment counts §3 keeps.
- AC3 re-derives the selftest figures. The h figures are read from the record, and AC4 checks the
  paragraph cites that record.

### Files touched (estimate)

- `tools/memory-recall/test_recall_floor.py`
- `memory/builds/dPinnedCorpus/README.md`

`memory/LIVE.md` and this spec's records block may move too, because the pre-commit hook re-renders
the build index, as `2026-12-23-build-TOOL-dPinnedCorpus-2-deviation-2` records for unit 2's commit.

## 5. Acceptance criteria

- **AC1** — When `grep -cE '(dozen|[0-9]+) arms' tools/memory-recall/test_recall_floor.py` runs at the
  unit's head, it prints `2`: the `CORPUS_REV` comment's "all 26 arms" and the `sys.path` comment's
  "15 of 16 arms". When the probe below runs over the `build_base_dir` docstring, it prints
  `[] True`.
  Red when: the docstring keeps "a dozen arms", or states any other count of arms.
  At the base of this unit the grep prints `3` and the probe prints `['dozen'] False`.
  figure: the `2` and `3` are PINNED 2026-12-23 by grepping blob `bbf5ef8a`.

  ```sh
  python -c "import ast,re; t=ast.parse(open('tools/memory-recall/test_recall_floor.py',encoding='utf-8').read()); d=ast.get_docstring([n for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='build_base_dir'][0]); print(re.findall(r'(dozen|\d+) arms', d), 'Extracting once per' in d)"
  ```

- **AC2** — When the probe below runs with the unit's build commit as its argument, it prints `True`.
  The syntax tree of `tools/memory-recall/test_recall_floor.py` is the same before and after the
  commit once the `build_base_dir` docstring is blanked, so only that docstring moved.
  Red when: the commit changes code, a literal or another docstring in the file.

  ```sh
  python -c "import ast,subprocess,sys; u=sys.argv[1]; f='tools/memory-recall/test_recall_floor.py'; g=lambda r: ast.parse(subprocess.run(['git','show',r+':'+f],capture_output=True,text=True,encoding='utf-8',check=True).stdout); a,b=g(u+'^'),g(u); [setattr(n.body[0].value,'value','') for t in (a,b) for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='build_base_dir']; print(ast.dump(a)==ast.dump(b))" <unit commit>
  ```

- **AC3** — When the probe below runs with `84acebdc` as its argument, it prints `86 86 86`: the
  decorated arms, the `order` entries and `SELFTEST_ARMS` of the memory-recall selftest file at that
  commit, read as a blob and never run. With `bd6fe04f88` as its argument, it prints `81 80 81`.
  Red when: the README's selftest figures differ from what the blobs hold.
  figure: both lines are PINNED 2026-12-23, read from the two blobs, and the probe re-derives them.

  ```sh
  python -c "import ast,re,subprocess,sys; s=subprocess.run(['git','show',sys.argv[1]+':tools/memory-recall/selftest.py'],capture_output=True,text=True,encoding='utf-8',check=True).stdout; t=ast.parse(s); d=[n for n in ast.walk(t) if isinstance(n,ast.FunctionDef) and any(isinstance(x,ast.Call) and getattr(x.func,'id',None)=='check' for x in n.decorator_list)]; m=[n for n in t.body if isinstance(n,ast.FunctionDef) and n.name=='main'][0]; o=[e for a in ast.walk(m) if isinstance(a,ast.Assign) and getattr(a.targets[0],'id',None)=='order' for e in a.value.elts]; print(len(d), len(o), re.search(r'^SELFTEST_ARMS = (\d+)',s,re.M).group(1))" 84acebdc
  ```

- **AC4** — When the probe below runs over `memory/builds/dPinnedCorpus/README.md` at the unit's head,
  it prints `[] 1`. Every sighting, the later commit of each cause, the probe record and the three
  asks are named in the problem section, and that section now holds two paragraphs split by one
  blank line.
  Red when: a sighting or the record is missing, or the paragraph lands outside that section.
  At the base of this unit the list holds every token but the three ask ids, which the existing
  paragraph already names, and the count is `0`.
  figure: the counts `1` and `0` are DERIVED from the section's blank-line separators at observation
  time; the `0` was read at blob `e6de306f` on 2026-12-23.

  ```sh
  python -c "s=open('memory/builds/dPinnedCorpus/README.md',encoding='utf-8').read(); p=s.split('## The problem this build exists to solve',1)[1].split('\n## ',1)[0]; need=['84acebdc','41446344406','bd6fe04f88','ce13efbe','39931745897','529b98a4','3d6c1702','fe19ac9e','2026-12-23-build-TOOL-dPinnedCorpus-2-baseline-probe','TOOL-dCalibratedLens-50','TOOL-dGroundRules-100','TOOL-dEasedEffort-3','accept line']; print([t for t in need if t not in p], p.count('\n\n'))"
  ```

- **AC5** — When the command below runs with the unit's build commit, it prints nothing: the commit
  moves `tools/memory-recall/test_recall_floor.py`, `memory/LIVE.md` and paths under
  `memory/builds/dPinnedCorpus/` alone.
  Red when: the commit edits another build's records, an ask row, `memory/backlog/TOOL.md` or another
  product file.

  ```sh
  git show --name-only --format= <unit commit> | grep -v -e '^tools/memory-recall/test_recall_floor.py$' -e '^memory/LIVE.md$' -e '^memory/builds/dPinnedCorpus/'
  ```

## 6. Gates

`recall floor arms` · `recall floor` · `memory hygiene` · `writing practice (records and units)`

`recall floor arms` runs `test_recall_floor.py` and guards `memory/` as well as the kit directory, so
both paths trip it. `recall floor` guards both too. `python tools/check-spec-tokens.py --legs-for`
printed every other guarded leg of the two paths as broad at `c8a811b9` (PINNED 2026-12-23). Neither
floor leg reads a docstring or the README's prose, so neither checks AC1 to AC5. `memory hygiene` and
`writing practice (records and units)` grade the README edit's shape. Neither checks that a figure in
the paragraph is true; AC3 and AC4 do that.

The unit adds and moves no suite arm.

## 7. Open questions

none. The review's fix offered two routes for M1: name the filed reds' cause, or state the
attribution beside the sightings. The first needs the held selftest run at old revisions, which only
the owner's opt-in admits (§3). The second is what the write set allows: the docstring line and this
build's own records. The P19 rule and the skeptic's verdict keep the `closes` verbs as they are (§3).

## 8. Revision log

- rev-1 · 2026-12-23 · initial draft, from the review record
  2026-12-23-review-TOOL-dPinnedCorpus-1-diff-review-round1, findings 1 and 2.
- rev-2 · 2026-12-23 · §1 · the build method's DIFF-exit rule is cited by its alias row tag in place
  of the positional name the tags check reds. No scope, criterion or status moved.

## 9. Reuse audit

No existing seam fits beyond the two this unit edits in place: the `build_base_dir` docstring
(`tools/memory-recall/test_recall_floor.py#build_base_dir`) and the README's problem section. A SCOPE
row cannot carry the attribution (`tools/memory-tree/backlog.py#_extract_scope`). The recall query
below found no earlier record of an ask credited to a later cause. It found the open class asks
`TOOL-dPlacedRequest-74` and `TOOL-dPlacedRequest-77`, which §3 hands the left-shift to.

Recall terms used: `python tools/memory-recall/query.py "an ask filed on an earlier red credited to a later cause by a closing spec" --terms "closes ask sighting attribution earlier red later cause SCOPE row misattribute filed sha predates"`,
`grep -n 'SCOPE' tools/memory-tree/backlog.py`
