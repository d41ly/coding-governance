# The pass legs

**What it is.** A build runs in passes, and the merge bar runs once, at the close. The pass legs are
the short list of gate legs the main loop runs between those two points: after each unit pass's
commit, over that pass's diff alone. A leg that reds there is known one pass after the change that
broke it, instead of at the close with every later pass on top. The bar still runs once, in full, at
the close, and a pass itself still runs no gate.

Under the unit harness, `tools/workflows/unattended-unit.js`, the return of a pass that committed
carries a `nextAction` when its caller handed it a `passLegs` command. It orders the main loop to
start that command in the background, over the pass commit, and to go on with the build:

- The check runs from the run's own tree with `--at <commit>`, so it reads a copy of the finished commit
  and never the next unit's half-written work.
- A pass built in its own worktree, the harness's `passBase` argument, is merged back without waiting.
- A unit that consumes from the unit under check, or declares a file that unit declared, waits for the
  verdict. A red is fixed before such a unit starts.
- While a pass is being built in the run's own tree, a red is fixed after that pass returns. A fix made
  sooner could commit the files that pass has staged.
- Every check has returned before the closing bar. One that returned no verdict is started again.

Holding the dependent unit back is an instruction and no refusal: a check killed half way must never
wedge a run.

The runner is `<prefix>/run-gates/pass-legs.sh` and the declaration is
`<prefix>/run-gates/pass_legs.py`, which are under `tools/run-gates/` in this repository. The
run-gates kit README's sections "The pass legs" and "The pass-leg runner" are the full reference.

## How to run it

Run `bash tools/run-gates/pass-legs.sh --base <rev>`, where `<rev>` is the commit the pass started <!-- usage: script:tools/run-gates/pass-legs.sh 4cf7c2f6 -->
from. The runner filters the leg manifest to the declared rows, writes them to
`<git-dir>/gate-pass-legs.json` and starts `run-gates.sh` once over that list, with `<rev>` as the
base each leg's own guard decides against. Every leg's command runs behind the held tier's leg shim,
`run-held-wsl.sh --leg`, so a leg that reads the manifest as its subject grades the whole manifest
and never the filtered list.

- **Exit code:** the bar runner's own where it is red. Where the runner is green or did not start,
  1 when the shell scans below found a shell file grown past its row or refused, else 0. It is 0 too
  when the switch below is `off`. It is 1 when no leg started in time, and 130, 143 or 129 when you
  interrupt, terminate or hang up the run, which ends its bar runner first.
- **Exit 2, nothing run:** `--base` is absent or names no commit. The bar runner reads an
  unresolvable base as empty and runs every leg, so the adapter stops first. With `--at`, also when that
  value names no commit, when its tree holds no `pass-legs.sh`, or when no copy could be made.
- **The record:** `<git-dir>/gate-pass-legs.txt`, one `key TAB value` per line, replaced on every
  run that got as far as reading the manifest.

| Key | Value |
|---|---|
| `run_id` | `pass-<UTC stamp>-<pid>`, the run's directory under `gate-run/`; `-` when no runner started |
| `base`, `head` | the resolved base, and `HEAD` when the run started, as full shas |
| `started` | UTC, to the second |
| `exit` | the runner's exit code, or `-` when no runner started |
| `verdict` | the runner's verdict; `EMPTY` when no row is declared; `NO-VERDICT` when it wrote none; `NOT-STARTED` when no leg started in time |
| `declared` | how many rows carried the field |
| `wall_s`, `budget_s`, `limit_s` | whole seconds around the runner call, and the two declared figures |
| `over` | `none`, `tolerance` or `limit` |
| `held` | the runner's count of held legs |
| `shell` | the shell scans' word: `clean`, `red`, `refused`, `unarmed` or `none` |
| `leg` | one line per declared leg: its name, its status and its seconds |

A leg's status is `ok`, `fail` or `timeout`. A declared leg the run did not start reads `not-run`:
its guard skipped it for this diff, or the runner held it.

