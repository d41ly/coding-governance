**Serves:** research TOOL-aStraightErrand-1
**Caused-by:** TOOL-aStraightErrand-1
**Answers:** memory/builds/aStraightErrand/prompts/2026-12-26-prompt-TOOL-aStraightErrand-1-19-reuse-scout.md task-sha=a49a3b7de19f

# Reuse scout: the closing command, its return

The return of the gov-reuse-scout dispatched from `memory/builds/aStraightErrand/prompts/2026-12-26-prompt-TOOL-aStraightErrand-1-19-reuse-scout.md`, run direct/a078e658c3f6a165f, extracted from its transcript by script. It ran after the build, because the close found none had run, so it grades the seams the unit took and chose none of them.

**outcome:** seam
**seam:** `tools/memory-tree/legacy_ledger.py`
**Index:** d0c766c6

## Matches

- tools/memory-tree/legacy_ledger.py#write_rows — put a `shell-role` row back to HEAD's — second implementation: `write_row_back` splits and writes the ledger text itself; use `read_ledger`, `_parse_rows` over HEAD's text, and `write_rows`
- tools/gate-lint/sh_hygiene.py#read_shell_sources — tell which listed files are shell sources — second implementation: `check_shell_source` copies `SHELL_SHEBANG` and the name rule; call it with the staged paths as pathspecs where gate-lint resolves
- tools/roles/handoff.py#write_session_record — replace a JSON state file whole — second implementation in the same kit: `write_state` repeats the temp file and `os.replace`; move one writer to `roles_lib.py`, raising, since `write_session_record` swallows an OSError
- tools/loop/upstream.py#write_upstream_record — number and create a `log` record in a build's `build/` folder — near match, not callable for a ledger: its name and body are fixed; extract the next-number and exclusive-create step it shares with `build_records.py#write_record`
- tools/memory-tree/ratchet.py#run_widen — raise a grown shell file's row with its record — called, as `ratchet.py widen`
- tools/memory-tree/gov_record.py#run_door — write a deviation record — called, as `gov_record.py new deviation`
- tools/playbook/positional.py — check the staged files — called, with `writing_practice.py check pinned-facts`
- tools/codebase-map/gen_map.py — render the map — called, as `gen_map.py --write`
- tools/lib/commit_trailers.py#read_charter_trailer — the message's charter trailer — called, from the memory-tree kit's copy
- tools/roles/roles_lib.py#run_bounded — run each child under a bound — called


## Population

- staging and unstaging by name · `build_records.py#add_to_index`, `adapt.py`, `probe.py` and `loop_transition.py` read; the first stages one path and none unstages a dropped one · none-fits · plain git calls, and every sibling writes its own
- acceptance ledger · searched the ledger name, `**Evidences:**` and numbering; `build_records.KINDS` has no acceptance-ledger kind, and its `acceptance` kind is a different record · none-fits · no product code writes this ledger, only fixtures. The next-number rule also stands in `write_record`, `write_upstream_record` and `handoff.py#derive_prompt_name`
- deviation records · `run_pass` read · seam · a call to `gov_record.py new deviation`
- shell file test · `read_shell_sources`, `pass_shell.py#read_touched_shell` and `extract_code.py#resolve_lex_profile` read · seam · a second implementation. An arm in `render_agents.py` holds the regex equal, but not the name rule, and it is skipped where one of the five kits it needs is absent
- widening a row and taking it back · `run_widen` and `legacy_ledger.py` read · seam · the widen is a call and the take-back is a second implementation. No undo verb exists, but the row API does. Rendering the live ledger's 174 rows (PINNED at d0c766c6) in `write_rows`' form gave the file's exact bytes
- staged checks · `run_pass`, `pass_shell.py` and the `pass-legs.sh` header read · seam · calls to the playbook kit. `pass-legs.sh` grades a committed diff, so it cannot stand in
- codebase map render · `gen_map.py`, `map_lib.py#load_conf` and the hook's `write_commit_render` read · seam · a call. The hook's render declines a work tree with other changes, so it does not replace this one. The `memory/map` default is typed again from `load_conf`
- commit message and commit · searched message and trailer renderers and commit sites · none-fits · the trailer line is a call; no shared function lays out a pass message or commits one
- cutting a hook's refusal · searched the hook's literals across tools, hooks and skills; `position.py#read_refusals` reads run-state rows instead · none-fits · `close_pass.py` is the only reader of that list, and an arm holds the literals to the hook
- kept state and the join · `write_session_record`, `write_return_record`, `govkit.py#take_write_lock`, `upgrade_steps.py#write_reclaimed_lock` and the run-gates beacon comments read · seam · only the whole-file write has one. The locks refuse or queue a second caller, and none joins a run and replays its answer
- pass file reader · searched schema, shape and defect readers · none-fits · no shared reader reports every defect of such an object; its `Risk` set comes from `build_records.KINDS`
