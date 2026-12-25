# TOOL-aDatedDelegate-1 — the minter owes a version for the delegates the verdict-epoch gate scans

**Status:** CLOSED · rev-3 · 2026-12-25 · node a · Tier-2 · base 00ac1f245f · streams tooling · order 1 · closes TOOL-aBatchedPacket-3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-aDatedDelegate-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-aDatedDelegate-1-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-aDatedDelegate-1-agent-ledger.md](../build/2026-12-24-build-TOOL-aDatedDelegate-1-agent-ledger.md) | log | — |
| [2026-12-24-build-TOOL-aDatedDelegate-1-deviation-1.md](../build/2026-12-24-build-TOOL-aDatedDelegate-1-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-aDatedDelegate-1-deviation-2.md](../build/2026-12-24-build-TOOL-aDatedDelegate-1-deviation-2.md) | deviation | — |
| [2026-12-25-build-TOOL-aDatedDelegate-1-deviation-3.md](../build/2026-12-25-build-TOOL-aDatedDelegate-1-deviation-3.md) | deviation | — |
| [2026-12-25-build-TOOL-aDatedDelegate-1-role-metrics.tsv](../build/2026-12-25-build-TOOL-aDatedDelegate-1-role-metrics.tsv) | log | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-3-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-3-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-4-builder.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-4-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-5-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-5-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-6-builder.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-6-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-7-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-7-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-8-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-8-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-brief.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-fix-brief.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-fix-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-aDatedDelegate-1-fold.md](../prompts/2026-12-24-prompt-TOOL-aDatedDelegate-1-fold.md) | research | — |
| [2026-12-25-prompt-TOOL-aDatedDelegate-1-1-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aDatedDelegate-1-1-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aDatedDelegate-1-2-builder.md](../prompts/2026-12-25-prompt-TOOL-aDatedDelegate-1-2-builder.md) | log | — |
| [2026-12-25-prompt-TOOL-aDatedDelegate-1-3-prompt-writer.md](../prompts/2026-12-25-prompt-TOOL-aDatedDelegate-1-3-prompt-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aDatedDelegate-1-4-spec-writer.md](../prompts/2026-12-25-prompt-TOOL-aDatedDelegate-1-4-spec-writer.md) | log | — |
| [2026-12-25-prompt-TOOL-aDatedDelegate-1-fold.md](../prompts/2026-12-25-prompt-TOOL-aDatedDelegate-1-fold.md) | research | — |
| [2026-12-25-prompt-TOOL-aDatedDelegate-1-merge-fix-brief.md](../prompts/2026-12-25-prompt-TOOL-aDatedDelegate-1-merge-fix-brief.md) | research | — |
| [2026-12-24-review-TOOL-aDatedDelegate-1-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-aDatedDelegate-1-diff-review-round1.md) | diff-review | — |

<!-- /gen:spec-records -->

## 1. Goal

`govkit.py mint` and `govkit.py epoch` owe memory-tree a version whenever a delegate the verdict-epoch gate scans has moved,
whether or not a kit ships that delegate. Today the gate counts `tools/check-spec-tokens.py` and the minter does not, so the
push reds on a version only a hand can write.

## 2. Scope (IN)

- **S1** — `version_from` in a kit descriptor gains one optional key, `delegates`: the name of a file in the kit's home that
  holds a `DELEGATES="..."` line. `tools/memory-tree/kit.toml` names `check-verdict-epoch.sh`. Observed by AC1 and AC5.
- **S2** — `derive_epoch_state` adds the files that line names to the paths it measures. Observed by AC1, AC2 and AC4.
- **S3** — A declared list that cannot be read answers `broken`, so both verbs print a FAILED line and exit 1. Observed by AC3.
- **S4** — The texts that state the rule state it as built. They are listed under "The texts" in section 4. Observed by AC5.
- **S5** — New arms in `check_mint_verb` hold the fixture case and the unreadable forms, and one arm reads this repository's
  own descriptor. Observed by AC2, AC3 and AC4.

## 3. Non-goals (OUT)

- Shipping `check-spec-tokens.py` with a kit. Its registry exemption stands.
- Any change to what the gate counts, its base or its messages. Its one edit is a comment.
- `tools/push-main.sh`, which another branch holds.
- The kickoff manifest's re-stamp when a mint moves a watched file. That is `TOOL-aMendedFleet-108`.
- Telling a comment from behaviour in the minter.
- What `govkit.py shipped --epoch` prints. The held-tier selection of `tools/run-gates/run-gates.sh` reads it.
- A version bump by hand. This unit's own edits move shipped bytes of memory-tree, and the lander mints for them.

### Edges

none

## 4. Design

### Current code

