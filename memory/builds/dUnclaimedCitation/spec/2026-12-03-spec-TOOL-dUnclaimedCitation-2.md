# TOOL-dUnclaimedCitation-2 — the `claims` column is denied off the `log` row, every walk note is advisory, and the AC6 arms stand on breaks that reach them

**Status:** CLOSED · rev-2 · 2026-12-03 · node d · Tier-2 · base 0db9b58a · streams tooling

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-dUnclaimedCitation-2-1-acceptance-ledger.md](../build/2026-12-03-build-TOOL-dUnclaimedCitation-2-1-acceptance-ledger.md) | log | — |
| [2026-12-03-build-TOOL-dUnclaimedCitation-2-override-2.md](../build/2026-12-03-build-TOOL-dUnclaimedCitation-2-override-2.md) | override | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-2-1-prompt-writer.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-1-prompt-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-2-2-spec-writer.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-2-spec-writer.md) | log | — |
| [2026-12-03-prompt-TOOL-dUnclaimedCitation-2-brief.md](../prompts/2026-12-03-prompt-TOOL-dUnclaimedCitation-2-brief.md) | research | — |
| [2026-12-03-review-TOOL-dUnclaimedCitation-2-diff-review-round2.md](../reviews/2026-12-03-review-TOOL-dUnclaimedCitation-2-diff-review-round2.md) | diff-review | TOOL-dUnclaimedCitation-1 |

<!-- /gen:spec-records -->

## 1. Goal

Close the four items of the closing diff review of TOOL-dUnclaimedCitation-1, round 1
(`2026-12-03-review-TOOL-dUnclaimedCitation-1-diff-review-round1`), each with its left-shift gate.
After this unit a `claims` value on any row but `log` reds and is ignored by check 13, no walk note is
keyed as a check 13-16 offender, each AC6 arm of the corpus-ids self-test is declared on a break that
reaches its path, and the kit's two descriptions of the registry's columns name `claims` under a parity
arm. TOOL-dUnclaimedCitation-1's spec is CLOSED and stays frozen; this unit is its correction on top.

## 2. Scope (IN)

- **S1** — Review item 1. `record_kinds.py` gains `CLAIMS_KINDS = ("log",)`. `check_row` reds a
  `claims` column on any row whose name is outside it, with one line naming the row, and
  `read_own_slug_homes` returns no home of such a row, so check 13 keeps grading that kind even while
  the registry is red. The record-kinds self-test gains the plant `claims-on-spec`, seen red before the
  fix lands. Observed by AC1 and AC6.
- **S2** — Review item 2. §7 declares, for each of the five AC6 arms of the corpus-ids self-test, the
  staged break of §4 that reaches that arm's path in `read_claim_homes`. This unit's acceptance ledger
  files an arm's seen-red under the `corpus-ids selftest` leg only from a run of that suite under the
  break, naming the arm's label; a probe P1 reading is filed as a probe reading. No code changes for
  this item. Observed by AC2.
- **S3** — Review item 3. `corpus_ids.py --check` prints every note `walk` returns with the
  `advisory ` prefix, so `add_offender_keys 13-16` keys none of them, the unreadable-registry note and
  the unarmed-asks note included. The corpus-ids self-test gains one `--offenders` arm over an
  unreadable-registry fixture, and check 13's catalogue entry says both notes print as advisory lines.
  Observed by AC3, AC4 and AC6.
- **S4** — Review item 4. The kit README's admitted-columns paragraph and `record_kinds.py`'s module
  docstring each name `claims`, its one value `own-slug`, the `log` row it is admitted on and what an
  absent value means. A new `check_column_docs` reds any `LATER_COLUMNS` name either paragraph omits,
  and the record-kinds self-test gains its parity arm. Observed by AC5.

## 3. Non-goals (OUT)

