# TOOL-aMendedHold-10 — the two gov portability legs name the feature whose dossier claims them

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 11

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `run-gates gov canary` fails one arm of its 81, the compare of each leg's `tests` field
against the dossiers' leg claims. Two legs of the portability pack disagree with the dossier that
claims them. Their two declarations take the claiming dossier's feature, so the compare reads clean
and the canary is green alone.

## 2. Scope (IN)

- **S1** — The `[[exempt_leg]]` row `portability (the interpreter floor, run for real)` of
  `tools/govkit/registry.toml` gains `tests = ["feature.gate-lint"]`. Observed by AC1.
- **S2** — The `[[exempt_leg]]` row `portability (a bare shell name launched)` of the same file
  carries `tests = ["feature.gate-lint"]` where it carries `["feature.run-gates"]` today. Observed
  by AC1.
- **S3** — `tools/gate-legs.json` is rendered again by `python tools/run-gates/leg_factory.py
  --write`, and only the two rows' `tests` keys differ from the base. Observed by AC2 and AC3.
- **S4** — The leg, run alone, ends on its pass line with no fewer assertions than at the base.
  Observed by AC4.

## 3. Non-goals (OUT)

- No edit to `tools/run-gates/run-gates.gov.test.sh`. Its compare is the grader that reads red, and
  it is right.
- No edit to `memory/map/features/gate-lint.md` or `memory/map/features/run-gates.md`, and no
  re-render of the map. The dossier's claim is the fact the rows are read against, and section 4
  says why.
- No other key of the two rows moves: not `argv`, `enforces`, `pack`, `chunk`, `ceiling` or `why`.
- No hand edit of `tools/gate-legs.json`. The manifest is generated.
- No speed-up of the leg. It read 127.1 s alone on a quiet node against a ceiling of 300 s (PINNED), and was
  killed at that ceiling twice beside a sibling session's bar.

## 4. Design

### The reading, diagnosed

The base run of this leg was killed at its ceiling on a loaded node. Read alone on 2026-12-03 at
`8b0f2bda6`, it exits 1 in 127.1 s and its last line is `gov-canary: FAIL (81 assertions)`. Three
lines of the log name a failure, and all three come from one arm:

```text
gov-canary: map/features/gate-lint.md claims leg 'portability (the interpreter floor, run for real)', whose tests does not name feature.gate-lint
gov-canary: leg 'portability (a bare shell name launched)' carries tests feature.run-gates, and map/features/run-gates.md does not claim it
gov-canary: map/features/gate-lint.md claims leg 'portability (a bare shell name launched)', whose tests does not name feature.gate-lint
```

The arm is the canary's block G11
(`tools/run-gates/run-gates.gov.test.sh@04ddbe865158:666`). It compares both ways: a leg whose
`tests` names `feature.<f>` is claimed by the dossier of feature `<f>`, and a leg a dossier claims
names that dossier's feature. Its predicate was run read-only over this tree on 2026-12-03 and
prints those three findings and no other, across 233 legs. PINNED, measured 2026-12-03 on node `a`.

The gate-lint dossier claims both legs (`memory/map/features/gate-lint.md@24d563fe7aaa:30` and
`:31`). The first row declares no `tests` key at all, and the second declares
`tests = ["feature.run-gates"]` (`tools/govkit/registry.toml@2a79bb11e00b:1746` and `:1759`). The
other fourteen legs of the pack name `feature.gate-lint`.

Both rows and both claims arrived in one commit, 6d1261958, TOOL-dWitnessedBar-24. Its message
carries the trailer `Decided: all nine new legs' gate-legs claims sit in the gate-lint dossier`. The
compare had landed in that commit's parent, d92f12115, TOOL-dWitnessedBar-22. So the two rows have
disagreed with their dossier since the commit that wrote them, and the canary is a held leg no
boundary ran.

### Product or suite

The defect is in the product code: two leg declarations of the deployer's registry. The suite is
right. TOOL-dWitnessedBar-22's spec, section 4 under "The `tests` values", states the rule the
compare holds: a claimed leg's row carries `feature.<f>`, `<f>` the claiming dossier's `feature`
value, and the dossiers are read and never edited. The commit that added the legs decided in its own
trailer that the gate-lint dossier claims all of them, and the pack is described there.

### The fix

Two lines of `tools/govkit/registry.toml` move, then the manifest is rendered:

```toml
# under name = "portability (the interpreter floor, run for real)", after its `tag` line
tests = ["feature.gate-lint"]
# under name = "portability (a bare shell name launched)", replacing its `tests` line
tests = ["feature.gate-lint"]
```

```bash
python tools/run-gates/leg_factory.py --write
```

`tools/run-gates/leg_factory.py --check` reads `fresh · 233 legs` on this tree today, so the render
starts from an agreeing manifest. The key `tests` has two readers outside the canary.
`tools/playbook/edge_grammar.py` reads it as an edge and resolves the target's namespace, which
`feature.gate-lint` shares with the fourteen sibling rows. `tools/unattended/fix_keeps.py#read_leg_tests`
returns the targets of one named leg. Neither compares a count the two rows move.