| Fact | Where |
|---|---|
| The one verdict both verbs call measures an entry's shipped sources alone | `tools/govkit/govkit.py#derive_epoch_state` |
| `epoch` fails on `broken` on and off the push boundary, and on `moved` at the boundary only | `tools/govkit/govkit.py#cmd_epoch` |
| `mint` prints a `broken` entry's line and exits 1 | `tools/govkit/govkit.py#cmd_mint` |
| A descriptor key with no declared reader is a selfcheck finding | `tools/govkit/govkit.py#check_descriptor_keys` |
| The list is one line, a plain literal of `${_kit}` words | `tools/memory-tree/check-verdict-epoch.sh@e51ee894b5a0:293` |
| The gate passes over an absent file, folds `..` and skips a path above the repository | `tools/memory-tree/check-verdict-epoch.sh@e51ee894b5a0:296` |

The list has 30 words, and `tools/check-spec-tokens.py` is the only one no kit ships (PINNED 2026-12-24, by a scratch probe
over the base).

### The key

```toml
version_from = { file = "check-memory-hygiene.sh", pattern = "^KIT_MEMORY_TREE_VERSION=", delegates = "check-verdict-epoch.sh" }
```

The key names the file and not the delegates, so the gate's own line stays the one list. An entry without the key behaves as
today. An entry declaring `none` mints nothing, so its `delegates` would not be read, as its `file` is not.

### Reading the line

`read_delegates(root, desc)` stands beside `derive_epoch_state` and returns `(paths, why)`. With no `delegates` key it
returns no path and an empty `why`. It reads the working tree, as `resolve_entry` does for the shipped sources. A
`DELEGATES=` or `DELEGATES+=` counts wherever it stands on a line that is no comment: indented, after `&&` or after `export`.
Exactly one line may hold one. That line begins `DELEGATES=` at column 0 and holds one double-quoted value and nothing after it
but blanks. A continued line, a second assignment or a value built at run time is outside the parse.

The words resolve by these rules, which are the gate's:

1. `${_kit}` is the kit's home, repository-relative, with its slash. It is empty for a kit at the repository root.
2. A `..` segment is folded, with `posixpath.normpath`.
3. A path that still opens with `..` lies outside the repository and is passed over.
4. A path that is no file in the working tree is passed over.

`why` is non-empty, and names the file and the fault, in each of these cases:

| Case | Why it is not clean |
|---|---|
| The file is missing or does not decode as UTF-8 | nothing was read |
| No line that is no comment holds a `DELEGATES=` or `DELEGATES+=`, or more than one does | the list is absent, or a second line changes it |
| The one line is not `DELEGATES=` at column 0 and one double-quoted value | the parse does not cover it |
| The value holds no word | an empty list is no coverage; a kit with no delegate drops the key |
| A word is not `${_kit}` and then a relative path of letters, digits, `_`, `.`, `-` and `/` | the shell would expand it to something this reader cannot name |

It returns the fault and does not raise. `tools/govkit/refusal_join.py` counts each `raise Refusal` as a branch, and this
fault already has its channel, the `broken` verdict.

### The verdict

`derive_epoch_state` calls it after the version is read and before the movers are asked for:

```python
delegates, why = read_delegates(root, desc)
if why:
    return "broken", f"FAILED · delegates: {why}", "", 0
paths = sorted({*paths, *delegates})
```

Every later use of `paths` in the function, the movers, the loose moves and the file count, then includes the delegates. The
call sits before the movers, so an unreadable list fails over a range that moved nothing. It sits after the test for an empty
shipped set, so an entry that ships nothing still reads `broken`.

`cmd_epoch` and `cmd_mint` change in their docstrings alone, and so does `cmd_shipped`.

### Why the parse lives in govkit

The other seam is a verb of the gate that prints its list. `epoch` and `mint` run over every registry entry, and a bash spawn
of the gate also walks the delegates' import closure, which costs seconds. The line is a plain literal, so a text read answers
it. The price is a second reader of the shell line. The strict parse pays it: a form it does not cover is a FAILED line, never
a shorter list.

### What does not agree by construction

The minter counts bytes and the gate counts behaviour lines. So a comment-only edit of a delegate owes a version at the minter
and none at the gate. In what counts as a move, the minter may owe where the gate does not, never the other way: it measures
every path the gate scans, and a behaviour line is made of bytes.

Which bump dates a move is a separate question that this unit leaves alone. The gate asks the newest bump, and the minter asks
whether any bump in the range holds the move. The lander's mint in the prepared merge is newer than every move it carries, so
both read it alike.

### The texts

