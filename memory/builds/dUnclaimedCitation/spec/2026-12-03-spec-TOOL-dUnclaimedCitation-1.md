# TOOL-dUnclaimedCitation-1 — check 13 reads a foreign-slug anchor in a prompts record as a citation

**Status:** CLOSED · rev-3 · 2026-12-03 · node d · Tier-2 · base d44a3aa4 · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-dUnclaimedCitation-1-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-dUnclaimedCitation-1-1-acceptance-ledger.md) | log | — |
| [2026-12-03-build-TOOL-dUnclaimedCitation-1-override-1.md](../build/2026-12-03-build-TOOL-dUnclaimedCitation-1-override-1.md) | override | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-1-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-1-2-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-2-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-brief.md) | research | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-1-passleg-fix-brief.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-passleg-fix-brief.md) | research | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-1-revision-brief.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-1-revision-brief.md) | research | — |
| [2026-12-03-review-TOOL-dUnclaimedCitation-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-dUnclaimedCitation-1-diff-review-round1.md) | diff-review | — |
| [2026-12-03-review-TOOL-dUnclaimedCitation-2-diff-review-round2.md](../reviews/2026-12-03-review-TOOL-dUnclaimedCitation-2-diff-review-round2.md) | diff-review | TOOL-dUnclaimedCitation-2 |

<!-- /gen:spec-records -->

## 1. Goal

Memory-hygiene check 13 stops crediting a build folder with an id that one of its `prompts/` records
only cites. The record-kind registry declares the rule on the `log` row, so a handoff that renders a
parent's cited-population list stops reading as its child build claiming the parent's ids. A genuine
claim stays graded: an anchor whose id carries the folder's own slug, or no slug at all. The
2026-12-03 re-ground left 78 such false collisions that no author can repair, because a dispatched
handoff is never re-rendered.

## 2. Scope (IN)

- **S1** — The registry gains one optional column, `claims`, whose one admitted value is `own-slug`.
  The `log` row of `tools/memory-tree/record-kinds.toml` carries it. `record_kinds.py` admits the
  column, reds any other value, and reads the column through one reader, `read_own_slug_homes`.
  Observed by AC7.
- **S2** — `corpus_ids.walk` credits an anchor to its build folder in `def_builds` unless two things
  hold: its file sits under a home the registry declares `own-slug`, and the id's slug segment names
  another build. The anchor is still recorded in `defs`, and every other record kind is graded as
  today. Observed by AC1, AC2, AC3, AC4, AC5.
- **S3** — Where the registry is absent, has no `log` row, or has a row without the column, every
  anchor claims as today. A registry that does not parse also leaves every anchor claiming, and adds
  one note naming the refusal. Observed by AC6.
- **S4** — The corpus-ids self-test gains the fixture arms of §7, and the record-kinds self-test
  gains one plant for an unknown `claims` value. Observed by AC1, AC2, AC5, AC6, AC7, through the
  `New arm:` lines of §7.
- **S5** — Check 13's catalogue entry in `tools/memory-tree/HYGIENE.template.md` states the rule,
  and its dogfood copy `memory/HYGIENE.md` matches it. The header comment of
  `tools/memory-tree/record-kinds.toml` documents the column. Observed by AC8.

## 3. Non-goals (OUT)

- No edit or re-render of any dispatched handoff, brief or other prompts record.
- No change to the anchor grammar: `tools/memory-tree/id_grammar.py` and
  `tools/memory-recall/extract.py` are read, never edited.
- No change to `defs`, to check 14 or to check 15. The rule touches `def_builds` alone, as the D12-g
  carve-out does.
- Foreign anchors in `spec/` and `build/` records stay graded as today: 33 at BASE, the member table of
  dPardonedBriefs' unit-1 spec among them. No `claims` value goes on the `spec`, `research` or typed
  `build/` rows.
- No change to the brief renderers or to `roles/handoff.py render`. The reading rule reaches 0 alone
  (AC3), so the brief's conditional renderer change is not owed.
- No `--report` count line and no new print mode. The tree probe P2 of §4 observes the population.
- No reading of a home glob against `MEMORY_ROOT`. The registry spells its homes under `memory/`, and
  every reader of it matches them literally (see risks in §5).
- No version bump and no upgrade step: the column is optional and absent reads as today.

### Edges

none

## 4. Design

### Measured at BASE