`tools/gate-legs.json` is on the watch line of `memory/guides/SESSION-KICKOFF.md`, so the commit
re-stamps that manifest's `last-audit`. No help page moves: no page under `help/` names a leg's
`tests` value.

### Alternatives rejected

- Moving the `bare shell name` claim to the run-gates dossier, where the leg's script lives. It
  edits the dossier the rule reads as the fact, it owes a map re-render, and it leaves the
  interpreter-floor row still disagreeing.
- Dropping both claims from the gate-lint dossier. Every leg is claimed by one dossier, and the pack
  would then be described where two of its legs are not claimed.
- Naming both features on the second row. The compare then owes a claim in both dossiers.

### Files touched (estimate)

- `tools/govkit/registry.toml`
- `tools/gate-legs.json`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp alone

## 5. Acceptance criteria

- **AC1** — When `grep -n -A3 'name = "portability (' tools/govkit/registry.toml` runs, each of the
  two rows named in S1 and S2 shows the line `tests = ["feature.gate-lint"]`, and neither shows
  `feature.run-gates`.
  Red when: either row keeps its base `tests` value, or the first row still declares none.
- **AC2** — When `python tools/run-gates/leg_factory.py --check` runs, it exits 0 and prints
  `fresh · 233 legs`.
  Red when: the registry moved and the manifest was not rendered, where it exits 1 naming each leg.
  - `figure:` DERIVED. 233 is the count the command prints over the declarations.
- **AC3** — When `git diff --numstat 41554698f -- tools/gate-legs.json` runs, it prints `4`, `1`
  and the path: three lines of a new `tests` key on one row, and one changed line on the other.
  Red when: the render moved a key other than `tests`, or a row other than the two.
  - `figure:` PINNED. The render writes a one-member list on three lines, read from the sibling rows
    on 2026-12-03.
- **AC4** — When the probe below runs from the repository root, it prints nothing.
  Red when: a leg's `tests` and a dossier's claim disagree in either direction, the base reading of
  three lines.

  ```bash
  python - <<'E'
  import json, pathlib, sys
  root = pathlib.Path('.').resolve()
  sys.path.insert(0, str(root / 'tools/codebase-map'))
  import map_extractors as ext, map_lib as m
  tree = m.load_map_tree(ext.inventory_ids(), root=root,
                         decision_id_re=getattr(ext, 'DECISION_ID_RE', m.DEFAULT_DECISION_ID_RE))
  claims = {}
  for d in tree.dossiers:
      for nm in d.claims.get('gate-legs', ()):
          claims.setdefault(nm, set()).add(d.feature)
  assert claims
  for l in json.load(open('tools/gate-legs.json', encoding='utf-8')):
      said = {t[8:] for t in l.get('tests') or () if t.startswith('feature.')}
      if said != claims.get(l['name'], set()):
          print(l['name'], sorted(said), sorted(claims.get(l['name'], set())))
  E
  ```
- **AC5** — When the leg `run-gates gov canary` runs alone at the fix commit, it exits 0 and its
  last line reads `PASS (81 assertions)`, or the same line with a higher figure.
  Red when: any `gov-canary:` line names a leg's `tests` or a dossier's claim.
  - `permission:` the main loop runs the leg; a role agent runs no suite.
  - `figure:` DERIVED. 81 is read from the quiet-node log of 2026-12-03, and the fix-commit figure
    from that run's own last line.

## 6. Gates

The main loop observes the first leg below alone at the close, by its argv in `tools/gate-legs.json`
with `{prefix}` as `tools`, red at `8b0f2bda6` and green at the fix commit, and records both
readings under `build/`. The unit adds and moves no arm: the canary's block G11 is red at the base
and is the regression arm.

The legs after the first on the line below are those whose guards this unit's files trip. They are
named as the leg join requires, and the close's one bar reads them; no pass runs them.

`run-gates gov canary` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `measure-legs selftest` · `run-gates canary` · `policy fixtures` · `memory hygiene` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the leg factory, `tools/run-gates/leg_factory.py`, which renders the manifest from each
leg's one declaration; the unit edits two declarations and builds nothing.
`tools/codebase-map/reuse_lookup.py "a leg's tests field agrees with the dossier that claims the
leg"` ranked `load_dossier_texts` of `tools/codebase-map/map_lib.py`, the reader the canary's
compare already loads the dossiers through. Recall returned the TOOL-dWitnessedBar-22 spec and its
reuse scout for the `tests` rule, and the ask `TOOL-dWitnessedBar-33` for deriving the dossier side.

Recall terms used: SlugPattern slug grammar tests enforces dossier gate-legs claim portability pack
canary SLUG_CLASS render recall fixture hits naive_terms
