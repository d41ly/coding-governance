# TOOL-aSparedStart-1 — a pack names the environment variable it needs, and the dispatcher does not start it without one

**Status:** CLOSED · rev-2 · 2026-12-28 · node a · Tier-1 · base 7bc5c93d · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aSparedStart-1-deviation-1.md](../build/2026-12-27-build-TOOL-aSparedStart-1-deviation-1.md) | deviation | — |
| [2026-12-27-build-TOOL-aSparedStart-1-deviation-4.md](../build/2026-12-27-build-TOOL-aSparedStart-1-deviation-4.md) | deviation | — |
| [2026-12-27-build-TOOL-aSparedStart-1-widen-1.md](../build/2026-12-27-build-TOOL-aSparedStart-1-widen-1.md) | widen | — |
| [2026-12-28-build-TOOL-aSparedStart-1-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aSparedStart-1-acceptance-ledger.md) | log | TOOL-aSparedStart-2 TOOL-aSparedStart-3 |
| [2026-12-28-build-TOOL-aSparedStart-1-agent-ledger.md](../build/2026-12-28-build-TOOL-aSparedStart-1-agent-ledger.md) | log | TOOL-aSparedStart-2 TOOL-aSparedStart-3 |
| [2026-12-28-build-TOOL-aSparedStart-1-flake-1.md](../build/2026-12-28-build-TOOL-aSparedStart-1-flake-1.md) | flake | — |
| [2026-12-28-build-TOOL-aSparedStart-1-flake-2.md](../build/2026-12-28-build-TOOL-aSparedStart-1-flake-2.md) | flake | — |
| [2026-12-28-build-TOOL-aSparedStart-1-leg-tail-1.md](../build/2026-12-28-build-TOOL-aSparedStart-1-leg-tail-1.md) | leg-tail | — |
| [2026-12-28-build-TOOL-aSparedStart-1-leg-tail-2.md](../build/2026-12-28-build-TOOL-aSparedStart-1-leg-tail-2.md) | leg-tail | — |
| [2026-12-28-build-TOOL-aSparedStart-1-reuse-scout.md](../build/2026-12-28-build-TOOL-aSparedStart-1-reuse-scout.md) | research | TOOL-aSparedStart-2 TOOL-aSparedStart-3 |
| [2026-12-28-build-TOOL-aSparedStart-1-role-metrics.tsv](../build/2026-12-28-build-TOOL-aSparedStart-1-role-metrics.tsv) | log | TOOL-aSparedStart-2 TOOL-aSparedStart-3 |
| [2026-12-28-build-TOOL-aSparedStart-1-runlog-7efd9280.md](../build/2026-12-28-build-TOOL-aSparedStart-1-runlog-7efd9280.md) | log | TOOL-aSparedStart-2 TOOL-aSparedStart-3 |
| [2026-12-27-prompt-TOOL-aSparedStart-1-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-1-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aSparedStart-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-1-brief.md) | research | TOOL-aSparedStart-2 TOOL-aSparedStart-3 |
| [2026-12-27-prompt-TOOL-aSparedStart-1-fix.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-1-fix.md) | research | — |
| [2026-12-27-prompt-TOOL-aSparedStart-1-fold.md](../prompts/2026-12-27-prompt-TOOL-aSparedStart-1-fold.md) | research | TOOL-aSparedStart-2 TOOL-aSparedStart-3 |
| [2026-12-28-prompt-TOOL-aSparedStart-1-1-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aSparedStart-1-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aSparedStart-1-2-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aSparedStart-1-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aSparedStart-1-3-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aSparedStart-1-3-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aSparedStart-1-4-reuse-scout.md](../prompts/2026-12-28-prompt-TOOL-aSparedStart-1-4-reuse-scout.md) | log | — |
| [2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round1.md) | diff-review | TOOL-aSparedStart-2 TOOL-aSparedStart-3 |
| [2026-12-27-review-TOOL-aSparedStart-1-diff-review-round2.md](../reviews/2026-12-27-review-TOOL-aSparedStart-1-diff-review-round2.md) | diff-review | TOOL-aSparedStart-2 TOOL-aSparedStart-3 |

<!-- /gen:spec-records -->

## 1. Goal

The `breaker` pack does nothing unless `GOV_ACT` names an act, yet the dispatcher starts it on every gated
call. It fails closed, so when a busy node cannot start it within its budget, a call of a session that holds
no act is refused. This unit lets a pack declare the variable it needs, and the dispatcher skips the pack
where that variable is unset.

## 2. Scope (IN)

- **S1** — `tools/runtime/dispatch.js#runPacks` skips a row whose `needs-env` names a variable that is unset
  or empty in the dispatcher's own environment. It starts no process for that row and journals nothing. A
  row without the field runs as it does today. Observed by AC1, AC2, AC3.