Measured 2026-12-03 at `ed6cf0677`, which is BASE `d44a3aa46` plus this build's opening records. All
figures below are PINNED to that tree. They were taken by harvesting every anchor under each build
folder through `corpus_ids.extract_ids` and splitting it by `id_grammar.parse_id_parts`.

| Build subfolder | own-slug anchors | foreign-slug anchors | slugless anchors |
|---|---|---|---|
| `prompts/` | 789 | 336 | 0 |
| `spec/` | 3349 | 18 | 0 |
| `build/` | 5735 | 15 | 0 |
| `reviews/` | 77 | 0 | 0 |

- 21 prompts records dated 2026-12-03, under dFurnishedOrders, dLinkedLibrary, dRankedPlan and
  dWellOiledMachine, hold 318 of the 336 foreign anchors. `corpus_ids.py --check` prints 78
  `check 13` lines, and every one has its second folder's only claim in those 21 files, PINNED.
- Applying the own-slug rule to the real `walk` output leaves 0 `check 13` lines and 0 of the 318
  foreign anchors credited to their folder. No other collision appears or disappears.
- 18 ids are anchored only in prompts records under a foreign slug. A build folder exists for all 8
  of their slugs, so each anchor cites a unit that its own build owns. None of them is a mint.
- 0 anchors in any build folder lack a slug segment. The slugless arm in S2 is the fail-closed
  default, not a measured population.

What keeps a genuine claim graded is therefore the slug. A unit id is minted from its own build's
slug, so a prompts record that claims an id for its folder spells that folder's slug. A foreign slug
in a prompts record is a citation of a unit that another build owns.

### Data model: the `claims` column

```toml
[[record-kind]]
name = "log"
# ... the row as it stands at tools/memory-tree/record-kinds.toml@26f13c5a:117 ...
purpose = { text = "the journal grammar moved into the core; writer item not named", source = "..." }
claims = "own-slug"
```

- `claims` is optional and goes after `purpose`. Absent means every anchor in a record of the kind
  claims its id for the record's build folder, which is today's reading.
- `own-slug` means an anchor claims only where the id's slug segment equals the folder's slug, or
  where the id has no slug segment, as a flat or node-scoped id does not.
- `record_kinds.py` gains `OWN_SLUG = "own-slug"` and appends `"claims"` to
  `tools/memory-tree/record_kinds.py#LATER_COLUMNS`, whose comment names this unit beside the other
  owners. `tools/memory-tree/record_kinds.py#check_row` reds any other value with one line:
  `row <name>: the column `claims` <value> is not 'own-slug', its one value: an anchor in a record
  of the kind claims its id only where the id carries the build folder's slug`.
- `read_own_slug_homes(rows) -> list[str]` is new in `record_kinds.py`. It returns the tracked-path
  home globs of each row whose `claims` is `OWN_SLUG`, read through
  `tools/memory-tree/record_kinds.py#derive_home_globs`, skipping a `refs/gov/` or
  `<git-common-dir>/` home. It is the column's one reader, so `corpus_ids.py` never spells the value.
- The registry's header comment gains one sentence for the column, beside `root` and `unarmed`.

### Flow in `corpus_ids.walk`

The carve-out sits beside the D12-g ask-cutoff block, at
`tools/memory-tree/corpus_ids.py@67a7e48e:504` through line 525, and takes its shape. `claims` starts
as `bool(b)`, a rule may set it False, and only `def_builds.setdefault` reads it. `defs.setdefault`,
one line above at line 503, runs first and is untouched.

1. New `read_claim_homes(root) -> tuple[list[str], str | None]` in `corpus_ids.py`. It imports the
   sibling `record_kinds` late, as `tools/memory-tree/corpus_ids.py#grammar` imports `id_grammar`. It
   calls `record_kinds.read_record_kinds(root)` through the module attribute, so probe P3 can swap
   the registry's rows. None or an empty list gives `([], None)`. A `RecordKindsError` gives
   `([], "corpus_ids: check 13 reads every anchor as its build folder's claim — <error>")`.
   Otherwise it returns `(record_kinds.read_own_slug_homes(rows), None)`.
2. `walk` calls it once, after the grammar `E` resolves and before the per-file loop, and appends a
   non-None note to `notes` beside the unarmed-asks note.
3. Per file, `own_slug = bool(b) and any(record_kinds.check_glob_path(g, p) for g in homes)`. The
   match is `tools/memory-tree/record_kinds.py#check_glob_path`, the registry's own reading of a
   home glob, so the path test is the registry's and no `prompts` literal enters `walk`.