- No edit of TOOL-dUnclaimedCitation-1's spec, its acceptance ledger, or any dispatched record.
- No change to the anchor grammar, to `defs`, to check 14 or to check 15.
- No `claims` value on any row but `log`, and no second member of `CLAIMS_KINDS`.
- No new records check for seen-red arm labels. Review item 2's class is already the gotcha
  `observed-by-claim-no-arm-discharges`.
- No change to the notes `check_read_path` returns for check 16. They are not walk notes, they print
  through the same channel and are keyed as today; this unit's class is the walk's notes alone.
- No change to the wording of either walk note, and no change to `walk`'s `notes` list or to
  `--report`. The prefix is added where `--check` prints, so every arm that reads `walk`'s notes keeps
  its expected text.
- No change to `add_offender_keys` or to any other part of `check-memory-hygiene.sh`.
- No edit of the registry's header comment in `tools/memory-tree/record-kinds.toml`. It describes the
  column's reading, not where it is admitted, and the parity arm grades the two descriptions the review
  named.

### Edges

none

## 4. Design

### Item 1: deny `claims` by default

Read at `tools/memory-tree/record_kinds.py@8dcb6bc1:467`: `check_row` grades only the value of
`claims` and never the row carrying it. Read at `tools/memory-tree/record_kinds.py@8dcb6bc1:415`:
`read_own_slug_homes` returns the homes of every row whose value is `OWN_SLUG`, whatever its name.

- `CLAIMS_KINDS = ("log",)` sits beside `OWN_SLUG`, its comment naming this unit and saying a kind
  joins it only where a foreign-slug anchor in its records is a citation.
- In `tools/memory-tree/record_kinds.py#check_row`, a row carrying `claims` whose name is not in
  `CLAIMS_KINDS` earns exactly one red and no value red:
  `row <name>: the column `claims` is admitted only on the CLAIMS_KINDS rows (log): a foreign-slug
  anchor is a citation only in a record of those kinds, so check 13 keeps grading every other kind`.
  A `CLAIMS_KINDS` row keeps today's value red for anything but `own-slug`.
- `tools/memory-tree/record_kinds.py#read_own_slug_homes` keeps a row only where its `name` is in
  `CLAIMS_KINDS` and its `claims` is `OWN_SLUG`. A misdeclared row therefore changes nothing in
  check 13 while the `record-kinds` leg reds it.
- The plant `claims-on-spec` joins `PLANTS` and the `want` table of
  `tools/memory-tree/record_kinds.py#run_selftest` as `("row spec", "`claims`", "admitted only")`. In
  `tools/memory-tree/record_kinds.py#build_fixture` it inserts `claims = "own-slug"` after
  `name = "spec"\n`, the way `claims-unknown` edits the `log` row. The plant lands before the
  `check_row` change, so the suite reds on it first: at BASE the fixture's `--check` exits 0.

Measured 2026-12-03 at `984cf8f9b`, whose code is BASE's: `check_row` on
`{'name': 'spec', 'claims': 'own-slug'}` returns no `claims` red, and `read_own_slug_homes` on that
row with home `memory/builds/*/spec/*.md` returns that glob. Both are PINNED.

### Item 2: the AC6 arms and the breaks that reach them

Read at `tools/memory-tree/corpus_ids.py@60e615d8:436` through line 441: an unparseable registry
returns `([], note)` and an absent or empty one returns `([], None)`, both before
`read_own_slug_homes` runs. The arms are at `tools/memory-tree/corpus_ids.py@60e615d8:1517` through
line 1526. Each break below is staged in a scratch worktree of the build head, the suite run, and the
break restored.

| Break | Arm | Its label at | Staged edit | Arm reads |
|---|---|---|---|---|
| B1 | no-column | line 1517 | `read_own_slug_homes` reads an absent `claims` as `OWN_SLUG` | no `ARCH-tOne-1` finding |
| B2 | no-registry | line 1520 | the no-row path of `read_claim_homes` returns the prompts home glob and no note | no `ARCH-tOne-1` finding |
| B3 | no-registry notes, "says nothing about the registry" | line 1522 | the no-row path returns no home and the registry note | a count of 1 instead of `NONE` |
| B4 | unreadable | line 1524 | the parse-error path returns the prompts home glob beside its note | no `ARCH-tOne-1` finding |
| B5 | unreadable notes, "says so once" | line 1526 | the parse-error path returns no home and no note | an empty count instead of 1 |

