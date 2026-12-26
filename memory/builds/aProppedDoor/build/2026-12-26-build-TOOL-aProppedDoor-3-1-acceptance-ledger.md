**Serves:** log TOOL-aProppedDoor-3
**Caused-by:** TOOL-aProppedDoor-3

# Acceptance ledger — TOOL-aProppedDoor-3, a build the owner asked to attend waits for the owner's own record

Node `a`, 2026-12-26. The unit's builder made each observation by a direct run. No suite, gate or bar ran, and nothing was written to the
real `refs/gov/attendance`. "The clone" is a clone of this repository under `%TEMP%` whose remote is a bare repository, with this pass's
files on `main`, `WIRING_CHECK="true"` and `RUN_CLAIMS="off"`. The owner's commands ran there from the home folder, with no session id and
with the proof that `tools/runtime/lifecycle_fixture.py` plants. "Before" names the files at `032c667c`, and "broken" a copy with the one
change the criterion warns of.

**Evidences:** TOOL-aProppedDoor-3

- AC1 — `--open-build tDoor --attended` — exit 0 after 225 s (PINNED), three commits, `phase: HELD`, `hold-until: attend`,
  `resume-owed: none · attend`, and an empty `git status --porcelain`. Under `ANCHOR_SCOPE="published"` it ended the same way, with the
  remote's branch at the commit that was held. With `--keepalive-id k1` beside the flag it printed check 122, and the status, the index and
  `HEAD` were what they had been. Before, the flag was check 14, an unknown argument. Broken so that the hold comes before the record's
  commit, the run stays `RUNNING` and `RUN.md` is staged.
- AC2 — `--resume tDoor --keepalive-id k2` — `still held`, with the reader's line under it, and an empty status. A record of the run's
  earlier hold ended a later hold no more than none did. Before, the same call took over the `owner` hold: `taken over — phase RUNNING`.
  Broken so that `attend` reads as met, the resume takes over with no record.
- AC3 — `lifecycle.py attend tDoor --value confirm-steps --repo <clone>` — from the home folder, exit 0 and a commit on the remote's
  `refs/gov/attendance`. Without the proof `life — proposal` and exit 2, from bash, PowerShell and `cmd`, with the line as printed.
  Before, `--repo` was an argument the parser refused.
- AC4 — `lifecycle.py attendance --build tDoor --since <held-at> --wait` — exit 0, 8 s (PINNED) after the record was written, and
  the resume then read `phase: RUNNING`. The fixture's case `attend-release` shows the record written before the instant ends neither the
  read nor the wait. Broken by its plant `since-ignored`, both end at once. With fetches that fail and a local read that times out,
  the wait went on, said so once, and still found the record.
- AC5 — `--hold tDoor --until owner`, then `--resume tDoor --keepalive-id k3` — taken over, with no new record.
- AC6 — `breakpoints.py list --build tDoor` — with a disposition record of `item.design.exit` the gate read `held`, and `--close` printed
  check 82 with one line of the owner's, a `--confirm` for each held tag. After `attend tDoor --confirm item.design.exit` that gate read
  `confirmed 184b94433ce2` and the other three `held`. Under `announce` the close printed no check 82. Broken so that
  the disposition reader is asked for a marked gate, the plant `attendance-confirm` reads it released.
- AC7 — `breakpoints.py list --build tDoor` — with `base` moved past the confirmed commit the gate read `held` again. `--confirm
  item.build.nothing` exited 2 and named the three held tags. Broken so that any confirmation of the tag counts, the plant is missed.
- AC8 — `gate-guard.js` — with a `driver.sh` that leaves a marker: `BUILDING` under `confirm-steps` exit 0, no marker, 0.8 s
  (PINNED); `LANDING` named by the landed log exit 0, no marker, 0.2 s (PINNED); `BUILDING` under `unattended` exit 2 with the marker;
  `LANDING` with a lease newer than the log exit 2 with the marker. Before, the first of these exited 2 with the marker. Broken so that
  the phase alone counts as landed, the last one exits 0.
- AC9 — `lifecycle.py attend fxLife` — under `attendance.scope` `session` with no session id: exit 2 naming the key, and no ref on the
  remote. The fixture's case `attend-sessionless`. Broken by taking the refusal away, the writer is handed a record with
  `session: absent`.
- AC10 — `breakpoints.py list --build tDoor` — with the remote moved away: `breakpoints: attendance · confirm-steps`, and the confirmed
  gate still confirmed. Broken so that the cached read fails too, the list falls to the policy value.
- AC11 — `grep -c 'until attend'` — 1 in the stop contract and 2 in the verbs guide (DERIVED), and `--confirm` 3 times in
  `help/runtime.md` (DERIVED). At `032c667c` each count is 0. The two guides equal their templates, and the Skill renders to 11623
  bytes (DERIVED), inside its row.