- **S2** — `tools/settings-merge.py#check_pack_fields` takes the optional fragment field `needs-env`, a string
  of upper-case letters, digits and underscores that opens with a letter. Any other value is refused, naming
  the file and the field. Observed by AC4.
- **S3** — `tools/settings-merge.py#build_pack_row` copies the field into the pack row, between `witness` and
  `fragment` in `_PACK_ORDER`, and `render_pack_fields` prints it as `needs-env=<name>`. Observed by AC4, AC5.
- **S4** — `tools/runtime/breaker-gate.fragment.json` declares `"needs-env": "GOV_ACT"`, and
  `.claude/hook-packs.json` is re-rendered by the merger. No other fragment declares the field. Observed by
  AC3, AC5.
- **S5** — The words. `help/runtime.md`, the `point.hook-packs` contract in `tools/runtime/points.toml`, the
  header of `tools/runtime/dispatch.js` and the schema docstring of `tools/settings-merge.py` each say that
  the field exists. The help page also says what it does. Observed by AC6.
- **S6** — The arms in `tools/runtime/dispatch.test.sh` and in the self-test of `tools/settings-merge.py`, and the
  plant `wrong-env` of the breaker's own fixture, `tools/runtime/breaker.py`, which `tools/runtime/selftest.py` runs.
  NOT OBSERVED by a criterion: the main loop observes each one red and then green at the close (section 6).

## 3. Non-goals (OUT)

- No change to any pack's `budget-ms`, `class`, `failure` or matcher, or to `runtime.hook-failure`.
- No `needs-env` on `act-binding` or `act-binding-early`. Their hook also reads `GOV_ACT`, and it has a hosted
  path that acts without it.
- No change to `tools/runtime/breaker-gate.js`. Its own test of `GOV_ACT` stays (section 4).
- No change to `tools/runtime/dispatch.js#runRemedyProbe`. It removes `GOV_ACT` on purpose and asks every guard.
- No list of variables, no value match and no negation. One pack needs one name today.
- No version bump. `tools/govkit/govkit.py` mints the next kit version at the lander.
- No leg for `tools/runtime/dispatch.test.sh`. The ask TOOL-dClosedLoop-4 holds that.

## 4. Design

### The skip

`runPacks` walks the event's rows in order. The new test sits directly after the matcher test and before
`readVerdict`, so a skipped row reaches neither the spawn nor `resolveFailureMode`:

```js
const need = pack["needs-env"];
if (need && typeof need === "string" && !process.env[need]) continue;
```

`readVerdict` gives a pack `process.env` unchanged. The dispatcher therefore reads the same value the pack
would read, and the skip cannot disagree with `breaker-gate.js#main`, which returns 0 with no act. A value
that is set but is no act id still starts the pack, which admits the call as it does today. A row whose
field is not a string was edited by hand, and its pack runs: a skip must never come from a malformed row.

`breaker-gate.js` keeps its own test because three callers still reach it: a malformed `GOV_ACT`, the remedy
probe, and an install whose dispatcher predates this unit.

### The field

`needs-env` follows `witness`, the other optional pack field. `check_pack_fields` reads it with
`frag.get`, treats `None` as absent, and refuses through `raise_field_refusal`. The pattern is a module
constant beside `_POLICY_KEY`, `\A[A-Z][A-Z0-9_]*\Z`. `build_pack_row` adds the key to its
`("refusal", "witness")` loop. `render_pack_fields` prints one more line, which `tools/check-wiring.sh` passes
over, since it reads four keys by name.

`_PACK_ORDER` keeps `name` then `matcher` first and `fragment` last, because two adopters split the table as
text on those keys. In the fragment file the field goes on its own line directly after `matcher`. Both
places are away from `budget-ms`, a line that unlanded work on local main edits in another fragment.

The two kits may be updated apart. An older merger drops the field and an older dispatcher ignores it, and in
both cases the pack runs as today. `settings.json` does not move: its timeout sums `budget-ms`, which is
unchanged.

### The render

`python tools/settings-merge.py --fragment tools/runtime/breaker-gate.fragment.json`, run from the worktree
root, writes the row. Do not edit `.claude/hook-packs.json` by hand.

### The breaker's fixture

`tools/runtime/breaker.py#build_world` builds the breaker's pack row for a scratch world. It reads the fragment from the
scratch copy of the kit, and the row carries that fragment's `needs-env` where it has one. The fixture therefore tests
the field that ships: a wrong variable name there reds its `trip` case, where every suite would otherwise stay green while
an ended act's calls were admitted.

`PLANTS` gains `wrong-env`, which rewrites the copied fragment's `GOV_ACT` to `GOV_ATC`. The dispatcher then never starts
the breaker pack, a call passes after the trip, and that case's own AC4 is red. The plant loop of `test_breaker` in
`tools/runtime/selftest.py` runs it. The loop takes only a failed `AC` line of the case as red, so a plant that finds
nothing to break does not pass.

