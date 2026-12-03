# TOOL-aMendedHold-28 — the build harness suite's layouts carry the slug grammar their render asks for, and its schema arm counts four pins

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 27

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-19 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `unattended-build self-test` fails 72 of its 1607 arms on two stale expectations of its own
suite. Seventy-one arms build an install layout that holds a checklist stub and none of the
memory-tree files the renderer now asks for the slug class, and one arm counts three schema pins
where the harness holds four. The suite plants the files and counts the four, so each arm grades
what it was written to grade.

## 2. Scope (IN)

- **S1** — `tools/workflows/unattended-build.test.sh` gains one function, `seed_slug_grammar`, which
  copies the four memory-tree files the slug-class export needs into the directory it is given.
  Observed by AC1.
- **S2** — The suite's `build_layout` calls `seed_slug_grammar` on the directory of every checklist
  stub it writes, before its commit, and the space-override arm calls it on its `vendor/m t`
  directory before its `git add`. Observed by AC2.
- **S3** — The verbatim negative control fills `{{SLUG_CLASS}}` with the legacy slug shape beside
  the four tokens it fills already, so its harness parses. Observed by AC3.
- **S4** — The disposal schema arm passes when `promoted`, `folded`, `refuted` and `routed` each
  carry `minimum: 0` and the harness holds four such pins. Observed by AC4.
- **S5** — The leg exits 0 alone, with an arm count not under 1607. Observed by AC5.

## 3. Non-goals (OUT)

- No edit to `tools/workflows/check-protocol-parity.test.sh`, the renderer. Its refusal of a layout
  whose memory-tree kit prints no slug class is the product working, and it is the grader that
  reads red.
- No edit to `tools/workflows/unattended-build.template.js` or its render. The fourth count and
  the `{{SLUG_CLASS}}` token are landed, deliberate changes.
- No arm is deleted, skipped or reworded to expect the slug-class refusal. Every arm keeps the
  message and the exit it owes today.
- The renderer takes the hygiene script's standard output as the slug class without reading its
  exit, so a refusal line that script prints there would be spliced into a pattern. Section 4 names
  it. It is not this leg's reading and this unit does not change it.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The leg was read alone on 2026-12-03 under the owner's slow-suite opt-in: exit 1 in 186.8 s,
`--- 1607 arms, exit 1`, 72 lines opening `FAIL`. The count is PINNED from that run's log. The
failing arms fall into three groups.

| Arms | Count | Cause |
|---|---|---|
| every `PV-`, `DGR`, `FH50`, `GH28` and `RA` arm that renders or checks a layout | 70 | the layout cannot render |
| `PV-AC6 the verbatim spelling` | 1 | the control's hand render leaves one token |
| `D DISPOSAL_SCHEMA does not pin minimum 0 on all three counts` | 1 | the harness holds four pins |

**The layouts.** `build_layout` writes a one-line stub at the checklist path it is given
(`tools/workflows/unattended-build.test.sh@b6736eef33b7:2516`) and copies nothing else of the
memory-tree kit. The renderer finds the kit by its tracked `gotchas.py`, then asks the
`check-memory-hygiene.sh` beside it for `--print-slug-class`, and exits 2 when the answer is empty
(`tools/workflows/check-protocol-parity.test.sh@bf136665bca2:626`). A layout with the stub and no
hygiene script therefore refuses every render and every check, printing `printed no slug class, so
{{SLUG_CLASS}} cannot be rendered`. The leg's log carries that line as the last line of the
no-python arm. Layouts built with no checklist path take the renderer's legacy branch and pass
today.

The slug-class step arrived with commit 202a354a4, TOOL-dTotalRecall-5 S5. That commit declared
the dependency in `tools/workflows/kit.toml` as a `requires_if` row on the memory-tree kit and did
not give the suite's layouts the kit.

A probe on 2026-12-03 built the flat layout by hand in a fixture repository, as `build_layout`
does, and ran the layout's own renderer. PINNED, measured on node `a`.

| Layout holds beside the stub | Render exit | Last line |
|---|---|---|
| nothing | 2 | `printed no slug class` |
| `check-memory-hygiene.sh`, `id_grammar.py` | 2 | the same; `id_grammar.py` cannot import `tree_lib` |
| those and `tree_lib.py` | 2 | the same; `tree_lib.py` cannot import `backlog` |
| those and `backlog.py` | 0 | five `rendered` lines |

