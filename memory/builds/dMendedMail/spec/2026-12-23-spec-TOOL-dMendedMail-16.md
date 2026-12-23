# TOOL-dMendedMail-16 — the lap limit counts every contended bar, restarts on a merged grader fix, and has each of its rules planted

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base 826766e1 · streams tooling · order 6 · ratified 2026-12-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-16-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-16-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dMendedMail-16-deviation-13.md](../build/2026-12-23-build-TOOL-dMendedMail-16-deviation-13.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedMail-16-deviation-14.md](../build/2026-12-23-build-TOOL-dMendedMail-16-deviation-14.md) | deviation | — |
| [2026-12-23-build-TOOL-dMendedMail-16-widen-3.md](../build/2026-12-23-build-TOOL-dMendedMail-16-widen-3.md) | widen | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-16-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-16-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-16-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-16-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-16-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-16-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-16-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-16-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-16-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-16-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-16-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-16-6-spec-writer.md) | log | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing review of this build left seven MEDIUM items, M1 to M7, on TOOL-dMendedMail-15's lap limit
and limit rule. Two are wrong behaviour: some contended bars are never counted, and a run stays blocked
after its flaky leg is fixed on the default branch. This unit fixes both. It also makes the limit rule
refuse a comment, tests the paths no check reaches, and brings the help page up to date.

## 2. Scope (IN)

- **S1** — M1. The unattended driver calls `write_gate_laps` where `read_gates_record` answers `hold` as
  well as `other`, so a flake classed ENVIRONMENT or INHERITED is counted. Observed by AC1.
- **S2** — M2. Past the limit, `laps` restarts the count when the default branch changed the grader of
  every spent leg since the last lap and HEAD holds that change. The `gate-laps` fact gains the commit
  that is compared from, and a fact in the old form still reads. Observed by AC2.
- **S3** — M2. The restarts of one product state are counted too, and stop at `flow.route-backs`.
  Observed by AC2.
- **S4** — M2. `derive_comparator` moves from `tools/run-gates/run-gates.sh` to
  `tools/run-gates/lib-attribute.sh`, so the bar and `laps` read one file set. Observed by AC3.
- **S5** — M2 and M7. One wording of the ways out, §4 "The ways out", stands in the driver's message, the
  `laps` docstring, the stop contract with its rendered copy, and `help/loop.md`. The help page also says
  what the key now limits. Observed by AC4.
- **S6** — M3. A `{prefix}/<file>#<NAME>` limit resolves only where the file's code uses the name.
  Observed by AC5, AC6.
- **S7** — M6 and M3. Eleven plants in `tools/loop/termination.py`, one for each way the limit rule refuses
  that has none, and one for a build's own composition. Observed by AC5.
- **S8** — M5. `tools/run-gates/run-gates.gov.test.sh` runs every entry of `FIXTURES` in
  `tools/run-gates/verdict_flow.py`, `laps` among them. Observed by AC7.
- **S9** — M4. The driver's suite closes an in-place run whose laps are spent, and one whose tree the push
  boundary answers `covered`. Observed by AC8.

## 3. Non-goals (OUT)

- A check that counts the driver's calls of `check_gate_laps`, proposed under M4. S9 covers the second of
  the two calls, and a third call would be a new design with its own spec.
- A check that joins every module offering `--fixture` to a leg, proposed under M5. It covers every kit
  under `tools/`, and this unit's subject is one module.
- A check that `help/` describes each policy key for every kit that reads it, proposed under M7. It needs
  a list of readers per key, which no file holds today.
- A suite arm over every class and every `verdict.blocks` value, proposed under M1. It is twelve closes in
  a shard already budgeted at 7391 s (PINNED, `tools/run-gates/selftest-budgets.txt`, 2026-12-23). S1 takes
  the one pair that was wrong and one hold that must stay uncounted.
- A check that each fault message of the limit rule has a plant, proposed under M6. S7 plants them all, and
  such a check would need the messages declared as a list first.
- The spec of TOOL-dMendedMail-15, which is CLOSED. Its §4 says the lap is written where the state is
  `other`. §4 below states the rule that replaces it.
