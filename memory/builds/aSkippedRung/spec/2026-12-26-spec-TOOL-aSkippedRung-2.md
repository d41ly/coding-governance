# TOOL-aSkippedRung-2 — the wiring check reads a rule a source composes into its rule line

**Status:** CLOSED · rev-2 · 2026-12-27 · node a · Tier-2 · base 444ea8d9 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aSkippedRung-2-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-aSkippedRung-2-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-aSkippedRung-2-deviation-1.md](../build/2026-12-26-build-TOOL-aSkippedRung-2-deviation-1.md) | deviation | — |
| [2026-12-26-build-TOOL-aSkippedRung-2-deviation-2.md](../build/2026-12-26-build-TOOL-aSkippedRung-2-deviation-2.md) | deviation | — |
| [2026-12-26-build-TOOL-aSkippedRung-2-widen-1.md](../build/2026-12-26-build-TOOL-aSkippedRung-2-widen-1.md) | widen | — |
| [2026-12-27-build-TOOL-aSkippedRung-2-deviation-3.md](../build/2026-12-27-build-TOOL-aSkippedRung-2-deviation-3.md) | deviation | — |
| [2026-12-27-build-TOOL-aSkippedRung-2-widen-2.md](../build/2026-12-27-build-TOOL-aSkippedRung-2-widen-2.md) | widen | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md) | research | TOOL-aSkippedRung-1 |
| [2026-12-26-prompt-TOOL-aSkippedRung-2-2-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-2-2-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-2-3-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-2-3-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-2-4-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-2-4-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-2-5-builder.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-2-5-builder.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-2-fix.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-2-fix.md) | research | — |
| [2026-12-27-prompt-TOOL-aSkippedRung-2-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aSkippedRung-2-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aSkippedRung-2-2-builder.md](../prompts/2026-12-27-prompt-TOOL-aSkippedRung-2-2-builder.md) | log | — |
| [2026-12-27-prompt-TOOL-aSkippedRung-2-3-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aSkippedRung-2-3-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aSkippedRung-2-4-spec-writer.md](../prompts/2026-12-27-prompt-TOOL-aSkippedRung-2-4-spec-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aSkippedRung-2-fold.md](../prompts/2026-12-27-prompt-TOOL-aSkippedRung-2-fold.md) | research | TOOL-aSkippedRung-1 |
| [2026-12-27-review-TOOL-aSkippedRung-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-aSkippedRung-1-diff-review-round1.md) | diff-review | TOOL-aSkippedRung-1 |

<!-- /gen:spec-records -->

## 1. Goal

In an adopter with the default kits, `check-wiring.sh --check` prints 15 `UNWIRED  packs` lines about refusal rules
whose sources do hold them. The check reads a rule only where its whole rule line is one literal, and two runtime
sources join the rule to the line at run time. This unit makes the check read those sources too.

## 2. Scope (IN)

- **S1** — In `tools/check-wiring.sh#check_packs`, a declared rule also counts as spelled in a source that composes its
  rule line and holds the rule as a whole quoted string, where the command of a pack declaring the rule names that
  source. Observed by AC1, AC2 and AC3.
- **S2** — Nothing else about the join moves. A declared rule no source holds stays UNWIRED, and so does an undeclared
  rule a source spells out. Observed by AC3 and AC4.
- **S3** — The comment above the join says what a composed rule line is, and its WHAT THIS DOES NOT CHECK gains the two
  costs §4 states. Observed by AC5.
- **S4** — `help/runtime.md` says how a composed rule line is read, in the paragraph that describes the both-ways
  check. Observed by AC5.
- **S5** — `tools/check-wiring.test.sh` gains the two arms of §7. NOT OBSERVED by a criterion: the main loop observes
  each arm RED and then GREEN by a direct run of the arm.

## 3. Non-goals (OUT)

- No edit to `tools/runtime/act-binding.js`, `tools/runtime/inflight.py` or their fragments, and none to the 15 rules.
- No change to which packs gov wires.
- No tracing of which value reaches a composed line. The check stays a read of text.
- No reading of undeclared rules out of a composing source.
- No version edit: a kit's version moves in the landing's own mint commit.

