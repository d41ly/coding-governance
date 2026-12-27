# PLAY-aFittedClock-2 — the charter names a kit file at the directory this install holds it in

**Status:** CLOSED · rev-1 · 2026-12-27 · node a · Tier-2 · base 444ea8d9 · streams playbook · order 2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-PLAY-aFittedClock-2-1-acceptance-ledger.md](../build/2026-12-27-build-PLAY-aFittedClock-2-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-PLAY-aFittedClock-2-red-fix-4.md](../build/2026-12-27-build-PLAY-aFittedClock-2-red-fix-4.md) | red-fix | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-fold.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold.md) | research | TOOL-aFittedClock-1 DEPL-aFittedClock-3 |
| [2026-12-27-prompt-PLAY-aFittedClock-2-1-prompt-writer.md](../prompts/2026-12-27-prompt-PLAY-aFittedClock-2-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-PLAY-aFittedClock-2-2-spec-writer.md](../prompts/2026-12-27-prompt-PLAY-aFittedClock-2-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-PLAY-aFittedClock-2-3-prompt-writer.md](../prompts/2026-12-27-prompt-PLAY-aFittedClock-2-3-prompt-writer.md) | log | — |
| [2026-12-27-prompt-PLAY-aFittedClock-2-4-builder.md](../prompts/2026-12-27-prompt-PLAY-aFittedClock-2-4-builder.md) | log | — |
| [2026-12-27-prompt-PLAY-aFittedClock-2-5-builder.md](../prompts/2026-12-27-prompt-PLAY-aFittedClock-2-5-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-aFittedClock-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md) | research | TOOL-aFittedClock-1 DEPL-aFittedClock-3 |
| [2026-12-27-review-DEPL-aFittedClock-3-diff-review-round1.md](../reviews/2026-12-27-review-DEPL-aFittedClock-3-diff-review-round1.md) | diff-review | TOOL-aFittedClock-1 DEPL-aFittedClock-3 |

<!-- /gen:spec-records -->

## 1. Goal

Gov spells a kit file in its drive rows and its charter template by gov's own directory name, and an
install may put that kit elsewhere. The harness kit is `workflows` in gov and `review-harness` in an
install, so an adopter's charter names scripts that are not there. This unit makes the render name the
directory that holds the kit in the install it renders.

## 2. Scope (IN)

- **S1** — A new function `resolve_kit_paths(text, engine_dir)` in `tools/playbook/render_playbook.py`
  rewrites the `<prefix>/<home>/` part of each kit path in a text, by the rules in §4. Observed by AC1.
- **S2** — `read_drive_rows` passes each string value of a drive row through `resolve_kit_paths`, so the
  render, `instruction_units.py drive` and a role's handoff hold one answer. Observed by AC2.
- **S3** — `render` passes the template text through `resolve_kit_paths` before any answer, rule or unit
  of the adopter joins it. An adopter's own words keep their bytes. Observed by AC3.
- **S4** — The rewritten text depends on where a kit's `kit.toml` is, never on whether the cited file
  exists yet. Observed by AC4.
- **S5** — Gov's own charter render does not move by a byte. Observed by AC5.
- **S6** — "The drive section" of `help/charter.md` says how a kit path is named in an install.
  Observed by AC6.

## 3. Non-goals (OUT)

- No rename of an install directory, and no change to a `[[drive]]` row or to
  `coding-governance-agents.template.md`.
- No change to `resolve_kit_dir`, whose inlined copies are held byte-identical by a gate.
- No rewrite of an answer, an adopter's rule or an instruction unit's text.
- No refusal and no note for a home that nothing resolves. It is left as written.
- No version bump. The lander mints it.

### Edges

- **hands-off** external — SDR's hand-written charter rule that maps the harness directory. Its owner can
  remove it once SDR has taken this change.
- **hands-off** external — the end-to-end run over a scratch SDR clone, which is the main loop's.

## 4. Design

### Evidence

Read at 444ea8d9.

| Fact | Where |
|---|---|
| The harness kit's drive rows spell `<prefix>/workflows/`. | `tools/workflows/kit.toml`, its `[[drive]]` rows |
| One template line spells the same home, inside the `kit:review-harness` fence. | `coding-governance-agents.template.md` |
| `resolve_kit_dir` returns the directory holding a home's anchor: from the install receipt, else by a probe beside the engine and beside its parent. A receipt row whose file is absent is skipped. | `tools/playbook/render_playbook.py#resolve_kit_dir` |
| `read_drive_rows` already finds each selected kit's `kit.toml` through it, and returns the row's text unchanged. | `tools/playbook/render_playbook.py#read_drive_rows` |
| `check_drive` renders its expected lines from `read_drive_rows`, and a handoff copies its role's lines out of the charter. | `tools/playbook/instruction_units.py#check_drive`, `tools/roles/roles_lib.py#extract_drive_lines` |
| A first `apply` writes the receipt before any kit's adopt step runs, so the first render can read it. | `tools/govkit/govkit.py#cmd_apply` |