- The `version_from` row of `DESCRIPTOR_KEYS` gains `delegates`.
- `derive_epoch_state`: the measured paths are the shipped sources and the declared delegates.
- `cmd_epoch`: the measured set, and in "DOES NOT CHECK" that a file a descriptor withholds is measured where it is a delegate.
- `cmd_shipped`: `--epoch` prints the shipped half of that set, so it no longer claims one answer for both readers.
- The comment above `DELEGATES` in the gate: the minter reads this line as text, so it stays one line of `${_kit}` words.
- The `check-spec-tokens.py` exemption in `tools/govkit/registry.toml`: no kit ships it, and a move of it is dated by the
  memory-tree version through this key.
- The purpose of the `kit epoch` leg in `tools/govkit/registry.toml`, and in `tools/gate-legs.json` as rendered from it: a
  kit's version moves when its shipped or delegate bytes do.
- The `govkit.py epoch` line of `memory/guides/SESSION-KICKOFF.md`: shipped or delegate bytes.

Four texts of other kits keep the old wording and are left to a unit that holds those kits:

- `tools/runtime/points.toml`, the `kits.version` purpose.
- `tools/push-main.sh`, the comment of `run_minter`.
- `tools/run-gates/README.md`, the held-tier paragraph.
- `tools/run-gates/run-gates.sh`, the selection comment.

### The ask this closes

`TOOL-aBatchedPacket-3` asks that `KIT_MEMORY_TREE_VERSION` and every carrier read past 2.161, in agreement. They read 2.207
at the base (PINNED 2026-12-24). That was a hand bump, and this unit removes the cause of the next one.

### Inventory

| Name | Cell |
|---|---|
| `read_delegates` | `py.function` |
| `delegates`, a key of `version_from` | none |

### Files touched (estimate)

- `tools/govkit/govkit.py`
- `tools/govkit/selftest.py`
- `tools/govkit/registry.toml`
- `tools/memory-tree/kit.toml`
- `tools/memory-tree/check-verdict-epoch.sh`
- `tools/gate-legs.json`
- `memory/guides/SESSION-KICKOFF.md`
- `memory/map/generated/symbols.json`

`tools/gate-legs.json` is rendered from `tools/govkit/registry.toml`, for the purpose of the `kit epoch` leg and for the guard of
the `govkit selftest` leg, which gains the gate alone, and not the checker: a change to the checker alone does not select that leg.
The file is on the kickoff manifest's `watch:` line, so the commit that changes it carries the re-stamp of
`memory/guides/SESSION-KICKOFF.md`.

### Alternatives rejected

- **Ship the checker with memory-tree.** It grades this repository's own specs against its own leg manifest, and an adopter
  would red on the day of the install.
- **List the delegates in the descriptor.** That is a second copy of the gate's line, and the two would drift.
- **Drop the checker from `DELEGATES`.** Check 29 runs its join, so a change to it does move a verdict.

## 5. Production-readiness checklist

- security — The value is read as text and never run. A path above the repository is passed over, and paths reach git after `--`.
- perf / scale — One file read for each entry that declares the key, which is one entry. No process is added.
- error / empty / loading states — A list that is missing, empty or not understood is a FAILED line, never clean.
- observability — The FAILED line names the file and the fault. A moved delegate prints in the same line a shipped file does.
- risks — A reformatted `DELEGATES` line stops `epoch` on every bar. That is wanted, and the comment above the line says so.
- testing — Arms in `check_mint_verb`, a probe of the real range, and one arm over this repository's descriptor.
- migration — N/A: the key is optional and no stored shape changes. Removing the key restores today's verdict.
- user docs — N/A: no page under `help/` describes `version_from`, and no command or flag changes.

## 6. Acceptance criteria

The probes are scratch scripts that import `tools/govkit/govkit.py` and call it. None runs a gate or a whole suite.

- **AC1** — When `derive_epoch_state` is called for memory-tree with base `36c4a2ea80^`, head `36c4a2ea80` and `now` the
  version value at `36c4a2ea80`, it answers `moved` and its text names that commit. The same call on the base's `govkit.py`
  answers `clean`.
  Red when: the descriptor lacks the key, or the delegates do not reach the movers.
  figure: the base read `clean · 2.205`, and a prototype of this design read `moved` with 1 file (PINNED 2026-12-24).
- **AC2** — When `check_mint_verb` runs alone from a scratch script, its new fixture kit moves a file that only its
  `DELEGATES` line names, spelled through a `..` segment. `epoch` with `GATE_PUSH_BASE` set prints FAILED for the kit and exits
  1, `mint` writes the next version, and once that is committed `epoch` prints it clean and exits 0.
  Red when: the arms run against the base's `govkit.py`, which reads the kit clean and mints nothing.