### The help page

Three passages of `help/runtime.md`, in the section "Hook packs" and in the breaker section:

- The paragraph listing a pack's fields adds `needs-env`: an optional environment variable name, and the
  pack is not started where that variable is unset or empty.
- The paragraph on what the dispatcher runs says that such a pack is passed over without a journal line, so
  it can neither refuse nor fail. It also states the limit: a misspelled name passes the render, and that
  pack then never runs.
- The breaker paragraph says the pack declares `GOV_ACT`, so a session that holds no act never starts it.

### The probe

The criteria run this script. The builder writes it as `needs-env.js` under the run's scratch directory, and
passes the repository root and a scratch directory of its own. The `shipped` line takes the real `breaker`
row and gives it a budget no node start meets, so it reproduces the owner's refusal.

```js
const fs = require("fs"), path = require("path"), cp = require("child_process");
const [repo, scratch] = process.argv.slice(2), mark = path.join(scratch, "ran");
const { runPacks, readPackTable } = require(path.join(repo, "tools/runtime/dispatch.js"));
const payload = { session_id: "probe", tool_name: "Bash", tool_input: { command: "ls" } };
function run(root, pack) {
  process.env.CLAUDE_PROJECT_DIR = root;
  fs.rmSync(mark, { force: true });
  const out = runPacks("PreToolUse", [pack], payload, JSON.stringify(payload), root);
  return `code ${out.code} · ran ${fs.existsSync(mark)}`;
}
cp.execFileSync("git", ["init", "-q", scratch]);  // the refusal's journal line lands in this clone, not the repo's
fs.writeFileSync(path.join(scratch, "mark.js"), `require("fs").writeFileSync("ran", "x");
process.stderr.write("BLOCKED by mark\\nrule — planted\\n"); process.exit(Number(process.argv[2]));`);
const row = (exit, more) => ({ name: "mark", matcher: "Bash", command: `node "\${CLAUDE_PROJECT_DIR}/mark.js" ${exit}`,
  class: "refuse", failure: "closed", "budget-ms": 20000, key: "none",
  refusal: [{ rule: "planted", remedy: "none", actor: "driver" }], ...more });
const need = { "needs-env": "GOV_ACT" };
console.log("refusing:", run(scratch, row(2, need)));
console.log("failing:", run(scratch, row(1, need)));
console.log("no field:", run(scratch, row(2, {})));
const shipped = readPackTable(repo).PreToolUse.find((r) => r.name === "breaker");
console.log("shipped:", run(repo, { ...shipped, "budget-ms": 1 }));
```

### Inventory

- `needs-env` — a fragment and pack-row key. No lexicon cell grades a JSON key.
- `_ENV_NAME` — the pattern constant in `tools/settings-merge.py`.
- `wrong-env` — a key of `PLANTS` in `tools/runtime/breaker.py`.
- `run_need` — a helper of the arm in `tools/runtime/dispatch.test.sh`. It clears the pack's mark, runs the dispatcher
  and reads the mark, once for each of the arm's seven runs. The symbol map indexes the shell functions of a suite too,
  so the pre-commit render adds its row to `memory/map/generated/symbols.json`. No product function is minted.

### Files touched (estimate)

- `tools/runtime/dispatch.js`
- `tools/runtime/dispatch.test.sh`
- `tools/settings-merge.py`
- `tools/runtime/breaker-gate.fragment.json`
- `tools/runtime/breaker.py`
- `tools/runtime/selftest.py`
- `tools/runtime/points.toml`
- `.claude/hook-packs.json`
- `help/runtime.md`
- `memory/map/generated/symbols.json`, re-rendered because the suite gains a function

### Bug classes

- `fixture-passes-by-finding-nothing` — a planted pack also leaves no mark when its matcher misses or its
  path is wrong, so each skip is paired with the same row run with the variable set.
- `staged-break-substitutes-a-synthetic-value` — a planted row proves nothing about the shipped one, so AC3
  reads the `breaker` row from the rendered table.
- `guard-above-a-fold-makes-its-fallback-dead` — the skip settles the test `breaker-gate.js` makes again; the
  callers that still reach that test are named above.
- `two-answers-to-one-question` — the field is described in four places, and AC6 reads each.

### Alternatives rejected

- Make the `breaker` pack `open`. A pack that could not start inside an act would then admit a call the
  breaker had ended.
- Raise its budget. Each call would still pay a start, and a busier node would pass the new budget too.
- Name `breaker` in `dispatch.js`. The table is how a pack tells the dispatcher what it is.

## 5. Acceptance criteria

`<probe>` is `node <scratch>/needs-env.js <repo root> <scratch>/w`. Every criterion was seen red over the base
on 2026-12-27, or states why it cannot be.

