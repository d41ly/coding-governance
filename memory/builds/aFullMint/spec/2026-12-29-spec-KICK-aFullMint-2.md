# KICK-aFullMint-2 — a change that moved version markers alone owes no manifest audit

**Status:** INPROGRESS · rev-2 · 2026-12-29 · node a · Tier-2 · base b917efc7 · streams kickoff+tooling · order 1 · closes TOOL-aMendedFleet-108

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-29-build-KICK-aFullMint-2-1-acceptance-ledger.md](../build/2026-12-29-build-KICK-aFullMint-2-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-KICK-aFullMint-2-agent-ledger.md](../build/2026-12-29-build-KICK-aFullMint-2-agent-ledger.md) | log | TOOL-aFullMint-1 |
| [2026-12-29-build-KICK-aFullMint-2-deviation-1.md](../build/2026-12-29-build-KICK-aFullMint-2-deviation-1.md) | deviation | — |
| [2026-12-29-build-KICK-aFullMint-2-deviation-2.md](../build/2026-12-29-build-KICK-aFullMint-2-deviation-2.md) | deviation | — |
| [2026-12-29-build-KICK-aFullMint-2-deviation-3.md](../build/2026-12-29-build-KICK-aFullMint-2-deviation-3.md) | deviation | — |
| [2026-12-29-build-KICK-aFullMint-2-deviation-4.md](../build/2026-12-29-build-KICK-aFullMint-2-deviation-4.md) | deviation | — |
| [2026-12-29-build-KICK-aFullMint-2-deviation-5.md](../build/2026-12-29-build-KICK-aFullMint-2-deviation-5.md) | deviation | — |
| [2026-12-29-build-KICK-aFullMint-2-deviation-6.md](../build/2026-12-29-build-KICK-aFullMint-2-deviation-6.md) | deviation | — |
| [2026-12-29-build-KICK-aFullMint-2-deviation-7.md](../build/2026-12-29-build-KICK-aFullMint-2-deviation-7.md) | deviation | — |
| [2026-12-29-build-KICK-aFullMint-2-red-fix-1.md](../build/2026-12-29-build-KICK-aFullMint-2-red-fix-1.md) | red-fix | — |
| [2026-12-29-build-KICK-aFullMint-2-role-metrics.tsv](../build/2026-12-29-build-KICK-aFullMint-2-role-metrics.tsv) | log | TOOL-aFullMint-1 |
| [2026-12-29-build-KICK-aFullMint-2-widen-1.md](../build/2026-12-29-build-KICK-aFullMint-2-widen-1.md) | widen | — |
| [2026-12-29-build-KICK-aFullMint-2-widen-2.md](../build/2026-12-29-build-KICK-aFullMint-2-widen-2.md) | widen | — |
| [2026-12-29-build-KICK-aFullMint-2-widen-3.md](../build/2026-12-29-build-KICK-aFullMint-2-widen-3.md) | widen | — |
| [2026-12-29-prompt-KICK-aFullMint-2-1-prompt-writer.md](../prompts/2026-12-29-prompt-KICK-aFullMint-2-1-prompt-writer.md) | log | — |
| [2026-12-29-prompt-KICK-aFullMint-2-2-spec-writer.md](../prompts/2026-12-29-prompt-KICK-aFullMint-2-2-spec-writer.md) | log | — |
| [2026-12-29-prompt-KICK-aFullMint-2-fix-brief-2.md](../prompts/2026-12-29-prompt-KICK-aFullMint-2-fix-brief-2.md) | research | — |
| [2026-12-29-prompt-KICK-aFullMint-2-fix-brief.md](../prompts/2026-12-29-prompt-KICK-aFullMint-2-fix-brief.md) | research | TOOL-aFullMint-1 |
| [2026-12-29-prompt-KICK-aFullMint-2-fold.md](../prompts/2026-12-29-prompt-KICK-aFullMint-2-fold.md) | research | — |
| [2026-12-29-prompt-KICK-aFullMint-2-unit-brief.md](../prompts/2026-12-29-prompt-KICK-aFullMint-2-unit-brief.md) | research | — |
| [2026-12-29-prompt-TOOL-aFullMint-1-brief.md](../prompts/2026-12-29-prompt-TOOL-aFullMint-1-brief.md) | research | TOOL-aFullMint-1 |
| [2026-12-29-review-KICK-aFullMint-2-diff-review-round1.md](../reviews/2026-12-29-review-KICK-aFullMint-2-diff-review-round1.md) | diff-review | TOOL-aFullMint-1 |

