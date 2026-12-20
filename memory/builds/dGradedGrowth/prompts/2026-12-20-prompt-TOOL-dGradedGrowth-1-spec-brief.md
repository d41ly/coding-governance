# Spec brief — dGradedGrowth: the shared design every unit's spec is written against

**Serves:** research TOOL-dGradedGrowth-1 TOOL-dGradedGrowth-2 TOOL-dGradedGrowth-3 TOOL-dGradedGrowth-4 TOOL-dGradedGrowth-5
**Caused-by:** TOOL-dGradedGrowth-1

The build's brief is `2026-12-20-prompt-TOOL-dGradedGrowth-1-brief.md` beside this file: its Items,
Acceptance, Gates and Non-goals bind every unit. The findings themselves are in the review report at
commit `31e9098a4d`, reachable in this clone:
`git show 31e9098a4d:memory/builds/dFreeFlow/reviews/2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md`.
Read the sections your unit names there WHOLE, the skeptic's fix verdict in the report's appendix
included. This record carries what orientation found at BASE `4ee3c011`. Every claim here is
background to re-verify against the code before a spec cites it.

## The units, in order

| order | unit | findings | writes |
|---|---|---|---|
| 1 | `TOOL-dGradedGrowth-1` | H1 L1 M4 M5 | `tools/roles/check_roles.py`, `tools/roles/adopt-roles.test.sh` arm 55, `tools/roles/README.md`, `help/size-caps.md`, one `memory/gotchas/` class with its map claim |
| 1 | `TOOL-dGradedGrowth-3` | M3 L2 M7 | `tools/playbook/gov_tag.py`, `tools/playbook/positional.py`, `tools/playbook/tag_index.py` only if its arm needs it, `tools/playbook/README.md`, `help/tags.md`, one `memory/gotchas/` class with its map claim |
| 1 | `TOOL-dGradedGrowth-4` | L3 | `tools/gate-lint/sh_hygiene.py`, its README and `help/` page, `memory/project/spawn-idiom-sites.txt`, the correction of dFreeFlow's widen record 8 |
| 2 | `TOOL-dGradedGrowth-2` | M1 M2 M6 | `tools/roles/roles_lib.py`, `tools/roles/check_roles.py` R17, `tools/roles/handoff.py` `render_policy_blocks`, `tools/roles/adopt-roles.test.sh` arm 54, `tools/roles/README.md`, `help/roles.md` |
| 3 | `TOOL-dGradedGrowth-5` | M8 | one record under this build's `build/` holding the observations, and this build's `BACKLOG.md` for the ask |

Units 1, 3 and 4 have disjoint write sets. Units 1 and 2 share the checker, its suite and its README,
so they sequence. Unit 5 runs last, because it observes arms 54 and 55 in the suite units 1 and 2 edit.
If units 1 and 3 both add a `memory/gotchas/` class they share `memory/gotchas/INDEX.md` and a map
dossier; they are dispatched one after the other in that case.

No unit writes `.githooks/`, `tools/drift-audit/`, `tools/govkit/`, `tools/lexicon/`,
`tools/memory-tree/`, `tools/workflows/`, `tools/gate-legs.json`, `tools/gate-lint/kit.toml`,
`tools/playbook/edges.toml` or `tools/unattended/`: dEarlyVerdict is landing the first nine. A need
there is an ask in this build's `BACKLOG.md`, which the spec's §4 states in one sentence and the main
loop files.

## Unit 1 — the growth rule

**The flaw.** `check_roles.py` `measure_source_bytes` (near line 285) returns zero bytes for any failed
`git show`, drops every line opening `budget:` from the whole file, and R5's warn branch (near line
1020) reads a difference as growth the repository made. On an adopter's install branch the compare base
holds no roles kit, and on an update branch the longer body is gov's, so both red.

**The seam.** The install receipt `.governance/install.json`. Gov's own reads `"mode": "source"`, the
test `tools/policy/policy.py` near line 1415 already makes, and its rows carry no `sha256`. An
adopter's `files` rows carry `sha256` beside `path`, written by `tools/govkit/govkit.py`
`write_install_receipt`. `roles_lib.resolve_kit_dir` reads the same file.

**What the spec decides, each from evidence:**
- The ownership rule, both fixes the skeptic judged sound taken together: growth is graded where the
  receipt reads `source`, or where the role's bytes differ from the ones its receipt row records. What
  an install with no readable receipt does is the one open question; the direction that cannot red an
  adopter wrongly is `growth not graded` with its reason, and then arm 55's fixture needs a receipt.
  Say which line-ending form the recorded `sha256` is over, read from the writer.
- "Absent at the base" apart from every other read failure: a role file new in a repository whose base
  already holds the roles kit stays graded, from zero; a base that holds no roles kit is not graded;
  any other git failure is not graded and says why.
- Only the front matter's `budget:` key is dropped, on both sides.
- Every `growth not graded` reason is one closed set, and each has an arm.

**The arms**, all in arm 55, each a row with a staged break that reds it: the install branch, the kit
update, the budget line whose edit lengthens the file (`budget: 0000000100`), the CRLF working copy, the
source outside the root, the removed remote, and the long body line opening `budget:`. The first two and
the last are red on main's code as it stands; the others are red only with the named line removed. Keep
the row order the report's M5 gives, so a removed remote does not blind a later row. Arm 55 grows a
shell file: `memory/project/shell-role.txt` and `spawn-idiom-sites.txt` grade it, so write the rows with
no new fork idiom and say what growth the shell-role row needs. `FLOOR_ASSERTIONS` moves by the rows
added.