4. Per anchor, after the D12-g block and before `if claims:`, `claims` becomes False when `claims` and
   `own_slug` both hold and the anchor's slug is neither None nor `b.group(1)`.
5. The slug is `id_grammar.parse_id_parts(anchor, root, alt="|".join(E.families))[1]`, through a
   small helper that maps `ValueError` to None. Passing `alt` reuses the families the bundle `E`
   already derived, so `parse_id_parts` does not resolve the conf a second time.
   `tools/memory-tree/id_grammar.py#parse_id_parts` raises `ValueError` for a flat or node-scoped
   id. Mapping that to None makes such an id claim, which is the fail-closed reading.

The harvest's row shape is unchanged. The classification by path stays inside `walk`, as
TOOL-dTotalRecall-23 S4 requires of the `id-harvest` leg row. No `continue` is added, so the
`_walk_continues` reachability arm owes no new fixture. The memo in `walk` keys on `(root, conf)`, and
the registry read sits inside the memoised body as every other input of `walk` does.

### Self-test arms

One fixture tree, built by `tools/memory-tree/corpus_ids.py#_scratch` with these extra files. The
registry file is rewritten between arms. `read_record_kinds` reads it from disk, and the file sits
outside the memory root, so no re-commit is needed.

| File in the fixture | Content |
|---|---|
| `<kit_rel>/record-kinds.toml`, `kit_rel` from `record_kinds.derive_kit_rel()` | one `log` row: `name`, `home = "memory/builds/*/prompts/*.md"`, `claims = "own-slug"` |
| build tTwo's README and a brief in its `prompts/` | the brief lists `- `ARCH-tOne-1`: specs 2, 6`, `- `ARCH-tGone-1`: spec 3` and `- ARCH-001 · a flat id` |
| build tThree's README and a brief in its `prompts/` | the brief lists `- `ARCH-tThree-1`: its own unit` |
| a second spec in build tOne | `# ARCH-tThree-1 — minted twice`, then `## ARCH-001 — a flat id` |
| the memory root's README | the present-tense prose `See ARCH-tGone-1.` |

The arms are added after the `builds` arms of `tools/memory-tree/corpus_ids.py#cmd_selftest`:

- foreign: with the registry as above, no `ARCH-tOne-1 is claimed` finding.
- genuine: `ARCH-tThree-1 is claimed by 2 build folders` is present.
- slugless: `ARCH-001 is claimed by 2 build folders` is present.
- defined: no `ARCH-tGone-1 is cited but never defined` finding.
- no column: with the `claims` line removed, the `ARCH-tOne-1` finding is back.
- no registry: with the file deleted, the `ARCH-tOne-1` finding is back and `walk`'s notes are empty
  of any registry line.
- unreadable: with the file holding `[[record-kind` alone, the `ARCH-tOne-1` finding is back and one
  note opens `corpus_ids: check 13 reads every anchor`.

`record_kinds.py` gains the plant `claims-unknown` in `PLANTS` and its `want` table. The plant sets
`claims = "all"` on the fixture's `log` row, and its red names `row log` and `claims`.

### Probes

Each probe runs from the repository root with `python - <<'EOF'`, its body below, and needs no
scratchpad file.

P1, the fixture probe. It needs about 4 seconds, PINNED 2026-12-03, and builds the self-test's
tree in a temporary directory:

```python
import os, sys, tempfile
sys.path.insert(0, "tools/memory-tree")
import corpus_ids as ci, record_kinds as rk
os.environ.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t.test", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t.test")
README = "---\nslug: {s}\nnode: a\nopened: 2026-08-01\nstreams: arch\nroster: ARCH\nids: ARCH-{s}-1\nstatus: OPEN\n---\n\n# {s}\n"
ROW = '[[record-kind]]\nname = "log"\nhome = "memory/builds/*/prompts/*.md"\n'
TREE = {
    "memory/builds/tTwo/README.md": README.format(s="tTwo"),
    "memory/builds/tThree/README.md": README.format(s="tThree"),
    "memory/builds/tOne/spec/2026-08-01-spec-tOne-2.md": "# ARCH-tThree-1 — minted twice\n\n## ARCH-001 — a flat id\n",
    "memory/README.md": "# r\n\nSee ARCH-tGone-1.\n",
    "memory/builds/tThree/prompts/2026-08-02-prompt-ARCH-tThree-1-brief.md": "- `ARCH-tThree-1`: its own unit\n",
    "memory/builds/tTwo/prompts/2026-08-02-prompt-ARCH-tTwo-1-brief.md":
        "- `ARCH-tOne-1`: specs 2, 6\n- `ARCH-tGone-1`: spec 3\n- ARCH-001 · a flat id\n",
}
for case, registry in (("rule", ROW + 'claims = "own-slug"\n'), ("no-column", ROW), ("no-registry", None), ("unreadable", "[[record-kind\n")):
    with tempfile.TemporaryDirectory() as t:
        extra = dict(TREE)
        if registry is not None:
            extra[rk.derive_kit_rel() + "/record-kinds.toml"] = registry
        w = ci.walk(t, ci._scratch(t, extra=extra))
        found = "\n".join(ci.checks(w))
        print(case, "foreign", "ARCH-tOne-1 is claimed" in found, "genuine", "ARCH-tThree-1 is claimed" in found,
              "slugless", "ARCH-001 is claimed" in found, "orphan", "ARCH-tGone-1 is cited but never" in found,
              "note", any("record-kinds.toml" in n or "reads every anchor" in n for n in w["notes"]))
EOF
```