<!-- /gen:spec-records -->

## 1. Goal

Check 5 of `skills/session-kickoff/manifest-check.sh` asks for a re-audit after any commit that touches a watched file.
The lander's version step touches such files and changes nothing the manifest claims, so a landing fails its own bar.
After this unit a change that moved version markers and nothing else is no drift, and any other change still is.

## 2. Scope (IN)

- **S1** — `check_version_only_diff` in `skills/session-kickoff/manifest-check.sh` reads one git patch over the watch
  list and succeeds only where every changed line is version-only by the rule in §4. Observed by AC1, AC2 and AC6.
- **S2** — `read_version_only_parent <commit>` prints the first parent the commit is version-only against, over all
  watched paths together, and fails where there is none. For a merge it skips each parent that is a strict ancestor of
  the commit `last-audit` names. Observed by AC1, AC2 and AC4.
- **S3** — Check 5 passes over a watched commit that the newest stamp does not cover only where S2 names a parent, and
  goes on from that parent. Anything else is red as today. Observed by AC1, AC2, AC3, AC4 and AC7.
- **S4** — The staged form of check 5 owes no stamp where S1 succeeds over the staged diff. Observed by AC5.
- **S5** — The refusal texts of check 5 and of its staged form say that a change of version markers alone owes no stamp. The first line
  of each stays as it is, since the suite matches it. The header's line on C5 says the same. Observed by AC2 and AC8.
- **S6** — The header of `tools/push-main.sh` and the comment on `run_minter` there state what now holds: `mint` also
  raises a kit its own writes moved, and a minted carrier on the manifest's watch line owes no stamp. Comments only.
  Observed by AC8.
- **S7** — Two texts that would become false are corrected: the `last-audit` bullet of
  `skills/session-kickoff/MANIFEST-TEMPLATE.md` and the kickoff manifest bullet of `WIRE-INTO-PROJECT.md`. Observed by AC8.

## 3. Non-goals (OUT)

- No machine writes `last-audit`, in the lander or anywhere else. F1 in §8 says why.
- No change to check 9, which counts watched commits since `last-body-change`, a marker move included. The count stands
  at 5 of 10 (PINNED 2026-12-29), and TOOL-aHonedRuleset-13 is the live ask on that counter.
- No change to check 12. On this node its `awk` drops the CR of a CRLF line, so a CRLF manifest passes it. That is a
  separate fault, reported to the driver beside this spec as an ask to file.
- No change to `memory/TEMPLATE-SPEC.md`. It tells a unit's author to plan a re-stamp, and a unit writes no version.
- No change to the watch list, the stamp grammar or `MANIFEST_FORMAT`.
- No code change in `tools/push-main.sh`, and no edit of `tools/govkit/`, which is the other unit of this build.
- No version bump by hand. The lander mints it.

### Edges

none

## 4. Design

### Evidence

All of it is PINNED 2026-12-29. A sketch of the rule below was run read-only over this repository's history:

| Commit | What it is | Check 5 today | With the rule |
|---|---|---|---|
| `1c1da64da2` | the mint commit of the attended landing | red | green |
| `161cf5a378` | a prepared merge, version-only against its first parent | red | green |
| `570a931e1e` | a prepared merge, version-only against its second parent | not run | not run |
| `c22cc94d86` | a prepared merge, version-only against its second parent | red | green |