### Edges

none

## 4. Design

**The cause.** `check_packs` finds a rule by `RULE_LIT`, a literal `rule — <rule>`, or by `REFUSAL_CALL`, the key of a
`renderRefusal(` call. `tools/runtime/act-binding.js` writes `"rule — " + d.rule`. `tools/runtime/inflight.py` writes
`"rule — %s"` over `HOLD_RULE`. Neither pattern sees a rule there. Gov wires neither pack, so gov never sees the lines.

| pack | declared rules | where the source holds them |
|---|---|---|
| `act-binding` | `no-binding`, `stale-epoch`, `unnamed-call`, `agent-call`, `shell-allow`, `write-tool`, `shape` | the first argument of a `buildDeny(` call in `tools/runtime/act-binding.js` |
| `act-binding-early` | the same seven | the same calls |
| `inflight-admit` | `held-past-hold` | `tools/runtime/inflight.py#HOLD_RULE` |

Two siblings compose a rule line and quote a pack's rules without being the script that refuses:
`tools/runtime/act_binding.py` quotes the same seven, and `tools/runtime/breaker.py` quotes `breaker-open`, which
`tools/runtime/breaker-gate.js` refuses by. The join is per directory, so a quoted name read in any composing source
would let either sibling hide the loss of the refusal. No declaring pack's command names either file, so a rule quoted
there does not count.

**The predicate.** A source composes its rule line where its text matches `COMPOSED`, one new pattern beside the two:

```python
COMPOSED = re.compile(r"rule \u2014 (?:[\"'\x60]\s*\+|%s|\$?\{)")
```

That is `rule — ` followed by a closing quote and `+`, by `%s`, or by a `{` or `${` placeholder. In such a source, a
rule declared for the source's directory counts as spelled where both of these hold:

1. The source holds the rule between two equal quotes: `"`, `'` or a backtick.
2. The command of a pack declaring that rule names the source, as a whole path segment or word.

The loop that fills `declared` keeps the words of the pack's command beside each of its rules:

```python
words = set(re.findall(r"[^/\\\s\"']+", str(r["command"])))
declared.setdefault(os.path.dirname(found[0]), []).extend((r.get("name"), x, words) for x in rules)
```

The loop that fills `spelled` takes the rules so held as a third list, beside what the two patterns find:

```python
held = [x for _p, x, words in declared[os.path.dirname(f)] if os.path.basename(f) in words and any(f"{q}{x}{q}" in src for q in "\"'\x60")] if COMPOSED.search(src) else []
```

- The test is per source file. `act-binding.js` is named as its packs' script, and `inflight.py` as the argument of
  `pyrun.sh`. A rule quoted in a sibling no such command names gains nothing, whether or not the sibling composes a line.
- A pack whose script leaves both the rule and the line to a file its command does not name reads UNWIRED, which is loud.
- The rule is formatted between its quotes, not concatenated. A refusal entry that names no rule gives `None`, on which a
  concatenation raises and loses every line the grade had collected. Formatted, it reads UNWIRED, naming its pack.
- `RULE_LIT` and `REFUSAL_CALL` do not move and ask nothing of the command. Which file spells a rule they find stays
  unchecked, as the comment says.
- `held` has declared rules only, so the other direction, which reds an undeclared spelled rule, cannot see it.
- The join's population, its file set and its messages stay as they are.

**What it costs**, which S3 writes into the comment:

1. An undeclared rule that a composing source holds is not seen.
2. In a composing source, a quoted string that merely equals a declared rule's name counts as its spelling.
   `act-binding.js` has one today: it also returns `["shape"]`, so the check would miss the loss of the `shape` deny.

**Tried on 2026-12-26**, in scratch repositories on node a, with a copy of the check carrying the predicate of rev-1,
which did not yet read the command. Every figure of this table and of the scan below it is PINNED to that date.

| fixture | base check | changed check |
|---|---|---|
| the three real packs, merged and committed | 15 UNWIRED | 0 |
| a stub that holds the 16 `scratch-guard` rules and composes the line, in each of four spellings | 16 | 0 |
| the same stub with no composed line | 16 | 16 |
| the composing stub with one rule taken out | 16 | 1 |
| that rule quoted only in a sibling that composes no line | 16 | 1 |

