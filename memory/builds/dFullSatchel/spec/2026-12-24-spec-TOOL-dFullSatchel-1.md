# TOOL-dFullSatchel-1 — each fixture's copy of the policy kit is taken by pattern

**Status:** CLOSED · rev-1 · 2026-12-24 · node d · Tier-2 · base 45493d9c · streams tooling · order 1 · advances TOOL-dKeptSession-11

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dFullSatchel-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dFullSatchel-1-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dFullSatchel-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dFullSatchel-1-agent-ledger.md) | log | TOOL-dFullSatchel-2 TOOL-dFullSatchel-3 |
| [2026-12-24-build-TOOL-dFullSatchel-1-red-fix-1.md](../build/2026-12-24-build-TOOL-dFullSatchel-1-red-fix-1.md) | red-fix | — |
| [2026-12-24-build-TOOL-dFullSatchel-1-widen-1.md](../build/2026-12-24-build-TOOL-dFullSatchel-1-widen-1.md) | widen | — |
| [2026-12-24-prompt-TOOL-dFullSatchel-1-brief.md](../prompts/2026-12-24-prompt-TOOL-dFullSatchel-1-brief.md) | research | TOOL-dFullSatchel-2 |
| [2026-12-24-review-TOOL-dFullSatchel-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dFullSatchel-1-closing-diff-round1.md) | diff-review | TOOL-dFullSatchel-2 |

<!-- /gen:spec-records -->

## 1. Goal

Six files copy the policy kit into a fixture from a typed list that leaves `presets.py` behind. In five
of them the fixture commits a policy file, so the copied reader refuses it and the arm grades that
refusal instead of its own rule. This unit takes each copy by pattern, so it holds every module the
reader imports, today's and the next one.

## 2. Scope (IN)

- **S1** — `tools/loop/review_bounds.py` copies the policy kit for its `no-driver` plant by the patterns
  `*.py` and `*.toml`, which `POLICY_FILES` holds in place of three file names. Observed by AC1.
- **S2** — `tools/roles/spawn-guard.test.sh` gains one function, `write_policy_kit`, and each of its
  typed copy loops becomes a call of it. The function also copies `policy-*`, the mirror hook and the
  shim that rule 7 runs. Observed by AC2.
- **S3** — The arm 6 copy in `tools/roles/adopt-roles.test.sh` takes the same three patterns. It does not
  fail today, because its fixture commits no policy file. It is completed because the check of
  TOOL-dFullSatchel-2 reads the list and not the fixture. Observed by AC3.
- **S4** — `seed_witness_fixture` in `tools/unattended/check-pass-order.test.sh`, `seed_bound_kits` in
  `tools/unattended/check-unattended.test.sh` and `write_switch_fixture` in
  `tools/unattended/unattended.test.sh` each copy `*.py` and `*.toml`. Observed by AC4.
- **S5** — Every one of these copies leaves the kit's descriptor, `kit.toml`, out. Observed by AC5.
- **S6** — The comments that name the copied files say what the pattern copies: the module docstring's
  `no-driver` sentence in S1's file, the two comments at `seed_bound_kits`, and the sentence above
  `write_switch_fixture` that says why the fixture holds `budgets.py`. Observed by AC6.
- **S7** — The `shell-role` row of `tools/roles/spawn-guard.test.sh` is widened in the unit's own commit
  for the line S2 adds. Observed by AC7.

## 3. Non-goals (OUT)

- The run-gates, pre-push and line-length copies, which dSteadyBar mended on its own branch.
- `build_layout` in `tools/workflows/unattended-build.test.sh` and `seed_pv_policy` in
  `tools/govkit/selftest.py`. Each copies the reader and the catalogue alone, commits no policy file, and
  reads the catalogue's default without importing either module.
- How `tools/policy/policy.py` answers a missing module. The refusal is right.
- A copy helper shared across files. The kits ship apart, so none may lean on another's library.
- Any other red of these suites, which dRedeemedHarness and dMendedShelf carry.
- A version constant of any kit. The landing mints those.
- A whole run of a held suite without the owner's typed `slow suites:`.

### Edges

- **hands-off** `TOOL-dFullSatchel-2` — the check that refuses the next short list, which is green over
  these six files only once this unit has landed in the tree

## 4. Design

### What fails, and why