At `570a931e1e` check 3 refuses the stamp, which names a commit that is no ancestor of that merge. Check 5 is therefore
skipped there, with the old checker and with the new. `read_version_only_parent` alone names the second parent,
`a24c667b0c`. No criterion rests on that row.

`read_version_only_parent` as sketched names no parent for `bea0498a5b`, a commit that moved the content of a watched file.

Four watched files carry a version, each on a line that also holds the marker: `tools/run-gates/run-gates.sh`,
`tools/memory-tree/check-memory-hygiene.sh`, `skills/session-kickoff/manifest-check.sh` and `memory/guides/BUILD-METHOD.md`.

### Definitions of the rule

A **marker** is `gov:kit <id>@<number>`, spelled as `write_version_carriers` in `tools/govkit/govkit.py` reads it: the id
is `[a-z0-9-]+` and the number is `[0-9]+(\.[0-9]+)*`.

A **changed pair** is one removed line and the added line that takes its place. It is version-only where all hold:

1. Both lines hold at least one marker, and the same ids in the same order.
2. The two lines are equal once numbers are masked. The number of a marker is masked where it stands. Any other
   number on the line is masked only where it equals the number of a marker on that same line, and the mask names
   that marker's id. A number is the longest run the grammar above matches, so `1.4` is never found inside `1.4.2`.
3. The two lines are not byte-equal as read, which would mean the reader lost the byte that differs.

So `KIT_X=1.4 # gov:kit x@1.4` to `KIT_X=1.5 # gov:kit x@1.5` passes. It does not pass where the constant and the marker
end on different numbers.

A **patch** is version-only where it holds at least one changed pair, every hunk removes as many lines as it adds,
and every pair is version-only. An added or removed line or file, a mode change, a rename, a binary file and a
missing final newline each print a line the reader does not know, and such a line makes the patch content.

### `check_version_only_diff`

It takes a git verb and its revisions, and reads:

```
git <verb> -r -p -U0 --no-ext-diff --no-textconv --no-color --no-renames --ignore-submodules=none <revisions> -- <watch list>
```

Both verbs are plumbing: `diff-tree <parent> <commit>`, and `diff-index --cached HEAD` for the staged form. In git
2.56.1 they print a plain patch even under an external diff program, a driver command, a `textconv` and colour set to
`always` (PINNED 2026-12-29). So the flags for those settings change nothing there, and stand as a guard for a git that
differs. Prefixes do not matter, because no path is read out of the patch. Context lines that `GIT_DIFF_OPTS` forces in
are unknown lines, so they end in red and never in green.

The patch is piped into one `LC_ALL=C awk -v BINMODE=3`. The option is needed: GNU awk 5.4.1 on this node drops the CR
before a newline without it, and a change of line ending would then read as no change (PINNED 2026-12-29). An awk
that does not know the variable ignores it. The program consumes each hunk by the counts in its `@@` line, so a removed
line that opens with `--` is not mistaken for a file header. Outside a hunk it accepts only `diff --git `, `index `,
`--- ` and `+++ ` lines.

**Failure is content.** The function succeeds only where `PIPESTATUS` reads `0 0` directly after the pipe and awk saw a
pair. A git call that fails prints nothing, which must never read as an empty and harmless change.

### The walk of check 5

`S` is found as today, once. Then, from `tip=HEAD`:

1. `W` is `git rev-list -1 <stamp sha>..<tip> -- <watch list>`. With no `W` the check is green. A `rev-list` that exits
   non-zero is red.
2. Where `S` exists and `W` is an ancestor of it or equal to it, the check is green, as today.
3. Where `read_version_only_parent W` prints a parent, `tip` becomes that parent. Go to 1.
4. Otherwise the check is red, through the one `fail 5` call that stands there today.

Going on from one parent is git's own rule, with one limit. By default `rev-list` leaves a merge out where it equals one
parent over the paths, and follows that parent alone. It does not do so for a parent below the start of the range while
another parent differs. The walk does the same with the markers set aside, and its limit is the stricter one: a merge is
never passed over against a parent that is a strict ancestor of `<stamp sha>`, the commit `last-audit` names. That commit
is not `S`, and it may itself be the parent the walk goes on from. The one parent of a plain commit is always compared.

