# DEPL-aFittedClock-3 — the renormalize guard refuses only what was dirty before the run

**Status:** CLOSED · rev-4 · 2026-12-27 · node a · Tier-2 · base 444ea8d9 · streams deployer · order 3

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-DEPL-aFittedClock-3-1-acceptance-ledger.md](../build/2026-12-27-build-DEPL-aFittedClock-3-1-acceptance-ledger.md) | log | — |
| [2026-12-27-build-DEPL-aFittedClock-3-deviation-1.md](../build/2026-12-27-build-DEPL-aFittedClock-3-deviation-1.md) | deviation | — |
| [2026-12-27-build-DEPL-aFittedClock-3-deviation-2.md](../build/2026-12-27-build-DEPL-aFittedClock-3-deviation-2.md) | deviation | — |
| [2026-12-27-build-DEPL-aFittedClock-3-deviation-3.md](../build/2026-12-27-build-DEPL-aFittedClock-3-deviation-3.md) | deviation | — |
| [2026-12-27-build-DEPL-aFittedClock-3-deviation-4.md](../build/2026-12-27-build-DEPL-aFittedClock-3-deviation-4.md) | deviation | — |
| [2026-12-27-build-DEPL-aFittedClock-3-deviation-5.md](../build/2026-12-27-build-DEPL-aFittedClock-3-deviation-5.md) | deviation | — |
| [2026-12-27-build-DEPL-aFittedClock-3-red-fix-2.md](../build/2026-12-27-build-DEPL-aFittedClock-3-red-fix-2.md) | red-fix | — |
| [2026-12-27-build-DEPL-aFittedClock-3-red-fix-5.md](../build/2026-12-27-build-DEPL-aFittedClock-3-red-fix-5.md) | red-fix | — |
| [2026-12-27-build-DEPL-aFittedClock-3-red-fix-6.md](../build/2026-12-27-build-DEPL-aFittedClock-3-red-fix-6.md) | red-fix | — |
| [2026-12-27-build-DEPL-aFittedClock-3-red-fix-7.md](../build/2026-12-27-build-DEPL-aFittedClock-3-red-fix-7.md) | red-fix | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-1-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-10-skeptic.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-10-skeptic.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-11-builder.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-11-builder.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-12-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-12-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-13-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-13-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-14-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-14-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-15-builder.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-15-builder.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-16-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-16-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-17-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-17-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-2-spec-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-2-spec-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-3-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-3-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-4-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-4-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-5-builder.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-5-builder.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-6-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-6-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-7-reviewer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-7-reviewer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-8-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-8-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-9-prompt-writer.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-9-prompt-writer.md) | log | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-fix-2.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fix-2.md) | research | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-fix.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fix.md) | research | TOOL-aFittedClock-1 |
| [2026-12-27-prompt-DEPL-aFittedClock-3-fold-2.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold-2.md) | research | — |
| [2026-12-27-prompt-DEPL-aFittedClock-3-fold.md](../prompts/2026-12-27-prompt-DEPL-aFittedClock-3-fold.md) | research | TOOL-aFittedClock-1 PLAY-aFittedClock-2 |
| [2026-12-27-prompt-TOOL-aFittedClock-1-brief.md](../prompts/2026-12-27-prompt-TOOL-aFittedClock-1-brief.md) | research | TOOL-aFittedClock-1 PLAY-aFittedClock-2 |
| [2026-12-27-review-DEPL-aFittedClock-3-diff-review-round1.md](../reviews/2026-12-27-review-DEPL-aFittedClock-3-diff-review-round1.md) | diff-review | TOOL-aFittedClock-1 PLAY-aFittedClock-2 |

<!-- /gen:spec-records -->

## 1. Goal

`apply` and `update --write` refuse their own renormalize over files the run itself wrote, wherever the
target pins every path to LF. The guard now refuses a path only where it was already dirty before the
run's first write, so an adopter's first install and first update finish in one run.

## 2. Scope (IN)

- **S1** — One new function in `tools/govkit/govkit.py`, `read_head_diff(target, receipt=None)`, returns
  the paths that differ from HEAD, minus the pair `ADOPT_STAGED_RECEIPT` names. It replaces both guards'
  own `git diff` read. Observed by AC1, AC2 and AC6.
- **S2** — `_cmd_apply` and `_cmd_update` each call it with the receipt right after
  `demand_writable_target` and keep the answer, then call it again with the target alone at the guard.
  Given the receipt, it also leaves out what an earlier, uncommitted run of gov staged: a path whose row
  records an `oid` and which `dirty_claimed_paths` does not call dirty. A path refuses only where it is
  pinned to LF, differs now, is in the first answer, and is not among the verb's own writes. S3 states how
  `_cmd_apply` answers for `.gitattributes`, and §4 states the limits.
  Observed by AC1, AC2, AC3 and AC4, and by the arm in §7.