`validate` imports `budgets` and then `presets` for every policy file it judges
(`tools/policy/policy.py@d928befe696a:674` and `tools/policy/policy.py@d928befe696a:677`). Where `presets`
does not import, that is a problem of the file, and the read refuses with exit 2.

| Copy | Where | Names it types |
|---|---|---|
| `POLICY_FILES`, read by `build_plant_repo` | `tools/loop/review_bounds.py@77cd6d8b4a4d:75` | the reader, `budgets.py`, the catalogue |
| six `for f in` loops | `tools/roles/spawn-guard.test.sh@d3d0d9532830:525`, then 564, 599, 702, 1373, 1469 | those, `caps.toml`, the mirror hook, the shim |
| arm 6 | `tools/roles/adopt-roles.test.sh@d623d750c08f:461` | the same six |
| `seed_witness_fixture` | `tools/unattended/check-pass-order.test.sh@94aa291c7b67:963` | the reader, `budgets.py`, `caps.toml`, the catalogue |
| `seed_bound_kits` | `tools/unattended/check-unattended.test.sh@16e6c25e3bc5:262` | the reader, `budgets.py`, the catalogue |
| `write_switch_fixture` | `tools/unattended/unattended.test.sh@d46172f9acc3:2662` | the reader, `budgets.py`, the catalogue |

### The change

In `tools/loop/review_bounds.py`:

```python
POLICY_FILES = ("*.py", "*.toml")   # the policy kit by pattern, so a module its reader gains is copied
# in build_plant_repo, in place of the loop over the names:
            for src in (p for pattern in POLICY_FILES for p in policy_dir.glob(pattern) if p.name != "kit.toml"):
                shutil.copy2(src, scratch / "kits" / policy_dir.name / src.name)
```

In `tools/roles/spawn-guard.test.sh`, directly below the line that sets `LIMPK`:

```bash
# The policy kit without its descriptor, by pattern, so a module its reader gains is copied.
write_policy_kit() { cp "$ROOTDIR/$LIMPK"/*.py "$ROOTDIR/$LIMPK"/*.toml "$ROOTDIR/$LIMPK"/policy-* "$1/" && rm -f "$1/kit.toml"; } # <dest dir>
```

Five loops sit in a branch that has already tested `LIMPK`, and each becomes
`write_policy_kit "<its fixture>/<its kits dir>/policy"`. The one that fills `$HOREPO` tests it per file
today, and becomes `[ -z "$LIMPK" ] || write_policy_kit "$HOREPO/kits/policy"`. The destination
directories are made where they are made now.

The four remaining copies stay inline, one per file, and keep their line counts:

```bash
# adopt-roles.test.sh, arm 6
[ -z "$A6PK" ] || { cp "$A6PK"/*.py "$A6PK"/*.toml "$A6PK"/policy-* "$TMP_ROOT/pack-landed/policy/" && rm -f "$TMP_ROOT/pack-landed/policy/kit.toml"; }
# check-pass-order.test.sh, seed_witness_fixture, two lines in place of two
cp "$SRC_ROOT/$PK_DIR"/*.py "$SRC_ROOT/$PK_DIR"/*.toml "${PFX}${PK_DIR##*/}/"
rm -f "${PFX}${PK_DIR##*/}/kit.toml"
# check-unattended.test.sh, seed_bound_kits, the last command of the chain
cp "$_pk_src"/*.py "$_pk_src"/*.toml "$1/$POLICY_KIT_REL/" && rm -f "$1/$POLICY_KIT_REL/kit.toml"
# unattended.test.sh, write_switch_fixture
cp "$_sw_src"/*.py "$_sw_src"/*.toml "$1/$_sw_home/" && rm -f "$1/$_sw_home/kit.toml"
```

### Why the descriptor stays out

`tools/unattended/lib-unattended.sh#resolve_generated_indexes` reads every `kit.toml` one directory beside
the unattended kit, and the driver, the gate and the pass-order leg all call it. The policy kit's
descriptor declares two `[[generated]]` rows, so a copied one would add two pairs to each fixture's set of
generated outputs. No copy holds the descriptor today, and nothing the reader imports reads it. The two
roles suites and the plant follow the same rule, so all six copies read alike.

### The probe