- Restarting the count for a fix merged from the default branch outside the leg's grader. Such a run
  commits on its own branch or waits for a raised limit, and the message says so.
- A lap limit on an attended push, which TOOL-dMendedMail-15 also left out.

### Edges

none

## 4. Design

Every claim about code below was read at `826766e1` on 2026-12-23. A *lap* is a red bar whose blocking
legs all flaked or were waiting for a quiet host, as `derive_lap_legs` in
`tools/run-gates/verdict_flow.py` decides.

### Which bars are counted (M1)

The last lines of the `gates-green` red branch in `tools/unattended/unattended.sh#dod_met` become:

```bash
case "$GR_STATE" in other|hold) write_gate_laps "$rel" "$_gr" "$_gdir" ;; esac
```

The verb alone decides what a lap is. A real hold stays uncounted: a leg red on both runs routes `fix-unit`
or `probe-repair`, and `laps --run` prints `laps  none`. The states `land`, `moved` and `none` still write
nothing. The first is met, and the other two have no usable record. Storing the fact on a held close does
not stop the later `--hold`, because `check_bar_tied` leaves the run-state file out.

### The restart (M2)

The brief of this build settles the rule: past the limit, the count restarts only when every spent leg's own
grader changed on the default branch. A leg's grader is the file set the bar's attribution already uses.

| Part of the grader | Read by |
|---|---|
| the leg's manifest row | `check_row_changed` in `verdict_flow.py`, over the keys outside `DECLARATIVE_LEG_KEYS` |
| each tracked file under the directory of a script the row names | `derive_comparator` |
| each root-level file those scripts name | `derive_comparator` |

A row the default branch added or removed counts as changed. A leg with no row at either commit has no
grader there, so its count stands.

**What is compared.** The base is `git merge-base HEAD <R>`, the newest commit of the default branch that
HEAD holds. Under an in-place landing that is R itself. Where R is ahead of HEAD, comparing R would start a
bar on a tree without the fix, so the merged commit is used. HEAD and R sharing no commit is a refusal.

**The fact.** It becomes `<state> <n> <run id>@<base>/<restarts> · <leg> · <leg>`. The base is the one the
last lap ran on, and `<restarts>` counts the restarts on this product state. The two new values sit inside
the run id's token, so either version of the verb reads either form:

- A fact in the old form has no `@`. Its count stands, its restarts read 0, and with no base it never
  restarts from the default branch. The next lap writes the new form.
- The old reader takes the longer token as the run id, so reverting this unit strands no run.

**The steps**, one function used with and without `--run`:

1. A fact of another product state counts 0 laps and 0 restarts, as today.
2. A count within the limit stands.
3. Past the limit, the count becomes 0 and the restarts rise by one when all of these hold: the fact names
   a base, that base differs from today's, the restarts are below the limit, and the grader of every spent
   leg changed between the two bases.
4. Otherwise the count stands, and no bar starts.

Without `--run`, a restart prints `laps  0 of <limit>  <state>`, then
`restart  <k> of <limit>  <leg>  <what changed>` for each leg, and exits 0. The verb writes nothing, so the
stored fact moves only if that bar is a lap: `laps --run` takes the same steps and prints a fact with count
1, today's base and the raised restarts. A bash or git call that fails inside step 3 is a refusal, exit 2,
which starts no bar.

### Why the restart ends

A restart needs a new commit on the default branch that changes the grader of every spent leg. A run cannot
make one, since it reaches that branch only by landing. The same change cannot serve twice, because the next
lap stores the new base. The one exception is a bar that ends with no usable record: it is no lap today
either, and the change stands for the next bar.

That alone is a weak limit here. The file set takes a script's whole directory. Of the
manifest's 258 legs (PINNED, 2026-12-23), 37 name a script directly under `tools/`, and for those any change under `tools/`
counts. Of the last week's 70 landings on `origin/main`, 25 made one (PINNED, 2026-12-23). So S3 adds the
second limit. With the default of 3, one product state allows four counts of four laps, which is 16
bars at most (DERIVED from `flow.route-backs`, as its value plus one, squared). A new product state
starts both counts again, as today, and needs a dispatched pass.