With the four files the layout's check mode then exits 0, names `MEMORY_TREE_DIR 'scripts'` and
prints `by-design parity: SKIP`, which are the lines the flat arms owe. The rendered harness holds
the class inside `UNIT_ID`.

The same probe read the space-override arm. With a stub alone under `vendor/m t` the renderer
stops at the slug-class refusal. With the four files beside the stub it reaches the charset
refusal and prints `holds a character outside`, which is the line the arm owes.

**The verbatim control.** The arm renders the template by `sed` over four tokens
(`tools/workflows/unattended-build.test.sh@b6736eef33b7:2837`). The template has carried a fifth,
`{{SLUG_CLASS}}`, inside `UNIT_ID` since the same commit
(`tools/workflows/unattended-build.template.js@612a31216a03:1756`). The surviving token makes the
pattern match no id, so the harness throws on its fixture subject `A-tBFix-1` and the arm grades a
throw. The suite's own comment on that `sed` says a surviving token must be filled so the harness
parses.

**The schema arm.** The arm counts lines of the rendered harness that read `type: 'integer',
minimum: 0` and owes exactly 3 (`tools/workflows/unattended-build.test.sh@b6736eef33b7:1781`).
`DISPOSAL_SCHEMA` pins four counts: `promoted`, `folded`, `refuted` and `routed`
(`tools/workflows/unattended-build.template.js@612a31216a03:1009`). The fourth arrived with commit
ffbe05eb4, TOOL-dDeclaredLoop-20. `grep -c` over `tools/workflows/unattended-build.js` prints 4.

### Product or suite

All three defects are in the suite. Each follows a landed product change that the suite's fixture
or expectation did not follow: a renderer that reads the slug class from the memory-tree kit, a
template token, and a fourth pinned count. The product refuses a layout that has a checklist and
no grammar, which is the contract `kit.toml` states.

The leg has two causes, the slug class and the fourth count. They share this unit because the
roster's mechanism names both, both sit in one suite file, and the leg reads green only with both.

### The fix

`seed_slug_grammar <dir>` copies `check-memory-hygiene.sh`, `id_grammar.py`, `tree_lib.py` and
`backlog.py` from `$ROOT/$MT_KIT_DIR` into `<dir>`. The suite resolves `MT_KIT_DIR` already and
copies two files of that kit by the same path for its by-design layout. The four names are the
closure the probe measured: PINNED 2026-12-03, and a fifth import in that closure reds AC1.

`build_layout` calls it inside its checklist branch, on the stub's directory, so the files are in
the layout's first commit. The space-override arm calls it on `vendor/m t` after it writes that
stub. A layout built with no checklist path gets nothing and keeps the legacy branch.

The verbatim `sed` gains one expression that replaces `{{SLUG_CLASS}}` with `[a-z][A-Za-z]{2,}`,
the legacy shape the renderer carries inline, which admits the fixture slug `tBFix`.

The schema arm reads the rendered harness for each of the four names followed by `{ type:
'integer', minimum: 0 }` and for a total of 4. Its `ok` and `FAIL` texts name four counts. The arm
then checks more than it did: a pin that moved to another key no longer satisfies it.

No help page moves. No page under `help/` names this suite's layouts.

### What the probe did not reach

The probe read the flat layout, its check mode and the space override. The other failing groups
build their layouts through the same `build_layout` and are expected to follow, UNVERIFIED until
the main loop runs the leg. One arm is named apart: `RA7-4`, the parity script on a host with no
python, owes the resolver's reason as its last line. By reading, the hygiene script's own refusal
goes to standard output, the renderer keeps it as the class, and the run then stops at its
resolver line, which is the line owed. That path is UNVERIFIED, and it rests on the weakness
section 3 names.

A builder who finds an arm still red on a cause apart from these three returns it with its line.
The arm is not loosened.

### Alternatives rejected

- Letting the renderer fall back to the legacy shape when the kit beside the checklist answers
  nothing. That edits the grader so its own red goes away, and it reverses a refusal
  TOOL-dTotalRecall-5 wrote on purpose.