It loads each suite's own copy code with `sed` or `grep` and runs no suite. `T` is the tree whose files are
under test and `K` the policy kit to copy. Save it in the run's scratch and run it from the repository root
in Git Bash. `missing` counts the kit's `.py` and `.toml` files the copy lacks, the descriptor aside.

```bash
R=$(cygpath -m "$PWD"); W=$(cygpath -m "$TEMP")/fs1; rm -rf "$W"; mkdir -p "$W"
unset GIT_DIR GIT_WORK_TREE GOV_REMOTE GOV_DEFAULT_BRANCH
load() { . <(sed -n "/^$1()/,/^}/p" "$T/$2"); }
read_key() { # label · fixture root · copied kit · policy text or - · key
  mkdir -p "$2/.governance"; [ "$4" = - ] || printf "$4" > "$2/.governance/policy.toml"
  ( cd "$2" && git init -q -b main . && git add -A \
    && git -c user.name=t -c user.email=t@t.test commit -qm fx --no-verify ) >/dev/null 2>&1
  o=$(cd "$2" && python -B "$3/policy.py" get "$5" --rev HEAD 2>&1); rc=$?
  m=0; for f in $(cd "$K" && ls *.py *.toml); do [ "$f" = kit.toml ] || [ -f "$2/$3/$f" ] || m=$((m+1)); done
  d=; [ ! -f "$2/$3/kit.toml" ] || d=" descriptor"
  case $o in *"No module named"*) o="refused: No module named${o##*No module named}" ;; esac
  echo "$1 · exit $rc · missing $m$d · ${o%%;*}"; }
ROOTDIR=${K%/*} LIMPK=${K##*/}; d=$W/sg; mkdir -p "$d/kits/policy"; sg=$T/tools/roles/spawn-guard.test.sh
if grep -q '^write_policy_kit()' "$sg"; then . <(grep '^write_policy_kit()' "$sg"); write_policy_kit "$d/kits/policy"
else R7=$d; . <(grep 'R7/kits/policy/"; done' "$sg"); fi
read_key spawn-guard "$d" kits/policy '[runtime]\nagents-in-flight = 2\n' runtime.agents-in-flight
A6PK=$K TMP_ROOT=$W/ar; mkdir -p "$TMP_ROOT/pack-landed/policy"
. <(grep 'A6PK.*cp .*pack-landed/policy/"' "$T/tools/roles/adopt-roles.test.sh")
read_key adopt-roles "$TMP_ROOT" pack-landed/policy - runtime.agents-in-flight
HERE=$R/tools/unattended KIT=$R/tools/unattended KIT_NAME=unattended PFX=tools/ SRC_ROOT=${K%/*} PK_DIR=${K##*/}
load seed_witness_fixture tools/unattended/check-pass-order.test.sh
d=$(TMPDIR=$W seed_witness_fixture refused)
read_key pass-order "$d" "tools/${PK_DIR##*/}" '[hooks]\nbypass = "refused"\n' hooks.bypass
_lk_src=$R/tools/loop LOOP_REL=tools/loop _pk_src=$K POLICY_KIT_REL=tools/policy
load seed_bound_kits tools/unattended/check-unattended.test.sh; seed_bound_kits "$W/cu"
read_key check-unattended "$W/cu" tools/policy '[review]\nmax-rounds = 5\n' review.max-rounds
_sw_src=$K _sw_home=policy; load write_switch_fixture tools/unattended/unattended.test.sh
write_switch_fixture "$W/un" 1 $'[review.spec-audit]\ndisposal = "promote-all"\n' >/dev/null 2>&1
read_key unattended "$W/un" policy '[review.spec-audit]\ndisposal = "promote-all"\n' review.spec-audit.disposal
rm -rf "$W"
```

Its readings on node d, PINNED 2026-12-24. The second column is this section's text staged on a scratch
copy of the files. The third is the same text over a kit copy whose `policy.py` imports a planted module.

| Row | BASE | The change | The change, a module planted |
|---|---|---|---|
| spawn-guard | exit 2, missing 4, no `presets` | exit 0, missing 0, `2` | exit 0, missing 0 |
| adopt-roles | exit 0, missing 4, `6` | exit 0, missing 0, `6` | exit 0, missing 0 |
| pass-order | exit 2, missing 4, no `presets` | exit 0, missing 0, `refused` | exit 0, missing 0 |
| check-unattended | exit 2, missing 5, no `presets` | exit 0, missing 0, `5` | exit 0, missing 0 |
| unattended | exit 2, missing 5, no `presets` | exit 0, missing 0, `promote-all` | exit 0, missing 0 |