### Checking a finished commit in a copy

`bash tools/run-gates/pass-legs.sh --base <rev> --at <rev>` checks the commit `--at` names in a tree of
its own. You can edit, commit and dispatch in your tree while it runs. `--at` comes after `--base`.

The runner makes a detached worktree of that commit under the git common dir, as `gate-pass.<pid>`, and
runs the copy's own `pass-legs.sh` there. So the legs, the manifest and the kits are those of the checked
commit. The output passes through, and the exit code is that run's.

When it ends, three things are brought back to your git dir, and the copy is removed:

- the record, whose `head` is the checked commit;
- the run directory its `run_id` names, which holds each leg's full output;
- the legs' rows of the gate ledger. A red row is written unless yours is at a later commit that descends
  from the checked one. A green row is written only over a red of yours at the checked commit or an
  ancestor of it. So a red closes once its fix is seen green, and a green of one branch closes no red of
  another. [The red-fix lane](red-fix-lane.md) reads these rows.

The copy is removed after a green, a red and an interrupt. A run killed outright leaves its copy, and the
next run with `--at` removes it. It does so only where the copy's owner line, the file `gate-owner` in the
copy's git dir, names the same shell install, machine and user. For any other shell a check that still runs
looks dead. So a copy with another owner line, or with none, stays. A `pass-legs: NOTE` line names it, and
names a copy git cannot remove. Remove either by hand, once no check runs in it.

## What it prints

The bar runner's output passes through uncaptured. Besides the shell scans' lines below, the
adapter adds at most these lines. Only the first moves the exit code:

```text
pass-legs: FINDING no leg started: <n>s passed and the runner waits on <name> (pid <pid>), so the run was ended
pass-legs: FINDING overrun: the run took <wall>s, over the <limit>s limit (budget <budget>s)
pass-legs: FINDING held: <n> declared leg(s) did not run, held as a self-test or a kit-subject leg
pass-legs: NOTE the run took <wall>s, inside the tolerance above the <budget>s budget
pass-legs: 0 legs declared, nothing ran
```

The first three are findings to act on. The `NOTE` line is a run over the budget and inside the
limit, which is no finding. The last line is a manifest in which no row carries the field.

**No leg started.** A run whose first leg has not started five minutes after its bar runner did is
stuck, on a wedged process or on a host too slow to use. The adapter then names the innermost process
the runner waits on, ends the runner and everything under it, and exits 1 with the verdict
`NOT-STARTED`. Look at the named process before you run the check again. A process that would not end is
named in a `NOTE` line. A run whose every leg is skipped by its guard ends by itself and is not failed.

## The shell scans

A unit pass that grows a shell file past its row in `memory/project/shell-role.txt`, or adds a
spawn idiom past its count in `memory/project/spawn-idiom-sites.txt`, reds at the pass. It no longer
waits for the full bar at the close.

After the bar runner, and whether or not a leg was declared, the adapter runs
`<prefix>/run-gates/pass_shell.py` once. It runs two bar legs from their own manifest rows,
`portability (shell lines only shrink)` and `shell hygiene (a fork spent on builtin work)`. It runs
each once over the same files as the full bar, so the two counts agree. It keeps each finding that names
a shell file the pass's diff from `--base` adds or changes: a `*.sh`, or a file whose name holds no dot.
Both stay bar legs, unchanged. Each kept finding is two lines:

```text
pass-legs: FINDING shell: portability (shell lines only shrink): tools/run-gates/lib-attribute.sh: 31 code line(s), above its row's 28 — …
pass-legs: remedy: raise the row with `ratchet.py widen shell-role --key <key> --reason <text> --unit <id>` and set its count to the measured figure; growth the unit's spec does not name is also a deviation record (Risk additive)
```

The figures are the scanner's own: the file, what it measures now, and its row's count.

**The remedy.** When the growth is meant, raise the row and record it:

1. Run `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit <id>`.
   For a spawn-idiom count, use `spawn-idiom-sites` and the key `<path><TAB><class>`. The door writes
   a widen record and sets the row one above its old count, with a `widened:` disposition.
2. Set that row's count by hand to the measured figure the finding printed.
3. When the unit's spec does not name the growth, write a deviation record of risk `additive`, with
   `gov_record.py new deviation`, in the build's `build/` folder.
4. Commit the three together.

When the growth is not meant, move the logic to Python or drain the site instead.

**A shrink gets a different remedy.** When the finding is a file that shrank under its row (`count
fell`), a row whose file is gone, a registry site the scan no longer finds, or a registry count
measured below its row, the line after it reads:

```text
pass-legs: remedy: lower or delete the row in this commit, as the finding says; a shrink owes no raise and no deviation record
```

Lower the row to the figure the finding printed, or delete the row, in the same commit. Do not run
the widen door for a shrink.

| Line | What it means |
|---|---|
| `pass-legs: NOTE shell scan — no shell file touched since <base>` | the pass touched no shell file, so nothing was scanned |
| `pass-legs: NOTE shell scan — <leg>: <n> finding(s) name no touched file, and the bar reds on them; the first: <finding>` | another file or the ledger itself is at fault, such as a row that does not parse; this run does not fail on it, and the full bar will |
| `pass-legs: NOTE shell scan unarmed — the manifest holds no <mode> row` | the leg manifest has no row for that scan |
| `pass-legs: NOTE shell scan unarmed — no pass_shell.py beside the kit` | the scan module is not installed beside the runner |
| `pass-legs: FINDING shell refused: <leg>: <why>` | a scan ran past its row's ceiling or refused, and the run exits 1 |
| `pass-legs: FINDING shell refused: <error>: <message>` | the scan module crashed or could not import a sibling; the record reads `refused`, never `red`, and the run exits 1 |

## How the list is declared

A row of the leg manifest, `tools/gate-legs.json` here, is a pass leg when it carries
`"pass_leg": true`. Nobody types the field: `pass_legs.py` derives it by one rule. Rank every <!-- usage: script:tools/run-gates/pass_legs.py ba37082c -->
eligible leg by its recorded reds per evidenced second of cost, then fill the budget in that order.
A self-test leg, a leg whose subject is the kit, an end-to-end leg, the unattended kit gate, a leg
that has never been red, a leg with no cost row and a leg over the cap are not eligible.

| Verb | What it does |
|---|---|
| `python tools/run-gates/pass_legs.py --report` | one line per leg: its verdict, reds, cost, score and name |
| `GOV_NODE=<tag> python tools/run-gates/pass_legs.py --write` | rewrites the evidence from this node's run log and ledgers, then applies |
| `python tools/run-gates/pass_legs.py --apply` | writes the field onto each selected row and removes it from every other |
| `python tools/run-gates/pass_legs.py --check` | exit 0 when the manifest is what `--apply` would write, 1 naming each leg that differs |

The evidence is `tools/run-gates/pass-leg-evidence.txt`, tracked and generated: one row per leg
that has been red, with its count of reds and its last seconds. With no evidence file the rule
selects nothing, which is an adopter's state until it runs `--write` on a node that has run a bar.
The field is re-applied at every landing, and each bar's preflight proves it fresh.

## The budget

The declared list is held to three figures, which are constants of `pass_legs.py`. A fourth constant
there, `PASS_START_LIMIT_SECONDS`, is the five minutes a run has to start its first leg.
`python tools/run-gates/pass_legs.py --figures` prints them as budget, limit and cap, in seconds:

```text
600	690	120
```

A list is filled up to the budget. A run over the budget and at or under the limit is the `NOTE`
line above, and a run over the limit is the `overrun` finding. No single leg may cost more than the
cap. In this repository `--check` printed `pass-legs: 29 declared, 486.5s of 600s` on 2026-11-12.