At BASE all four lines read `foreign True genuine True slugless True orphan False note False`.

P2, the tree probe. It needs about 5 seconds, PINNED 2026-12-03. It reads each slug with its own
pattern rather than through `parse_id_parts`, so it shares no state with the rule it observes:

```python
import re, subprocess, sys
sys.path.insert(0, "tools/memory-tree"); import corpus_ids as ci
w = ci.walk(".", ci.load_conf(".")); E = ci.grammar(".")
four = ("dFurnishedOrders", "dLinkedLibrary", "dRankedPlan", "dWellOiledMachine")
fs = [f for f in subprocess.run(["git", "ls-files", "memory/builds/*/prompts/2026-12-03-*.md"], capture_output=True, text=True).stdout.split() if f.split("/")[2] in four]
held = foreign = claimed = 0
for f in fs:
    slug, n0 = f.split("/")[2], foreign
    for row in ci.extract_ids(ci.read(f), E)["lines"]:
        m = row[2] and re.fullmatch(r"[A-Z]+-([A-Za-z]+)-\d+[a-z]*", row[2])
        if m and m.group(1) != slug:
            foreign += 1; claimed += slug in w["def_builds"].get(row[2], ())
    held += foreign > n0
print(f"files {held} foreign {foreign} claimed {claimed}")
EOF
```

At BASE it prints `files 21 foreign 318 claimed 318`.

P3, the switch probe. It walks the real tree twice, once with the registry's rows and once with the
`claims` key stripped from each row:

```python
import sys
sys.path.insert(0, "tools/memory-tree"); import corpus_ids as ci, record_kinds as rk
c = ci.load_conf("."); on = ci.walk(".", c)
real = rk.read_record_kinds
rk.read_record_kinds = lambda *a, **k: [{x: v for x, v in r.items() if x != "claims"} for r in real(*a, **k) or []]
off = ci.walk(".", c)
orph = lambda w: sorted(set(w["cites"]) - set(w["defs"]))
print("defs same", on["defs"] == off["defs"], "cites same", on["cites"] == off["cites"],
      "orphans same", orph(on) == orph(off), "def_builds moved", on["def_builds"] != off["def_builds"])
EOF
```

At BASE it prints `def_builds moved False`, because nothing reads the column yet.

### Alternatives rejected

- Exempt every anchor in a prompts record. This fails brief item 3: an id that a prompts record mints
  for its own folder would stop colliding with a second folder's mint.
- Spell `prompts/` as a path test in `walk`. This fails brief item 2, and it would hard-code a home
  the registry already declares.
- Read only the `### brief:*` blocks of a handoff as citations. The brief measured that this reaches
  212 of 318 anchors, because the 8 cross-check briefs carry their lists under `### Goal`.
- Change the brief renderers' emitted form. This is a non-goal, and the dispatched records would
  still red.
- A boolean column. `claims = "own-slug"` names its reading where the row is read, and `check_row`
  refuses any other spelling.

### Files touched (estimate)

- `tools/memory-tree/corpus_ids.py`
- `tools/memory-tree/record_kinds.py`
- `tools/memory-tree/record-kinds.toml`
- `tools/memory-tree/HYGIENE.template.md`
- `memory/HYGIENE.md`
- `memory/builds/dUnclaimedCitation/build/2026-12-03-build-TOOL-dUnclaimedCitation-1-1-acceptance-ledger.md`,
  the unit's acceptance ledger: a log record whose `**Evidences:** TOOL-dUnclaimedCitation-1` block
  answers AC1 to AC8 of this spec