The `refused` of the pass-order row is the value of `hooks.bypass`. The spawn guard itself was run the same
day over a repository built as rule 7's own section builds it, its settings at the landed limit. Over the
typed list it denied the call with `the landed agent limit cannot be read`, and over the patterns it
admitted it.

### The plant's probe

The `no-driver` plant is read through its own builder, from the repository root:

```python
import os, pathlib, subprocess, sys, tempfile
sys.path.insert(0, "tools/loop")
import review_bounds as rb
from loop_witness import remove_tree
s = pathlib.Path(tempfile.mkdtemp(prefix="fs"))
m = rb.build_plant_repo(s, "no-driver")
env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_") and k not in ("GOV_REMOTE", "GOV_DEFAULT_BRANCH")}
p = subprocess.run([sys.executable, "-I", str(m), "show", "--rev", "HEAD"], cwd=s, env=env,
                   capture_output=True, text=True, encoding="utf-8")
print(p.returncode, sorted(f.name for f in (s / "kits" / "policy").iterdir() if f.is_file()), p.stdout + p.stderr)
remove_tree(s)
```

The plant owes exit 2 either way, so its needle is what tells the two apart. At BASE the line names
`presets.py`. With the change it names `review.design.round-count is 4, above review.max-rounds 3`.

### Inventory

| Identifier | Cell that grades it |
|---|---|
| `write_policy_kit`, a shell function of `tools/roles/spawn-guard.test.sh` | the lexicon's verb table, `write` |

The name is the one dSteadyBar gave the same function in `.githooks/pre-push.test.sh`. The comment above it
is its purpose, so it owes no row of the pending-purpose ledger.

### What it does not check

The patterns read the top of the kit directory. A module the reader took from a subdirectory or from another
kit would still be absent. The probe reads one key per fixture, so a file only another key needs is
unproven by the answer and is seen by `missing` alone.

### Files touched (estimate)

- `tools/loop/review_bounds.py`
- `tools/roles/spawn-guard.test.sh`
- `tools/roles/adopt-roles.test.sh`
- `tools/unattended/check-pass-order.test.sh`
- `tools/unattended/check-unattended.test.sh`
- `tools/unattended/unattended.test.sh`
- `memory/project/shell-role.txt`, the widened row, through
  `python tools/memory-tree/ratchet.py widen shell-role --key tools/roles/spawn-guard.test.sh --reason <text> --unit TOOL-dFullSatchel-1`
- `memory/builds/dFullSatchel/build/`, the widen record that verb writes and the unit's acceptance ledger
- `memory/map/generated/symbols.json`, regenerated for the new shell function
- `memory/builds/dFullSatchel/README.md`, `memory/LIVE.md` and the other renders of the index generator

### Alternatives rejected

- **Adding `presets.py` to each list.** It answers today's read and fails at the next import, which is how
  these lists fell short. TOOL-dSteadyBar-9 measured that failure on the line-length copy.
- **Deriving the list from the reader's import lines, as dSteadyBar does in `.githooks/pre-push.test.sh`.**
  That suite keys a template cache on the list and wants it short. These fixtures key nothing on it, and the
  pattern cannot miss an import's shape.
- **Six inline copies in the spawn-guard suite.** They would be one text typed six times in one file.
- **Dropping arm 6 from the unit.** TOOL-dFullSatchel-2 would then red on it or need a waiver.

## 5. Production-readiness checklist

- security — N/A: fixtures of self-tests change, and no write path, input or shipped hook does.
- perf / scale — each fixture copies a few more files in one `cp`, the largest being `check_policy.py`; the
  spawn-guard loops ran one `cp` per file, so its count of processes falls.
- error / empty / loading states — a pattern that matches nothing makes `cp` fail, and the fixture's read
  then refuses. An unresolved policy kit keeps the branch each suite has for it.
- observability — N/A: no arm's label or message changes.
- risks — a fixture that passes by finding nothing. AC2 and AC4 want the value the fixture's own policy file
  sets, which differs from the catalogue's default in every row that commits one.