- **AC1** — When `env -u GOV_ACT <probe>` runs, it prints `refusing: code 0 · ran false` and
  `failing: code 0 · ran false`. `GOV_ACT= <probe>` prints the same two lines.
  Red when: `runPacks` starts a row whose variable is unset or empty, as the base does with
  `code 2 · ran true`.
- **AC2** — When `GOV_ACT=act-000000000000 <probe>` runs, the `refusing` and `failing` lines read
  `code 2 · ran true`. The `no field` line reads `code 2 · ran true` in this run and in both runs of AC1.
  Red when: the skip ignores the variable's value, or takes a row that declares no field. The base passes
  this one, since it is the behaviour that must not move.
- **AC3** — When `env -u GOV_ACT <probe>` runs, it prints `shipped: code 0 · ran false`, and with
  `GOV_ACT=act-000000000000` it prints `shipped: code 2 · ran false`.
  Red when: the rendered `breaker` row lacks `needs-env`, so a slow start refuses a call that holds no act.
- **AC4** — When `python tools/settings-merge.py --resolve-pack <copy>` runs over scratch copies of the
  `breaker` fragment whose `needs-env` is `"gov_act"`, `"1ACT"`, `""` and `7`, each run exits 2 and its stderr
  holds `field needs-env`. Over the shipped fragment it exits 0 and prints `needs-env=GOV_ACT`.
  Red when: the field is not graded, as at the base, where a malformed copy exits 0.
- **AC5** — When `git diff --numstat 7bc5c93d -- .claude/hook-packs.json tools/runtime/breaker-gate.fragment.json`
  runs, each file reads one line added and none removed, and
  `git diff --stat 7bc5c93d -- .claude/settings.json` prints nothing. When
  `python tools/settings-merge.py --fragment tools/runtime/breaker-gate.fragment.json --check` runs, it exits 0.
  Red when: the table was edited by hand, `_PACK_ORDER` moved another key, or a second row changed.
- **AC6** — When `grep -c "needs-env" help/runtime.md tools/runtime/points.toml tools/runtime/dispatch.js
  tools/settings-merge.py` runs, no count is 0, and a reading of the help page finds the three passages of
  section 4.
  Red when: one of the four does not name the field, as at the base, where every count is 0.

## 6. Gates

`lexicon naming predicates` · `check-wiring self-test` · `settings-merge selftest` · `govkit selftest` · `runtime points registry` · `runtime selftest` · `recall floor` · `recall floor arms` · `docs` · `help page commands` · `hook destinations (every declared hook path ships)`

The self-tests in that line are held suites. They run at the close only on the owner's typed opt-in, and are
warned as owed otherwise.

New arm: tools/runtime/dispatch.test.sh · covers AC1 AC2 · a planted pack that writes a mark and then refuses or exits 1, over the row with `needs-env` and `GOV_ACT` unset, empty and set, and over the row without the field; the skip line removed from the fixture's dispatcher turns the unset and empty cases red · none
New arm: tools/settings-merge.py · covers AC4 AC5 · in `check_fragment_arms`, each malformed value refused naming `field needs-env`, a sound one loaded and printed, and its row carrying the key between `witness` and `fragment`; the check removed from `check_pack_fields` turns it red · none
New arm: tools/runtime/selftest.py · covers none · in `test_breaker`, the `trip` case of the breaker's fixture under the plant `wrong-env`, whose fragment names a variable nothing sets, so its AC4 fails; the same case is green with no plant · none

No leg runs `tools/runtime/dispatch.test.sh`, so its arm is observed by a direct check.

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-27 · initial draft.
- rev-2 · 2026-12-28 · §2 S6 · §4 The breaker's fixture, Inventory, Files touched (estimate) · §6 · folds
  `2026-12-27-build-TOOL-aSparedStart-1-deviation-1`: the symbol map gains the row of the arm's helper `run_need`; and
  `2026-12-27-build-TOOL-aSparedStart-1-deviation-4`: the breaker's fixture carries the fragment's `needs-env`, and the
  plant `wrong-env` reds it. The leg line gains the legs of the files now listed. No status, criterion label or
  criterion number moves.

## 9. Reuse audit

The seam is the optional pack field `witness`, in `tools/settings-merge.py#check_pack_fields`,
`build_pack_row` and `render_pack_fields`, and the row walk of `tools/runtime/dispatch.js#runPacks`. All four
were read at the base. No existing seam fits the skip itself: a row's one condition today is its matcher,
which reads the call and never the environment. The recall query returned no record that considered skipping
a pack that cannot act. TOOL-dWellOiledMachine-10, the dispatcher's own unit, is the record that binds it.

Recall terms used: dispatcher pack hook budget-ms matcher breaker GOV_ACT hook-failure fragment
settings-merge runPacks witness spawn