- **AC3** — When the same call of `check_mint_verb` gives that kit in turn a file with no `DELEGATES` line, with two, with an
  empty value, with an unquoted value and with a word that does not open with `${_kit}`, both `epoch` and `mint` print a FAILED
  line naming the kit and exit 1 each time, over a range in which the kit has no undated move.
  Red when: any of the forms reads as a shorter list, or the read runs only where something moved.
- **AC4** — When `bash tools/memory-tree/check-verdict-epoch.sh HEAD` prints its `scanned` line, every path after that word is
  in the union of memory-tree's shipped sources in `EPOCH_ROLES` and the paths `read_delegates` returns.
  `tools/check-spec-tokens.py` is in the second and not in the first.
  Red when: a word resolves to another spelling than the gate's, or is dropped.
  figure: 31 scanned paths, the engine and 30 delegates, DERIVED at the observation.
- **AC5** — When `check_descriptor_keys` is called over this repository's descriptors, it returns no finding naming `delegates`.
  When `grep -n "delegate"` runs over `tools/govkit/registry.toml`, it prints the line in the checker's exemption, and a read of
  the diff finds each text of section 4 changed.
  Red when: the `DESCRIPTOR_KEYS` row lacks the key, or a text still says the measured set is the shipped one.
- **AC6** — When `cmd_shipped` is called with `epoch` true and false, on the base's `govkit.py` and on the built one over the
  same tree, the two outputs are byte-identical for each flag.
  Red when: the delegates leaked into the shipped rows, which would move the held-tier selection.
- **AC7** — When `git grep -hoE 'gov:kit memory-tree@2\.[0-9]+' -- tools memory/HYGIENE.md memory/TEMPLATE-SPEC.md | sort -u` runs, it
  prints one value, later than 2.161 and equal to `KIT_MEMORY_TREE_VERSION`.
  Red when: a carrier was left behind by the bump the closed ask names.

## 7. Gates

The pass legs run after the unit, and the full bar runs once, at the push boundary. The self-test suites on this line are held
and are named as owed: this build observes its new arms by calling their one function.

`verdict epoch (kit version dates the engine)` · `kit epoch (shipped bytes move, the version moves)` · `govkit selfcheck` · `govkit refusal join` · `govkit acceptance matrix` · `govkit selftest` · `verdict-epoch self-test` · `policy fixtures` · `adopt instructions selftest` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `memory hygiene` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest`

New arm: tools/govkit/selftest.py · covers AC2 AC3 · `check_mint_verb`'s delegate kit, staged by the base's `govkit.py`, which ignores the key · none
New arm: tools/govkit/selftest.py · covers AC4 · `read_delegates` over this repository's descriptor returns one path per word of the line, the checker among them; staged by removing the key from the descriptor · none

What no arm checks: that the gate and the minter pick the same bump, and that the gate's shell line and `read_delegates` agree
on a word form neither uses today. The second arm does not run the gate. AC4 does, once.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, from `2026-12-24-prompt-TOOL-aDatedDelegate-1-brief`.
- rev-2 · 2026-12-24 · §4 §7 · folds `2026-12-24-build-TOOL-aDatedDelegate-1-deviation-1` and
  `2026-12-24-build-TOOL-aDatedDelegate-1-deviation-2`. Files touched gains two paths and the manifest's re-stamp. The texts gain
  two entries and name the four left to other kits. Reading the line counts an assignment wherever it stands on its line, as the
  fix pass `a40611aaa1` built it. The §7 leg line names the three legs whose guard `tools/gate-legs.json` trips.
- rev-3 · 2026-12-25 · §4 · folds `2026-12-25-build-TOOL-aDatedDelegate-1-deviation-3`. The guard of the `govkit selftest` leg
  gains the gate alone, and not the checker. The owner approved the loosening on 2026-12-25.

## 10. Reuse audit

The seam is `derive_epoch_state` in `tools/govkit/govkit.py`, the one verdict `epoch` and `mint` share, extended in place. The
arms extend `check_mint_verb` and its fixture. No reuse scout ran for this unit.

For the read of the shell line, no existing seam fits. `parse_conf_assignment` in the same file reads a `KEY=VALUE` line as
bash does under `source`. It admits an indented, exported or unquoted assignment and drops any text after the closing quote, so
a list it does not understand would read as a shorter one. `tools/memory-tree/import_walk.py` is handed the resolved paths by
the gate and never reads the line.

`gotchas.py --for-paths` over the touched files selects `two-answers-to-one-question`, answered by the one list, and
`fixture-passes-by-finding-nothing`, answered by the arm over the real descriptor and by AC1's real range.

Recall terms used: verdict-epoch DELEGATES check-spec-tokens mint lander owed EPOCH_ROLES exempt bump version_from