### The rewrite

A kit path is the literal `<prefix>/`, one segment of letters, digits, `.`, `_` or `-`, and a `/`. That
segment is the home. A file directly under the tool root, such as `<prefix>/push-main.sh`, has no home
and does not match. Neither does a placeholder segment such as `<home>`.

For each match, `resolve_kit_dir(home, 'kit.toml', engine_dir)` answers a directory:

| Answer | The matched part becomes |
|---|---|
| a directory below the tool root | `<prefix>/`, the directory's path below the tool root, `/` |
| a directory elsewhere in the repository | the directory's path from the repository root, `/` |
| `LookupError` | itself, unchanged |

The tool root is the parent of `engine_dir`, as `resolve_kit_descriptor` already reads it. The repository
root is found as `resolve_kit_dir` finds it: the nearest directory at or above `engine_dir` holding
`.git`. Take `engine_dir` with `absolute()` and never `resolve()`, so both sides of each `relative_to`
share the spelling the resolver returns. Only the receipt can answer outside the tool root, and the
resolver holds that answer inside the repository, so neither `relative_to` can raise.

### The two calls

- `read_drive_rows` rewrites the row's own values where it builds each row, before it adds `kit` and
  `row`. A value that is no string passes as it is, since `check_drive` reports it.
- `render` rewrites `text` once, right after `TEMPLATE_MARKER_LINE_RE` is removed. The unselected
  kits' blocks are gone by then, and no placeholder is filled yet. The drive lines join later and
  already hold their answer, so no text is rewritten twice.

### Why the anchor is `kit.toml`

A first install may render the charter before the harness file itself is rendered. An anchor on the cited
file would leave gov's name in that charter, and the next check would report drift once the file exists.
Every directory kit ships its `kit.toml` as an engine file, so it lands before any render.

### What this does not check

- That the cited file exists in the directory. The rewrite corrects the directory only.
- An instruction unit's text. The playbook kit's units spell `<prefix>/playbook/` and
  `<prefix>/policy/`, and this unit leaves them as they are.
- A render run by gov's engine over another repository. The directories come from the engine's own
  install, as the kit descriptors already do, so that charter holds gov's names until the repository's
  own engine renders it. `govkit` always runs the installed engine.

### Inventory

One function, `resolve_kit_paths`. The cell `py.function` grades it, and
`python tools/lexicon/lexicon.py --suggest resolve_kit_paths --as py.function` accepts the name. One module constant, `KIT_PATH_RE`; the lexicon
declares no cell for a Python constant.

### Rollout

No switch. An adopter's next `govkit update` renders its charter again through the kit's
`[[regenerate]]` step. The builder runs `python tools/codebase-map/gen_map.py --write` and commits what
it rewrites with the code.

### Files touched (estimate)

- `tools/playbook/render_playbook.py`
- `help/charter.md`
- `memory/map/generated/symbols.json`

### Bug classes

- `fixture-passes-by-finding-nothing` — a fixture whose engine is outside a git repository never reads
  its receipt, so every home stays as written and an "unchanged" arm passes for the wrong reason.
- `two-answers-to-one-question` — a second rewrite in a caller of `read_drive_rows` would let the charter
  and its check disagree.

### Alternatives rejected

- **Change the drive rows and the template to `review-harness`.** Gov's own directory is `workflows`, so
  gov's charter would then be the wrong one.
- **Rewrite the finished charter.** It would also rewrite the adopter's own words.
- **Anchor on the cited file.** See "Why the anchor is `kit.toml`".

## 5. Production-readiness checklist

- security — No new input. The receipt is read through `resolve_kit_dir`, which skips a row that leaves
  the repository.
- perf / scale — One receipt read per kit path in the text, and a charter holds a few dozen at most.
- error / empty / loading states — No receipt, an unreadable one or an unknown home leaves the path as
  written, which is today's output.
- observability — None owed. `instruction_units.py drive --list` prints the resolved rows.
- risks — An adopter's charter changes at its next update. The same update renders it, so its check
  agrees.
- testing — AC1 to AC5 are direct probes, and one selftest arm holds AC1 to AC4 (§7).
- migration — N/A — no stored data changes, and the charter is a rendered file.
- user docs — `help/charter.md`, S6.