A scan of every tracked fragment of class `refuse` found 48 declared rules in four directories. The 15 were the only
ones unspelled before the change, none was after it, and no undeclared rule appeared.

**Tried again on 2026-12-27**, the real-pack arm in scratch repositories on node a, PINNED to that date. Over the check
of ff05716b37, which carries the predicate of rev-1, its two loss cases fail: the rule line gone from `breaker-gate.js`,
and a deny renamed in `act-binding.js`. Over the check as built, all four of its cases pass.

### Inventory

`COMPOSED`, `words` and `held`, all inside the check's embedded python. No function, file, key or leg is minted.

### Files touched (estimate)

- S1, S2, S3: `tools/check-wiring.sh`
- S4: `help/runtime.md`
- S5: `tools/check-wiring.test.sh`
- `memory/project/shell-role.txt`: both shell files gain code lines, and the ledger only shrinks without a widen. Its
  two rows move through `python tools/memory-tree/ratchet.py widen`, which writes the widen record.
- `memory/map/generated/symbols.json`, re-rendered from the changed sources. The pre-commit hook refuses a commit that
  leaves it stale.
- `memory/LIVE.md`, `memory/builds/aSkippedRung/README.md` and this spec, each moved only by the index generator, which
  the pre-commit hook runs and stages.
- This unit's deviation records, in the pass commit.

The brief lists the first and third files alone. The page is added because it says today that every declared rule is
spelled as a `rule —` line. TOOL-aSkippedRung-1 edits the same page in its section on upgrade steps, so the two build
passes run one after the other, in either order.

### Bug classes

- `consumer-armed-against-a-stub-of-its-producer` — a stub alone would pass while the real packs still fail, so the
  second arm runs over the real fragments and sources.
- `fixture-passes-by-finding-nothing` — a fixture whose merge failed prints no UNWIRED line at all. Each arm asserts the
  `ok` line with its rule count, never the absence of UNWIRED alone.
- `heredoc-escape-reaches-the-regex` — the python sits in a shell heredoc. Its tag stays quoted, and the pattern raw.

### Alternatives rejected

- Spelling the rule lines out in the two sources. The check reads both ways, and gov wires no pack that declares them, so
  gov would go red.
- Counting any quoted rule in any source. A pack that never writes a rule line would then read as wired.

## 5. Production-readiness checklist

- security — no write path and no new input. The check reads tracked files it already reads.
- perf / scale — one pattern search per source, and a substring test per declared rule in a source that composes.
- error / empty / loading states — an unreadable source is skipped, and zero refusing packs reads `unarmed`, as today.
- observability — the lines keep their text and their population counts.
- risks — the two costs of §4: a real miss in a composing source can read as spelled.
- testing — the criteria of §6 and the arms of §7.
- migration — N/A — no stored data. An adopter gets the change with its next update.
- user docs — `help/runtime.md`, S4.

## 6. Acceptance criteria

Each probe runs in a scratch repository, never in this checkout or in `C:/projects/sdr`. The fixture holds, under
`tools/`, the changed `check-wiring.sh` and `settings-merge.py`, and under `tools/runtime/` the files `dispatch.js`,
`witnesses.toml` and `baseline.settings.json`. Each pack's script and fragment are copied in, then merged with
`python tools/settings-merge.py --fragment <fragment>`, then committed. The merge must print `wired`.

- **AC1** — When the fixture holds the real `act-binding.js`, `inflight.py`, `pyrun.sh` and the three fragments
  `act-binding`, `act-binding-early` and `inflight-admit`, `bash tools/check-wiring.sh --check` prints
  `15 refusal rule(s) over 3 refusing pack(s)` on an `ok` line, and no `UNWIRED  packs` line.
  Red when: the check of ac1974b5 is copied in, which prints 15 of them.
  `figure:` 15 is PINNED on 2026-12-26. The arm derives its count from the fragments.