The prompts home glob is the `log` row's home, `memory/builds/*/prompts/*.md`, and the registry note is
the text `read_claim_homes` builds on its parse-error path. Each label line is in
`tools/memory-tree/corpus_ids.py@60e615d8`.

B1 to B4 were read by probe P1 of TOOL-dUnclaimedCitation-1 §4 at `ec543e4b9` and `70cd73525`, as that
unit's ledger records. Those are probe readings of the path; no `arm(...)` literal has yet been seen red.

### Item 3: every walk note prints as an advisory line

Read at `tools/memory-tree/check-memory-hygiene.sh@8d76a243:420` through line 426:
`add_offender_keys` drops only a line opening `HYGIENE advisory `. Read at
`tools/memory-tree/corpus_ids.py@60e615d8:2061`: `main` appends `w["notes"]` to the printed notes
unchanged. Two walk notes lack the prefix, the unarmed-asks note at
`tools/memory-tree/corpus_ids.py@60e615d8:640` and the registry note built at line 438.

- In `tools/memory-tree/corpus_ids.py#main`, the `--check` branch adds each walk note as
  `n if n.startswith("advisory ") else "advisory " + n`. The check 15 notes already carry the prefix
  and are not doubled. This is the class fix the review's skeptic named: a walk note added later is
  advisory without its author remembering.
- `tools/memory-tree/HYGIENE.template.md@006dca99:386` and line 394 each say the line is a
  `HYGIENE advisory` line: "one `HYGIENE advisory` line names the verdict" and "the last says so in one
  `HYGIENE advisory` line". `memory/HYGIENE.md` is re-rendered to match.
- The new arm goes after the AC6 arms of `tools/memory-tree/corpus_ids.py#cmd_selftest`, over its own
  fixture built by `_scratch`. That fixture holds the unreadable registry `[[record-kind`, tTwo's
  README and a brief citing `ARCH-tOne-1`, and a `memory/builds/tNew/BACKLOG.md` with one ask row. Its
  conf appends `BACKLOG_MODE="builds"` and a blank `ASK_CUTOFF`. The arm runs `corpus_ids.py --check`
  in the fixture, takes the `add_offender_keys` body from `HYGIENE` (the engine beside this module,
  from `add_offender_keys() {` to the next `}` in column 0), and runs it under `resolve_bash()` over
  that output as `add_offender_keys 13-16`. It wants `printed 2 keyed 0 keys 1`: both notes print,
  neither is a key, and the collision is the one key, so a filter that keyed nothing cannot pass.

### Item 4: the column descriptions and their parity arm

Read at `tools/memory-tree/record_kinds.py@8dcb6bc1:187`: `LATER_COLUMNS` holds `claims`. Read at
`tools/memory-tree/record_kinds.py@8dcb6bc1:22` and `tools/memory-tree/README.md@1da5c218:304`: both
admitted-columns sentences name `root`, `sections`, `cardinality` and `unarmed` only.

- The docstring sentence becomes "`root`, `sections`, `cardinality`, `unarmed` and `claims` are
  admitted for the units that add them", and gains one sentence: `claims`, on a `CLAIMS_KINDS` row
  alone, takes its one value `own-slug`, which check 13 reads, and an absent `claims` means every
  anchor claims.
- The README paragraph names `claims` beside `root`, `sections` and `cardinality` with the same three
  facts.
- `check_column_docs(doc: str, readme: str) -> list[str]` is new in `record_kinds.py`. Each text is split
  into blank-line paragraphs with whitespace squeezed, and the first paragraph holding `admitted for`
  is graded. It reds a text with no such paragraph, naming it, and each `LATER_COLUMNS` name not
  backticked in that paragraph, naming the name and the text. The texts are labelled
  `record_kinds.py docstring` and `README.md`.