What the restart does not check is that the change fixed the leg. The bar it starts answers that. A leg
flaking because of a module its script imports from another directory is outside the file set, and keeps
its count.

### One comparator

`derive_comparator` is a function of the runner and reads three of its globals. It moves to
`lib-attribute.sh`, which the runner sources before it attributes, and takes them as arguments:
`derive_comparator <leg argv> <signature argv> <rev> <changed paths>`. The argvs stay joined by the byte
`\x1f`, and the body is otherwise unchanged. The runner's one call passes `$ATTR_RSHA` and `$ATTR_CHG`.

`verdict_flow.py` sources that library in one bash call per spent leg, in turn, each under `BOUND`. The
bash is the one `profile_bar.resolve_bash` finds. The call computes the changed paths itself with
`git diff --name-only <old base> <new base>`, so a long list never crosses a command line. The leg's argv and
`signature` come from its row at the new base, their `{prefix}` resolved by `resolve_prefix_token`, which
`measure_legs.py` beside it already holds. The manifest's path comes from `derive_manifest_rel`.

### The ways out

This is the one wording. Each of the five places S5 names carries it, wrapped as its file wraps.

```text
the ways out: a commit on the run's branch outside the memory root, which starts a new count; a change on
the default branch, merged in, to the grader of every leg named, which starts a new count at most
flow.route-backs times; the owner raising flow.route-backs on the default branch; or the run's own abort.
A leg's grader is its manifest row, the directory of a script it runs, and each root file that script
names: a fix merged from the default branch outside them starts no new count
```

In `tools/unattended/STOPS.template.md` it replaces the two sentences from "The ways out are a commit" to
"starts no new count", and the fact's form above it is updated. In `help/loop.md` it joins the paragraph
that opens "Contention draws nothing". That paragraph also says that an unattended close counts the bars
blocked only by flaked or contended legs, per product state, against `flow.route-backs`. It says that past
the limit the close starts no bar and files one ask per leg. The key's two effects stand side by side.

### The limit rule reads code (M3)

In `derive_passed_limits`, a named constant resolves when the file, with every line whose first non-blank
character is `#` left out, holds `NAME=`, `NAME+=`, `$NAME` or `${NAME`, the name whole. Probed in memory on
2026-12-23, that accepts line 225 of `tools/push-main.sh`, refuses the file with line 225 dropped, and
refuses the name `the`. No other limit in `tools/loop/loop.toml` has this form. A name used only in a
trailing comment or a printed string still resolves, and the module's docstring says so. The docstring,
`help/loop.md` and `tools/loop/README.md` say that the script must use the constant.

### The plants (M6, M3)

Each plant uses the stage that `limit-declared` uses. The review lists seven refusals and one passing case
for M6, and the comment case for M3. The last two refusals in the table are branches of the same function
that its list leaves out. They are added so that every refusal is planted.

| Plant | What it stages | Owes |
|---|---|---|
| `limit-comment-only` | a script naming the constant in a comment alone | refused |
| `limit-no-name` | a script without the constant | refused |
| `limit-no-file` | a script that does not exist | refused |
| `limit-no-on-limit` | no `on-limit` | refused |
| `limit-on-limit-limited` | an `on-limit` that `limits` holds | refused |
| `limit-on-limit-waits` | an `on-limit` in `waits`, with a valid `deadline` and `on-deadline` | refused |
| `limit-no-outcome` | a `limits` key that is no outcome, the retry route left unlimited | refused |
| `limit-wrong-type` | `policy.flow.wait-ceiling` | refused |
| `limit-no-table` | `limits` as a string | refused |
| `limit-bad-form` | a limit in neither form | refused |
| `limit-build-form` | a missing script, over a build's composition with `gov` unset | no finding |

"Refused" is exactly one `counted` finding on the stage's cycle and one `limit` finding on its exit item, as
`limit-unread` owes. A scratch run of the function on 2026-12-23 gave those findings for each of them but
`limit-comment-only`, which passes today. The first three plants set `gov`, since the file lookup runs only
there. The tool root the rule reads becomes a module constant, which the first two plants point at a scratch
directory for the call.

### The fixture's runner (M5)