- **S3** — In `_cmd_apply` the run's own writes are its `staged` list alone. Before the first write,
  `.gitattributes` leaves the first answer. It joins it again where the receipt claims no row of that path
  and `git status`, asked with `--untracked-files=all`, prints anything for it or fails. So a first `apply`
  refuses over an edited or an untracked `.gitattributes` and names it. Where the receipt claims the row,
  the precondition has already judged the operator's part, and a second uncommitted `apply` passes.
  Observed by AC1, and by the arm in §7.
- **S4** — The receipt pair leaves the LF path list of both verbs, so the renormalize never stages it.
  In `_cmd_apply` the same list feeds the check of the index after the renormalize. Observed by AC2 and
  AC5.
- **S5** — The comments that describe the old rule state the new one: those at both guards, the one on
  `ADOPT_STAGED_RECEIPT`, and the two in `tools/govkit/selftest.py` named in §4. Observed by AC6.
- **S6** — The check of the index after the renormalize in `_cmd_apply` reports only a pinned blob whose
  index field in `git ls-files --eol` is `i/crlf` or `i/mixed`. A binary blob and a blob with no line
  ending pass. Observed by AC7.

## 3. Non-goals (OUT)

- No change to `eol_population`, to the dirty-path precondition, or to what a rollback restores.
- No change to the refusal's text, to the test for a pinned path missing from the worktree, or to the
  rule that `update` skips the renormalize on a run with findings.
- No shared body for the two guards. They differ in their precondition, their own writes and their
  steps afterwards, as DEPL-cMendedVintage-25 measured. Only the read is shared.
- No refusal over a pinned path somebody edits while the run is going. It is staged with the rest. The
  brief accepts this cost.
- No repair of the `u2pins` fixture in `tools/govkit/selftest.py`. Its `apply --kits push-main` is refused
  at the base, because push-main requires run-gates (§4 Evidence).
- No exemption for a CRLF text file the target marks `-text` under an `eol=lf` rule. Git never converts
  it, so S6's check still reports it, as at the base.
- No version bump. The lander mints it.

### Edges

none

## 4. Design

### Evidence

A scratch gov with one kit, which declares one `lf_pin`, was driven with the engine at the base. The
target's own `.gitattributes` held `* text=auto eol=lf`. All results are PINNED 2026-12-27.

| Run | Exit | Paths the refusal names |
|---|---|---|
| first `apply` | 1 | `.gitattributes` |
| the same `apply` again, nothing committed | 1 | `.gitattributes` |
| `update --write` over a moved pin block, all committed | 1 | `.governance/install.json`, `.governance/install.sums` |
| the same `update --write`, `notes.md` edited before it | 1 | the receipt pair and `notes.md` |
| first `apply`, `notes.md` edited before it | 1 | `.gitattributes` and `notes.md` |

The suite's `u2pins` fixture was replayed by hand over a target with the attributes line above. Its
`apply --kits push-main` exits 2 with `'push-main' requires 'run-gates'`, before any write. The arms
labelled `[-2]` that follow it read a receipt that is not there, so this unit's arms do not build on it.

### The reader

```python
def read_head_diff(target: pathlib.Path, receipt: dict | None = None) -> set[str]:
    out = subprocess.run(["git", "-C", str(target), "diff", "--name-only", "-z", "HEAD"],
                         capture_output=True, text=True, encoding="utf-8")
    differs = {p for p in out.stdout.split("\0") if p and p not in ADOPT_STAGED_RECEIPT}
    landed = {f["path"]: f["oid"] for f in (receipt or {}).get("files") or []
              if f.get("oid") and f.get("path") in differs and f["path"].isascii()
              and (target / f["path"]).is_file()}
    return differs - (set(landed) - set(dirty_claimed_paths(target, list(landed), landed)))
```

The receipt is what tells a seed from an operator's edit. The first run stages the seed and the next run
skips it, so it is dirty before that run and no write of it. `dirty_claimed_paths` is the one definition of
gov's own staging: a path whose index blob is the recorded `oid` and whose worktree file matches the index.

A path with no worktree file is never asked about, nor is one whose name is not ASCII. Both stay in the
answer. `dirty_claimed_paths` reports the first under a longer string, and it decodes names in the host
codepage, so it could read the second as absent from the index.