- The parity arm in `run_selftest` calls it on `__doc__` and on `KIT / "README.md"` and wants no red.
  It calls it again with the backticks around `claims` removed from each text in turn, and wants one
  red naming `claims` and that text. The README ships with the kit under the `include = "**"` engine rule of
  `tools/memory-tree/kit.toml`, so the arm reads it in an install too.

Measured 2026-12-03 at `984cf8f9b`: exactly one paragraph of each text holds `admitted for`, and each
omits `claims` alone. Both are PINNED.

### Inventory

| Name | Kind | Home |
|---|---|---|
| `CLAIMS_KINDS` | constant | `tools/memory-tree/record_kinds.py`, ungraded: no naming cell declares a constant |
| `check_column_docs` | function | `tools/memory-tree/record_kinds.py`, cell `py.function`, which `lexicon.py --suggest` reads OK |
| `claims-on-spec` | plant | `PLANTS` of `record_kinds.py` |

### Probes

Each probe runs from the repository root with `python - <<'EOF'`, its body below. Probes P1, P2 and P3
are TOOL-dUnclaimedCitation-1's, at
`memory/builds/dUnclaimedCitation/spec/2026-12-03-spec-TOOL-dUnclaimedCitation-1.md@67d78dab:189` and
line 223.

P4, the offender probe. It needs about 4 seconds, PINNED 2026-12-03:

```python
import os, subprocess, sys, tempfile
sys.path.insert(0, "tools/memory-tree")
import corpus_ids as ci, record_kinds as rk
os.environ.update(GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@t.test", GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@t.test")
README = "---\nslug: {s}\nnode: a\nopened: 2026-08-01\nstreams: arch\nroster: ARCH\nids: ARCH-{s}-1\nstatus: OPEN\n---\n\n# {s}\n"
with tempfile.TemporaryDirectory() as t:
    ci._scratch(t, extra={
        rk.derive_kit_rel() + "/record-kinds.toml": "[[record-kind\n",
        "memory/builds/tTwo/README.md": README.format(s="tTwo"),
        "memory/builds/tTwo/prompts/2026-08-02-prompt-ARCH-tTwo-1-brief.md": "- `ARCH-tOne-1`: specs 2, 6\n",
        "memory/builds/tNew/BACKLOG.md": "# tNew\n\n## Asks\n\n- ARCH-tNew-1 · filed 2026-09-05 · an ask\n"})
    with open(os.path.join(t, ".memory-tree.conf"), "a", encoding="utf-8") as f:
        f.write('BACKLOG_MODE="builds"\nASK_CUTOFF=""\n')
    out = subprocess.run([sys.executable, os.path.abspath(ci.__file__), "--check"], cwd=t,
                         capture_output=True, text=True, encoding="utf-8")
    body = open(ci.HYGIENE, encoding="utf-8").read().split("\nadd_offender_keys() {\n", 1)[1].split("\n}\n", 1)[0]
    sh = ("add_offender_keys() {\n" + body + "\n}\nOFFENDER_KEYS=\n"
          "add_offender_keys 13-16 $'\\n'\"$1\"\nprintf '%s' \"$OFFENDER_KEYS\"\n")
    keys = subprocess.run([ci.resolve_bash(), "-c", sh, "probe", out.stdout.rstrip("\n")],
                          capture_output=True, text=True, encoding="utf-8").stdout.splitlines()
    notes = ("check 13 skipped", "check 13 reads every anchor")
    print("rc", out.returncode, "printed", sum(any(n in ln for n in notes) for ln in out.stdout.splitlines()),
          "keyed", sum(any(n in k for n in notes) for k in keys), "keys", len(keys))
EOF
```

At BASE it prints `rc 1 printed 2 keyed 2 keys 3`, PINNED 2026-12-03 at `984cf8f9b`.