The `laps` fixture joins an existing suite, `run-gates.gov.test.sh`, which already runs another module's
fixtures in a loop. The loop reads the names from `FIXTURES` and never types them, and counts one assertion
each. All 17 entries pass today, with and without a git identity, in 19.2 s together against 1.7 s for `laps`
alone (PINNED, node d, 2026-12-23). The sixteen others are the routing, the selection and the
quarantine of every bar, and nothing else runs them, so the loop takes them all. `FLOOR_ASSERTIONS` rises
from 81 to 98, so an entry that disappears turns the suite red. The suite is a held leg, so it runs in the
daily held job and not at each push.

### The two probes

Both run from the repository top. The first observes the moved comparator, the second the one wording.

```bash
bash -c '. tools/run-gates/lib-attribute.sh
a=$(printf "bash\037tools/push-main.sh"); b=$(printf "bash\037tools/lexicon/adopt-lexicon.sh")
derive_comparator "$a" "" HEAD "$(printf "help/loop.md\ntools/loop/budget.py")"; echo
derive_comparator "$a" "" HEAD help/loop.md; echo
derive_comparator "$b" "" HEAD .lexicon.conf; echo'
```

```python
import pathlib, re
def squeeze(t): return " ".join(t.replace("`", "").split())
def read(p): return pathlib.Path(p).read_text(encoding="utf-8")
spec = read("memory/builds/dMendedMail/spec/2026-12-23-spec-TOOL-dMendedMail-16.md")
wording = squeeze(re.search(r"text\n(the ways out: .*?)\n`{3}", spec, re.S).group(1))
print(*[squeeze(read(p)).count(wording) for p in (
    "tools/unattended/unattended.sh", "tools/run-gates/verdict_flow.py", "tools/unattended/STOPS.template.md",
    "memory/guides/UNATTENDED-STOPS.md", "help/loop.md")])