## Unit 2 — the citation test

**The flaw.** R17 (`check_roles.py` near line 1068) pairs backticks by a one-line regex over
`lib.render_role`'s output, which includes the repository's overlay units between the `gov:repo` marks.
`handoff.py` `render_policy_blocks` (near line 803) tests for the backticked key as a substring. Two
answers to one question, and the checker's blames vendored files for an adopter's text.

**What the spec decides:**
- One `roles_lib` function both callers use, over the catalogue keys or the handed tuple, returning
  which keys a text cites. The render's substring test is the one the skeptic judged sound.
- How the checker separates gov's text from an overlay unit's, so it can name the unit's tag: from the
  overlay units `render_role` itself joins rather than by parsing marks back out, if the library
  already holds them apart.
- An overlay citation of a key no route hands is one `roles: note:` line naming the unit's tag, never a
  defect, and it counts for neither the harness half nor the tuple's uncited half.
- R17's unknown-key and unarmed outcomes armed, and the wrapped-span and overlay cases, all in arm 54.

## Unit 3 — the positional readers

**The flaws.** `gov_tag.py` `read_positional` (near line 402) parses `git grep -n` output with
`str.splitlines()` and calls `int()` on each record. `positional.py` `check_positional` (near line 631)
prints `gone from the tree` for a listed row whose one occurrence is now a handed copy, which `handed`,
already in scope, holds. `tag_index.load_roles_lib`'s `except LookupError` has no arm.

**The seams.** `positional.read_git_grep(root, pattern, memory_root, paths, flags, numbered)` is
NUL-separated and newline-split already; check its pathspec exclusions match the reader it replaces,
because `read_positional` excludes nothing today. The selftest's `SELFTEST_ROWS` and the
`positional-handed` plant hold the arms.

**What the spec decides:** whether the now-a-handed-copy line is a note or a red with a true message;
the report's preference is a note, since nothing is wrong in the adopter's tree. Sweep
`tools/playbook/` for other `splitlines()` over line-addressed tool output and name what it found.

## Unit 4 — the fork scanner

**The flaw.** `sh_hygiene.py` `scan_spawn_file` (near line 1092) counts each `$(` its regex finds on a
code half, quoting unread, so a `$(name …)` inside a single-quoted sed pattern is a site once a sourced
library defines `name`. `build_blanked(code, keep_substitutions=True)` beside it already tracks quotes
and keeps offsets.

**What the spec decides:** how nested and multi-line quoting behave (the blanker tracks one line); the
effect on the BANNED classes as well as the registry ones; which other scans in the file share the
regex and the flaw. **Measure first:** run the scanner over the tree before and after a scratch change
and put the per-row movement in the spec. Every registry row whose count falls is lowered, and
`check-unattended.test.sh`'s `pure-fn-subst` row is expected to reach 1. Do not edit that suite.

**The widen record.** dFreeFlow's `build/2026-12-14-build-TOOL-dFreeFlow-14-widen-8.md` gives a false
reason for one of its three rows. Decide from precedent whether a landed build's record is corrected in
place or by a new record that names it, and follow the memory tree's own rule for it.

## Unit 5 — the owed observations

The three ledgers (`memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-13-1-acceptance-ledger.md`,
`-14-`, `-15-`) name what was owed. This unit writes no product code: Tier 1, `records-only` on its
status line. It observes, each by its staged break in a scratch copy, outside the repository's tree:
arms 53 and 54 of `adopt-roles.test.sh` with the break the arm's comment names; arm 55's growth rule;
the `positional-handed` rows; each other `New arm:` line of dFreeFlow's specs 13, 14 and 15; and the two
`--check` commands of AC4. It records each with what it printed, in HYGIENE's seen-red grammar where a
line of it fits. `tools/unattended/` suites are slow and not granted to this run, so an arm living there
is observed by its own slice against its staged break, as the memory of the pass says. The three suite
floors "counted by reading", 4386, 1152 and 1141, need a whole suite run each: the roles suite is granted
at VERIFYING, and any floor whose suite is not granted goes into ONE ask that names it. The ask also
carries any observation that could not be made. The close gate the report proposes, refusing a unit
whose ledger still says `owed at the close`, belongs to `tools/unattended/`: an ask, not a unit.

## Shared rules

- Every spec but unit 5's is Tier-2 (a shipped kit edit) with `order` as the table above gives it.
- A finding that no longer holds at BASE is dropped in the spec's §2 with the evidence, never silently.
- Each spec names its own `New arm:` lines with the staged break that reds each, and says which are red
  on main's code as it stands. No criterion's command is a gate leg, a suite or the bar.
- A message an adopter can read names no vendored file as the thing to edit.
- Each spec's reuse audit names the seam and the recall terms used:
  `growth rule role-body budgets.enforce compare base install receipt adopter kit-owned HANDED_POLICY_KEYS positional handed spawn idiom`.
- `help/` and the kit README for each changed surface are part of the unit that changes it.
- Every figure a spec states carries PINNED, DERIVED or an id on its own line, red-when lines included.
  Each writer runs `python tools/playbook/writing_practice.py check pinned-facts`,
  `python tools/playbook/positional.py check` and `python tools/check-spec-tokens.py --spec <its spec>`
  before returning, and cites code as `path` with a symbol, never `path:line`.