P5, the parity probe. It applies the head's `check_column_docs` to the head's texts and to BASE's:

```python
import ast, subprocess, sys
sys.path.insert(0, "tools/memory-tree"); import record_kinds as rk
base = lambda p: subprocess.run(["git", "show", f"0db9b58a:{p}"], capture_output=True, text=True,
                                encoding="utf-8").stdout
print("head", rk.check_column_docs(rk.__doc__, (rk.KIT / "README.md").read_text(encoding="utf-8")))
print("base", rk.check_column_docs(ast.get_docstring(ast.parse(base("tools/memory-tree/record_kinds.py"))),
                                   base("tools/memory-tree/README.md")))
EOF
```

P6, the catalogue probe. It counts the advisory phrase in each copy of check 13's entry, whitespace
squeezed so a wrap does not hide it:

```python
for p in ("tools/memory-tree/HYGIENE.template.md", "memory/HYGIENE.md"):
    print(p, " ".join(open(p, encoding="utf-8").read().split()).count("`HYGIENE advisory` line"))
EOF
```

At BASE each file counts 0.

### Alternatives rejected

- Admit `claims` by home glob, every glob of the row under `memory/builds/*/prompts/`. That spells a
  path the registry already declares, and a second home on the `log` row would change what is admitted.
- Prefix each of the two notes where it is built. The skeptic judged that INSTANCE-ONLY: the next
  walk note would be keyed again.
- Exempt `corpus_ids: ` lines in `add_offender_keys`. That teaches the engine one producer's prefix,
  where `advisory ` is already the one contract every producer opts into.
- Generate both column descriptions from `LATER_COLUMNS`. Each sentence carries prose per column, so a
  generated list would still need the hand-written facts beside it; the parity arm grades the join.

### Files touched (estimate)

- `tools/memory-tree/record_kinds.py`
- `tools/memory-tree/corpus_ids.py`
- `tools/memory-tree/README.md`
- `tools/memory-tree/HYGIENE.template.md`
- `memory/HYGIENE.md`
- `memory/builds/dUnclaimedCitation/build/2026-12-03-build-TOOL-dUnclaimedCitation-2-1-acceptance-ledger.md`,
  the unit's acceptance ledger: a log record whose `**Evidences:** TOOL-dUnclaimedCitation-2` block
  answers AC1 to AC6 of this spec and carries the seen-red lines of §7
- `memory/map/generated/symbols.json`, regenerated by the codebase map's generator run with its write
  flag, python tools/codebase-map/gen_map.py --write, and staged in the unit's commit. The generator
  is run, not written, so it is left unquoted here.

## 5. Production-readiness checklist

- security — Deny by default is the point of S1: a `claims` column is admitted on the `CLAIMS_KINDS`
  rows alone, red elsewhere, and ignored by its one reader elsewhere. No write path, no input from
  outside the repository, no new surface.
- perf / scale — One name test per registry row in `check_row` and in `read_own_slug_homes`, and one
  string test per walk note under `--check`. The new corpus-ids arm adds one fixture and one `--check`
  subprocess, about 4 seconds by P4, PINNED 2026-12-03.
- error / empty / loading states — `check_column_docs` reds a text with no `admitted for` paragraph,
  so an empty population is a red and not a pass. An absent or unreadable registry reads as before.
- observability — Both walk notes still print, now as `HYGIENE advisory` lines. The new `check_row` red
  names the row.
- risks — A reader grepping `--check` output for `HYGIENE corpus_ids:` would miss the prefixed lines;
  a repo-wide grep at `984cf8f9b` finds no such reader. A future kind whose foreign anchors are
  citations needs a `CLAIMS_KINDS` edit, which is the deny-by-default cost.
- testing — The plant `claims-on-spec`, the parity arm, the `--offenders` arm, and the five AC6 arms
  on their declared breaks, all under §7, plus probes P1, P2, P4, P5 and P6.