- `memory/map/generated/symbols.json`, regenerated by the codebase map's generator run with its write
  flag, python tools/codebase-map/gen_map.py --write, and staged in the unit's commit. The generator
  is run, not written, so it is left unquoted here.

## 5. Production-readiness checklist

- security — N/A: no write path, no input from outside the repository, no new surface. The rule is
  deny by default: an absent, unknown or unreadable declaration leaves every anchor claiming, which
  is the strict verdict, and `check_row` refuses any value but `own-slug`.
- perf / scale — One TOML read per `walk`, one glob test per build-folder file, and one id parse per
  anchor under an own-slug home: 1,125 anchors at BASE. That is negligible beside the measured walk
  of 4 to 17 seconds, PINNED 2026-12-03. No new subprocess.
- error / empty / loading states — An absent registry or one with no `log` row reads as today. A
  registry that does not parse reads as today and prints one note through the `HYGIENE` channel. The
  `record-kinds` leg already reds that registry. An id with no slug claims.
- observability — The unreadable-registry note is the one new line. It prints only where the rule
  could not be read, as the D12-g unarmed-asks note does. Collisions still print as `check 13` lines,
  and probe P2 counts the population.
- risks — A prompts record that mints an id under another build's slug would read as a citation.
  This was measured at 0: all 18 prompts-only foreign ids have their own build folders. A tree whose
  `MEMORY_ROOT` is not `memory` matches no registry home, as
  `tools/memory-tree/record_kinds.py#check_homeless_records` reads homes today, so the rule is inert
  there and check 13 reads as before.
- testing — The seven corpus-ids fixture arms and the record-kinds plant of §4, declared under §7,
  plus probes P1, P2 and P3 against BASE and the build head.
- migration — N/A: the column is optional and absent reads as today. The registry is a kit file that
  `govkit update` replaces, so an adopter takes the line on update. Reverting is deleting the line.
- user docs — Check 13's entry at `tools/memory-tree/HYGIENE.template.md@f3e3ff6b:379` gains one
  paragraph beside the `ASK_CUTOFF` paragraph, and `memory/HYGIENE.md` is re-rendered to match. No
  page under `help/` documents check 13 or the registry's columns: `grep -rn "check 13" help/` finds
  none, and `help/tags.md` names registry rows only as tags.

## 6. Acceptance criteria

- **AC1** — When probe P1 of §4 runs against `tools/memory-tree/corpus_ids.py`, its `rule` line
  reads `foreign False`. At BASE `d44a3aa46` the same line reads `foreign True`.
  Red when: `walk` credits a foreign-slug anchor in a prompts record to that record's folder.
- **AC2** — When probe P1 runs, its `rule` line reads `genuine True` and `slugless True`, both at
  BASE and at the build head.
  Red when: the rule drops every anchor in an own-slug home rather than the foreign-slug ones, or
  reads an id without a slug segment as foreign.
- **AC3** — When probe P2 runs over the real tree, it prints `files 21 foreign 318 claimed 0`. At
  BASE it printed `claimed 318`, and the `files 21 foreign 318` half shows the population is not
  empty. It reads `walk`'s `def_builds` from `tools/memory-tree/corpus_ids.py`.
  Red when: any of the 318 foreign anchors still adds its folder to `def_builds`.
  figure: 21, 318 and 318 are PINNED, measured 2026-12-03 at `ed6cf0677`.
- **AC4** — When `python tools/memory-tree/corpus_ids.py --check | grep -c 'is claimed by'`
  runs over the real tree, it prints 0. At BASE it printed 78.
  Red when: a collision caused by the 21 re-ground files survives.
  figure: 78 is PINNED, measured 2026-12-03 at `ed6cf0677`.
- **AC5** — When probe P3 runs, it prints `defs same True cites same True orphans same True
  def_builds moved True`, and every line of probe P1 reads `orphan False`. P3 swaps the rows that
  `record_kinds.read_record_kinds` returns.
  Red when: the rule runs before `defs.setdefault`, or reaches `cites`, so an id defined only by a
  prompts anchor becomes a check 14 orphan.
- **AC6** — When probe P1 runs, its `no-column`, `no-registry` and `unreadable` lines read
  `foreign True`. Only the `unreadable` line reads `note True`. P1 builds the registry at the path
  `record_kinds.derive_kit_rel()` names.
  Red when: an absent declaration reads as `own-slug`, or a registry that does not parse raises or
  changes the verdict silently.