Owed to the close, because only a suite observes them: the arms of the `attend` hold in region 5 and of `--attended` in region 3 of
`tools/unattended/unattended.test.sh`; Q18 to Q21 of `tools/runtime/gate-guard.test.sh`; the cases `attend-release` and `attend-sessionless`
of `tools/runtime/lifecycle_fixture.py`; and the plant `attendance-confirm` of `tools/loop/breakpoints.py`. Each was run here alone, outside
its suite, green, and its check red on a staged break.

## Round 2's repairs

The fix pass over `2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round2`, its items 1 to 15. Each arm's own text ran outside its suite, behind
the suite's fixture functions, once on the files of this pass, green, and once on a red one. "Before" is the file at `e5aad8c5`; "broken" is a copy
of this pass's file with the one change named. No suite, gate or bar ran.

- Item 1, what another process stages during the render. Before: a README of another build, `.claude/settings.json` and a file in the build's own
  folder were each in the opening commit, and the settings file in the held record's. Now each stops the commit, is named, and `HEAD` stays. So does
  the registry made executable, which is the verb's own by its bytes; broken so that the mode is not read, it is committed. An attended reopening still
  retires its old record: broken so that the archive's name is not handed on, `RUN.ABORTED.<blob8>.md` stops it. A view
  written with other line ends under `core.autocrlf` still opens: broken so that the bytes on disk alone are compared, it is refused.
- Item 2, a render that fails after a write. In `gen_build_index.py`, with a README that `plan()` refuses, `--write --blobs` has printed the line of
  the view it wrote; broken so that the lines follow the last write, it has printed none. In the driver, a generator that names `memory/LIVE.md`,
  writes it and exits 1 leaves the tree as it was, and the last line names no other process; broken so that the lines of a failed render are
  not read, the view stays.
- Item 3, the attendance ref rebuilt on a new root with the same record. Before: `attendance --since <tip>` exit 0. Now exit 2, naming the tip the ref
  no longer descends from.
- Item 4, a committed stray file taken back uncommitted, with the `commit-msg` hook and a cutoff in force. Before: check 122. Broken so
  that check 123 asks of every path, the hook refuses it. Now `preflight OK`, and the opening commit holds the removal. In the repository of the check 123 arms a stray file
  changed again is still refused.
- Item 5, a clone without the marked commit whose remote is gone, then back with a newer record. Before: exit 2 at once. Now the wait says both reasons
  once and ends 0.
- Item 6, a file staged as the new branch holds it and edited again. Before: the user stays on `branch/tBr`. Now the branch, the index and the
  edited bytes are back. A file taken out of the index and kept needs nothing: a probe showed git refusing to cut the branch over it.
- Item 7, the legs a change starts, by `write_guard_slices` taken out of `run-gates.sh` over the manifest before and now. For
  `.claude/skills/unattended/SKILL.md` alone: before `check-wiring self-test` and `lexicon naming predicates`; now `runtime selftest` as well. For
  `tools/unattended/SKILL.template.md` alone: `runtime selftest` now, and not before.
- Item 8, `GOV_SKILL_HOME` naming a folder with no Skill. Before: a pass, "so nothing was compared". Now a failure naming both files. With one kit
  beside this one only its Skill is asked for, with none neither is, and the passing line names those read.
- Item 9, the real `--write --blobs` over a stale as-built view, a stale `memory/LIVE.md` and an orphan shard: the lines name each path git shows changed,
  by the blob `git hash-object --no-filters` gives, `-` for the shard. Broken by each of the three calls of `print_rendered` taken out, it is red.
- Item 10, a repository with no attendance ref. `--tip` prints `none`, `--since none` exits 1 and then 0 after the first record, and the held run
  records and prints `none`. Broken so that the reader does not know the word, the first record releases nothing; broken so that the
  hold does not record it, the arm of `--attended` is red.
- Item 11, a hold with the remote gone is refused at check 55 with the reader's `life — refused`, the record unchanged; one without `attendance-tip` is
  asked by `held-at`. Broken by the reader's exit not asked, by its words not printed and by the fall-back taken out, each arm is red.
- Item 12, `git merge-tree` failing: exit 0, no check 123, and the NOTE. Broken so that the failure says nothing, the NOTE is missing.
- Item 13, the search. Sixteen phrases (DERIVED) of four words that the round 1 repairs took out of a printed line, over every suite and fixture of
  the repository: no expectation of any of them is left. The hits are other verbs' own messages.
- Item 14, a default branch this clone has no ref for, and a `GOV_REMOTE` that is no remote: each NOTE names its own cause. Broken by either branch taken
  out, it gives the third one.
- Item 15, the text of the refusal: `--since <mark>`. No other line of the file holds the old form.