Without the limit, a merge that keeps the files from before the stamp, with the versions raised, would drop an audited
change and read green. With it, a prepared merge that folded raised versions is passed over, and a merge that combines
real watched changes of both sides still owes a stamp. A root commit has no parent and is content.

A tree that is green today runs the same git calls as now. Each step passed over costs one `rev-list`, one ancestry
test against `S` where `S` exists, one read of the parents, and one patch per parent compared. A merge adds one ancestry
test for each parent looked at, unless that parent is `<stamp sha>` itself.

The list of files in the refusal stays the range's, and may name a file that moved its markers alone. The added sentence
tells the reader that such a file owes nothing.

### The staged form

Where the staged stamp did not move, `check_version_only_diff diff-index --cached HEAD` is asked before the `fail 5`. With no
`HEAD` commit the call fails, and the check is red as today.

### Texts

| File | What stands | What it becomes |
|---|---|---|
| `tools/push-main.sh`, header | a mint does not re-stamp, so a minted carrier still reds C5 | a mint writes no stamp and owes none: check 5 passes over a change of version markers alone |
| `tools/push-main.sh`, header and `run_minter` | `mint` writes the versions the range owes | and those of the kits its own writes moved, each kit once |
| `MANIFEST-TEMPLATE.md` | the gate goes red whenever `watch` files move past the stamp | a move of version markers alone excepted |
| `WIRE-INTO-PROJECT.md`, kickoff manifest bullet | the leg refuses a merge that moved watched files without a re-stamp | a merge that moved more than their version markers |

A search of `help/`, `skills/session-kickoff/`, `WIRE-INTO-PROJECT.md` and `memory/guides/` found no other text that says a
version change needs a re-stamp. The probe in `WIRE-INTO-PROJECT.md` that commits a throwaway change stays true.

### Inventory

| Identifier | Kind |
|---|---|
| `check_version_only_diff` | function in `skills/session-kickoff/manifest-check.sh`, graded by the lexicon's `sh.function` cell |
| `read_version_only_parent` | function in the same file, same cell |

### Migration

An adopter gets the rule with its next `govkit update`. The change only turns reds into greens, and it asks for no new
key, tool or manifest edit.

### Files touched (estimate)

- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `skills/session-kickoff/MANIFEST-TEMPLATE.md`
- `tools/push-main.sh`, comments only
- `WIRE-INTO-PROJECT.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, after re-reading the claims drawn from the checker
- `memory/map/generated/symbols.json`, rendered by the codebase map for the new functions, never by hand
- `memory/project/shell-role.txt`, the measured line counts of the checker and of its suite, admitted by the widen record
  `2026-12-29-build-KICK-aFullMint-2-widen-1`

### Bug classes

- `shipped-checker-edit-is-an-adopter-contract-change` — every adopter runs this file.
- `a-combined-diff-read-as-what-a-merge-changed` — a merge has no plain diff, so each parent is compared on its own.
- `fixture-inherits-ambient-machine-state` — the two settings arms set the operator's diff settings themselves. They
  observe the checker's answer, not the flags.
- `fixture-passes-by-finding-nothing` — a green arm must hold a watched commit past the stamp, or it proves nothing.
- `floor-left-below-the-arms-it-guards` — the suite's floor moves with the arms.

### Alternatives rejected

- The lander writes the stamp — lost to the prepared merge, whose sha does not exist when the stamp would name it · `tools/push-main.sh`
- Read the whole list of watched commits and grade each — lost to a merge equal to one parent, where the other side's commits are graded though git leaves them out · `skills/session-kickoff/manifest-check.sh`
- Compare the two trees at the stamp and at `HEAD` once — lost to an audited change below a later marker move, which it reads as drift · `memory/builds/aFullMint/prompts/2026-12-29-prompt-KICK-aFullMint-2-unit-brief.md`

## 5. Production-readiness checklist

- security — the check gets weaker by one case, so the case is narrow and fails closed. Text that hides behind a marker
  line is content, because everything but the marker's own number must be equal.
- perf / scale — a green tree costs what it costs now. The cost of a step passed over is in §4.
- error / empty / loading states — a failed git call, an empty patch and an unknown line are all content, so red.
- observability — the refusal says which kind of change owes no stamp. A commit passed over prints nothing.
- risks — a line that holds a marker may state the same number for another reason, and that number moves unseen with the
  marker. The header of `tools/push-main.sh` describes TOOL-aFullMint-1 as well, so the two units land together.
- testing — the arms in §7. The suite is slow and runs only on the owner's typed opt-in.
- migration — in §4. A revert of the commit restores the old check.
- user docs — `WIRE-INTO-PROJECT.md`, in S7. No page under `help/` describes check 5.

## 6. Acceptance criteria

A hook refuses `manifest-check.sh` to a role agent at its tracked path. So every criterion runs a copy of the checker in
the scratchpad, named `<checker>` below, inside a scratch repository with a short path under `%TEMP%`. Its watch list
names `kit.sh`, which holds `KIT_X="1.4"   # gov:kit x@1.4`, and `doc.md`, which holds that marker in a comment.

