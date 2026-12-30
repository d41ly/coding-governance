# DEPL-dShippedRelease-24 — the closing review's round 1, the findings in the settings merge and its readers repaired

**Serves:** log DEPL-dShippedRelease-24
**Caused-by:** DEPL-dShippedRelease-24

The fix pass of 2026-12-30, node d, over `memory/builds/dShippedRelease/reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md`.
It ran no merge bar, no suite and no gate leg but the naming lexicon. Each arm below was run alone, as a call of its function in a
process of its own. Each was seen RED with its repair taken out of the file and GREEN with the file's bytes put back. The arms of
`tools/check-wiring.test.sh` are the exception: no part of a suite runs in a pass, so what they assert was seen by a probe of the
checker over a scratch repository, and their own RED is owed at the close.

| Finding | Arm | The break it was seen RED on | Again |
|---|---|---|---|
| H1 | `tools/settings-merge.py#check_guard_arms`, 19d | `run` does not ask whether its file is a managed one | GREEN |
| H1 | the same arm | the guard table at the file's place is not looked for | GREEN |
| H1 | the same function, 19f | the platform's managed directory is not looked at | GREEN |
| H1 | the same function, 19d | `run` refuses each file under `managed`, a project's own outside its tree among them | GREEN |
| M1, the writer | the same function, 19d | the hook path of a guard is not graded | GREEN |
| M1, the writer | the same arm | a link out of the repository is not looked for | GREEN |
| M1, the reader | the same function, 19g, which runs `tools/runtime/dispatch.js` | a row counts as held wherever its file lies | GREEN |
| M1, the reader | the same arm | links are not followed | GREEN |
| M5 | `tools/settings-merge.py#check_renamed_runtime` | the second marker is taken out | GREEN |
| M6 | `tools/settings-merge.py#check_guard_arms`, 19e | a group whose hooks are no list is read | GREEN |
| M6 | the same arm | the fault of a damaged table row stays the interpreter's own | GREEN |
| M6 | the same arm | what was read before the fault is graded on | GREEN |
| M6, `check_guards` | a probe of `tools/check-wiring.sh`, the stub exiting 1 | exit 1 counts as graded with no `UNWIRED` line, as at `e807a1f1c9` | GREEN |
| L2 | the same probe, the stub exiting 2 | the branch for an exit above 1 is taken out | GREEN |
| L2 | the same probe, a stub without the verb | the note's branch is taken out | GREEN |
| The `schema` path | `tools/playbook/render_playbook.py#check_schema_path_arms` | the schema reader does not grade its path | GREEN |
| The `schema` path | the same function | the kind's source reader does not, so a file that is absent outside the tree reads as a kind with no schema | GREEN |
| The `schema` path | the same function | the text of the path is not graded before a file system call | GREEN |
| The `schema` path | the same function | links are not followed | GREEN |
| `check_answers_parity` | the function itself | the engine reads no entry's own table, then no `[answers]` value behind it | GREEN |
| `check_playbook_hole_modes` | its trailer arm | an `[answers]` value is let in without its class | GREEN |
| `check_playbook_hole_modes` | its new arm for a key nobody names | an `[answers]` value is let in for an entry that names no such token | GREEN |

## The schema path reproduced

Over a scratch tree whose `kinds.toml` named a file beside the tree, by an absolute path, a `..` and a link, the report opened that file and
quoted a value of it in its refusal. It is refused by name now, before a file is opened. A `..` that stays inside the tree is read as it was.

## The two arms that were RED on the run's branch

Both arms were wrong and the program was right. `45bfa495ce`, TOOL-dSafePassage-8's S3, parted them: since then `target_context` lets an
`[answers]` value in only for an entry whose descriptor names its token, so that gov's own charter answers pass.

- **`check_answers_parity`** asked for each entry under an empty descriptor, which names no token. It asks now under one that names the
  key, and holds the same pairs.
- **The last arm of `check_playbook_hole_modes`** answered `commit_trailer`, a key no kit names, and expected a refusal. The same trailer
  now answers `manifest_path`, which the kit of that fixture names, and is refused. A second arm holds the other half of S3. The text of
  DEPL-aRepatriatedFork-1's AC9 does not say which key it means, so it still holds.

## Where a repair is not the review's own text

- **M6.** `check_managed_guards` catches the one exception its two readers raise, and those turn an `AttributeError` or a `TypeError` over a
  damaged table into it. `--install-guards` over the same file is then a refusal too, where a catch in the check alone left it a crash.
- **H1, M1, M6 and the `schema` path** each leave a clause of the unit's spec: deviations 1424, 1425, 1426 and 1427.

## What this pass did not write

- **`tools/runtime/dispatch.test.sh`**, though it is declared. No row of `tools/gate-legs.json` runs it, so an arm there would hold nothing.