- **AC2** — When the fixture holds the `scratch-guard` fragment and a stub `scratch-guard.js` with each declared rule
  quoted once and one composed line, `bash tools/check-wiring.sh --check` prints no `UNWIRED  packs` line and an `ok` line
  counting every rule. It holds for each of `"rule — " + d.rule`, `"rule — %s"`, `f"rule — {r}"` and `rule — ${d.rule}`.
  Red when: the pattern misses one of the four spellings, or the check of ac1974b5 is copied in.
- **AC3** — When one declared rule is taken out of AC2's stub, `bash tools/check-wiring.sh --check` prints one
  `UNWIRED  packs` line, naming that rule. It prints the same line when the rule is then quoted in a second tracked file
  beside the stub that composes no line, and one line per rule when the stub loses its composed line instead.
  Red when: one composing source admits every declared rule, or a source that composes nothing is read for quoted rules.
- **AC4** — When AC2's stub also gains the literal line `x("rule — stray-rule\n")`, `bash tools/check-wiring.sh --check`
  prints `spells refusal rule stray-rule`. When `HOLD_RULE` in AC1's fixture is given another value, it prints an
  `UNWIRED  packs` line naming `held-past-hold`.
  Red when: the change drops the other direction, or accepts a rule its real source no longer holds.
- **AC5** — When `grep -n -i 'compos' tools/check-wiring.sh help/runtime.md` runs, it shows the comment above `COMPOSED`,
  both costs of §4 after WHAT THIS DOES NOT CHECK, and a sentence in the page's paragraph on the both-ways check.
  Red when: the check changes and either text still says that only a literal rule line counts.

## 7. Gates

`check-wiring self-test` · `govkit selfcheck` · `govkit selftest` · `step-rows-frozen` · `straggler-guard arms` · `transition-audit arms` · `docs` · `portability (shell lines only shrink)` · `recall floor` · `recall floor arms`

`check-wiring self-test` and `govkit selftest` are held suites. They run only on the owner's typed opt-in.

New arm: `tools/check-wiring.test.sh` · covers AC2 AC3 AC4 · in the block of the `DW21 AC8` arms, the stub rewritten to compose its line from a variable, then one rule taken out of it, then a stray literal line; RED on the check of ac1974b5 · none
New arm: `tools/check-wiring.test.sh` · covers AC1 · a fixture of its own over the real `act-binding` and `inflight-admit` fragments and sources, which prints a skip line and counts no pass where the runtime kit is not beside the suite; RED on the check of ac1974b5 · none

One `--check` over such a fixture took 5.6 s on node a (PINNED 2026-12-26), so the arms fit the suite's ceiling.
Neither arm sees a pack whose source composes its line in a fifth spelling: that pack reads UNWIRED, which is loud.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-26 · initial draft.
- rev-2 · 2026-12-27 · S1 · §4 The cause, The predicate, Tried, Inventory, Files touched · folds three deviation records,
  the third a stricter predicate, which S1 now states as well:
  `2026-12-26-build-TOOL-aSkippedRung-2-deviation-1` (the rule formatted between its quotes),
  `2026-12-26-build-TOOL-aSkippedRung-2-deviation-2` (the records and generated files in the pass commit),
  `2026-12-27-build-TOOL-aSkippedRung-2-deviation-3` (a quoted rule counts only in the source a declaring pack's
  command names).

## 10. Reuse audit

- The seam is `tools/check-wiring.sh#check_packs`, the join TOOL-dWellOiledMachine-31 S4 built and
  TOOL-dWellOiledMachine-21 S8 extended with `REFUSAL_CALL`. This unit adds a third reading to the same loop. No reuse
  scout record names this unit, and no existing seam fits better: a search of the tree for the composed spellings found
  no other reader of rule lines at registration. The suite's own `newrepo`, `ck` and `read_pack_lines` serve the arms.
- Recall terms used: `--terms "check_packs refusal rule-line act-binding inflight-admit renderRefusal dispatcher UNWIRED
  fragment hook-packs spelled declared"`, asked as "why does check-wiring check both ways that a refusing pack's declared
  refusal rule is spelled as a rule line".