## 6. Acceptance criteria

The fixture for AC1 to AC4 is a scratch git repository with the engine directory inside it at
`tools/playbook`, and a `.governance/install.json` whose row has `source` `tools/workflows/kit.toml` and
`path` `tools/review-harness/kit.toml`, a file that exists. The tree holds no such fixture today.

- **AC1** — When a probe calls `resolve_kit_paths` over that fixture, `<prefix>/workflows/a.js` becomes
  `<prefix>/review-harness/a.js`. With the receipt row and the file moved to the directory other/deep, outside
  the tool root, it becomes other/deep/a.js. In both, `<prefix>/nokit/a.py`, `<prefix>/push-main.sh` and
  `<prefix>/<home>/a.js` come back unchanged.
  Red when: the receipt is not read, a directory outside the tool root keeps the token, or an unknown
  home is changed or raises.
- **AC2** — When `run_drive` of `tools/playbook/instruction_units.py` runs `--list` over a fixture install
  whose drive row cites a kit the receipt moved, the line names the receipt's directory. `--check` over a
  charter holding those lines returns 0, and over a charter holding gov's spelling it returns 1.
  Red when: the rewrite sits in the render alone, so the check still expects gov's spelling.
  fixture: `write_drive_tree` lays the install; its directory kit is `memory-tree`, so the receipt row
  moves that kit's `kit.toml`.
- **AC3** — When `render` runs over the fixture with a template line citing
  `<prefix>/workflows/tier2-review.js` and an answered placeholder whose value cites the same path, the
  template line names `review-harness` and the answer still says `workflows`.
  Red when: the template text is not rewritten, or the rewrite runs after the answers join.
- **AC4** — When the renders of AC3 are taken before and after the file tier2-review.js is
  written into the fixture's harness directory, the two texts are equal and both name `review-harness`.
  Red when: the lookup is anchored on the cited file.
- **AC5** — When a probe calls `render` over this repository with the changed
  `tools/playbook/render_playbook.py` and with the copy at 444ea8d9, at one commit, the two texts are
  equal, and `python tools/playbook/instruction_units.py drive --check` prints the same lines under both.
  Red when: a home in gov's own tree resolves to anything but its own directory, such as the absent
  `tools/review-harness` that gov's receipt names.
  figure: the compare is DERIVED at observation. Neither check can stand in for it, since both are red on
  the unchanged tree: `--check-render` over the preset line of `AGENTS.md`, and `drive --check` over
  workflow roles that no drive row names. This unit repairs neither.
- **AC6** — When `grep -n "review-harness" help/charter.md` runs, it prints a line of "The drive section"
  saying that the render names the directory the install holds the kit in, and that an adopter's own rules
  are left as written.
  Red when: the page still leaves a reader to map gov's directory name by hand.

## 7. Gates

`playbook parity` · `playbook render wiring` · `playbook render selftest` · `instruction render (one renderer of record)` · `lexicon naming predicates` · `govkit selfcheck` · `govkit selftest` · `policy fixtures` · `codebase-map coverage + freshness` · `recall floor` · `recall floor arms` · `docs` · `memory hygiene`

`govkit selftest`, `policy fixtures`, `playbook render selftest` and `recall floor arms` are held suites
and run only on the owner's typed opt-in. The new arm is observed RED over 444ea8d9 and then GREEN by a
direct call of its function.

`playbook render wiring` and `instruction render (one renderer of record)` compare the charter region, so
both meet the preset-line drift AC5 names until `AGENTS.md` is rendered again. That red is not this unit's.

New arm: `tools/playbook/render_playbook.py` · covers AC1 AC2 AC3 AC4 · a new `check_kit_path_arms(check_arm)` beside `check_scope_arms`, RED on the base engine, whose lines still name gov's directory · no floor

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-27 · initial draft.

## 10. Reuse audit

The seam is `resolve_kit_dir`, already in `tools/playbook/render_playbook.py`, and the unit extends its
two callers there, `read_drive_rows` and `render`. For the rewrite of a text no existing seam fits.
`python tools/codebase-map/house_index.py` lists `resolve_kit_dir` and `resolve_prefix_token` as the only
helpers of this kind, and `resolve_prefix_token` (`tools/playbook/tag_index.py`) replaces the `{prefix}`
token with a tool root and knows no kit directory. The recall query returned `TOOL-aScouredKit-26`, an ask for a
descriptor token that names a sibling kit's directory. It covers the `[adopt]` argv in `govkit.py`, not
charter text, and stays open.

Recall terms used: `resolve_kit_dir prefix token install receipt rendered home review-harness workflows drive rows charter render kit.toml descriptor`