The argv stays a literal list holding `-z`, because the suite's `check_git_split_parses` grades that
shape. The comments on `-z` and on the absent pathspec move here from the two guards. `update`'s copy
passed no `encoding`, so it read names in the host codepage; the one reader ends that difference.

The function sits above `demand_writable_target`. `ADOPT_STAGED_RECEIPT` stays where it is defined.

### The guards

Both verbs bind `_pre_dirty = read_head_diff(target, receipt)` on the statement after
`demand_writable_target`.
In `_cmd_update` that is inside the `if write:` of the ordinary path. The source-mode call returns
before the guard and gets no read. Each guard then computes its dirty list as the LF set, intersected
with `read_head_diff(target)` and with `_pre_dirty`, minus its own writes.

| Verb | Own writes |
|---|---|
| `_cmd_apply` | `set(staged)` |
| `_cmd_update` | `written_paths` plus `_reaped` |

The third term of `update`'s set today, the declared paths of a `[[regenerate]]` block that were clean
before its argv ran, is deleted. Such a path was clean before the run too, so `_pre_dirty` answers it.

The own-writes term still matters after S2. A second `apply` over an uncommitted first one finds the first
run's files dirty before it starts, and `staged` lists the ones this run wrote again.

`.gitattributes` is not in `staged`, and `_cmd_apply` answers for it right after it binds `_pre_dirty`. The
verb splices its block into whatever the file holds and stages it, so afterwards nothing tells an
operator's lines from gov's. The path is first discarded from `_pre_dirty`. What follows depends on the
receipt:

- **The receipt claims a row of the path.** It stays out. That row has no `oid`, so the first read cannot
  take it off, but `demand_writable_target` has already refused an operator's change outside gov's block.
  What is left dirty is the block, and a second uncommitted `apply` passes.
- **The receipt claims none, or there is no receipt.** `git status --porcelain --untracked-files=all` is
  asked about that one path. Any output, or a non-zero exit, puts the path back, and the guard then
  refuses over it by name. The command is `status` because `git diff HEAD` lists no untracked file. The
  flag is there because `status.showUntrackedFiles=no` in the operator's config hides one from `status`.

`_cmd_update` has no such step.

Two limits remain, and the comment at `apply`'s guard states both:

- **A file an adopter program wrote in an earlier, uncommitted run.** Where it is tracked and pinned, a
  second run refuses over it, as at the base. The receipt holds no `oid` for it, so nothing there tells
  it from an operator's edit.
- **An operator's edit to a seed.** Unstaged, it refuses every time. Staged, it refuses once: the refused
  run records the index blob as the row's `oid`, so the next run reads it as gov's own staging. That
  content was in the index already, so no worktree-only work is folded in.

### The receipt pair

`lf_paths` in `_cmd_apply` and `_rn_lf` in `_cmd_update` drop the pair where each list is built. Every
later use follows from that one place: the missing-path test, the renormalize, the staging journal
lines, the index check and the row's `renormalized` list. Both verbs write the receipt again after the
renormalize, so a staged copy would be stale at once.

### The index check after the renormalize

The check asks whether the field holds `i/lf`, so it reports every other answer git gives. Read with git
2.56.1 under `* text=auto eol=lf` (PINNED 2026-12-27):

| Blob | Field before `git add --renormalize` | Field after |
|---|---|---|
| LF text | `i/lf` | `i/lf` |
| CRLF text | `i/crlf` | `i/lf` |
| mixed text | `i/mixed` | `i/lf` |
| no line ending, or empty | `i/none` | `i/none` |
| binary | `i/-text` | `i/-text` |

The renormalize cannot move the last two rows, so the base fails every first `apply` over a target that
pins every path and tracks such a file. A binary may hold CR bytes, as a PNG's signature does, and git
still leaves it alone. The main loop saw ten such findings over a clone of SDR at its pre-adoption commit
(PINNED 2026-12-27).

The test becomes `ln.split()[0] in ("i/crlf", "i/mixed")`. The message, the population and the count in
the step line follow from it unchanged. `_cmd_update` holds no such check.

### Comments in the suite

Two passages above the first `[-2] AC1` arm become false. One says the added `.gitattributes` rule arms
the subtraction. The other says `apply`'s hole is left where it is. The comment above `[-2] AC5` says
that every earlier run would refuse without the subtraction. Each is rewritten to the rule of S2, and
no `check` line of these arms changes.

### Inventory

| Identifier | Kind |
|---|---|
| `read_head_diff` | function in `tools/govkit/govkit.py`, graded by the lexicon's verb table |
| `_pre_dirty` | local in `_cmd_apply` and `_cmd_update` |
| `check_renormalize_guard` | function in `tools/govkit/selftest.py`, graded by the same table |

### Files touched (estimate)