- testing — the two probes of §4 in the unit pass; the plant's leg at the close; the held suites owed.
- migration — N/A: no stored shape changes, and an adopter receives the new bytes by an update.
- user docs — N/A: `help/loop.md` names the plant and not the files it copies, and no page describes a
  suite's fixture.

## 6. Acceptance criteria

- **AC1** — When the plant's probe of §4 runs, it prints exit 2 with
  `review.design.round-count is 4, above review.max-rounds 3`, and its file list holds `presets.py` and
  `presets.toml`.
  Red when: `POLICY_FILES` holds the three names of BASE, and the line names `presets.py` as not importing.
- **AC2** — When the shell probe of §4 runs with `T` the worktree and `K` its policy kit, the `spawn-guard`
  row reads exit 0, missing 0 and `2`; and `grep -c 'write_policy_kit "' tools/roles/spawn-guard.test.sh`
  prints 6 while `grep -c 'for f in policy.py' tools/roles/spawn-guard.test.sh` prints 0.
  Red when: `T` holds the BASE files, and the row reads exit 2 with `No module named 'presets'`; or one loop
  is left typed.
  - figure: 6 is PINNED, the copy loops counted at BASE on 2026-12-24.
- **AC3** — When the same probe runs, the `adopt-roles` row reads exit 0 and `missing 0`.
  Red when: `T` holds the BASE files, and the row reads missing 4, still at exit 0.
- **AC4** — When the same probe runs, the `pass-order`, `check-unattended` and `unattended` rows read exit 0,
  missing 0 and the values `refused`, `5` and `promote-all`. With `K` a copy of the kit whose `policy.py`
  imports a planted `planted.py`, the five rows still read exit 0 and missing 0.
  Red when: `T` holds the BASE files, and the three rows read exit 2 with `No module named 'presets'`; or a
  copy types its names, and the planted run refuses.
  - fixture: `T` for BASE is a scratch directory filled by `git archive 45493d9c` over the six files.
- **AC5** — When the same probe runs, no row carries the word `descriptor`, and AC1's file list holds no
  `kit.toml`.
  Red when: a copy keeps the pattern and drops the `rm -f` or the name test, and its row prints it.
- **AC6** — When `grep -nE "three files into a tree|the policy kit's three|policy.py, budgets.py and catalogue.toml|holds budgets.py because"`
  runs with `-r` over `tools/loop/` and `tools/unattended/`, it prints nothing.
  Red when: one of the four sentences of BASE stands beside a copy that no longer does what it says.
- **AC7** — When `python tools/gate-lint/sh_hygiene.py --shell-role --measure . ":!memory/"` runs, the count it
  prints for each of the five suites is at or below that file's row in `memory/project/shell-role.txt`.
  Red when: S2 lands without its widened row, and the measure prints one more than the row.
  - figure: both counts are DERIVED when the command runs.

## 7. Gates

`loop review bounds fixtures` · `spawn-guard self-test` · `roles adopter self-test` · `portability (shell lines only shrink)` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `policy check` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms`

The unit adds and moves no arm, so it declares none. The arms it repairs exist: the `no-driver` plant, rule 7
and its neighbours in the spawn-guard suite, and the arms over the three unattended fixtures. The close runs
the plant's leg. The spawn-guard, roles adopter, pass-order, check-unattended and unattended suites are held,
so each run is named owed until the owner types `slow suites:`.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.

## 10. Reuse audit

No existing seam fits as code. The kits ship apart and carry shared text inline, so no library both may
import holds a copy of the policy kit. `git grep` over `tools/`, `.githooks/` and `skills/` for `budgets.py`
beside `policy.py` found one function doing this work, `write_policy_kit` in `.githooks/pre-push.test.sh` on
dSteadyBar's branch, which is that suite's own. The unit takes its name and the pattern form TOOL-dSteadyBar-9
gave `tools/check-line-length.test.sh`. Inside each file it edits the copy already there. The recall query
named TOOL-dKeptSession-11, the ask, and TOOL-dSteadyHold-9, which closed the same gap in the policy kit's own
fixtures through `READER_FILES` in `tools/policy/check_policy.py`; that constant is the kit's own and no other
kit may import it. No record disagreed with the code.

Recall terms used: policy.py budgets.py presets.py fixture copy kit import typed list validate refusal no-driver