`python tools/run-gates/pass_legs.py --budget` is the gate over the list the rule leaves. It exits
1 with a `PASS-BUDGET FAILED` line per finding, and 2 when it cannot grade:

| Finding | The declared leg, or the list |
|---|---|
| excluded class | is a self-test leg, an end-to-end leg or the unattended kit gate |
| held | has the kit as its subject, so the runner would hold it and run nothing |
| no cost row | has no row in `ceiling-evidence.txt` |
| over the cap | costs more than the cap, by its cost row or its last seconds |
| over the limit | the declared legs' cost rows sum above the limit |

A sum over the budget and at or under the limit prints `pass-budget: WARN` and is no finding. The
bar leg `leg ceilings clear their evidenced maximum` carries the gate, so every bar grades it.

## The scoped legs

A full leg too slow for a pass can have a cheap form: a second manifest row carrying `scope_of`,
the name of the leg it is a form of. A scoped row is credited that leg's reds, so it can earn its
place in the list. The manifest holds three, and each is declared a pass leg:

| Scoped leg | A form of | What it runs |
|---|---|---|
| `memory hygiene (the pass checks)` | `memory hygiene` | `check-memory-hygiene.sh --only 9,21,23` |
| `spec tokens (the pass's own spec)` | `spec tokens (a spec's own names resolve)` | `check-spec-tokens.py --pass-spec` |
| `positional (the citation check alone)` | `tags (the resolver's checks)` | `positional.py check` |

A scoped leg's green says nothing about the checks it left out, and the full leg runs at the bar.

### A proven scoped leg is skipped at the bar

A bar that runs a scoped leg beside the leg it is a form of runs the same checks twice. So the bar
skips the scoped leg when its full leg executes in the same run, and only for a pair a test has
proven:

```
GATE skip  memory hygiene (the pass checks)  (scoped: memory hygiene runs in this bar)
```

The closing line counts these as ` (<n> scoped)`, apart from the skipped legs, so a full bar still
stamps its green, and the run record counts them too, as `scoped` in its `verdict` file. The full
leg must execute in that run. When it is held, skipped by its guard or the docs mode, refused for
want of the owner's opt-in, or reused from the cache, the scoped leg runs as before. So does a
scoped leg the cache's sample drew, or one reused from the cache on 10 bars in a row: that run is
the check on its cached result. It always runs in a pass, where the full leg is not in the list.

**How a pair is proven.** The main loop runs, with no other bar on the node:

<!-- run: no — holds the placeholders <tag> and <scoped leg>, which the reader fills in -->
```bash
GOV_NODE=<tag> python tools/run-gates/pass_legs.py --scope-prove "<scoped leg>"
python tools/run-gates/pass_legs.py --scope-check    # which pairs are proven now, and why not
```

`--scope-prove` plants each case `tools/run-gates/scope-cases.json` declares for the leg into a
scratch clone, runs the full leg and the scoped leg there, and writes the pair's row to
`tools/run-gates/scope-proof.txt` only when every failing row the scoped leg prints is a row the
full leg prints too, and the full leg is red wherever the scoped leg is. It refuses while the
manifest, the case file or either leg's script differs from `HEAD`. Commit the row it writes.

Inside the clone every command runs with every `GIT_` and `GATE_` variable dropped, so a `GIT_DIR`
exported by a hook cannot point the clone's commit at your repository. Each leg is held to its
row's `ceiling`: one that runs past it has its process tree killed and the pair is unproven on
`the parent ran past its ceiling` or `the child ran past its ceiling`, never read as a red leg. A
case that plants into `.git`, spelled in any case or with a trailing dot, is refused.

**What makes a proof stale.** The row pins both manifest rows, the leg's cases and the bytes of both
legs' entry scripts. When any of them moves, the pair reads `proof stale`, the scoped leg runs at
the bar again, and the bar says so on stderr: `run-gates: scope — <leg> runs: proof stale`. Nothing
goes red; run `--scope-prove` again to get the saving back. The proof covers the declared cases
and no other input.