- migration — N/A: no data or schema changes. The registry's one `claims` line already sits on the
  `log` row, and the kit files are replaced on update. Reverting is reverting the commit.
- user docs — Check 13's entry in `tools/memory-tree/HYGIENE.template.md` and the kit README change
  as §4 says. No page under `help/` names check 13, `LATER_COLUMNS`, `own-slug` or `--offenders`:
  a recursive grep of `help/` for those four found none on 2026-12-03.

## 6. Acceptance criteria

- **AC1** — When `python -c "import sys; sys.path.insert(0, 'tools/memory-tree'); import record_kinds as
  rk; print([r for n in ('spec', 'log') for r in rk.check_row({'name': n, 'claims': 'own-slug'}, 1, set(),
  '.', '') if 'claims' in r]); print(rk.read_own_slug_homes([{'name': 'spec', 'home':
  'memory/builds/*/spec/*.md', 'claims': 'own-slug'}])); print([r for row in rk.read_record_kinds('.')
  for r in rk.check_row(row, 1, set(), '.', '') if 'claims' in r])"` runs, the first list holds one red,
  opening `row spec:`, the second list is empty, and the third is empty. At BASE the three print `[]`,
  `['memory/builds/*/spec/*.md']` and `[]`.
  Red when: `check_row` admits `claims` on a row outside `CLAIMS_KINDS`, or reds it on `log`, or
  `read_own_slug_homes` returns a home of a row outside `CLAIMS_KINDS`.
  figure: the BASE lines are PINNED, measured 2026-12-03 at `984cf8f9b`.
- **AC2** — When probe P1 of TOOL-dUnclaimedCitation-1 §4 runs at the build head with each break of §4
  staged in turn, B1 makes its `no-column` line read `foreign False`, B2 its `no-registry` line
  `foreign False`, B3 its `no-registry` line `note True`, B4 its `unreadable` line `foreign False`, and
  B5 its `unreadable` line `note False`. Restored, every line reads as at the head.
  Red when: a declared break does not reach the path its arm guards, so the line it names keeps its
  head reading.
- **AC3** — When probe P4 of §4 runs, it prints `rc 1 printed 2 keyed 0 keys 1`. At BASE it printed
  `rc 1 printed 2 keyed 2 keys 3`.
  Red when: a walk note prints without the `advisory ` prefix, so `add_offender_keys 13-16` keys it, or
  the prefix is applied by dropping a note.
  figure: the BASE line is PINNED, measured 2026-12-03 at `984cf8f9b`.
- **AC4** — When probe P6 of §4 runs, each of `tools/memory-tree/HYGIENE.template.md` and
  `memory/HYGIENE.md` counts 2. At BASE each counted 0.
  Red when: check 13's entry still says a walk note prints as a plain line, or the dogfood copy differs.
- **AC5** — When probe P5 of §4 runs, its `head` line is `[]` and its `base` line holds two reds, each
  naming `claims`, one for `record_kinds.py docstring` and one for `README.md`.
  Red when: either description omits a `LATER_COLUMNS` name, or `check_column_docs` grades no
  paragraph and returns no red.
- **AC6** — When probe P2 of TOOL-dUnclaimedCitation-1 §4 runs over the real tree, it prints
  `files 21 foreign 318 claimed 0`, and `python tools/memory-tree/corpus_ids.py --check | grep -c 'is
  claimed by'` prints 0.
  Red when: S1's reader filter or S3's prefix changes which anchors claim, so a foreign anchor in the
  21 files, PINNED 2026-12-03 at `984cf8f9b`, is credited again or a collision returns.
  figure: 21, 318, 0 and 0 are PINNED, measured 2026-12-03 at `984cf8f9b`.

## 7. Gates

`memory hygiene` · `corpus-ids selftest` · `record-kinds` · `code record` · `brief-recorded` · `policy fixtures` · `kit/dogfood doc parity` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