- **AC1** — When both files move to 1.5 in one commit after the stamp and `bash <checker>` runs, it exits 0 and prints
  nothing.
  Red when: the checker of b917efc7 runs, which prints `check 5 FAILED`.
- **AC2** — When the commit of AC1 also holds one of the changes below, `bash <checker>` exits 1 and prints
  `check 5 FAILED`. The changes, each alone: another line changed; other text on the marker's line; another number on
  it; the constant at 1.6 beside a marker at 1.5; another id; a CR added to the line; the final newline lost; a line
  added; a watched file added, or removed; its mode changed.
  Red when: the masking reaches past a marker's own number, or the reader skips a line it does not know.
- **AC3** — When a real change is committed and a marker-only commit follows it, `bash <checker>` prints `check 5 FAILED`.
  When a stamp stands between the two, it exits 0.
  Red when: a passed-over commit ends the walk as green, or the walk does not go on to the commit `S` covers.
- **AC4** — When a merge made with `--no-commit` gets the raised versions before its commit, `bash <checker>` exits 0. It
  does so where the marker move stands against either parent. When that merge also changes another watched line, or
  joins a real watched change of each side, it prints `check 5 FAILED`. It prints that too when the merge keeps the
  watched files of a parent from before the audited commit, with the versions raised.
  Red when: the merge is compared with its first parent alone, or by a combined diff, or is passed over against a parent
  that is a strict ancestor of the commit `last-audit` names.
- **AC5** — When the marker move of AC1 is staged, `bash <checker> --staged` exits 0. With another changed line staged
  beside it, it exits 1 and prints `staged changes touch watched files`.
  Red when: the staged form keeps its own test, or reads the working tree in place of the index.
- **AC6** — When the repository sets `color.ui=always`, a `diff.<driver>.command` and a `textconv` for `*.sh`, and
  `GIT_EXTERNAL_DIFF` names a program, `bash <checker>` answers AC1 and the first case of AC2 as before. When a `git` first
  on `PATH` exits 128 for `diff-tree` and passes every other verb on, the tree of AC1 prints `check 5 FAILED`.
  Red when: one of those settings changes an answer, or the exit code of git is not read. A missing flag of §4 does not
  red it, because the two verbs read none of these settings.
- **AC7** — When `bash <checker>` runs in a scratch clone at `1c1da64da2` and in one at `161cf5a378`, it prints no line
  holding `check 5 FAILED`. With one word of a watched file changed in a commit on top of either, it prints it.
  Red when: the checker of b917efc7 runs, which prints `check 5 FAILED` at both commits.
  cost: two clones.