- `tools/govkit/govkit.py`
- `tools/govkit/selftest.py`
- `memory/map/generated/symbols.json`, as `gen_map.py --write` renders it. The pre-commit hook refuses a
  commit whose symbol file does not list the two new functions.

### Bug classes

- `fixture-passes-by-finding-nothing` — a target without the all-path pin passes at the base too, so
  each arm first asserts that git resolves `eol: lf` for the path it is about.
- `a-new-local-collides-in-a-long-function` — `_pre_dirty` is bound near the top of two very long
  functions and read near their ends.
- `two-answers-to-one-question` — the guard's read stood in two copies, and only one named its encoding.

### Alternatives rejected

- Add the receipt and each adopter output to the lists of own writes. The next file a step writes would
  refuse again.
- Move the receipt write below the renormalize. The step walk and the adopters read that receipt.

## 5. Production-readiness checklist

- security — the guard still stands between the run and an operator's uncommitted work. A path dirty
  before the run refuses as before, unless it is among the verb's own writes or the receipt shows that gov
  staged it. A `.gitattributes` the operator left uncommitted refuses a first `apply`, although that run
  writes the file. The limit on a staged edit to a seed is in §4.
- perf / scale — one more `git diff` per writing run, with no pathspec. Where files the receipt records
  differ from HEAD, the first read adds one `dirty_claimed_paths` call, which names those files on git's
  command line. The precondition above it already names every row a writing verb can write, so an
  uncommitted install adds no larger list than that one, plus its seeds. Where the receipt claims no row
  of `.gitattributes`, `apply` also runs one `git status` over that one path before its first write.
- error / empty / loading states — before the first commit `git diff HEAD` fails and both reads are
  empty, so nothing refuses, as today. With a HEAD, the precondition just above the first read already
  refuses a target whose `git diff` fails, wherever a receipt claims a path. A `git status` that fails
  over `.gitattributes` counts as an uncommitted file, never as a clean one.
- observability — the refusal's text is unchanged, and now names only paths dirty before the run.
- risks — the edit made during a run, accepted in §3. A first `apply` over a `.gitattributes` the operator
  had edited or left untracked refuses at the guard and names the file. The verb has already spliced and
  staged it by then, so the operator's lines are in the index beside gov's block. The refusal reports
  that, and does not undo it. The next run stops at the precondition until those lines are committed.
- testing — the arm in §7. No arm observes `update`'s own-writes term alone, and the unit says so in the
  comment it rewrites.
- migration — none. The engine that runs is gov's own, so an adopter's next run has the fix, and a revert
  of the commit restores the old guard.
- user docs — N/A — no page under `help/` or `docs/` describes the guard.

## 6. Acceptance criteria

Every criterion runs a scratch gov whose one kit declares an `lf_pin`, over a scratch target whose own
`.gitattributes` holds `* text=auto eol=lf` and which tracks a `notes.md` no receipt claims.

- **AC1** — When `govkit.py apply` runs for the first time over the target, it exits 0 and its output does
  not hold `not clean relative to HEAD`. The same command run again with nothing committed also exits 0
  where the files the first run left are its landed files, its seeds and `.gitattributes`. One kind of
  file does not come off: a pinned, tracked file that an adopter program wrote in that earlier run has no
  `oid` in the receipt, so the second run refuses over it, as at the base. No arm observes that refusal.
  Red when: `.gitattributes` stays in `apply`'s first answer, or `git status` puts it back, although the
  receipt claims its row, or the first read does not take the receipt and the first run landed a seed.
  Each refuses the second run.
- **AC2** — When `govkit.py update --write` runs over the committed install and gov's pin block has moved,
  it exits 0 and prints `renormalize: re-staged`. Afterwards `git diff --cached --name-only` names
  neither path of `ADOPT_STAGED_RECEIPT`.
  Red when: the guard counts the receipt this run wrote, as at the base, or the renormalize stages it.
- **AC3** — When `notes.md` is edited before the `update --write` of AC2, the run exits 1, its
  `not clean relative to HEAD` line names `notes.md` and no other path, and `git diff --cached --name-only`
  does not name `notes.md`.
  Red when: the first read happens after a write or not at all, or the line still names the receipt.
- **AC4** — When `notes.md` is edited before a first `govkit.py apply`, the run exits 1, its
  `not clean relative to HEAD` line names `notes.md` and no other path, and `git diff --cached --name-only`
  does not name `notes.md`.
  Red when: `apply` has no first read, or the line still names `.gitattributes`.