```

### Inventory

| Identifier | Cell |
|---|---|
| `derive_lap_base`, `derive_lap_count`, `derive_grader_change` | python functions |
| `check_constant_used` | python function |
| `build_limit_root` in `tools/loop/termination.py`, the scratch tool root the first two plants read | python function |
| `build_ih_laps` in `tools/unattended/unattended.test.sh`, which seeds the fixture of the driver's new lap block | shell function |
| the eleven plant names above | plant names, no cell |

### Files touched (estimate)

- `tools/run-gates/verdict_flow.py`
- `tools/run-gates/run-gates.sh`
- `tools/run-gates/lib-attribute.sh`
- `tools/run-gates/run-gates.gov.test.sh`
- `tools/run-gates/README.md`
- `tools/run-gates/selftest-budgets.txt`: `plants=29` on the `loop termination` row; the `run-gates gov
  canary` row and the rows of driver shards 7/8 and 8/8 re-priced from each new arm's reading alone
- `tools/loop/termination.py`
- `tools/loop/README.md`
- `help/loop.md`: the plant list, the limit form and the contention paragraph
- `tools/unattended/unattended.sh`
- `tools/unattended/unattended.test.sh`
- `tools/unattended/STOPS.template.md`
- `memory/guides/UNATTENDED-STOPS.md`, its rendered copy
- `memory/guides/SESSION-KICKOFF.md`: its `last-audit` line alone, stamped with the pass's time and base,
  since the manifest's `watch:` line holds the runner
- `memory/map/generated/symbols.json`, written by its generator
- `memory/project/code-purpose-pending.txt`, only where a new function carries no docstring
- `memory/project/shell-role.txt` and `memory/project/spawn-idiom-sites.txt`, under a widen record of this
  unit where a file's shell grows; the runner's rows fall by what moves out

### Alternatives rejected

- **One bar per product change on the default branch**, the review's other fix for M2. The brief rejects it,
  because it ties the limit to that branch's rate.
- **A python copy of the comparator.** It leaves the runner alone, but two copies of one file set drift, and
  the charter asks for the shared function at the second use.
- **Storing R as advertised.** Where HEAD lags R, a fix already on R would be stored as seen before it was
  merged, and merging it would then restart nothing.
- **New fields after the run id.** The old reader would refuse the fact, so a revert would strand the run.

## 5. Production-readiness checklist

- security — the limit is still read at the advertised tip, and a run cannot change the default branch
  before it lands, so it cannot restart its own count that way. No new write path.
- perf / scale — one more git call per close. Past the limit, one bash call per spent leg, 0.2 s at most in
  a scratch probe (PINNED, node d, 2026-12-23).
- error / empty / loading states — an old fact, a missing row and an unchanged base all keep the count. A
  failed read is refused by name and starts no bar.
- observability — the driver prints each `restart` line, and the fact keeps the base and the restarts.
- risks — the diff edits `run-gates.sh` and `lib-attribute.sh`, both in the list of files that make the
  runner read every red as the run's own. So at this build's landing an inherited red also blocks. The
  comparator serves every attributed bar, and only the held `run-gates canary` observes it inside a bar, so
  that leg is named OWED.
- testing — AC1 to AC8 are direct probes. §7 names the arms.
- migration — none is run. The fact reads in both directions, and reverting the commit restores today's
  behaviour.
- user docs — `help/loop.md` (S5, S6, S7).

## 6. Acceptance criteria

- **AC1** — When the lap block of the driver's suite is cut out with its `run_ih` fixture
  and run alone, it prints no `FAIL`. Under `every-red`, a close with `IH_VERDICT=ENVIRONMENT IH_FLAKE=1`
  leaves a `gate-laps` fact of count 1 beside its `hold · inherited-red` line, and a close with
  `IH_VERDICT=INHERITED` and no flake prints `laps  none` and leaves no fact.
  Red when: the driver writes the lap for `other` alone, which is today's line.
  permission: the suite itself may not run in this pass, so the arm's run inside it is OWED.
- **AC2** — When `python tools/run-gates/verdict_flow.py --fixture laps` runs, it exits 0 over today's cases
  and these. With the count past a limit of 3, a merged change on the default branch to the leg's manifest
  row, to a file beside its script, or to a root file its script names each prints `laps  0 of 3` and a
  `restart  1 of 3` line, and exits 0. Each of these exits 3: a merged change to an unrelated file, a grader
  change not yet merged, a change to the grader of one of two spent legs, an old-form fact over a merged
  grader change, and a fact whose restarts are at 3. A lap after a restart leaves count 1, the new base and
  restarts 1. With `flow.route-backs` raised to 4 at R, a count of 4 exits 0.
  Red when: the restart ignores its base, so the same change serves again, or it drops one of the three
  sources of the grader.
- **AC3** — When the first probe of §4 "The two probes" runs, it prints `tools/loop/budget.py`, an empty line,
  then `.lexicon.conf`. And `grep -c '^derive_comparator() {'` over the runner and over
  `tools/run-gates/lib-attribute.sh` prints 0 for the runner and 1 for the library.
  Red when: the function still reads the runner's globals, or a second copy stays behind.
- **AC4** — When the second probe of §4 "The two probes" runs, it prints `1 1 1 1 1`; and
  `grep -n "one ask per leg" help/loop.md` names a line of the paragraph that opens "Contention draws
  nothing".
  Red when: one place keeps the old promise, that any commit fixing the leg starts a new count.
- **AC5** — When `python tools/loop/termination.py --fixture --plant <case>` runs for each of the eleven
  plants of §4 "The plants", each exits 0 and closes `held`.
  Red when: the rule searches the whole file text, which misses `limit-comment-only`, or passes every named
  constant and never checks `on-limit`, which misses each of those plants.
- **AC6** — When `python tools/loop/termination.py check` runs, it exits 0 with no finding, so the `stale`
  limit on `GOV_PUSH_MAIN_MAX_RETRIES` still resolves from the lander's code.
  Red when: the stricter form refuses `${GOV_PUSH_MAIN_MAX_RETRIES:-3}`.
- **AC7** — When the new loop of the gov canary suite is cut out and run alone, it runs
  every name in `FIXTURES` and sets no failure. With `n <= int(value)` changed to `n < int(value)` in a
  scratch copy of the kit, it names the fixture `laps` and fails.
  Red when: the loop types its names, so a new fixture is never run.
  figure: 17 names today, DERIVED from `FIXTURES` at observation.
- **AC8** — When the in-place arm of the driver's suite is cut out with its
  `init_declared_merge` fixture and run alone, it prints no `FAIL`. With `gate-laps: - 4 planted · x leg`
  committed in `RUN.md` and the hook answering `full`, the stub bar leaves no `barenv.txt` and the output
  names `laps  4 of 3`. With the hook answering `covered`, the output has no `laps  ` line and the close is
  met without a bar.
  Red when: the in-place call of `check_gate_laps` is deleted, or its `covered` guard is inverted.
  permission: the suite itself may not run in this pass, so the arm's run inside it is OWED.

## 7. Gates

`loop termination` · `run-gates gov canary` · `run-gates canary` · `run-gates evidence` · `lexicon naming predicates` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test` · `govkit selftest` · `docs` · `every held leg is budgeted, every budget row resolves`