- **AC8** — When `git grep -nE "still reds C5|re-stamp the kickoff manifest" -- tools/push-main.sh` runs, it prints nothing.
  Every changed line of `git diff b917efc7 -- tools/push-main.sh` opens with `#`. The four rows of the texts table in §4
  read as their last column says.
  Red when: a text still says that a landing's version change needs a re-stamp, or the lander's code changed.

## 7. Gates

`kickoff-manifest ratchet` · `manifest-check self-test` · `lexicon naming predicates` · `govkit selftest` · `runtime session-binding fixtures` · `policy fixtures` · `record door fixtures` · `recall floor` · `recall floor arms`

The self-tests run only on the owner's typed opt-in, and one that did not run is named as owed at the wrap-up.

The new arms stand in one block after arm 18, between the comment lines `# >>> version-only arms` and
`# <<< version-only arms`. To run them alone, a scratch script takes the suite's lines from `export GIT_CONFIG_GLOBAL` to
the line above `# ---- 1 clean pass`, then that block. The script sits beside a copy of the checker, which its `CHECK` line
finds, and it carries no `.test.sh` name. Its line on the missing card store is expected there. With the checker of
b917efc7 as the copy, the green arms are seen RED; with this unit's they pass. The red arms are seen RED by a
`check_version_only_diff` that always succeeds.

New arm: `skills/session-kickoff/manifest-check.test.sh` · covers AC1 AC2 AC3 AC4 AC5 AC6 · one `run` call per case, over `mkrepo` repositories whose watch list holds a marker file; the checker of b917efc7 reds each case that must be green, and a version-only test that always succeeds greens each that must be red · `FLOOR_ASSERTIONS` rises by the number of `run` calls in the block

## 8. Open questions

- **F1 — Who closes the gap between a mint and the manifest's stamp?** The request asks for a safe re-stamp in the landing.
  - (a) Check 5 owes no audit for a change of version markers alone. No stamp moves. Both landing paths are covered, and
    so are a version commit made by hand and an adopter's `govkit update`.
  - (b) The lander writes the stamp. The stamp says somebody re-read the manifest's claims, and the lander did not. It also
    needs the sha of a commit that `--prepare` has not made yet, and it repairs the lander's own writes only.
  - (c) The lander names the owed stamp before the bar. The landing still stops for a repair by hand.

  Recommendation: (a). It meets the build's goal, which asks for no audit where only the markers moved, and it is the
  first remedy TOOL-aMendedFleet-108 accepts.
  RESOLVED (agent, 2026-12-29, delegated): (a), the check learns the difference and no machine vouches for a reading.
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-29 · initial draft.
- rev-2 · 2026-12-29 · §2 S2 · §4 · §6 AC4, AC6 · folds `2026-12-29-build-KICK-aFullMint-2-deviation-1` (stricter),
  `2026-12-29-build-KICK-aFullMint-2-deviation-2` (additive), `2026-12-29-build-KICK-aFullMint-2-deviation-3` (editorial)
  and `2026-12-29-build-KICK-aFullMint-2-deviation-4` (editorial): a merge is never passed over against a parent below
  the stamp's commit, the files list gains the shell-role ledger, a missing diff flag reds no arm, and check 5 never ran
  at `570a931e1e`. The pick of F1 stands.

## 10. Reuse audit

- The seam is check 5 and its staged form in `skills/session-kickoff/manifest-check.sh`, with its `run` and `mkrepo` helpers in the
  suite. For the version-only test no existing seam fits. `check-verdict-epoch.sh` greps a `-U0` patch for one version line and
  does not pair lines, and `write_version_carriers` writes markers and grades no diff. The kit is installed by copy, so it
  could import neither. The flag set follows `tools/improve/prove.py`, and `BINMODE=3` follows
  `tools/unattended/unattended.test.sh`. The house index gave no answer within its bound, so no scout record exists, and the
  claim rests on a search of `tools/` and `skills/` for a reader of marker diffs.
- Recall terms used: `mint epoch marker_carriers write_version_carriers last-audit re-stamp watch C5 manifest-check
  push-main run_minter fixpoint`
