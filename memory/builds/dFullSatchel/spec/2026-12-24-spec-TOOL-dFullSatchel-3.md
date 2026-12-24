# TOOL-dFullSatchel-3 — the copy-list arm reads no comment as a list, leaves an installed kit's files alone, and each copy is checked

**Status:** CLOSED · rev-1 · 2026-12-24 · node d · Tier-2 · base 45493d9c · streams tooling · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dFullSatchel-1-agent-ledger.md](../build/2026-12-24-build-TOOL-dFullSatchel-1-agent-ledger.md) | log | TOOL-dFullSatchel-1 TOOL-dFullSatchel-2 |
| [2026-12-24-build-TOOL-dFullSatchel-3-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dFullSatchel-3-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dFullSatchel-3-red-fix-2.md](../build/2026-12-24-build-TOOL-dFullSatchel-3-red-fix-2.md) | red-fix | — |
| [2026-12-24-build-TOOL-dFullSatchel-3-widen-2.md](../build/2026-12-24-build-TOOL-dFullSatchel-3-widen-2.md) | widen | — |
| [2026-12-24-prompt-TOOL-dFullSatchel-3-brief.md](../prompts/2026-12-24-prompt-TOOL-dFullSatchel-3-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing review of this build confirmed five mediums and one low, all in `arm_kit_copies`, its test
case or its texts. This unit closes the six, so the arm reds a short typed copy and nothing else, here
and in an adopter's repository, and each rule it states has a case that can fail. The review is
`2026-12-24-review-TOOL-dFullSatchel-1-closing-diff-round1`.

## 2. Scope (IN)

- **S1** — M1. `scan_statements` in `tools/policy/check_policy.py` strips a `#` comment that starts a
  line or follows whitespace, outside quotes, in every file it reads by line. The arm leaves JavaScript
  files out of its population. Observed by AC1.
- **S2** — M3. A line continues onto the next only where, its comment stripped, it ends in an odd number
  of backslashes. Observed by AC2.
- **S3** — M2. A whole copy typed over several statements stays red. The finding says what the statement
  names, and that every module is named in one statement. Observed by AC3.
- **S4** — M4. In an adopter, a file its install receipt records as `engine` is left out of the
  population, and the count left out is printed. A source-mode receipt, no receipt, and one that does not
  read each leave nothing out. Observed by AC4.
- **S5** — M5. The `kit-copies` case holds two Python files that do not tokenize, one raising
  `TokenError` and one `IndentationError`, each owed one finding at its line. Observed by AC5.
- **S6** — L1, text, and the words of S1 to S4. The finding, the arm's docstring, both rows of
  `tools/policy/README.md` and `help/policy.md` say that the kit's `kit.toml` is left out of a copy by
  pattern and that a typed list names every module in one statement. Observed by AC3 and AC6.
- **S7** — L1, assertion. Each of the six copies the review's table names is followed by a check that it
  holds `presets.py` and no `kit.toml`, in the suite that makes it. Observed by AC7.
- **S8** — The `shell-role` rows of the five suites S7 grows are widened in the unit's own commit.
  Observed by AC9.

## 3. Non-goals (OUT)

- A change to the six copies themselves, beyond the check beside each.
- A waiver list or a switch for the arm.
- A JavaScript comment and string scanner (F1).
- One shared answer to whose file a path is. TOOL-dGradedGrowth-14 holds that ask, and this unit neither
  closes nor advances it.
- A change to what `arm_single_reader`, `arm_cap_census` or `derive_code_files` read.
- An edit to the closed specs of units 1 and 2. This text states what the arm now does.
- A bump of `KIT_POLICY_VERSION`, which the lander mints, another review round, and landing on main.
- A whole run of a held suite without the owner's typed `slow suites:`, and any move of a wall-clock
  ceiling.

### Edges

- **consumes-from** external — the arm and the six copies as units 1 and 2 of this build left them, both
  closed. Without them there is nothing to correct
- **hands-off** external — TOOL-dGradedGrowth-14, to which this unit adds one more reader of the receipt

## 4. Design

Everything but S7 is in the arm, its scanner and its case: `tools/policy/check_policy.py#arm_kit_copies`,
`#scan_statements` and `#run_kit_copies`. The code below was staged on a scratch clone at 622ce8bccf,
whose `tools/` and `help/` equal those of the reviewed tip ccbeeea586, and gave the readings this section
quotes.

### The line half of the scanner (S1, S2)

```python
JS_SUFFIXES = (".js", ".mjs", ".cjs")
# An escape, a quoted run, or a comment. A quote the statement never closes opens no run.
SHELL_TOKEN = re.compile(r"""\\[\s\S]|'[^']*'|"(?:\\[\s\S]|[^"\\])*"|(?<!\S)#.*""")
CONTINUED = re.compile(r"(?<!\\)(?:\\\\)*\\$")   # an odd number of trailing backslashes
# in scan_statements, after the except branch, which now resets `out` alone:
    held, first, lines = "", 0, text.splitlines()
    for n, line in enumerate(lines, 1):
        if not first and line.lstrip().startswith(COMMENT_LEADS):
            continue
        held, first = SHELL_TOKEN.sub(lambda m: "" if m[0].startswith("#") else m[0], held + line), first or n
        if CONTINUED.search(held) and n < len(lines):
            held += "\n"
            continue
        out.append((first, held))
        held, first = "", 0
    return out
```

The substitution runs over the statement so far, so a quote opened on one line and closed on its
continuation is one run. The line numbers do not change.

The `COMMENT_LEADS` skip stays. Shell suites hold JavaScript in here-documents.
Of their lines, 638 open with `//` (PINNED 2026-12-24), which the `#` strip alone would start to read.

The arm drops a path ending in one of `JS_SUFFIXES` from what `derive_code_files` answers. That function
does not change, since the two other arms that call it read JavaScript.

### The receipt (S4)

```python
def read_claimed_files(repo):
    """The paths an adopter's install receipt records as `engine`, the files gov's updates overwrite;
    none for gov's own source-mode receipt, for no receipt and for one that does not read, which
    `arm_cap_census` reds."""
    try:
        tree, held = policy.derive_census_tree(repo)
    except policy.Refusal:
        return set()
    rows = held.get("files") if tree == "adopter" else None
    return {r.get("path") for r in rows if isinstance(r, dict) and r.get("role") == "engine"} if isinstance(rows, list) else set()
```

`derive_census_tree` is the policy kit's one reader of that file, and it answers `source` for a source-mode
receipt (`tools/policy/policy.py#derive_census_tree`). Only `engine` rows count. A `seed` is the adopter's to
edit once it is written and an `adopter-owned` file was never gov's, so the arm still grades both.

The arm's population is what remains, and its text gains the two facts:

```
<n> tracked code file(s), self-tests included, outside <kit prefix>, the memory root and help/, JavaScript unread · <k> file(s) of an installed kit left out
```

With every file left out the count is 0, which `run_arm` prints as `not graded` with the same text.

### The finding (S3, S6)

```
<file>:<line>: this statement names policy.py and budgets.py and not presets.py, which policy.py imports too; copy the kit's *.py and *.toml by pattern, its kit.toml left out, or name every module in one statement
```

### The texts (S6)

- The arm's docstring states the one-statement rule and that a whole copy over several statements is red by
  design. It states the two groups of files left out. Its WHAT IT DOES NOT SEE becomes: a list naming no
  module; a list split so that no statement names the reader and a module; a list of names without `.py`; a
  shell array over several lines; a JavaScript file; an adopter's own edit of a file the receipt claims; and
  the names after a ` #` whose quotes nest inside a command substitution. The entry on a trailing comment
  that names the omitted module goes, since the arm now reds that list.
- The docstring also names two texts that are no copy and red: a message outside a comment, and a line inside
  a `/* */` block of a program held in a shell file.
- `scan_statements`' docstring states the comment, quote and continuation rules in place of today's last
  sentence.
- The first README row says a comment ends a statement, every module is named in one statement, a copy by
  pattern leaves `kit.toml` out, and JavaScript is not read. The row under "Each arm in an adopter" says a
  file the receipt records as `engine` is left out and counted.
- `help/policy.md`, the sentences under "Check the file", become: a statement naming `policy.py` and some, not
  all, of the modules it imports is refused; copy the kit's `*.py` and `*.toml` by pattern, leaving its
  `kit.toml` out, or name every module in one statement; JavaScript files, and files an installed kit owns,
  are not read. The phrase `part of the policy kit` stays on one line.
- `run_kit_copies`' docstring names the receipt checks. The checker's module docstring says nothing this unit
  makes untrue and stays.

### The case (S1 to S5)

New rows of `SHORT_COPIES`, each red at its second line. The first line of each is a shebang or a docstring.

| Row | Lines from the second |
|---|---|
| `split.test.sh` | a `cp` of the reader and `budgets.py`, then a `cp` of `presets.py` |
| `comment-names.test.sh` | a `cp` of the two, ending `# and not presets.py` |
| `comment-backslash.test.sh` | a `cp` of the two, ending `# copy \`, then `test -f T/presets.py` |
| `two-backslashes.test.sh` | a `cp` of the two, ending `T/\\`, then `test -f T/presets.py` |
| `open-quote.py` | a tuple of the two on one line, then a triple quote never closed |
| `bad-dedent.py` | a tuple of the two on one line, then an `if` whose body dedents to no outer level |

New rows of `WHOLE_COPIES`, none red.

| Row | Text |
|---|---|
| `trailing.test.sh` | `run_it   # policy.py asks budgets.py` |
| `quoted-hash.test.sh` | a `cp` of the two and `"$T/a # b"`, continued onto a line naming `presets.py` |
| `mid-word-hash.test.sh` | a `cp` of the two, then `$T/a#b`, then `presets.py`, on one line |
| `embedded.test.sh` | a here-document holding `// policy.py asks budgets.py` |
| `script.js` | a JSDoc block naming the reader and `budgets.py`, then an array of the two |

The check of a short list wants `and not presets.py`, `its kit.toml left out` and `in one statement` in the
finding. The count expected with the short lists untracked becomes the controls that are not JavaScript,
because `build_repo`'s consumer is a JavaScript file and is no longer read.

Three checks follow the first run, each writing the receipt at `RECEIPT_REL` beside a registry file at
`REGISTRY_REL` under `budgets.derive_tool_root()`. The receipt's rows claim `two-lines.test.sh` as `engine`
and `tuple.py` as `adopter-owned`, both under kit `loop`.

| Receipt | Owed |
|---|---|
| an adopter's | `tuple.py` red, `two-lines.test.sh` not, `1 file(s) of an installed kit left out` |
| the same with `mode` set to `source` | both red, 0 left out |
| `{`, which does not parse | both red, 0 left out |

The receipt is removed before the case goes on.

### The six checks (S7)

Each carries the words `the policy kit's copy holds presets.py and no kit.toml`, and none starts a process.

| Copy | Its check |
|---|---|
| `tools/loop/review_bounds.py#build_plant_repo` | after the copy loop, a `LookupError` naming the files held, which `run_plant` prints as `MISSED` with exit 2 |
| `write_policy_kit` in `tools/roles/spawn-guard.test.sh` | after its first call, over `$R7/kits/policy`, one `ok` or `FAIL` line moving `pass` or `fail` |
| arm 6 of `tools/roles/adopt-roles.test.sh` | `check_arm`, on the line after the copy |
| `seed_witness_fixture` in `tools/unattended/check-pass-order.test.sh` | `same`, first in the loop's `refused` branch |
| `seed_bound_kits` in `tools/unattended/check-unattended.test.sh` | `same`, after R1 sets `mar` |
| `write_switch_fixture` in `tools/unattended/unattended.test.sh` | `same`, after the call that fills `$_sw_tmp/k` |

The shell form, with `P` the copied directory as that suite spells it:

```bash
_v=0; [ -f "$P/presets.py" ] && [ ! -e "$P/kit.toml" ] && _v=1
same "fixture: the policy kit's copy holds presets.py and no kit.toml" "$_v" "1"
```

The executed-count floors follow each suite's own practice of one per added assertion. `FLOOR_ASSERTIONS`
rises by one in both roles suites, and each of the two arm 6 skips of `adopt-roles.test.sh` subtracts 7, not
6. In `check-unattended.test.sh` and `unattended.test.sh` the unsharded floor and that of the region holding
the check rise by one. The skip branch above `write_switch_fixture`'s first policy call counts 25 in place of
24, in its sum and in its message. `check-pass-order.test.sh` holds no such floor.

### The probe of the six

It takes each suite's own copy code and its own check from the file, and runs no suite. `T` is the tree whose
files are under test. Run it in Git Bash from the repository root. The plant is read through its own verb.

```bash
K=$(cygpath -m "$PWD")/tools/policy; R=${K%/tools/policy}; W=$(cygpath -m "$TEMP")/fs3w; rm -rf "$W"; mkdir -p "$W"
unset GIT_DIR GIT_WORK_TREE GOV_REMOTE GOV_DEFAULT_BRANCH; pass=0 fail=0
SAY="the policy kit's copy holds presets.py and no kit.toml"
load() { . <(sed -n "/^$1()/,/^}/p" "$T/$2"); }                        # a function, as its suite spells it
run_check() { . <(grep -B1 -F "$SAY" "$T/$1" | grep -F "${2:-_v}"); }  # the check, as its suite spells it
same() { if [ "$2" = "$3" ]; then echo "ok   $1"; else echo "FAIL $1"; fi; }
check_arm() { same "$1" "$2" 1; }
s=tools/roles/spawn-guard.test.sh ROOTDIR=$R/tools LIMPK=policy R7=$W/sg; mkdir -p "$R7/kits/policy"
. <(grep '^write_policy_kit()' "$T/$s"); write_policy_kit "$R7/kits/policy"; run_check "$s" "$SAY"
s=tools/roles/adopt-roles.test.sh A6PK=$K TMP_ROOT=$W/ar; mkdir -p "$TMP_ROOT/pack-landed/policy"
. <(grep 'A6PK.*cp .*pack-landed/policy/"' "$T/$s"); run_check "$s"
s=tools/unattended/check-pass-order.test.sh HERE=$R/tools/unattended KIT=$R/tools/unattended KIT_NAME=unattended
PFX=tools/ SRC_ROOT=$R PK_DIR=tools/policy; load seed_witness_fixture "$s"; d=$(TMPDIR=$W seed_witness_fixture refused)
. <(grep -B1 -F "$SAY" "$T/$s" | sed "s|\$T/|$d/|g")
s=tools/unattended/check-unattended.test.sh _lk_src=$R/tools/loop LOOP_REL=tools/loop _pk_src=$K POLICY_KIT_REL=tools/policy
mar=$W/cu; load seed_bound_kits "$s"; seed_bound_kits "$mar"; run_check "$s"
s=tools/unattended/unattended.test.sh _sw_src=$K _sw_home=policy _sw_tmp=$W
load write_switch_fixture "$s"; write_switch_fixture "$W/k" 1 "" >/dev/null 2>&1; run_check "$s"
rm -rf "$W"
```

### What was observed

Every figure here is PINNED, read on 2026-12-24 on node d over the staged clone.

| Staged | Rows that go red |
|---|---|
| the scanner and arm of ccbeeea586 under the new rows | 14 checks, `comment-names`, `comment-backslash`, `two-backslashes`, `trailing`, `script.js` and the adopter's receipt by behaviour, the rest by the finding or population text |
| the strip dropped | `comment-names`, `comment-backslash`, `trailing` |
| the quoted runs dropped from `SHELL_TOKEN` | `quoted-hash` |
| `(?<!\S)` dropped | `mid-word-hash` |
| `CONTINUED` replaced by a test for one trailing backslash | `two-backslashes` |
| the `COMMENT_LEADS` skip dropped | `embedded` |
| the `JS_SUFFIXES` filter dropped | `script.js` |
| the receipt unread, or every role counted | the adopter's receipt |
| the receipt's `mode` unread | the source-mode receipt |
| the `Refusal` not caught | the case ends in a traceback at the receipt that does not parse |
| `except` narrowed to either exception | the case ends in the other's traceback |
| `out` not reset | `open-quote` and `bad-dedent`, two findings each |
| the `rm -f` of `kit.toml`, or the plant's name test, dropped | all six checks of S7 |

With none of these breaks staged, the case read 0 wrong and the six checks passed. Over the real tree the arm
found nothing in 500 files, the 541 files of today less 41 in JavaScript (PINNED 2026-12-24).

### Inventory

| Identifier | Cell that grades it |
|---|---|
| `read_claimed_files`, a function of `tools/policy/check_policy.py` | the lexicon's verb table, `read` |
| `JS_SUFFIXES`, `SHELL_TOKEN`, `CONTINUED`, constants of the same file | none: they open with no verb |

### Files touched (estimate)

- `tools/policy/check_policy.py`
- `tools/policy/README.md`
- `help/policy.md`
- `tools/loop/review_bounds.py`
- `tools/roles/spawn-guard.test.sh`
- `tools/roles/adopt-roles.test.sh`
- `tools/unattended/check-pass-order.test.sh`
- `tools/unattended/check-unattended.test.sh`
- `tools/unattended/unattended.test.sh`
- `memory/project/shell-role.txt`, through one run of
  `python tools/memory-tree/ratchet.py widen shell-role --key <path> --reason <text> --unit TOOL-dFullSatchel-3`
  with one `--key` per suite
- `memory/map/generated/symbols.json`, regenerated for the new function
- `memory/builds/dFullSatchel/build/`, the widen record and the unit's acceptance ledger
- `memory/builds/dFullSatchel/README.md`, `memory/LIVE.md` and `memory/backlog/TOOL.md`, the index generator's
  renders

### Alternatives rejected

- **`shlex` for the shell comment.** It ends a word at any `#`, so
  `shlex.split('[ $# -gt 1 ] && cp a b', comments=True)` answers `['[', '$']`. It was run over each line that
  opens with no comment, in the shell files the arm reads.
  - Read: 143186 lines of 169 files (PINNED 2026-12-24).
  - Raised for an open quote: 10092 lines (PINNED 2026-12-24).
  - Cut otherwise than by the rule the review states: 1566 lines (PINNED 2026-12-24).
- **An unclosed quote read as running to the end of the statement.** The two readings differ on 10 statements
  of those files, and on 8 of them (PINNED 2026-12-24) the text it would keep is a real trailing comment, after
  a string opened lines above.
- **Clearing a module another statement of the file names.** The review rejected it: a later
  `test -f T/presets.py` would hide a short list.
- **Leaving JavaScript out in `derive_code_files`.** Two other arms read those files.

### What it does not check

The strip reads quotes flat. One statement of today's files holds a ` #` in quotes nested inside a command
substitution, and it is split there: `tools/run-gates/run-gates.gov.test.sh@0c18b839795e:1264`. It names no kit
file. S7 reads two names of each copy, not the whole list.

## 5. Production-readiness checklist

- security — N/A: the arm reads tracked files and the receipt, and writes nothing. A forged receipt row hides a
  file from this arm alone, in the tree whose owner wrote the row.
- perf / scale — one substitution per line of a file that names `policy.py`, and one read of the receipt.
- error / empty / loading states — a receipt that does not read leaves nothing out, and `arm_cap_census` already
  reds it by name. A population of 0 is announced with the count left out.
- observability — the population line prints what was left out, and the finding says what the statement names.
- risks — a short list in a JavaScript file or in an installed kit's file is no longer seen in an adopter. No
  JavaScript file here names a module of the reader, and gov's own bar reads the kits' files before they ship.
- testing — the `kit-copies` case and the probe of the six in the pass; the arms seen red at the close; the held
  suites owed.
- migration — N/A: no stored shape changes, and an adopter receives the new bytes by an update.
- user docs — S6: `help/policy.md` and both arm tables of the kit's README.

## 6. Acceptance criteria

- **AC1** — When `python tools/policy/check_policy.py --fixture kit-copies` runs, it finds nothing at the
  rows `trailing`, `quoted-hash`, `mid-word-hash`, `embedded` and `script.js`, and it names `comment-names` at
  line 2.
  Red when: the scanner of ccbeeea586 runs under the same rows, and `trailing`, `script.js` and
  `comment-names` read `WRONG`; or the strip ignores quotes or a word's inside, and `quoted-hash` or
  `mid-word-hash` does.
- **AC2** — When `--fixture kit-copies` runs, it names `comment-backslash` and `two-backslashes`, one finding
  each, at line 2.
  Red when: the scanner of ccbeeea586 runs under the same rows, and both read `WRONG: no finding`.
- **AC3** — When `--fixture kit-copies` runs, it names `split` at line 2, and every short list's finding holds
  `this statement names`, `and not presets.py`, `its kit.toml left out` and `in one statement`.
  Red when: the arm of ccbeeea586 runs under the same rows, whose finding says `without presets.py` and `or
  name every module`; or the arm clears a module that a later statement names.
- **AC4** — When `--fixture kit-copies` runs, the adopter's receipt leaves the row `two-lines` out and prints
  `1 file(s) of an installed kit left out`, with `tuple.py` still red. The source-mode receipt and the one that
  does not parse leave both red.
  Red when: the arm of ccbeeea586 runs under the same rows, and the claimed file is red; or the receipt's `mode`
  is not read, and gov's own files are left out.
- **AC5** — When `--fixture kit-copies` runs, it names `open-quote.py` and `bad-dedent.py`, one finding each, at
  line 2.
  Red when: the `except` clause names one of the two exceptions, and the run ends in the other's traceback; or
  `out` is not reset, and each file has two findings. The behaviour at ccbeeea586 is right, so what is red there
  is the absence: `git grep -c bad-dedent ccbeeea586 -- tools/policy/check_policy.py` prints nothing.
- **AC6** — When `grep "^| .arm_kit_copies. |" tools/policy/README.md` runs, the first row holds `kit.toml` and
  `one statement` and the second `engine`. `grep -c "kit\.toml" help/policy.md`,
  `grep -c "one statement" help/policy.md` and `grep -c "part of the policy kit" help/policy.md` each print 1 or
  more. A `python -c` probe printing `arm_kit_copies.__doc__` shows `kit.toml`, `one statement` and no
  `trailing`.
  Red when: the files hold their text of ccbeeea586, where the first two greps of the help page print 0.
- **AC7** — When the probe of the six in §4 runs with `T` the worktree, it prints five `ok` lines and no `FAIL`,
  and `python tools/loop/review_bounds.py --fixture --plant no-driver` prints `held`. With `T` a scratch copy
  whose copies keep `kit.toml`, it prints five `FAIL` lines, and the copy's own plant prints `MISSED` naming
  `kit.toml`.
  Red when: `T` holds the files of ccbeeea586, and the probe prints no line, since no suite holds the check.
  fixture: the scratch copy needs all of `tools/`, since the plant removes its tree through the memory-tree kit.
- **AC8** — When a `python -c` probe calls `run_arm` with the `arm_kit_copies` row over this repository, it answers
  no finding, and its text ends `0 file(s) of an installed kit left out`. With `tools/loop/review_bounds.py`
  holding its text of 45493d9c, it answers one finding, keyed at the line of `POLICY_FILES`.
  Red when: gov's own receipt leaves its files out, and the real short list passes.
  fixture: the file is put back after.
- **AC9** — When `python tools/gate-lint/sh_hygiene.py --shell-role --measure . ":!memory/"` runs, the count it
  prints for each of the five suites is at or below that file's row in `memory/project/shell-role.txt`.
  Red when: S7 lands with no widened row, and each measure is above its row, which it equals today.
  figure: both counts are DERIVED when the command runs.

## 7. Gates

`policy check` · `policy fixtures` · `loop review bounds fixtures` · `spawn-guard self-test` · `roles adopter self-test` · `portability (shell lines only shrink)` · `lexicon naming predicates` · `codebase-map coverage + freshness` · `memory hygiene` · `kit version markers` · `docs` · `help page commands` · `recall floor` · `recall floor arms` · `spec tokens (a spec's own names resolve)` · `writing practice (records and units)` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`

The close runs the bar once, the shell hygiene legs with it. `policy fixtures` whole, `spawn-guard self-test`,
`roles adopter self-test` and the unattended suites are held. Each is named owed until the owner types
`slow suites:`, and its new arm is seen red by the direct check named here. Every row of the case runs in
`--fixture kit-copies`, and every check of S7 but the plant's in the probe of §4.

New arm: tools/policy/check_policy.py · covers AC1 · `trailing`, the strip dropped · none
New arm: tools/policy/check_policy.py · covers AC1 · `comment-names`, the strip dropped · none
New arm: tools/policy/check_policy.py · covers AC1 · `quoted-hash`, the quoted runs dropped from `SHELL_TOKEN` · none
New arm: tools/policy/check_policy.py · covers AC1 · `mid-word-hash`, `(?<!\S)` dropped from `SHELL_TOKEN` · none
New arm: tools/policy/check_policy.py · covers AC1 · `embedded`, the `COMMENT_LEADS` skip dropped · none
New arm: tools/policy/check_policy.py · covers AC1 · `script.js`, the `JS_SUFFIXES` filter dropped · none
New arm: tools/policy/check_policy.py · covers AC2 · `comment-backslash`, the strip dropped · none
New arm: tools/policy/check_policy.py · covers AC2 · `two-backslashes`, one trailing backslash taken as a continuation · none
New arm: tools/policy/check_policy.py · covers AC3 · `split`, the arm's body answering no finding; the texts, the finding of ccbeeea586 put back · none
New arm: tools/policy/check_policy.py · covers AC4 · the adopter's receipt, `read_claimed_files` answering an empty set · none
New arm: tools/policy/check_policy.py · covers AC4 · the source-mode receipt, the `files` rows read whatever the `mode` · none
New arm: tools/policy/check_policy.py · covers AC4 · the receipt that does not parse, the `Refusal` not caught · none
New arm: tools/policy/check_policy.py · covers AC5 · `open-quote`, `except` narrowed to `SyntaxError` · none
New arm: tools/policy/check_policy.py · covers AC5 · `bad-dedent`, `except` narrowed to `tokenize.TokenError` · none
New arm: tools/loop/review_bounds.py · covers AC7 · the `no-driver` plant, the name test dropped from its copy loop · none
New arm: tools/roles/spawn-guard.test.sh · covers AC7 · the check after the first `write_policy_kit`, its `rm -f` dropped · `FLOOR_ASSERTIONS` by one
New arm: tools/roles/adopt-roles.test.sh · covers AC7 · the arm 6 check, the copy's `rm -f` dropped · `FLOOR_ASSERTIONS` by one, and the two arm 6 skips
New arm: tools/unattended/check-pass-order.test.sh · covers AC7 · the `refused` branch's check, the `rm -f` of `seed_witness_fixture` dropped · none
New arm: tools/unattended/check-unattended.test.sh · covers AC7 · the check at R1, the `rm -f` of `seed_bound_kits` dropped · the unsharded floor and its region's, by one
New arm: tools/unattended/unattended.test.sh · covers AC7 · the check after `$_sw_tmp/k`, the `rm -f` of `write_switch_fixture` dropped · the unsharded floor and its region's, by one, and the skip branch's count

## 8. Open questions

- **F1 — Does the arm read JavaScript with a comment and string scanner, as the review's M1 asks, or leave it out?**
  - (a) Leave it out of this arm's population. None of the 41 JavaScript files it reads today (PINNED 2026-12-24)
    names `budgets.py` or `presets.py`, so no copy goes unread. An array over several lines was
    already unseen. The cost is that a one-line list in a later JavaScript file is not seen, which the
    docstring, the README and the help page say.
  - (b) A scanner that skips `//` and `/* */` outside string, template and regular-expression literals. Telling
    a regular expression from a division needs the token before it, so this is a second language's lexer, with
    blind spots of its own, for a population that holds no copy.
  Recommendation: (a), which departs from the review's fix. Both end the false finding on a JavaScript comment,
  and (a) leaves no second scanner to correct.
  RESOLVED (agent, 2026-12-24): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — In an adopter, is another installed kit's file left out, or found with an update as its remedy, as the review's M4 asks?**
  - (a) Leave it out where the receipt records it as `engine`, and print the count. The adopter can mend such a
    file only by an update, and gov's own bar grades it before it ships. The cost is that an old kit's short
    list goes unsaid in that repository, where it fails a fixture and no shipped path.
  - (b) Keep the finding, and name the kit and `govkit update --kits <kit>`. A policy-only update, which is legal,
    then still reds the adopter's bar on a file the adopter does not own, which is the consequence M4 names.
  Recommendation: (a), which departs from the review's fix. It alone meets the criterion that such an update reds
  nothing, and it needs no second remedy text.
  RESOLVED (agent, 2026-12-24): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft, from the brief, the closing review and the code at 622ce8bccf.

## 10. Reuse audit

No scout record exists for this build, so the seams were read in the code. The unit extends
`tools/policy/check_policy.py#scan_statements`, `#arm_kit_copies` and `#run_kit_copies`, and each suite's own
assertion function. The receipt is read through `tools/policy/policy.py#derive_census_tree`, which already tells
an adopter's from gov's own. For the rows of a receipt no existing seam fits: `read_receipt_rows` in the checker
serves its fixtures and raises where no receipt is. TOOL-dGradedGrowth-14 counts five readers that each ask
whose a path is, and says none stands in for another. For a trailing shell comment none fits either: `shlex`
fails by §4's reading, and the other scanners of the checker match a comment at the start of a line alone.

The recall query answered this build's own review, TOOL-dGradedGrowth-14, and TOOL-aRepatriatedFork-38 on
trailing comments in a conf value, which is another grammar. No record disagreed with the code.

Recall terms used: "Should a check on typed copies of a kit skip the files an install receipt claims, and how do
line scanners strip a trailing comment" --terms "arm_kit_copies scan_statements receipt install.json adopter
engine row source mode trailing comment strip quote continuation backslash shlex COMMENT_LEADS untokenizable"