The memory-hygiene self-test, which runs `record_kinds.py --selftest`, and the held kit self-tests run
only on the owner's `slow suites:` opt-in. Without it, AC1, AC2, AC3 and AC5 observe each change by
probe, and every arm below stays owed in the ledger until its suite runs.

The five AC6 arms of the corpus-ids self-test landed with TOOL-dUnclaimedCitation-1; their lines below
move each onto the break of §4 that reaches it. The ledger files a seen-red for one of them only from a
run of `corpus_ids.py --selftest` under that break, naming the arm's label.

New arm: tools/memory-tree/record_kinds.py · covers AC1 · the plant `claims-on-spec`, red at BASE where `check_row` admits `claims` on the `spec` row · none
New arm: tools/memory-tree/corpus_ids.py · covers AC2 · the no-column arm, staged red by break B1 · none
New arm: tools/memory-tree/corpus_ids.py · covers AC2 · the no-registry arm, staged red by break B2 · none
New arm: tools/memory-tree/corpus_ids.py · covers AC2 · the no-registry notes arm, staged red by break B3 · none
New arm: tools/memory-tree/corpus_ids.py · covers AC2 · the unreadable arm, staged red by break B4 · none
New arm: tools/memory-tree/corpus_ids.py · covers AC2 · the unreadable notes arm, staged red by break B5 · none
New arm: tools/memory-tree/corpus_ids.py · covers AC3 · the `--offenders` arm over the unreadable-registry fixture, red at BASE where both walk notes are keyed · none
New arm: tools/memory-tree/record_kinds.py · covers AC5 · the column parity arm, red at BASE where both descriptions omit `claims` · none

What these do not check. The `--offenders` arm runs `add_offender_keys` alone, never the whole engine,
so a change to how `check-memory-hygiene.sh` captures or routes the corpus-ids output is not seen. It
grades walk notes only; check 16's notes from `check_read_path` are keyed as before. The parity arm
reads one paragraph per text, the first holding `admitted for`, and checks a backticked name is present,
never that the sentence around it is true. The plant grades the `spec` row; every other non-`log` row
rests on the same `CLAIMS_KINDS` test, not on a plant of its own.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-03 · initial draft.
- rev-2 · 2026-12-03 · AC6 · a record correction of this CLOSED spec under the owner's override
  `2026-12-03-build-TOOL-dUnclaimedCitation-2-override-2`: the `21 files` fact in AC6's red-when is
  pinned on its own line. No scope, design, other AC or gate line moves.

## 10. Reuse audit

`tools/codebase-map/reuse_lookup.py` with "record kind registry column admitted claims row deny default
advisory note offender key parity docstring" ranked `read_record_kinds` and `RecordKindsError` as the
registry seams, among generic row and key helpers. The seams this unit extends are the `log` row of
`tools/memory-tree/record-kinds.toml`, read through
`tools/memory-tree/record_kinds.py#read_record_kinds` and its one `claims` reader
`tools/memory-tree/record_kinds.py#read_own_slug_homes`; the row grader
`tools/memory-tree/record_kinds.py#check_row` and the plant table of
`tools/memory-tree/record_kinds.py#run_selftest`; and the `advisory ` contract of
`tools/memory-tree/check-memory-hygiene.sh`, which the check 15 notes and the id-harvest line already
use. The D12-g ask-cutoff carve-out in `tools/memory-tree/corpus_ids.py#walk` is left as it is: its
unarmed-asks note gains the prefix where `--check` prints it. The fixture builder
`tools/memory-tree/corpus_ids.py#_scratch` and `tools/memory-tree/corpus_ids.py#resolve_bash` are
reused unchanged. No existing seam fits the docstring and README parity: a grep of the kit's Python for
`__doc__` finds only usage printing, so `check_column_docs` is new. `tools/memory-recall/query.py` with
the terms below printed no hit.

Recall terms used: `python tools/memory-recall/query.py "non-gating walk note keyed as offender advisory
prefix" --terms "advisory add_offender_keys offender walk note non-gating claims own-slug LATER_COLUMNS
check_row parity docstring"`