- **AC7** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import record_kinds
  as rk; print([r for v in ('all', 'own-slug') for r in rk.check_row({'name': 'log', 'claims': v}, 1,
  set(), '.', '') if 'claims' in r]); print(rk.read_own_slug_homes(rk.read_record_kinds('.')))"`
  runs, the first list holds one red, which names `'all'` and no other value. The second list is
  `['memory/builds/*/prompts/*.md']`.
  Red when: `claims` is not in `LATER_COLUMNS`, so `own-slug` reds as no column, or a stray value
  passes, or the `log` row lacks the line.
- **AC8** — When `grep -c "own-slug" tools/memory-tree/HYGIENE.template.md memory/HYGIENE.md` runs,
  each file counts at least 1, inside check 13's entry.
  Red when: the dogfood copy differs from the template, or check 13's entry is silent on the rule.

## 7. Gates

`memory hygiene` · `corpus-ids selftest` · `code record` · `brief-recorded` · `record-kinds` · `policy fixtures` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

The memory-hygiene self-test, which runs `record_kinds.py --selftest`, runs only on the owner's
`slow suites:` opt-in. Without that opt-in, the plant's red is observed directly by AC7's probe.

New arm: tools/memory-tree/corpus_ids.py · covers AC1 · the foreign arm over the fixture of §4, red at BASE where every anchor claims · none
New arm: tools/memory-tree/corpus_ids.py · covers AC2 · the genuine and slugless arms, staged red by a rule that drops every anchor in an own-slug home · none
New arm: tools/memory-tree/corpus_ids.py · covers AC5 · the defined arm, staged red by moving the rule above `defs.setdefault` · none
New arm: tools/memory-tree/corpus_ids.py · covers AC6 · the no-column, no-registry and unreadable arms, staged red by reading an absent `claims` as `own-slug` · none
New arm: tools/memory-tree/record_kinds.py · covers AC7 · the plant `claims-unknown`, red at BASE where `claims` is no column · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-03 · initial draft.
- rev-2 · 2026-12-03 · §4 Files touched · folded revision brief
  `2026-12-03-prompt-TOOL-dUnclaimedCitation-1-revision-brief`, the first build pass's divergence on
  two paths the commit hooks require. Files touched gains the unit's acceptance ledger and
  `memory/map/generated/symbols.json`. Both trip only `recall floor` and `recall floor arms`, which
  §7 already names, so the leg line is unchanged. No scope, design, AC or gate line moves.
- rev-3 · 2026-12-03 · §4 · §5 · AC4 · folded pass-leg fix brief
  `2026-12-03-prompt-TOOL-dUnclaimedCitation-1-passleg-fix-brief`, a record correction of this
  CLOSED spec under the owner's override `2026-12-03-build-TOOL-dUnclaimedCitation-1-override-1`.
  Four measured facts carry PINNED on their own lines: the 21 files and the probe and walk timings.
  AC4's command counts `is claimed by` lines rather than the check's literal prefix, which the
  positional leg read as a citation of the check. AC4's red-when and pinned figure are unchanged.
  No scope, design, other AC or gate line moves.

## 10. Reuse audit

`tools/codebase-map/reuse_lookup.py` with "check 13 build folder claim anchor citation record kind
home glob prompts slug" ranked `read_record_kinds`, `RecordKindsError`, `anchor_at`,
`derive_slug_grammar` and `checks`. The seams this unit extends are the D12-g ask-cutoff carve-out in
`tools/memory-tree/corpus_ids.py#walk`, whose `claims` flag gates `def_builds` alone, and the `log`
row of `tools/memory-tree/record-kinds.toml`, read through
`tools/memory-tree/record_kinds.py#read_record_kinds`. Three existing readers are reused unchanged:
`tools/memory-tree/record_kinds.py#check_glob_path` matches the home,
`tools/memory-tree/id_grammar.py#parse_id_parts` yields the slug, and
`tools/memory-tree/corpus_ids.py#_scratch` builds the fixture. `tools/memory-recall/query.py`
returned the ask PLAY-dClosedLoop-1004 and the D12-g design in TOOL-dDerivedDocket-8 §4, whose
"touches `def_builds` and nothing else" shape this rule copies. The recall and the code disagreed
nowhere.

Recall terms used: `python tools/memory-recall/query.py --terms "check 13" def_builds "build folders"
claimed anchor prompts citation "record kind" "own slug" "ask cutoff" collision foreign`