- **AC5** — When `govkit.py apply` runs again over the committed install, whose committed
  `.governance/install.json` blob holds CRLF, it exits 0 and `git diff --cached --name-only` does not name
  that file.
  Red when: the pair stays in the list, so the renormalize stages it or the index check fails over it.
  fixture: the blob is written with `git hash-object -w --stdin` and `git update-index --cacheinfo`, then
  committed from the index.
- **AC6** — When `git grep -n "read_head_diff(" -- tools/govkit/govkit.py` runs, it prints the definition
  and four calls, two in each verb. `git grep -nE "left where it is rather than repaired|THE SECOND RULE ARMS THE SUBTRACTION" -- tools/govkit/selftest.py`
  prints nothing.
  Red when: a guard keeps its own read, or a comment still describes the old rule.
- **AC7** — When a first `govkit.py apply` runs over the target, which also tracks `logo.bin`, a binary
  with a NUL byte, and `flat.json`, a file with no newline, it exits 0 and its output does not hold
  `INDEX blob is not LF`. When the run of AC4 is made over a target that tracks those two and a
  `crlf.md` whose committed blob holds CRLF, the only path its `INDEX blob is not LF` lines name is
  `crlf.md`.
  Red when: the check reports every field but `i/lf`, as at the base, which names `logo.bin` and
  `flat.json`, or it stops reporting `i/crlf`, which leaves `crlf.md` unnamed.
  fixture: a renormalize that runs turns `crlf.md` into LF, so the second run uses the refusal over
  `notes.md`, which leaves the CRLF blob in place. The blob is written as in AC5.

## 7. Gates

`govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `policy fixtures` · `check-wiring self-test` · `lexicon naming predicates` · `playbook parity`

The self-tests run only on the owner's typed opt-in. The new arm is observed RED over 444ea8d9 and then
GREEN by a direct call of its function. Its two cases over the operator's own `.gitattributes` are observed
RED over c5abc911c0 instead, because the base refuses over that file whoever wrote it.

New arm: `tools/govkit/selftest.py` · covers AC1 AC2 AC3 AC4 AC5 AC7 · a new function `check_renormalize_guard`, called after `check_update_safety`; the base engine refuses over the run's own writes in every case, and reports `logo.bin` and `flat.json` as not LF; it also installs and updates a target that tracks a pinned file the kit's adopter and its regenerate write, where neither verb may refuse, which reds when a guard does not read `_pre_dirty`; and it runs `apply`, `apply --resume` and `update --write` over an uncommitted install that landed a seed, which red when the first read does not take the receipt, and over an unstaged edit to that seed, which must refuse; and it runs a first `apply` over an edited `.gitattributes`, and over an untracked one that `status.showUntrackedFiles=no` hides, where each must exit 1 and name that file alone, which reds when `apply` counts the file as its own write or asks without `--untracked-files=all` · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-27 · initial draft.
- rev-2 · 2026-12-27 · S6 · AC7 · §3 · §4 · §7 · the driver's amendment before the build: the index check
  after the renormalize reports only `i/crlf` and `i/mixed`, and the arm covers it.
- rev-3 · 2026-12-27 · §2 S1, S2 · §4 The reader, The guards, Files touched · §5 · §6 AC1 · §7 · §10 ·
  folds `2026-12-27-build-DEPL-aFittedClock-3-deviation-1`, `2026-12-27-build-DEPL-aFittedClock-3-deviation-2`,
  `2026-12-27-build-DEPL-aFittedClock-3-deviation-3` and `2026-12-27-build-DEPL-aFittedClock-3-deviation-4`,
  as built at `e4c2a55daa`. §7 names `recall floor`, which the symbol file trips.
- rev-4 · 2026-12-27 · §2 S2, S3 · §4 The guards · §5 · §6 AC1 · §7 · folds
  `2026-12-27-build-DEPL-aFittedClock-3-deviation-5`, as built at `eab994276d`.

## 10. Reuse audit

- No reuse scout record exists for this unit, since the house index passed its time bound. For the read,
  no existing seam fits. `dirty_claimed_paths` reads only the paths a receipt claims, so the first read
  calls it for those alone,
  `demand_adopt_index_clean` compares only the index with HEAD, and `read_dirty_paths` belongs to the
  run-gates kit and reads `git status`. The new function is the two guards' own read, made one. The seams
  reused are `ADOPT_STAGED_RECEIPT`, `written_paths` and, for the arm, `build_scratch_gov`, `SAFE_REG` and
  `SAFE_DEPLOY`. The prior records of this guard are DEPL-cMendedVintage-10 and DEPL-cMendedVintage-25.
- Recall terms used: `renormalize pinned population clean HEAD dirty staged written_paths gitattributes
  lf_pin receipt`
