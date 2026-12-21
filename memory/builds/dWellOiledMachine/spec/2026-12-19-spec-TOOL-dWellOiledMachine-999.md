# TOOL-dWellOiledMachine-999 — the closing review's round 2 minors: one guard, three missing arms, one budget row and one corrected sentence

**Status:** CLOSED · rev-1 · 2026-12-19 · node a · Tier-2 · base 1304074ed · streams tooling · order 91 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-999-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-999-acceptance-ledger.md) | journal | — |
| [2026-12-19-build-TOOL-dWellOiledMachine-999-widen-88.md](../build/2026-12-19-build-TOOL-dWellOiledMachine-999-widen-88.md) | widen | — |
| [2026-12-19-build-TOOL-dWellOiledMachine-999-widen-89.md](../build/2026-12-19-build-TOOL-dWellOiledMachine-999-widen-89.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-999-deviation-1636.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-999-deviation-1636.md) | deviation | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-999-1-prompt-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-999-1-prompt-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-999-3-spec-writer.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-999-3-spec-writer.md) | log | — |
| [2026-12-19-prompt-TOOL-dWellOiledMachine-999-adopt-brief.md](../prompts/2026-12-19-prompt-TOOL-dWellOiledMachine-999-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Round 2 of the closing diff review
(`2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2`) confirmed two MEDIUM and four LOW
findings over units 994 to 998, none of them wrong runtime behaviour.
`doc.build-method#m4-the-spec-audit-owed-only-where-the-build-or-its-project-declares-it`
batches a diff review's minors into one unit, and this is that unit. Each item is closed here by the
fix the report gives as binding:

| Item | What was wrong | Closed by |
|---|---|---|
| M1 | the bindings leg's guard omits kits its fixture reaches | S1, S2 |
| M2 | no arm tests the brace half of the PowerShell operator set | S3 |
| L1 | one raising case ends the whole door fixture run | S4, S5, S6 |
| L2 | the workspace leg's budget row prices six plants of eight | S7 |
| L3 | the named-branch start refusal runs in no fixture | S8 |
| L4 | spec 997 says it is last in build order, and it is not | S9 |

## 2. Scope (IN)

- **S1** — M1, the guard. The `[[gate_leg]]` row 'runtime bindings fixtures' in `tools/runtime/kit.toml`
  gains `"{prefix}/memory-tree/"`, `"{prefix}/playbook/"`, `"{prefix}/policy/"` and
  `"{kit}/redaction.tsv"`. Every entry there today stays. The comment above the row says where each half
  of the list comes from: the Python closure from `py_reads.py --guards "<leg>"`, and what a subprocess
  reaches from the `resolve_kit_dir` homes of the shell and Python files the fixture runs, read by hand.
  §4 "What the bindings fixture reaches" says why the three kits are all of them, and §8 F1 why the
  fourth entry joins them. Observed by AC1 and AC2.
- **S2** — M1, the render. `tools/gate-legs.json` is re-rendered by
  `python tools/run-gates/leg_factory.py --write`, never by hand
  (`tools/run-gates/README.md@365ed8596d6b:1399`). It is a watched path of
  `memory/guides/SESSION-KICKOFF.md` (`memory/guides/SESSION-KICKOFF.md@903eb68e24bf:7`), so the same
  commit re-stamps that file's `last-audit` line. Observed by AC1 and AC2.
- **S3** — M2. The probe tuple of `tools/runtime/act_binding.py#run_plant_shell` gains
  the script-block probe §4 "The brace probe" spells, and the matching loop in
  `tools/runtime/dispatch.test.sh` gains the same string. The operator set itself does not change.
  Observed by AC3.
- **S4** — L1, the loop. The run-every-case loop of `tools/memory-tree/door_fixture.py#main` moves into
  a function `run_cases(cases, verb, closing)`, which returns the missed count. It catches `Exception`
  for each case, as the sibling fixtures do (`tools/runtime/graph_fixture.py#run_fixture`). The case
  prints as `raised <type>`, counts as MISSED, and the loop goes on. The count line prints where more
  than one case ran, so a `--case` run prints what it prints today. Observed by AC4.
- **S5** — L1, the arm. `tools/memory-tree/door_fixture.py` gains the case `raised-case`, the function
  `check_raised_case`, which `check_case` answers before it builds a world. §4 "The raising case" states
  it. Observed by AC4.
- **S6** — L1, the class record. A new `kind: class` record,
  `memory/gotchas/one-raising-case-ends-the-whole-run.md`, says a run-all loop that names its exception
  types ends at the first type it does not name. Its body anchors `tools/memory-tree/door_fixture.py`.
  `INDEX.md` is rendered by `gotchas.py --write`. The record's file name joins the `gotcha-classes` list
  of `memory/map/features/memory-tree-hygiene.md`, and
  `python tools/codebase-map/gen_map.py --write` re-renders the map. Observed by AC5.
- **S7** — L2. The 'runtime workspace fixtures' row of `tools/run-gates/selftest-budgets.txt` reads a
  budget of 97 and the reason §4 "The budget row" spells, marked MEASUREMENT OWED until the close reads
  the leg. Observed by AC6.
- **S8** — L3. `tools/runtime/workspace.py#run_plant_remote` calls `resolve_build_branch` once more in
  the `headless` clone, with `GOV_DEFAULT_BRANCH` set to `nosuch` for that call alone. The plant holds
  only where the refusal names `neither refs/remotes/origin/nosuch nor refs/heads/nosuch`, and its
  existing check that the clone holds no build branch is read after the call. The plant's detail line
  and docstring name the new case. Observed by AC7.
- **S9** — L4, the correction, which is this text and no edit. §4 "The sentence in spec 997" states it.
  Observed by AC8.

## 3. Non-goals (OUT)

- No edit to any CLOSED spec (P19). The generated records region of a CLOSED spec is the index
  generator's, and it still gains rows.
- **No shell-home reader in `tools/run-gates/py_reads.py`**, the report's wider check for M1. It would
  red 'runtime selftest', whose guard this unit may not touch, and many more legs on arrival. §8 F2
  decides it.
- No change to the guard of 'runtime selftest'. The report's three refuted findings concern that guard.
- No change to the guards of the session-binding, workspace and commit-keys legs. The report confirms no
  finding on them.
- No extension of `check_plant_tokens` in `tools/run-gates/run-selftests.sh` to modules outside the loop
  kit, the report's left-shift for L2. The binding fix is the one row, and the extension is a gate of its
  own that grades rows no finding names.
- No records check that an ask stays open while a roster unit of its build is open, the report's
  left-shift for L4. It is a new verdict over every build's asks.
- No change to what `resolve_build_branch`, `checkAllowance` or any door rule does.
- No new leg for `tools/runtime/dispatch.test.sh`. §7 says what that costs.

### Edges

- **consumes-from** external — the closing review round 2, `2026-12-19-review-TOOL-dWellOiledMachine-994-closing-diff-round2`, whose six confirmed items this unit carries
- **hands-off** external — the reader of `resolve_kit_dir` homes reached through a subprocess, which first needs each leg it would red widened or listed
- **hands-off** external — the reading of 'runtime workspace fixtures' that replaces S7's figure, which the main loop takes once at the close

## 4. Design

### What the bindings fixture reaches

Read at base 1304074ed, 2026-12-19. The fixture runs four kinds of child: git, `bindings.sh`, a copy of
`bindings.py --check`, and the bash probe of `hosts.resolve_bash`. These are the sibling homes they and
the parent reach:

| Reached | From | Kit |
|---|---|---|
| `gov_record.py`, run as the record door | `tools/runtime/bindings.py#run_fixture_shell` sets `GOV_DOOR_SCRIPT` | memory-tree |
| `edges.toml` | `tools/runtime/bindings.py#read_key_table` | playbook |
| `policy-shim.sh get trace.identity`, which runs `policy.py` | `tools/runtime/bindings.sh@26000158ba69:930`, run at `:949` | policy |
| `secret_scan.py payload binding` | `tools/memory-tree/gov_record.py#check_payload_shape`, in the door | runtime |

**The three kits are all the sibling kits.** Each child was followed one step further:

- The door's other sibling reads are `read_writer_binding` (runtime) and `read_build_holder` (loop).
  Neither runs here. `refs/gov/bindings/` is in `FLEET_NAMESPACES`, so `run_door` takes
  `check_fleet_writer`, which reads no session and no lease.
- `policy.py get` resolves the loop, roles, runtime and memory-tree kits on other paths only: a
  `--build` read, a role model, a point-registry value, the design configuration. The fixture's policy
  file holds `trace.identity` alone.
- `bindings.sh` resolves the policy kit a second time inside its `resolve_python` copy, on the path
  where no python was found. `hosts.py` resolves the unattended kit in its tick read, which
  `resolve_bash` does not call. The fixture runs no `session-binding.sh`.

An audit hook on `open` and `subprocess.Popen` agrees. It ran over `policy.py get trace.identity`,
`policy.validate` of the fixture's policy text, the door on a planted binding commit, the payload scan
and `read_key_table`. The files it listed lie in the memory-tree, playbook, policy and runtime kits,
beside the install receipt every kit resolver reads (PINNED 2026-12-19).

**One more file is outside the guard, in the runtime kit itself.** The payload scan reads
`redaction.tsv` through `tools/runtime/redaction.py#TABLE_NAME`, and a table that does not read refuses
every binding write. The row names its own kit's files one by one, so no directory entry covers it.

The three directories are already broad, carried by 31, 24 and 27 legs, and `redaction.tsv` by none
(PINNED 2026-12-19). So no guard crosses the spec-token checker's breadth floor.

### The brace probe

The tuple gains `("PowerShell", "git log {Remove-Item x}")`, and the loop gains the word
`'PowerShell git log {Remove-Item x}'`.

Over the three probes, the shipped `POWERSHELL_COMPOUND_RE` matches all. With `{}` taken out of the set
it still matches `git log (Remove-Item x)` and `git log @(iex x)`, and it misses
`git log {Remove-Item x}` (PINNED 2026-12-19, both expressions run in node). So the new probe is the
only one that sees the brace half. The string holds no quote or backslash, so it passes through
`render_payload`'s `%s` and the loop's word split unchanged.

### The raising case

`check_raised_case` writes a copy of this kit's `gov-claim.sh` to a scratch directory, with the
`# >>> gov_ref_sh` marker line taken out. For the length of the call it points `BLOCK_COPIES` at that
copy alone, by its absolute path, which `resolve_kit_dir`'s probe joins unchanged. It then calls
`run_cases(("unwired", "namespace-coverage", "host-parity"), "", "")` with stdout captured. The first two
cases meet `text.index` and raise `ValueError`. The third reads no block and holds. `BLOCK_COPIES` and
the scratch directory are put back in a `finally` block. Three facts are checked:

- `unwired` and `namespace-coverage` each print `raised ValueError` and `MISSED`;
- `host-parity`, after them, prints `held`;
- the count line reads `3 case(s) · 2 missed`.

An exception leaving `run_cases` is itself a miss, `the run ended at <type>`. So the staged break shows
as one MISSED case, not as the traceback the finding describes.

The shape was run in scratch against the real `check_case`. With `Exception` caught, it printed
`3 case(s) · 2 missed` and `host-parity` held. With today's tuple the run ended at `ValueError` in
`unwired` (PINNED 2026-12-19). `unwired` takes about 16 s and `host-parity` about 2 s (PINNED
2026-12-19), inside the 'record door fixtures' ceiling of 1200 s. That leg's own budget row is already
marked MEASUREMENT OWED, so the close's reading covers the new case.

### The budget row

The row's budget reads 97 and its reason reads, on one line:

```
ESTIMATE, not a reading: a pass may not run the leg. Six of its eight plants run together by direct CLI on node a 2026-12-07 read 55.3 s (PINNED 2026-12-07), the queue plant's forty commits 15.0 s of it alone; TOOL-dWellOiledMachine-997 added remote, about 3 s, and build-sweep, about 6 s, and TOOL-dWellOiledMachine-999 one call in remote, 0.31 s (PINNED 2026-12-19), so the eight plants read about 64.6 s (DERIVED); x1.5 rounded up is 97, under the leg's 180 s ceiling. MEASUREMENT OWED (TOOL-dWellOiledMachine-999 S7): the main loop measures the leg once at the close, since a pass runs no suite; that reading x1.5, rounded up, replaces 97 here with the reading and its date in this reason. TOOL-dWellOiledMachine-11
```

The wording of the mark is the one unit 995's rows use. The two middle figures are unit 997's ledger's.

### The named-branch refusal

```python
os.environ["GOV_DEFAULT_BRANCH"] = "nosuch"
try:
    named = read_fx_refusal(resolve_build_branch, headless, FX_BUILD)
finally:
    del os.environ["GOV_DEFAULT_BRANCH"]   # the calls below and the later plants read it too
```

The call follows `start` and comes before `made` is read. Run in a scratch clone built by the same
helpers, it refused with `neither refs/remotes/origin/nosuch nor refs/heads/nosuch names a commit` in
0.31 s and left no build branch (PINNED 2026-12-19).

### The sentence in spec 997

Spec 997's §1 says "this unit is last in build order", and gives that as the reason its header carries
the `closes` link for TOOL-dWellOiledMachine-62. **That sentence is false, and this is its correction.**
Spec 997 was written as the last unit. Unit 998 was adopted after it, at commit `70737e988`, shares its
order 90, and went CLOSED at `1304074ed`. This unit was adopted after both, at order 91, and is the last.

The link stays where it is. Spec 997 is CLOSED and frozen, and an ask closes through any one CLOSED spec
whose header links it so. Units 998 and 999 carry `advances`, which moves the ask without closing it.
So the ask reads CLOSED by 997 today, and it goes on reading CLOSED while this unit is open. That reading
therefore says nothing about 998 or 999. The other half of the ask's acceptance, every roster unit
CLOSED, is read from the specs' own headers. AC8 makes both observations, and neither needs an edit to a
CLOSED spec.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `run_cases` | Python function, `tools/memory-tree/door_fixture.py` | `py.function`, OK |
| `check_raised_case` | Python function, `tools/memory-tree/door_fixture.py` | `py.function`, OK |
| `raised-case` | a `CASES` member, a `--case` value | none |
| `one-raising-case-ends-the-whole-run` | gotcha class name, the report's `new:` slug | none |

The verdicts are `python tools/lexicon/lexicon.py --suggest <name> --as py.function`, 2026-12-19.

### Files touched (estimate)

- S1: `tools/runtime/kit.toml`
- S2: `tools/gate-legs.json`, rendered by `leg_factory.py --write`, and
  `memory/guides/SESSION-KICKOFF.md`, its `last-audit` line re-stamped in the same commit
- S3: `tools/runtime/act_binding.py`, `tools/runtime/dispatch.test.sh`
- S4, S5: `tools/memory-tree/door_fixture.py`
- S6: `memory/gotchas/one-raising-case-ends-the-whole-run.md`, `memory/gotchas/INDEX.md`
- S6, the claim: `memory/map/features/memory-tree-hygiene.md`, and its renders
  `memory/map/generated/MAP.md`, `memory/map/generated/CARDS.md` and
  `memory/map/generated/inventories.json`
- S5, the new functions' render: `memory/map/generated/symbols.json`
- S7: `tools/run-gates/selftest-budgets.txt`
- S8: `tools/runtime/workspace.py`
- S9: none

### Alternatives rejected

- **The finder's fix for M1**, judged INSTANCE-ONLY by the skeptic. It names the memory-tree and playbook
  kits and misses the policy kit, which only `bindings.sh` resolves.
- **`{kit}/` in place of the bindings row's exact files.** It would cover `redaction.tsv`, and also run
  the leg on every edit to the runtime kit. Spec 996 chose exact files for this row.
- **`ValueError` added to the door loop's tuple.** It cures the two cited calls and leaves the next
  unnamed type to end the run.
- **The raising arm in a child process**, as `--door-closing` is run. It needs a hidden argument, and the
  swap lasts one call in this process anyway.

## 5. Production-readiness checklist

- security — S3 adds an arm for a refusal that keeps a script block from running unasked. No grant, write
  path or operator set changes.
- perf / scale — the bindings leg runs on more edits, under its 180 s ceiling. The door leg gains about
  18 s, and the workspace leg 0.31 s.
- error / empty / loading states — a raising door case is a named miss, and the cases after it run.
- observability — the door run always ends in its count line.
- risks — S4 also catches an error in the fixture's own code. It is counted MISSED and the run exits 1, so
  nothing passes by it. `KeyboardInterrupt` is no `Exception` and still ends the run.
- testing — the criteria in §6 and the arms in §7.
- migration — N/A — no stored data changes shape.
- user docs — N/A — no page under `help/` names these fixtures, the guard or the budget row.

## 6. Acceptance criteria

- **AC1** — When
  `python -c "import json,sys; g={l['name']: l['guard'] for l in json.load(open(sys.argv[1], encoding='utf-8')) if l.get('guard')}['runtime bindings fixtures']; print(*(e in g for e in ('{prefix}/memory-tree/', '{prefix}/playbook/', '{prefix}/policy/', '{prefix}/runtime/redaction.tsv')), len(g))" tools/gate-legs.json`
  runs, it prints `True True True True 15`.
  Red when: an entry is missing from the row or the render, or one of the eleven entries of today is
  lost. Before this unit it prints `False False False False 11`.
  figure: 11 is PINNED 2026-12-19 at base 1304074ed.
- **AC2** — When `python tools/run-gates/leg_factory.py --check` runs, it exits 0 and prints a `fresh`
  line. When `python tools/run-gates/py_reads.py --guards "runtime bindings fixtures"` runs, it exits 0
  and prints no `py-reads: RED guard` line.
  Red when: `tools/gate-legs.json` is edited by hand or not re-rendered, or the rewritten row loses a
  module of the Python closure.
- **AC3** — When `python tools/runtime/act_binding.py --fixture --plant shell` runs, it exits 0 and prints
  an `ok` line for `PowerShell git log {Remove-Item x} is denied ending rule shell-allow`. With `{}` taken
  out of `POWERSHELL_COMPOUND_RE` in the working tree, that line alone reads as failed and the run exits
  1; `git checkout -- tools/runtime/dispatch.js` puts the set back. And
  `git grep -c "git log {Remove-Item x}" -- tools/runtime/act_binding.py tools/runtime/dispatch.test.sh`
  prints both files with a count of 1.
  Red when: the new probe is absent, or carries a `(` that the rest of the set refuses for it.
- **AC4** — When `python tools/memory-tree/door_fixture.py --case raised-case` runs, it exits 0 and its
  last line reads `door-fixture: raised-case · held · exit 0`. With the `except` in `run_cases` set back
  to `(OSError, LookupError, subprocess.SubprocessError)` in the working tree, the same run exits 1 and
  prints a `raised-case · miss` line naming `ValueError`.
  Red when: the loop names its exception types again, so `host-parity` and the count line never print.
  cost: about 18 s a run.
- **AC5** — When `python tools/memory-tree/gotchas.py --for-paths tools/memory-tree/door_fixture.py` runs,
  it lists `one-raising-case-ends-the-whole-run`. And
  `grep -l "one-raising-case-ends-the-whole-run" memory/gotchas/INDEX.md memory/map/features/memory-tree-hygiene.md memory/map/generated/MAP.md memory/map/generated/inventories.json`
  prints all four paths. And `grep -c "check_raised_case" memory/map/generated/symbols.json` prints a
  count above 0.
  Red when: the record anchors no path of the fixture, no dossier carries the class, or a render is stale.
- **AC6** — When
  `awk -F'\t' '$1 == "runtime workspace fixtures" {print $2, ($4 ~ /eight plants/), ($4 ~ /MEASUREMENT OWED .TOOL-dWellOiledMachine-999 S7/)}' tools/run-gates/selftest-budgets.txt`
  runs, it prints `97 1 1`.
  Red when: the row still prices six plants, or hides that its figure is an estimate. Before this unit it
  prints `83 0 0`.
  figure: 97 is DERIVED from the readings §4 names, and holds until the close's reading replaces it.
- **AC7** — When `python tools/runtime/workspace.py --fixture --plant remote` runs, it prints a line
  opening `PASS remote` whose detail holds `neither refs/remotes/origin/nosuch nor refs/heads/nosuch`.
  With the raise in `resolve_build_branch` made conditional on `not branch` in the working tree, the same
  run prints `FAIL remote` and names a build branch left in `b`.
  Red when: the named-branch case starts the build branch at `HEAD` again.
- **AC8** — When `python tools/memory-tree/gen_build_index.py --asks TOOL-dWellOiledMachine-62 --tsv` runs,
  its `ask` row's third field reads `CLOSED` and its fourth reads `TOOL-dWellOiledMachine-997`. When
  `grep -LE "^\*\*Status:\*\* (CLOSED|WONTDO|DEFERRED)" memory/builds/dWellOiledMachine/spec/*.md` runs, it
  prints this spec's path alone while this unit is open, and nothing once it is CLOSED. And every line
  `git diff -U0 1304074ed -- memory/builds/dWellOiledMachine/spec/2026-12-19-spec-TOOL-dWellOiledMachine-997.md memory/builds/dWellOiledMachine/spec/2026-12-19-spec-TOOL-dWellOiledMachine-998.md | grep -E "^[-+][^-+]"`
  prints opens `+| [`, a row of the generated records region.
  Red when: the correction is made by editing a CLOSED spec's header or text, or another roster unit is
  still open when the ask is read as met.

## 7. Gates

`runtime bindings fixtures` · `runtime selftest` · `runtime workspace fixtures` · `runtime session-binding fixtures` · `commit-keys selftest` · `record door fixtures` · `python reads (a name never bound, an import outside its guard)` · `gate-leg conformance` · `govkit selfcheck` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `policy fixtures` · `gotchas selftest` · `codebase-map gate coverage` · `codebase-map kit selftest` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/runtime/act_binding.py · covers AC3 · the `git log {Remove-Item x}` probe of the `shell` plant, red alone while `{}` is out of `POWERSHELL_COMPOUND_RE` · none
New arm: tools/runtime/dispatch.test.sh · covers none · the same string in the PowerShell allowance loop, red under the same break · none
New arm: tools/memory-tree/door_fixture.py · covers AC4 · the `raised-case` case: a kit copy without the `# >>> gov_ref_sh` marker, red while the loop names its exception types · none
New arm: tools/runtime/workspace.py · covers AC7 · the `remote` plant's call under `GOV_DEFAULT_BRANCH=nosuch`, red while the raise is conditional on `not branch` · none

What these gates do not check:

- No leg of `tools/gate-legs.json` names `tools/runtime/dispatch.test.sh`, in an argv or a guard (read
  2026-12-19). The `act_binding.py` row is the one a leg runs, through 'runtime selftest', so the loop's
  row is observed only when somebody runs that suite.
- Nothing grades the four entries S1 adds. `py_reads.py --guards` reads no subprocess target and no data
  file, so a kit a shell child resolves tomorrow is a gap nothing reds. The class record
  `memory/gotchas/held-suite-guard-misses-a-sibling-kit.md` is the check until a reader exists.
- Nothing grades the budget row's plant count, and nothing stops a later adopted unit from making a
  "last unit" sentence false again.

## 8. Open questions

- **FACT-QUESTION · F1 — Are the report's three kits all that the bindings guard omits (S1)?** The probe
  is §4's: each child's `resolve_kit_dir` homes read to the end, and an audit hook over the files each
  child opens. It can answer no, since a fourth kit or file would be listed as the first three are.
  It found no fourth kit, and one more file, the runtime kit's own `redaction.tsv`.
  (a) The three directories, and that file. (b) The three directories alone, which leaves a file the
  fixture's verdict rests on outside the guard, the defect M1 names.
  RESOLVED (agent, 2026-12-19, delegated): (a), by the probe above. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Does this unit build the shell-home reader in `py_reads.py`?** (a) Leave it out, and hand it off.
  (b) Build it: `--guards` reports each literal `resolve_kit_dir` home that a guarded leg's Python or
  shell files name and its guard does not cover. A scratch scan of each guarded leg's entry file, and of
  the shell files its guard names, found 36 legs of 90 with such a gap (PINNED 2026-12-19). Many of the
  36 are the policy home inside the inlined `resolve_python` copy, so the reader also needs a rule for
  inlined blocks. 'runtime selftest' is one of the 36, through the unattended kit. Under (b) the
  'python reads' leg goes red until that guard is widened, and §3 keeps this unit off it, so veto 1
  discards (b).
  RESOLVED (agent, 2026-12-19, delegated): (a), the one option that survives M3's vetoes.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-19 · initial draft, by the brief 2026-12-19-prompt-TOOL-dWellOiledMachine-999-adopt-brief:
  round 2's items M1, M2 and L1 to L4 as S1 to S9.

## 10. Reuse audit

The seams extended: the 'runtime bindings fixtures' row of `tools/runtime/kit.toml`, rendered by
`tools/run-gates/leg_factory.py --write` as units 996 and 998 did; the probe tuple unit 994 added to
`run_plant_shell`, and its loop in the dispatch suite; `check_case`, `CASES` and the two cases
`check_case` answers without a world, in `tools/memory-tree/door_fixture.py`; unit 997's `remote` plant
and `read_fx_refusal` in `tools/runtime/workspace.py`; and the MEASUREMENT OWED form of unit 995's budget
rows. The per-case `except Exception` is the form of the six runtime fixtures. The probes
`python tools/codebase-map/reuse_lookup.py "run every fixture case and survive one that raises"` and
`python tools/codebase-map/reuse_lookup.py "widen a gate leg guard to the kits a fixture's shell child resolves"`
ranked name-stem hits only, among them `run_selftest_cases` in the loop kit, which the memory-tree kit
may not import, and `resolve_kit_dir`. No seam beyond those above fits.

Recall terms used: `python tools/memory-recall/query.py "one raising fixture case ends the run, and a leg guard that omits kits a shell file resolves" --terms "door_fixture ValueError per-case except guard resolve_kit_dir bindings.sh policy-shim GOV_DOOR_SCRIPT held-suite-guard plant budget PLANTS"`