## Who runs it

The main loop, and nobody else. A role agent's pass stays gate-free: the hooks kit's role gate
refuses a role agent's call of `pass-legs.sh` under its row `G2 runner`, which matches the bar
runner, the self-test runner, the unattended gates runner and the pass-leg runner by basename, and
admits none of them for any role. The refusal tells the agent to return the need to the main loop.

## The switch

`pass.fast-legs` in `.governance/policy.toml` turns the mechanism on or off. <!-- usage: policy:pass.fast-legs 3272585d -->

| Value | What the runner does |
|---|---|
| `on` | the default: it runs the declared legs |
| `off` | it exits 0 having started no runner and written no file, and prints nothing |

```toml
[pass]
fast-legs = "off"
```

`python tools/policy/policy.py get pass.fast-legs` prints the value in force. The runner asks the
key once, before it starts anything, at the landed revision: a branch's own edit of the policy file
has no effect until it lands. A read the policy reader refuses, or a value that is neither `on` nor
`off`, ends the run with exit 0 and no leg run, under one line saying so. A repository with no
policy kit has no switch and keeps the mechanism: the runner prints one `NOTE` line on stderr and
runs. [The policy file](policy.md) says how a key is set and read. A red leg a pass-leg run
records may be fixed through [the red-fix lane](red-fix-lane.md).

## What a run costs the bar's records

A pass-leg run goes through the bar runner, so it writes what a bar writes:

- A red run replaces `gate-last-failure.txt`, as the next red bar would.
- A green run with no skipped leg and a clean tree replaces the `gate-full-green` stamp with one
  naming the filtered manifest. The push hook trusts a stamp only when its manifest is the kit's
  own, so the next push runs its bar in full, and the next full bar re-earns the stamp.
- The run adds its legs' rows to the gate ledger, `gate-ledger.tsv`, and leaves every other row
  standing. A row it writes is keyed on the command behind the shim.

With `--at`, the failure file and the stamp are the copy's and go with it, and the ledger follows the rule
[above](#checking-a-finished-commit-in-a-copy).

## Example

<!-- run: no — runs a kit by its path in gov's checkout, absent from a scratch adopter -->
```bash
bash tools/run-gates/pass-legs.sh --base HEAD~1
cat "$(git rev-parse --absolute-git-dir)/gate-pass-legs.txt"
```

## What it does not check

- For the shell scans: a finding that names no file the pass touched is counted in a `NOTE`, which quotes
  only the first, and does not fail the run; the full bar does. A library you change can move the count
  of a file you did not touch, and that is such a finding. Whether a raised row has its deviation record,
  and every other shell-hygiene check, are not checked here.
- Whether the declared list is the rule's own output or inside its budget. Those are
  `pass_legs.py --check` and `pass_legs.py --budget`.
- Whether a leg its guard skipped should have run: a guard too narrow for the diff is not seen.
- Any runner knob beyond `GATE_FULL` and `GATE_SELFTESTS`, which it empties. An inherited
  `GATE_DOCS_BASE` or `GATE_REUSE` reaches the runner as the caller set it.
- The budget gate reads cost rows, and a cost row is the worst reading on record on one node: a leg
  never re-measured can sit under its true cost. Its sum is the legs run one after another, and a
  leg its guard skips counts in full.
- With `--at`: a file the commit does not hold, since an ignored or untracked file of your tree is absent
  from the copy; two checks that end at the same moment, where one ledger row can be lost until the closing
  bar grades that leg again; a dead run whose process id another process took, whose copy stays until that
  process ends; whether the check in a copy it keeps for its owner line is over; two shells with the same
  owner line that cannot see each other's processes; and that a dependent unit waited.
- Anything the bar checks and the list leaves out. A green pass-leg run is not a green bar.