Owed to the close, because only a suite observes them inside it: the arms marked `R2` in regions 3, 4 and 5 of `tools/unattended/unattended.test.sh`; the
`R2` checks of the case `attend-release` in the leg `runtime lifecycle fixtures`; the two arms after `TOOL-aTrimmedWait-8 AC3` in
`gen_build_index.py --selftest`; and the plant `skill-answers` in the leg `runtime selftest`.

## Round 3's repairs

The fix pass over `2026-12-26-review-TOOL-aProppedDoor-1-diff-review-round3`, its items 1 to 8. Each arm's own text ran outside its suite, behind
the suite's fixture functions: on this node, and in a Linux container with no network, whose file system keeps links and modes. "Before" is
the file at `1434be06`; "broken" is a copy of this pass's file with the one change named. On this node, which makes no symbolic link and keeps no
executable bit, the arms of both print that they were skipped, so the container alone shows those three. No suite, gate or bar ran.

- Item 1, the entry set aside and not its bytes. Before: a regular file over a staged link was written through the link, the file it points at read
  `mine`, and the path was a link again; a dangling link was gone; an added executable bit was lost; a folder in the file's place left the user on
  `branch/tBr`. Now each comes back with the status, the index and the branch. A staged path whose folder is now a file is left to git, which refuses
  the switch; before, and broken so that the folders of a path are not looked at, that file was deleted.
- Item 2, a row saved before the generator reads the registry. Before: the foreign row was in the opening commit. Now check 122 names the registry,
  `HEAD` stays, both rows stay in the file, and the next call opens with the row it finds. Where the generator then fails, the foreign line stays; before,
  the older bytes were written over it. An edit of the README saved before the audit line goes in stops the opening, with no line added; before,
  and broken by that question taken out, the edit was committed.
- Item 3, a file and a registry row that landed on the local default branch alone, undone. Before: check 123 passed the file. Now it names each. Broken so
  that the commit is measured from the remote's branch alone, both pass. A stray file taken back passes the commit and, once the local
  default branch holds that commit, the push; broken so that the push is measured from the local branch too, the push refuses it. A stray edit of a
  file that local work changed is refused by both; broken so that the commit is measured from the second point alone, it passes the commit and
  is refused at the push.
- Item 4, a stray registry row taken back, with the hook and the cutoff in force. Before, and broken by the registry left in the question put to
  `HEAD`: the hook refuses at check 123. Now `preflight OK`, and the commit holds this build's row and not the stray one.
- Item 5, `attendance --since <mark> --wait` after the ref is rewritten. Before: still waiting after 60 s (PINNED), killed. Now exit 2 at the second look,
  with the way out. The wait of the clone that lacks the marked commit still outlasts its outage. One failed look behind a fetch that
  answered does not end the wait; broken so that the first refusal ends it, it does.
- Item 6, a switch back that git refuses, over a file a `post-checkout` hook made. The edit is back, `HEAD` stays on `branch/tBr` and the last line says
  `could not put back`. Broken so that the entry is moved back only after a switch that went through, the file reads `two`.
- Item 7, a removal. One that another process staged stops the commit; broken so that a path nobody named reads as removed, it is committed. One
  that the generator names is committed; broken by the case `*" 000000"` taken out, it is refused.
- Item 8, the wait with its second line taken out. The named row fails with the one line that was read, and the 15 rows (DERIVED) beside it print. Before, the
  same break printed no row within 300 s (PINNED), and was killed.

The exits walked for each function that changed:

- `remove_opening_writes`: a branch or `HEAD` moved by another process, where nothing is touched; a held index lock and a default branch that moved, where
  nothing is set aside; a switch refused, and one that went through, with the found index put back or not, after each of which every entry is moved back;
  an entry that cannot be moved aside, which stays for the switch to refuse; one that cannot be moved back, which is named, with the scratch
  directory that holds it kept.
- `write_opening_commit`, whose one caller is `run_open_build`: a generator that fails before its write, after it, and not at all, each with the registry
  its own, foreign or unmoved. Each stop goes on into `remove_opening_writes`.
- `write_audit_opt_in`: the four returns that write nothing, a README that moved, a write that fails, and the line written.
- `check_work_recorded`, called for the commit being made and for each commit of a push: a build with a live run, one below the cutoff and a `Red-fix:`
  commit, which are never compared; no landed tip; one point, two, and one git does not compare, where nothing is left out; the registry admitted by
  each point, by one, and by the parent; and a comparison with no answer. For a merge of the default branch the parent is that branch's
  commit, so the second point is the parent itself and leaves nothing out.
- `run_wait`: the owner's record; the ceiling; a refusal behind a fetch that failed, which goes on, and behind one that answered, which ends it at the
  second look running; and any other failure of the read, which goes on.

Owed to the close, because only a suite observes them inside it: the arms marked `R3` in regions 3 and 4 of `tools/unattended/unattended.test.sh`, and
the `R3` check of the case `attend-release` in the leg `runtime lifecycle fixtures`.