The held legs run only on the owner's typed opt-in, else each is named OWED. No unattended suite runs in
this build, so its two arms are cut out, run alone and named OWED.

New arm: tools/run-gates/run-gates.gov.test.sh · covers AC2 AC7 · each entry of `FIXTURES`, seen red with the limit's comparison off by one · `FLOOR_ASSERTIONS` 81 to 98
New arm: tools/loop/termination.py · covers AC5 · the eleven plants, `limit-comment-only` seen red on today's search, and each other refusal with its own branch dropped · none
New arm: tools/unattended/unattended.test.sh · covers AC1 · a flake classed ENVIRONMENT under `every-red`, seen red with the lap written for `other` alone · the suite's own floor, where it carries one
New arm: tools/unattended/unattended.test.sh · covers AC8 · an in-place close past the limit, seen red with the in-place call alone removed · the suite's own floor, where it carries one

## 8. Open questions

- **F1 — What ends the restarts when the default branch keeps changing a leg's grader?** The brief says the
  count restarts only on a grader change, and that the limit must not follow that branch's rate. For a
  script directly under `tools/` the grader is all of `tools/`, so the change alone comes often.
  - (a) Count the restarts in the fact and stop at `flow.route-backs`. It costs one number and adds no key.
  - (b) Rely on the grader change alone. For those legs it is close to the option the brief rejected.
  - (c) Leave the directory out for a script directly under `tools/`. The file set would then differ from
    the one the attribution uses, which this unit is told to reuse.
  - Recommendation (a). It keeps the file set and gives a fixed number of bars.

  RESOLVED (agent, 2026-12-23, delegated): (a), under `handoff.py owner-question --kind fork`, which printed
  `resolve`. The ranking leaves out (b) and (c), because each breaks a decision the brief or the hand-off
  already made.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 · folds `2026-12-23-build-TOOL-dMendedMail-16-deviation-13`, the Inventory
  naming the two fixture helpers `build_limit_root` and `build_ih_laps`, and
  `2026-12-23-build-TOOL-dMendedMail-16-deviation-14`, Files touched naming the kickoff manifest's stamp.

## 10. Reuse audit

No scout record of dMendedMail names this unit, so the seams were found by reading. This unit extends
`cmd_laps`, `derive_lap_state` and `run_fixture_laps` of TOOL-dMendedMail-15, and reuses `check_row_changed`,
`derive_manifest_rel` and `read_policy_at` in `tools/run-gates/verdict_flow.py`, `resolve_bash` in
`tools/run-gates/profile_bar.py`, and the runner's `derive_comparator`. The loop of S8 copies the shape of the
`verdict_backends.py` loop in the same suite, and the plants extend `PLANTS` in `tools/loop/termination.py`.
For the restart itself no existing seam fits: `derive_quarantine_at` releases a quarantine on a row
change or enough greens, reads the asks at R, and knows nothing of a run's bars. The query below returned
TOOL-dWitnessedBar-8 and TOOL-dWitnessedBar-30, that quarantine, and TOOL-dEarlyRed-5, the cache keyed on a
leg's row and script, and no other count of bars.

Recall terms used: `python tools/memory-recall/query.py "how does a contention lap count restart when a leg's grader changes on the default branch" --terms "contention lap gate-laps flow.route-backs comparator derive_comparator grader KF3 INHERITED ENVIRONMENT flake quarantine release check_row_changed"`