- A stub `check-memory-hygiene.sh` that prints a typed class. The layouts are real repositories
  built from the kits' own files, and a typed class agrees with whatever the arm expects.
- Copying the whole memory-tree kit. The four files are the export's closure, and the layouts'
  path arms count every tracked file.
- Moving the schema arm's literal from 3 to 4 and nothing else. It passes, and it still cannot
  tell which keys hold the pins.

### Files touched (estimate)

- `tools/workflows/unattended-build.test.sh`

## 5. Acceptance criteria

- **AC1** — When a probe script cuts `seed_slug_grammar` alone out of the suite file section 4
  names, calls it on an empty directory of a fixture repository, and runs
  `python id_grammar.py --print slug-class <the fixture root>` with that directory as the working
  directory, the command exits 0 and prints one non-empty line, and the directory holds
  `check-memory-hygiene.sh`.
  Red when: the function copies fewer than the four files, where the command exits 1 on a
  `ModuleNotFoundError`, the reading the probe took with two and with three.
  - `fixture:` a fixture repository under `%TEMP%` with a short name; the tree holds none.
- **AC2** — When `grep -c 'seed_slug_grammar "' tools/workflows/unattended-build.test.sh` runs, it
  prints 2, and one of the two lines sits inside `build_layout` above its `git commit`.
  Red when: `build_layout` writes a checklist stub with no call beside it, the base reading, where
  the count is 0.
- **AC3** — When the verbatim control's `sed` expressions run over
  `tools/workflows/unattended-build.template.js` and the output is searched with
  `grep -c '{{[A-Z_]*}}'`, it prints 0.
  Red when: the expression for `{{SLUG_CLASS}}` is absent, where it prints 2, measured 2026-12-03.
  - `figure:` DERIVED from the template at observation time.
- **AC4** — When `grep -c "type: 'integer', minimum: 0" tools/workflows/unattended-build.js` runs it
  prints 4, and the suite's disposal schema arm names `routed` and compares against 4.
  Red when: the arm's literal is 3, the base reading, or the arm passes with `routed` unpinned.
  - `figure:` DERIVED from the rendered harness.
- **AC5** — When the leg `unattended-build self-test` runs alone at the fix commit, it exits 0 and
  its last line reads an arm count not under 1607.
  Red when: any line opens `FAIL`.
  - `permission:` the main loop runs the leg, under the owner's typed slow-suite opt-in; a role
    agent runs no suite.
  - `cost:` about 190 s (PINNED) alone, measured 2026-12-03.
  - `figure:` PINNED. 1607 is the base run's own count, read from its log on 2026-12-03.

## 6. Gates

The main loop observes the leg below alone at the close, by its argv in `tools/gate-legs.json`
with `{prefix}` as `tools`: exit 1 with 72 failing arms before the fix, exit 0 at the fix commit,
and both readings land under `build/`. The leg carries the slow-suite block, so it runs only on
the owner's typed opt-in. The unit adds and moves no arm: the 72 arms red at the base are the
regression arms.

The suite file also trips the guards of four more legs, which the close's bar runs and this unit
does not move. Two of them are red at the base on causes other units of this build own:
`tier2-review self-test` is TOOL-aMendedHold-15's and `review-join self-test` is
TOOL-aMendedHold-3's.

`unattended-build self-test` · `spawn-guard self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `review-join self-test`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the suite's own `build_layout`, which already copies each sibling kit's files into a
layout by the directory `resolve_kit_dir` printed, and `seed_unattended_kit`, the suite's existing
helper of the same kind and verb. `tools/codebase-map/reuse_lookup.py "a self-test fixture layout
copies a sibling kit's files so the renderer can ask it for the slug class"` ranked
`resolve_kit_dir` first, the resolver the suite's `MT_KIT_DIR` comes from. Recall returned the
TOOL-dTotalRecall-5 spec and its reader census, and TOOL-aMendedHold-13, a sibling fixture the
same grammar change left stale.

Recall terms used: SLUG_CLASS slug grammar fixture layout protocol-parity render print-slug-class
sabotage census plane orient preflight DISPOSAL_SCHEMA
