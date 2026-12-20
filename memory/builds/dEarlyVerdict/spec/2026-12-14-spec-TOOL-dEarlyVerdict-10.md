# TOOL-dEarlyVerdict-10 — the closing review's nine findings: the staged deviation join reads the push's record population and the amended commit, the citation form keeps a cited path, the cutoff seed reads what drift counts, and each new refusal gets an arm that can fail

**Status:** CLOSED · rev-2 · 2026-12-19 · node d · Tier-2 · base 8998faf9 · streams tooling · order 10

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-19-build-TOOL-dEarlyVerdict-10-1-acceptance-ledger.md](../build/2026-12-19-build-TOOL-dEarlyVerdict-10-1-acceptance-ledger.md) | log | — |
| [2026-12-19-build-TOOL-dEarlyVerdict-10-deviation-15.md](../build/2026-12-19-build-TOOL-dEarlyVerdict-10-deviation-15.md) | deviation | — |
| [2026-12-19-build-TOOL-dEarlyVerdict-10-deviation-16.md](../build/2026-12-19-build-TOOL-dEarlyVerdict-10-deviation-16.md) | deviation | — |
| [2026-12-19-build-TOOL-dEarlyVerdict-10-disposition-2.md](../build/2026-12-19-build-TOOL-dEarlyVerdict-10-disposition-2.md) | disposition | — |
| [2026-12-19-build-TOOL-dEarlyVerdict-10-red-fix-3.md](../build/2026-12-19-build-TOOL-dEarlyVerdict-10-red-fix-3.md) | red-fix | — |
| [2026-12-19-build-TOOL-dEarlyVerdict-10-widen-4.md](../build/2026-12-19-build-TOOL-dEarlyVerdict-10-widen-4.md) | widen | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-6 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-20-build-TOOL-dEarlyVerdict-10-disposition-3.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-10-disposition-3.md) | disposition | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-10-disposition-4.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-10-disposition-4.md) | disposition | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-10-disposition-5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-10-disposition-5.md) | disposition | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-10-red-fix-5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-10-red-fix-5.md) | red-fix | — |
| [2026-12-19-prompt-TOOL-dEarlyVerdict-10-fold.md](../prompts/2026-12-19-prompt-TOOL-dEarlyVerdict-10-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review of this build, `2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1`,
confirmed eight MEDIUM findings and one LOW. Three are wrong verdicts in the new commit-time checks,
one is a derived pin read from another population than its measure, four are refusals or predicates no
arm can turn red, and one is a leg guard that misses a file its suite reads. This unit closes all nine,
one mechanism each, so every early verdict the build added agrees with the push it stands in for and
has an arm that fails when it is removed.

## 2. Scope (IN)

- **S1** — M1. `deviation_join.py --staged` reads its deviation records through the push join's own
  reader, `read_records`, and joins a frozen spec's address through `derive_joins`, so a record
  filed under another build or unit stem departing from the address admits the edit.
  Observed by AC1 and AC8.
- **S2** — M2. `CITATION_FORM` drops only a citation's moving part. A backticked `path:n` or
  `path@oid:n` keeps its path text in the cited form, and the bare-sha arm no longer takes a figure of
  digits, one `e` and digits. The module docstring's list of what the form cannot see is brought
  current. Observed by AC2 and AC12.
  **Readers:** by name: no name leaves the tree; `CITATION_FORM` and `derive_cited_form` keep their
  names. by value: `check_material` compares the two cited forms, for both push revision arms and
  for the staged verb.
- **S3** — M3. `ratchet.py measure-cutoffs` selects a conf line by the key `tree_lib.parse_conf_line`
  reads from it, so the seed admits the spellings drift's `parse_conf_text` counts: leading
  whitespace, an `export ` prefix and a key of any case. `CUTOFF_RE` is deleted. Observed by AC3 and AC4.
  **Readers:** by name: `tools/memory-tree/ratchet.py` alone spells `CUTOFF_RE`, at its definition
  and in `measure_cutoffs`, by a grep over `tools/` at writing; `id_grammar.py`'s `_CUTOFF_RE` is
  another name. by value: `measure_cutoffs` admits a line by it, and its rows are the `date-cutoffs`
  seed, which `ratchet (both ways)` compares and drift's derived pin counts; AC4 holds this tree's
  rows unchanged.
- **S4** — M4, the Red-fix half. A shared reader, `routed_commits.read_head_change`, names the paths
  HEAD changed against its first parent. `--red-fix-message` grades a trailer when the index or that
  change writes a path under `ROUTED_PATHS`, and its skip line no longer claims the commit is
  unrouted. Observed by AC5 and AC8.
- **S5** — M4, the frozen-spec half. `check_staged_specs` grades each spec HEAD's own change
  modified, against HEAD's first parent, beside each spec the index modifies against HEAD.
  Observed by AC6 and AC8.
- **S6** — M4, the hook's selector. The frozen-spec block of `.githooks/pre-commit` also runs the verb
  when HEAD's own change names a spec path, so a message-only amend reaches it. Observed by AC7.
- **S7** — M5. The cutoff-dates block of `.githooks/pre-commit` reads its verb's exit as the
  frozen-spec block does, and `.githooks/pre-commit.test.sh` gains its refusal, admit and exit-2
  arms. Observed by AC9.
- **S8** — M6. The lexicon staged block reads its exit the same way, and its fixture gains the
  refusal, admit and exit-2 arms and a staged `.sh` instrument. Observed by AC10.
- **S9** — M7. Two `lander` cases in the routed-commits self-test make the `Pass:` conjunct of
  `check_lander_mint` the deciding term. Observed by AC11.
- **S10** — M8. A table-driven arm in the deviation join's self-test covers every `CITATION_FORM`
  alternation, lookahead and documented exception. Observed by AC12.
- **S11** — L1. The `drift-audit selftest` leg's guard names `ratchet.py`, `legacy_ledger.py` and
  `coverage_join.py` of the memory-tree kit, in the leg's one declaration, and `tools/gate-legs.json`
  is regenerated from it. Observed by AC13.
- **S12** — The bug class `commit-time-diff-blind-to-amend`, recorded under `memory/gotchas/` and
  claimed by the `memory-tree-hygiene` dossier. Observed by AC14.
- **S13** — The help pages and the drift-audit kit README say what changed. Observed by AC15.

## 3. Non-goals (OUT)

- No change to the push join, its population, its two revision arms or the host's exit. The staged
  verb moves to the push's reader; the push does not move.
- No amend signal. Git hands `pre-commit` and `commit-msg` none (§4, M4), so this unit adds no
  `prepare-commit-msg` hook and reads no process tree.
- No change to a parenthesised citation. A parenthesis holding one backticked `path:n`, `path@oid:n`
  or `path#symbol` is still dropped whole, so adding one stays immaterial; §4 lists what that hides.
- No narrowing of drift's `cutoff_keys_armed` count, and no change to `measure_scalar_pins` or its
  `*_PIN` grammar.
- No derivation of a leg's guard from its suite's copy sites, and no extension of `python reads` or
  `gate-leg conformance`. The review names both as the class fix for L1; each is its own unit.
- No arm-coverage gate over hook blocks or selectors, the left-shift the review names for M5 and M6.
- No edit to a CLOSED spec of this build. Specs 1 to 8 stay frozen; §4 names the one landed claim this
  unit supersedes, spec 1's AC5 reading of an unrouted commit.
- No edit under `tools/roles/`, `tools/hooks/scratch-guard.js`, `tools/memory-tree/build_records.py`,
  `tools/workflows/`, `skills/session-kickoff/`, `tools/run-gates/`, `tools/unattended/` or
  `tools/push-main.sh`. Running `tools/run-gates/leg_factory.py --write` is no edit there.

### Edges

none

## 4. Design

### Where the code was read

Every citation was read at BASE `8998faf9`.

| Fact | Where |
|---|---|
| The staged verb lists records under its own build and unit stem only | `tools/memory-tree/deviation_join.py@b658f5c4:1215` |
| The push's records: every tracked `builds/*/build/*-deviation-*.md`, read from the working tree | `tools/memory-tree/deviation_join.py#read_records`, `tools/memory-tree/build_records.py#read_records` |
| The tracked list is one `ls-files` through a runner that drops `GIT_INDEX_FILE` | `tools/memory-tree/design_lib.py#read_tracked_builds`, `tools/memory-tree/design_lib.py#run_git`, `tools/memory-tree/tree_lib.py@c9a2a7e8:506` |
| A revision member joins the record whose address equals its own | `tools/memory-tree/deviation_join.py#derive_joins` |
| The staged verb compares `HEAD:<p>` with `:<p>` over the index's modified specs | `tools/memory-tree/deviation_join.py@b658f5c4:1153`, `tools/memory-tree/deviation_join.py@b658f5c4:1156` |
| The citation form and its five alternations | `tools/memory-tree/deviation_join.py@b658f5c4:602`, `tools/memory-tree/deviation_join.py#derive_cited_form` |
| What the form cannot see, as the docstring lists it | `tools/memory-tree/deviation_join.py@b658f5c4:54` |
| The only persistent citation arms, two plants over one figure | `tools/memory-tree/deviation_join.py@b658f5c4:1325` |
| The seed matches `([A-Z0-9_]+_CUTOFF)=` at a line's start | `tools/memory-tree/ratchet.py@ac0072bf:270`, `tools/memory-tree/ratchet.py#measure_cutoffs` |
| Drift counts every key ending `_CUTOFF` that its parser returns, indented or exported | `tools/drift-audit/drift_report.py#build_cutoff_keys_armed`, `tools/drift-audit/drift_report.py#parse_conf_text` |
| The derived pin counts the ledger's rows not at the blank sentinel | `tools/drift-audit/drift_report.py#read_drift_populations` |
| The memory-tree kit's one conf-line parser strips indentation and `export` | `tools/memory-tree/tree_lib.py#parse_conf_line` |
| The Red-fix verb's routed test reads `diff --cached` against HEAD | `tools/memory-tree/routed_commits.py@d5b27074:2253`, `tools/memory-tree/routed_commits.py@d5b27074:2255` |
| The RANGE half counts a merge and grades none of its paths | `tools/memory-tree/routed_commits.py@d5b27074:736` |
| The `lander` cases, five carrying `Pass: none` | `tools/memory-tree/routed_commits.py@d5b27074:1234`, `tools/memory-tree/routed_commits.py@d5b27074:1262` |
| Spec 1's AC5 fixture: a root commit that writes `src/a.txt` | `tools/memory-tree/routed_commits.py@d5b27074:1489` |
| The frozen-spec block's selector and its exit switch | `.githooks/pre-commit@61a3c877:333`, `.githooks/pre-commit@61a3c877:338` |
| The cutoff-dates and lexicon blocks refuse on every non-zero exit | `.githooks/pre-commit@61a3c877:359`, `.githooks/pre-commit@61a3c877:377` |
| The instrument selector's `.py` and `.sh` alternatives | `.githooks/pre-commit@61a3c877:225` |
| The two blocks' only hook arms, stand-ins that exit 0 | `.githooks/pre-commit.test.sh@d49a9d14:371`, `.githooks/pre-commit.test.sh@d49a9d14:396` |
| Each verb's exit 2 is a git read that failed, or a usage refusal | `tools/memory-tree/ratchet.py#run_cutoff_dates`, `tools/lexicon/lexicon.py#check_staged_names` |
| The leg's one declaration is an `[[exempt_leg]]` row of the deployer's registry | `tools/govkit/registry.toml@b0cc14e8:1215` |
| Its rendered row, whose guard omits the three files | `tools/gate-legs.json@8a75d72e:3204` |
| The suite copies `legacy_ledger.py`, `coverage_join.py` and `ratchet.py` | `tools/drift-audit/selftest.py@9bb47783:408`, `tools/drift-audit/selftest.py@9bb47783:3243` |

### M1 — the staged verb reads the push's records (S1)

`read_records(root, conf)` gains one keyword, `reader`, defaulting to `read_record`, and hands it to
`build_records.read_records`. Every push caller is unchanged.

A new reader, `read_record_address(path, text)`, returns the fields `derive_joins` reads and nothing
more: `id`, `path`, `address`, an empty `follow`, `build` and `n` as None and an empty `malformed`.
The address is `derive_record_address` over the record's first `**Departs from:**` field, read with
`build_records.FIELD`, as step 7 reads it today. It binds no slug grammar, so it pays none of the
policy reads spec 2's deviation-2 measured.

Step 7 of `check_staged_specs` keeps its unit match and replaces its `ls-files` and batch with one
call, made once per run and only when a candidate reaches step 7:
`read_records(root, conf, reader=read_record_address)`. The spec is admitted where
`derive_joins([{"kind": "revision", "address": address}], records)` returns a record, and the
admitted line names that record's path.

**Population.** The verb's records are the push's: one population function, one path predicate, one
address rule and one join. Two things differ from the hook's index, and the docstring's WHAT IT DOES
NOT CHECK names both. The tracked list is read from the default index, since `design_lib.run_git`
drops `GIT_INDEX_FILE`. A plain commit's hook index is the default index, and `git commit -a` adds no
untracked path, so the membership matches; under `git commit <path>` a record staged but not named is
read, though the commit leaves it out. A record's text is its working copy, as the push reads it, so
a record whose staged copy differs from its working copy is read as the working copy.

**Cost.** Over this tree's 2494 tracked records the call reads in 163 ms, against 142 ms for an
`ls-files` and one batch over the same glob (PINNED, 2026-12-15, node d, timed in-process). Spec 2
measured the frozen path at a median of 524 ms. AC8 measures the new median.

### M2 — the citation form keeps a cited path (S2)

The pattern's leading whitespace becomes a named group, `ws`. Two alternations change:

- The backticked path cite captures its path, `` (?P<cite>`<_PATH>) `` followed by the optional
  `@<_HEX>`, the `:n` or `:n-m` and the closing backtick.
- The sha arm adds `(?![0-9]+e[0-9]+(?![A-Za-z0-9_]))` after its lookbehind.

`derive_cited_form` substitutes through a function: where `cite` matched it returns `ws`, the `cite`
text and a closing backtick, and otherwise the empty string. So `` `a/b.md:12` `` and
`` `a/b.md@0123abc:40` `` both read `` `a/b.md` ``, and a change to the text before the colon stays
material. A port, a line number and an object id are the moving part, and only they are dropped.

The docstring lists what the form still cannot see: a word changed inside a dropped parenthesis; a sha
written as a design value; a whitespace-only change; a port alone changed in a backticked
`host:port`, which reads as a re-pin; and a `host:port` alone in a parenthesis, dropped whole. It
lists what stays material: a digits-only sha, a sha whose one letter is a lone `e` between digit runs,
an extensionless path, a bare `path#symbol`, and the path text of a backticked cite.

The table below is the arm of S10 and the pairs AC2 and AC12 read. `True` means the two texts have
one cited form. Every row was run against the proposed pattern before this spec was written, and all
26 held (PINNED, 2026-12-15, a scratch copy of the pattern). Against BASE's pattern six rows read the
other way: the four M2 rows, the lone-`e` sha, and a line number added to a backticked path, which
BASE reads as material because it drops the whole token. That last row is the one verdict this unit
loosens, and it is a citation added to a path already cited.

```text
target | before | after | equal
path cite :n and @oid:n | x `a/b.md:12` | x `a/b.md@0123abc:40` | True
a line number added to a path cite | x `a/b.md` | x `a/b.md:12` | True
a real re-pin | x `a/b.md@0123abc:12` | x `a/b.md:14` | True
parenthesised path#symbol | see (`a/b.md#sym`) | see | True
parenthesised path:n | see (`a/b.md:9`) | see | True
backticked sha | at `71ac11eeb` | at `0a1b2c3d4` | True
bare sha | at 71ac11eeb | at 0a1b2c3d4 | True
PINNED parenthesis | x (PINNED, a) | x (PINNED: a.md@0123abc:9) | True
bare mark | 9 PINNED | 9 | True
[a-f] lookahead | 12345678 | 12345679 | False
[0-9] lookahead | defaced | effaced | False
extensionless path | (`Makefile:3`) | (`Makefile:4`) | False
bare path#symbol | a/b.md#x | a/b.md#y | False
a figure | of 8660 | of 8661 | False
a word | was trimmed | was cut | False
the word boundary after a sha | id abc1234x | id abc1235x | False
host before the colon (M2) | binds `example.com:8080` | binds `example.org:8080` | False
address before the colon (M2) | binds `127.0.0.1:8080` only. | binds `0.0.0.0:8080` only. | False
a d+e+d figure, bare (M2) | retry limit 1e10000 | retry limit 9e10000 | False
a d+e+d figure, backticked (M2) | retry `1e10000` | retry `9e10000` | False
a sha holding one e alone stays | at 1234e567 | at 2345e678 | False
exception: a word in a PINNED paren | x (PINNED, measured) | x (PINNED, guessed) | True
exception: a sha as a design value | key 0a1b2c3d | key 0a1b2c3e | True
exception: whitespace only | a  b | a b | True
exception: a port alone | x `example.com:8080` | x `example.com:9090` | True
exception: host:port in a parenthesis | (`127.0.0.1:8080`) | (`0.0.0.0:8080`) | True
```

The columns are separated by ` | `, and no cell holds a pipe.

### M3 — the cutoff seed reads what drift counts (S3)

**Pick: widen the seed, not narrow drift.** Bash arms an indented line, an `export` line and a
mixed-case key alike. Narrowing drift to the seed's grammar would leave such a key armed, unseeded and
uncounted, a cutoff no ledger and no signal sees. Widening the seed keeps every armed key in both.

`measure_cutoffs` drops its `CUTOFF_RE.match` test. It calls `parse_conf_line(line)` once per line and
keeps a line whose key ends in `_CUTOFF`, the class `build_cutoff_keys_armed` keeps. Its value rules
and the blank sentinel are unchanged. `CUTOFF_RE` has no other reader in the tree (grep at BASE) and
is deleted. The docstring says the seed admits bash's spellings.

**One population, two parsers.** Drift's `parse_conf_text` and `tree_lib.parse_conf_line` are two
kits' parsers of one grammar. Drift does not import `ratchet.py`, by unit 5's S2, so no shared reader
fits; the drift-audit arm below runs the real seed over the three spellings and grades the parity. Over
this tree both grammars select the same 41 keys (PINNED, 2026-12-15, an in-process comparison over
`read_root_conf_lines`). The drift side reads tracked confs and the seed reads untracked ones too; an
untracked conf raises the pin and not the count, so it cannot red.

The arm is a block appended to `test_cutoff_keys_armed` in `tools/drift-audit/selftest.py`. It removes
`.untracked.conf`, appends `  H_CUTOFF="2026-05-05"` and `Low_CUTOFF="2026-06-06"` to `.other.conf`,
which already holds `export D_CUTOFF=2026-02-02`, and writes the ledger from the rows the memory-tree
kit's own `ratchet.py measure-cutoffs` prints with the fixture as its working directory. It then
asserts the signal's `value` equals its derived `tolerance` and `--check` exits 0. At BASE the seed
writes no row for `D_CUTOFF`, `H_CUTOFF` or `Low_CUTOFF`, so the value exceeds the pin and the check reds.

### M4 — an amend-aware base for both commit-time comparisons (S4, S5, S6)

**Pick: always read HEAD's own change.** An amend cannot be told apart in either hook. A probe hook
printed every `GIT_` variable for a fresh commit and for `git commit --amend`; the two sets were equal
but for `GIT_AUTHOR_DATE`, which on an amend holds HEAD's author date, and which a fresh commit made
in the same second also holds (PINNED, 2026-12-15, git 2.54.0.windows.1 on node d, a scratch
repository). `git commit -c` and `-C` reuse an author date too. `prepare-commit-msg` is told an amend,
but it runs after `pre-commit`, and a marker it wrote would be state shared between two guards. So both
verbs read the union every time.

**The shared reader.** `routed_commits.read_head_change(repo)` returns `(parent, {path: status})`:
one `rev-list --parents -n 1 HEAD` and one `diff-tree -r --no-renames --name-status -z`. With one
parent the diff is `<parent> HEAD` and `parent` is its sha. With none it is `--root HEAD` and `parent`
is None. A merge, and an unborn HEAD, give `(None, {})`: the RANGE half grades no merge, and a merge's
first-parent diff carries a whole branch whose edits were graded on that branch. `read_routed_commits`
answers the same question and was rejected: one call over `-1 HEAD` read in 942 ms against 35 ms for
the `diff-tree` (PINNED, 2026-12-15, node d), because it reads the trailer key table.

**The Red-fix verb (S4).** The routed test reads the index's names, as today, and every path of
`read_head_change`. The skip line becomes `red-fix message · neither the index nor HEAD's own change
writes a path under ROUTED_PATHS, so its trailer is not graded`. A fresh commit over a routed HEAD
now has its trailer graded where the push would not grade it. The remedy is a trailer naming a leg,
and the case is recorded in §5. This supersedes spec 1's AC5 reading. That spec stays frozen; the
routed-commits self-test's AC5 fixture gains a second commit writing only `notes.txt`, so its HEAD's
own change is unrouted.

**The frozen-spec verb (S5).** The verb grades `(base, path)` pairs. Each spec the index modifies
against HEAD is paired with `HEAD`, as today. Each spec `read_head_change` lists with status `M` is
paired with the parent's sha. A path in both is graded against both bases and refused when either
refuses: a fresh commit's base is HEAD and an amend's is the parent, and the verb cannot tell which.
Every step reads its base where it read `HEAD`: the frozen token, the header revision, the material
test, the unit's H1 and the address `<unit>@rev-<N>`. The REFUSED line names its base as `HEAD` or as
`HEAD's first parent <sha8>`, and the remedy it prints is unchanged.

A fresh commit over a HEAD that made an unrecorded material edit to a frozen spec is refused until a
record or a rev bump lands. The push refuses HEAD for the same edit, so the refusal names a real red.

**The hook's selector (S6).** The frozen-spec block runs the verb when a staged name matches its
pattern, or when `git diff-tree --no-commit-id -r --name-only HEAD` names one. That command prints
nothing for a merge, a root commit or an unborn HEAD, and a root commit holds no modified spec. Every
commit pays the one `diff-tree`, and a commit over a HEAD that changed a spec starts the verb.

**Cost.** AC8 times the deviation verb on the path an amend of a frozen edit takes, which reads HEAD's
change, the blobs, the strip, the key rule, the cutoff builds and the whole record population. It
times the Red-fix verb over a routed amend, and the selector's `diff-tree` alone.

### M5 and M6 — the two hook blocks' exits and arms (S7, S8)

Both blocks take the frozen-spec block's switch, each into its own exit variable: 0 leaves `rc`;
2 prints one line and leaves `rc`; any other exit sets `rc=1`. The lines are
`pre-commit: cutoff-dates leg could not run (exit 2); the bar still grades it` and
`pre-commit: lexicon staged leg could not run (exit 2); the bar still grades it`.

Exit 2 of each verb is a git read that failed, a registration the ledger refuses, or a usage refusal,
so nothing was measured. The bar's `ratchet (both ways)` and `lexicon naming predicates` legs grade
the same rows and names. A refusal there would block every commit for a fault in the environment, and
the frozen-spec block already lets exit 2 through for that reason. Today both blocks refuse on exit 2,
so the exit-2 arms are red at BASE.

In `.githooks/pre-commit.test.sh` each fixture's stand-in exits with the code a file beside it holds,
read at each run. For each of 1, 0 and 2 the fixture stages its path and commits. Exit 1 must refuse
the commit with HEAD unmoved, 0 must land it, and 2 must land it and print the could-not-run line.
The staged-names fixture also stages `zz-probe.sh` under the fixture build's `build/` folder,
and its arm reads the stand-in's argv naming that path. The frozen-spec section gains S6's arm:
over a commit that staged a spec path, `git commit --amend -m` with nothing staged must run the
stand-in and, at exit 1, leave HEAD unmoved.

### M7 — the lander cases the Pass conjunct decides (S9)

The `lander` dict gains `"no Pass line"`, `{mint}` then a blank line and `Gov-Mint: {sha40}` alone,
and `"a free-text Pass"`, the same with `Pass: pending` before it. The case loop's `no unit id`
condition names both beside `no trailer`. Each reads rc 1 in WHOLE and in RANGE, names its sha8 and
prints no `lander mint`.

### M8 — the citation table arm (S10)

`check_cited_pairs()` returns one `(held, what, detail)` per row of the M2 table, held when
`derive_cited_form(before) == derive_cited_form(after)` equals the row's `equal`. It reads no strip
and no fixture. The table is a module constant, `CITED_PAIRS`, and `run_plant_arms` appends the arms.
The seen-red probe removes each alternation, each lookahead and the new `e` exclusion in turn, and
records the row that reds for each.

### L1 — the selftest leg's guard (S11)

The leg is declared once, as an `[[exempt_leg]]` row of `tools/govkit/registry.toml`. The drift-audit
kit's descriptor withholds `selftest.py` as `project-owned`, and the row's recorded reason is that a
descriptor row naming a leg the target cannot carry reds the deployer. The framing asked for the
descriptor; the registry is the one declaration, so the edit goes there. Its `guard` gains
the `{prefix}` form of `tools/memory-tree/ratchet.py`, `tools/memory-tree/legacy_ledger.py` and
`tools/memory-tree/coverage_join.py`. `tools/run-gates/leg_factory.py --write` renders the manifest,
and `--check` proves it fresh. The manifest is never hand-edited.

### The bug class (S12)

`memory/gotchas/commit-time-diff-blind-to-amend.md`, `kind: class`, `universal: false`, with the
sections Symptom, Where it bit, The fix, Related and Its gate. Its body backticks
`tools/memory-tree/routed_commits.py`, `tools/memory-tree/deviation_join.py` and `.githooks/pre-commit`,
which become its derived anchors. Its gate is the two message-only-amend arms and the hook selector's
arm. `gotchas.py --write` renders the index. The `memory-tree-hygiene` dossier, which already claims
the Red-fix verb's module and the `commit-msg` hook, lists the class under `gotcha-classes`, and
`gen_map.py --write` renders the map.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `read_head_change` | function, `routed_commits.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `read_record_address` | function, `deviation_join.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `check_cited_pairs` | function, `deviation_join.py` | the lexicon's `py.function` cell (`--suggest`: OK) |
| `CITED_PAIRS` | module constant, `deviation_join.py` | none |
| `reader` | keyword of `read_records` | none |
| `commit-time-diff-blind-to-amend` | gotcha class | `gotchas.py --check` |

### Files touched (estimate)

- `tools/memory-tree/deviation_join.py`
- `tools/memory-tree/routed_commits.py`
- `tools/memory-tree/ratchet.py`
- `tools/drift-audit/selftest.py`
- `tools/drift-audit/README.md`
- `.githooks/pre-commit`
- `.githooks/pre-commit.test.sh`
- `tools/govkit/registry.toml`
- `tools/gate-legs.json`
- `memory/guides/SESSION-KICKOFF.md`
- `memory/gotchas/commit-time-diff-blind-to-amend.md`
- `memory/gotchas/INDEX.md`
- `memory/map/features/memory-tree-hygiene.md`
- `memory/map/generated/`
- `help/deviation-close.md`
- `help/red-fix-lane.md`
- `help/commit-checks.md`
- `tools/memory-tree/README.md`, whose `routed_commits.py`, `deviation_join.py` and `date-cutoffs` rows
  state the three verbs this unit changes, declared by `--dispatch`
- `memory/project/shell-role.txt`, the ledger row the widen below sets, declared by `--dispatch`
- `memory/builds/dEarlyVerdict/build/2026-12-19-build-TOOL-dEarlyVerdict-10-widen-4.md`, that widen's
  record
- `memory/builds/dEarlyVerdict/build/2026-12-19-build-TOOL-dEarlyVerdict-10-1-acceptance-ledger.md`,
  the log record memory hygiene's acceptance-ledger check wants evidencing AC1 to AC15 of a CLOSED unit

`tools/gate-legs.json` is on the kickoff manifest's `watch:` line, so the pass commit re-stamps
`last-audit` in `memory/guides/SESSION-KICKOFF.md`. The kit README's view rule counts
`deviation_join.py` among the as-built view's inputs, so the pass runs `gen_build_index.py --write`
and stages the view only where its bytes moved. The pass that grows `.githooks/pre-commit` owes one
`ratchet.py widen shell-role`, which unit 7 made write the measured value.

`tools/govkit/registry.toml` is outside the write set the framing lists. The build README admits "the
records and registries their units name", and the leg has no other declaration.

### Rollout

One pass. The routed-commits self-test fixture change for spec 1's AC5 lands in the same commit as
S4, so no commit leaves that arm red.

### Alternatives rejected

- **Restate the push's glob over the hook index, with a parity arm.** It reads the index's text, but
  it is a second copy of the population the framing asks the verb to share.
- **Narrow drift to the seed's grammar (M3).** An exported cutoff would then be armed and seen by
  neither side.
- **Read HEAD's change only when the index equals HEAD (M4).** It catches a message-only amend and
  misses an amend that stages an unrouted path over a routed commit, the review's second case.
- **`read_routed_commits` over `-1 HEAD` as the shared reader (M4).** It answers in 942 ms, past the
  cost rule.
- **Move the leg to the drift-audit descriptor (L1).** The registry row records why that reds the
  deployer.

## 5. Production-readiness checklist

- **security** — Each verb reads the index, HEAD and its first parent, and writes nothing. The new
  reader runs two fixed git argvs with no input from the message.
- **perf / scale** — The record population is linear in the tracked records, 2494 today. AC8 holds
  the deviation verb's median under 1000 ms, and records the Red-fix verb's median and its cause with
  no bound. Every commit pays one `diff-tree` for the selector.
- **error / empty / loading states** — An unborn HEAD, a root commit and a merge contribute no path
  from HEAD's change. A git failure in the new reader is the verb's existing `Refusal`, exit 2, which
  every hook block lets through with its line.
- **observability** — The REFUSED line names its base. The Red-fix skip line names both inputs it read.
- **risks** — A fresh commit over a routed HEAD has its `Red-fix:` trailer graded where the push would
  not; a fresh commit over an unrecorded frozen edit is refused; a commit over a spec-changing HEAD
  starts the verb. A record's working copy, not its staged copy, is read. A port alone changed in a
  backticked `host:port` is still immaterial.
- **testing** — The New arms in §7, each seen red before its change.
- **migration** — None. The real tree's seed rows are unchanged (AC4).
- **user docs** — `help/deviation-close.md`, `help/red-fix-lane.md`, `help/commit-checks.md` and the
  drift-audit kit README (S13).

## 6. Acceptance criteria

The commands run from the worktree root with these names set. The clone gives the criteria an index
and a working tree of their own, so the worktree and its index are never touched.

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
W=$PWD; MT=$W/tools/memory-tree
T=<the run's scratch directory, outside the repository>
S=memory/builds/dFreeFlow/spec/2026-12-14-spec-TOOL-dFreeFlow-3.md
R=memory/builds/dEarlyVerdict/build/2026-12-14-build-TOOL-dEarlyVerdict-10-deviation-99.md
C=$T/c
git clone -q --shared --no-checkout "$W" "$C"
git -C "$C" checkout -q --detach "$(git -C "$W" rev-parse HEAD)"
git -C "$C" -c user.name=p -c user.email=p@p commit -q --no-verify --allow-empty -m "probe: base"
B=$(git -C "$C" rev-parse HEAD)
```

A clone criterion first runs `git -C "$C" reset -q --hard "$B"` and then works with `cd "$C"`. It
commits with `git -c user.name=p -c user.email=p@p commit -q --no-verify`. The frozen edit is
`git show HEAD:$S | sed 's/of 8660 (PINNED/of 8661 (PINNED/' > $S` then `git add $S`. The record `$R`
holds `**Serves:** deviation TOOL-dEarlyVerdict-10` and `- **Departs from:** TOOL-dFreeFlow-3@rev-5 [§5]`.
The deviation verb is `"$PY" "$MT/deviation_join.py" --staged`, and the Red-fix verb is
`"$PY" "$MT/routed_commits.py" --red-fix-message "$T/m"`.

- **AC1** — When the clone holds the frozen edit and `$R` written and added, the deviation verb exits 0
  and its admitted line names `$R` and `TOOL-dFreeFlow-3@rev-5`. With `$R` departing from
  `TOOL-dFreeFlow-3@rev-4` and added again, it exits 1. With the rev-5 record moved by `git mv` into
  `memory/builds/dEarlyVerdict/reviews/` under the same name, it exits 1.
  Red when: the record filed under another build and unit stem leaves the verb at exit 1, as at BASE,
  or the copy outside a `build/` folder admits the edit.
  fixture: `$S` is CLOSED at rev-5 at BASE, and no tracked record departs from `TOOL-dFreeFlow-3@rev-5`.
  cost: the clone's checkout of the tree, tens of seconds on node d.
- **AC2** — When `check_material` runs from `"$PY" -c` in `tools/memory-tree` over the four §4 table
  rows marked M2 and the row `a real re-pin`, the M2 rows return True and the re-pin row returns False.
  Red when: the `127.0.0.1:8080` row or the `1e10000` row returns False, as at BASE.
- **AC3** — When `"$PY" "$MT/ratchet.py" measure-cutoffs` runs in a fresh `git init` repository at
  `$T/m` whose `.fix.conf` holds `export X_CUTOFF="2026-01-01"`, `  Y_CUTOFF="2026-02-02"`,
  `Low_CUTOFF="2026-03-03"` and `Z_CUTOFF="2026-04-04"`, one per line, it prints four rows, one per key,
  their dates `20260101`, `20260202`, `20260303` and `20260404`.
  Red when: the export, indented or mixed-case line prints no row; at BASE only `Z_CUTOFF` prints.
- **AC4** — When `"$PY" tools/memory-tree/ratchet.py measure-cutoffs | cut -f1,2 | sort` is compared
  by `diff` with the conf and key columns of the uncommented rows of `memory/project/date-cutoffs.txt`,
  sorted, `diff` prints nothing.
  Red when: the widened grammar seeds a row the ledger does not hold, or drops one it holds.
  figure: DERIVED at observation time; 41 rows on both sides at BASE.
- **AC5** — When `$T/m` holds `fix: a`, a blank line and `Red-fix: not a leg`, and the clone commits a
  line appended to `tools/memory-tree/README.md`, the Red-fix verb exits 1, printing
  `routed-commits FAILED` and naming `Red-fix: not a leg` and `tools/gate-legs.json`. With `README.md`
  then changed and added, it still exits 1. Reset to `$B` with only `README.md` changed and added, it
  exits 0 and prints `neither the index nor HEAD's own change`.
  Red when: the message-only amend exits 0 printing `stages no path under ROUTED_PATHS`, as at BASE,
  or the unrouted commit over `$B` is graded.
- **AC6** — When the clone commits the frozen edit and the index equals HEAD, the deviation verb exits
  1 and its REFUSED line names `$S`, `TOOL-dFreeFlow-3@rev-5` and `HEAD's first parent`. With `$R`
  then added and committed by `git commit --amend --no-edit`, it exits 0.
  Red when: the message-only amend exits 0 reading `0 spec(s)`, as at BASE.
- **AC7** — When a throwaway repository wires a copy of `.githooks/pre-commit` through
  `core.hooksPath`, with the tracked resolver under `tools/lib`, `.githooks/gate-env.sh` holding
  `GOV_KITROOT=tools`, and a stand-in `deviation_join.py` under `tools/memory-tree` that prints
  `FROZEN RAN` and its argv and exits 1, a commit made with `--no-verify` that stages a spec path, then
  `git commit --amend -m again` with nothing staged, is refused. Its output holds
  `FROZEN RAN --staged` and `git rev-parse HEAD` is unmoved. A commit staging only `README.md` over a
  HEAD that changed no spec prints no `FROZEN RAN`.
  Red when: the amend lands with no stand-in run, the selector reading the staged names alone.
- **AC8** — When the deviation verb runs five times in AC6's committed state, and the Red-fix verb
  five times in AC5's routed state, each timed by `date +%s%N`, the deviation verb's median is under
  1000 ms, and the Red-fix verb's median is recorded with its cause and held to no bound. When
  `git diff-tree --no-commit-id -r --name-only HEAD` runs five times in `$W`, its median is recorded.
  The builder records every reading and the node in the acceptance ledger line for AC8.
  With `MT` the worktree's kit the Red-fix verb read 2193, 2788, 1435, 1638 and 1524 ms, median 1638
  ms, of which `read_head_change` adds 34 to 51 ms (PINNED, 2026-12-19, node d). With the kit copied
  into the clone it read 965, 970, 943, 927 and 973 ms, against the base verb's 910, 904, 882, 926
  and 919 ms (PINNED, 2026-12-19, node d). The cause is `build_id_re` in
  `tools/memory-tree/routed_commits.py`, 1285 of 1519 ms in a profile of the routed run (PINNED,
  2026-12-19, node d): its slug class costs three `policy.py get` processes through
  `read_policy_value` in `tools/memory-tree/tree_lib.py`, against the repository the kit lives in.
  That read precedes the routed test since TOOL-dEarlyVerdict-1, and this unit does not touch it.
  Red when: the deviation verb's median reaches 1000 ms, or the ledger line omits a Red-fix reading.
  figure: DERIVED at observation time for the deviation verb, whose bound is the brief's cost rule;
  PINNED for the Red-fix verb, as above.
- **AC9** — When a throwaway repository wires the hook as AC7 does, with a stand-in `ratchet.py` that
  prints `RATCHET STUB` and its argv and exits with the code in a file beside it, a commit staging
  `memory/project/date-cutoffs.txt` is refused with HEAD unmoved at exit 1, lands at exit 0, and at
  exit 2 lands and prints `cutoff-dates leg could not run (exit 2)`.
  Red when: exit 1 lets the commit land, the block's `rc=1` replaced by `:`, or exit 2 refuses it, as
  at BASE.
- **AC10** — When the same wiring holds a stand-in `lexicon.py` that prints `LEXICON STUB` and its
  argv and exits as AC9's does, a commit staging `zz-probe.sh` under the fixture build `tB`'s `build/`
  folder prints `LEXICON STUB --staged --` followed by that path. The commit is refused with HEAD
  unmoved at exit 1, lands at exit 0, and at exit 2 lands and prints
  `lexicon staged leg could not run (exit 2)`.
  Red when: exit 1 lets the commit land, the `.sh` alternative is dropped from the selector, or exit 2
  refuses the commit, as at BASE.
- **AC11** — When `check_lander_mint` runs from `"$PY" -c` in `tools/memory-tree` over a commit dict
  whose subject is `mint: kit versions onto upstream/main at 1234abcd` and whose `mint` is that sha8
  and 32 zeros, it returns False with `Pass` values `[]` and `["pending"]`, and True with `["none"]`.
  Red when: the `derive_tokens(...) == ["none"]` conjunct is deleted and the first two return True.
- **AC12** — When `check_cited_pairs` runs from `"$PY" -c` in `tools/memory-tree`, it returns 26 arms,
  one per §4 table row, and every arm is held.
  Red when: any `CITATION_FORM` alternation, either lookahead of the sha arm or the `e` exclusion is
  removed and an arm is not held; at BASE the function does not exist.
- **AC13** — When `"$PY" -c` loads `tools/gate-legs.json`, the `drift-audit selftest` row's guard holds
  the `{prefix}` form of `tools/memory-tree/ratchet.py`, `tools/memory-tree/legacy_ledger.py` and
  `tools/memory-tree/coverage_join.py`, and `"$PY" tools/run-gates/leg_factory.py --check` exits 0.
  Red when: a path is absent, as at BASE, or the manifest is hand-edited so `--check` names the row.
- **AC14** — When `"$PY" tools/memory-tree/gotchas.py --check` runs it exits 0, and
  `"$PY" tools/memory-tree/gotchas.py --for-paths tools/memory-tree/deviation_join.py` names
  `commit-time-diff-blind-to-amend`. A `grep` for that name lists it in `memory/gotchas/INDEX.md`,
  `memory/map/features/memory-tree-hygiene.md` and `memory/map/generated/MAP.md`.
  Red when: the record has no anchor the checklist selects, or no dossier claims it.
- **AC15** — When `grep -n -- "--amend"` runs over `help/deviation-close.md` and
  `help/red-fix-lane.md`, each names the amend, and `grep -n "could not run (exit 2)"
  help/commit-checks.md` lists both checks' lines.
  Red when: a page still says the checks read only the staged set, or omits the exit-2 pass-through.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `routed-commits selftest` · `branch-guard self-test` · `drift-audit selftest` · `transition-audit arms` · `policy fixtures` · `docs` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest`

New arm: `tools/memory-tree/deviation_join.py` · covers AC1 AC6 AC12 · its `--selftest`, which `routed_commits.py --selftest` runs, gains a staged case with a record under another build and unit stem, a message-only-amend case, and the `check_cited_pairs` table; their failing cases are BASE's step 7, BASE's `HEAD`-only base and each `CITATION_FORM` target removed · none
New arm: `tools/memory-tree/routed_commits.py` · covers AC5 AC11 · its `--selftest` gains a message-only-amend case over a routed commit and the two `lander` cases; their failing cases are BASE's staged-only routed test and the `Pass:` conjunct deleted · the suite's recorded count, where one is declared
New arm: `tools/drift-audit/selftest.py` · covers AC3 · `test_cutoff_keys_armed` gains the seeded-ledger block over an exported, an indented and a mixed-case key; its failing case is BASE's `CUTOFF_RE` seed · `CHECK_FLOOR`
New arm: `.githooks/pre-commit.test.sh` · covers AC7 AC9 AC10 · the frozen-spec section gains the amend case, and the date-cutoffs and staged-names fixtures gain exit 1, 0 and 2 runs and a staged `.sh`; their failing cases are the staged-only selector, each block's `rc=1` replaced by `:`, and the `.sh` alternative removed · none

The suites are run directly by the main loop at the close. The routed-commits and drift-audit
self-tests are slow and run only on the owner's typed `slow suites:` opt-in; their new arms are seen
red first by the direct criteria above.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-15 · initial draft, from the MEDIUM and LOW sections of
  `2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1` and the framing of
  `2026-12-14-prompt-TOOL-dEarlyVerdict-1-9-prompt-writer`, grounded at `8998faf9`.
- rev-2 · 2026-12-19 · §6 AC8 · §5 · folds `2026-12-19-build-TOOL-dEarlyVerdict-10-deviation-15`
  (loosening): the Red-fix verb's median is recorded, not held under 1000 ms; it read 1638 ms
  (PINNED, 2026-12-19) with the worktree's kit, from the policy reads of `build_id_re`, which predate
  this unit. The deviation verb keeps the bound. Section 5's perf / scale bullet follows AC8.
- rev-2 · 2026-12-19 · §4 Files touched · folds `2026-12-19-build-TOOL-dEarlyVerdict-10-deviation-16`
  (additive): the list gains `tools/memory-tree/README.md`, `memory/project/shell-role.txt`, the widen
  record and the acceptance ledger, the first two declared by `--dispatch`.

## 10. Reuse audit

The seams extended: `tools/memory-tree/deviation_join.py#read_records`, given a `reader` keyword, and
`#derive_joins`, called as the push calls it; `#derive_record_address` and `#check_staged_specs`;
`#derive_cited_form` and its pattern; `tools/memory-tree/routed_commits.py#run_git`, under the new
`read_head_change`, which `deviation_join.py` already imports through `routed_commits`;
`tools/memory-tree/tree_lib.py#parse_conf_line`, now the seed's line test; the hook's
`read_hook_staged`, `resolve_kit_gate` and its frozen-spec exit switch, copied to the two blocks; the
existing `lander` dict, `test_cutoff_keys_armed` and the `pre-commit.test.sh` fixtures; and the
registry row with `leg_factory.py --write`. `reuse_lookup.py "paths the head commit changed against its
first parent on amend"` ranked `changed` in `run-gates.sh`, `read_head_sha` and `read_commits`; none
reads a commit's paths against its first parent at hook cost, and `read_routed_commits`, which does,
costs 942 ms. `reuse_lookup.py "conf cutoff key line grammar export prefix"` ranked `load_conf` and
`parse_conf`; `parse_conf_line` is the kit's line form of the same grammar.

Recall terms used: amend first parent diff-tree staged index deviation record population citation form cutoff seed export guard
