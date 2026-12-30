# Red fix — dIndexedDesign: a session another machine ran is a cause that resolves everywhere

**Serves:** research TOOL-dIndexedDesign-14
**Caused-by:** TOOL-dIndexedDesign-14

## Owner confirmation

The owner, 2026-12-30, asked "Fix the check that rejects other machines' session ids?": "Fix the check".

## The brief

### Goal

Leg `record causes (causes and orphans over the legacy population)` is red on every machine but the one that ran the session. A build README opened from 2026-12-28 on may name, as its `caused-by:`, the session that opened it. `check_cause_target` resolves a session through `read_session_ids`, which lists this machine's own session bindings. So `aFullMint`, `aNamedLanding` and `aParaphrasedWitness`, landed from another machine, red here, and block every landing from here that adds a record.

The history every clone shares already names the sessions: a commit carries the trailer `Gov-Session: <session id>`. All three builds' sessions are named by commits `origin/main` holds, read on 2026-12-30. So read them there too. The verdict is then the same on every machine, and an id nobody ran is still refused.

### Items

1. In `tools/memory-tree/record_causes.py`, `read_session_ids` returns the union of this machine's binding stems and the values of the `Gov-Session` trailers of the commits HEAD reaches that `SESSION_ID_RE` matches whole. One `git log` call, through the file's own `run_git`, and no fetch. A salted digest matches no session id and stays out.
2. Where a session resolves by neither, the refusal says both were read: this machine holds no such session, and no commit HEAD reaches names it.
3. The file's docstring, the verb's usage line and the function's docstring say what the class's members now are. `help/runtime.md` or another page is touched only where it states the old rule.
4. The namespace registry `tools/playbook/namespaces.toml` names the resolver and needs no change: check that its other reader, `tools/playbook/edge_grammar.py#read_native_members`, still reads the verb's output.

### Acceptance

- `python tools/memory-tree/record_causes.py --check` names none of the three READMEs, where before the fix it named each. Read that before you edit, and quote one line.
- A session id in the right shape that no binding holds and no commit names is still refused. Show it with `python -c` over `check_cause_target`, on this tree, with an id you make up, and quote the refusal.
- An id that only a commit trailer names resolves, shown the same way in a scratch repository whose bindings folder is absent: the id written by one commit's trailer resolves, and the same id in a commit's body outside the trailer block does not.
- The commit is inside the four limits: `python tools/memory-tree/routed_commits.py --red-fix-limits <rev>`.

### Non-goals

No other cause class changes: `act` and `intake-key` stay as they are. No README of another build is edited. No waiver, no registry row, no policy key. No spec edit, no record, no push, no merge, no kit version line.

### Limitations

- THE TASK IS THIS BRIEF, not the unit's spec, which is built and closed: read `memory/builds/dIndexedDesign/prompts/2026-12-30-prompt-TOOL-dIndexedDesign-14-session-cause.md` whole first, and build its Items and nothing of the spec.
- Work in the run's own tree, `C:/projects/coding-governance/.claude/worktrees/elastic-wozniak-8c02fd`, where nobody else is building. Stage by name, never `git add -A`.
- Never touch the bindings folder of the shared git directory. A scratch repository goes in a folder of its own under the scratchpad.
- Run no merge bar and no `*.test.sh` suite. `record_causes.py --check` is the leg's own command: where the role refuses it, name it as owed and prove the change by `check_cause_target`.
- One commit. Its message ends with the trailer block `Red-fix: record causes (causes and orphans over the legacy population)`, `Pass: none`, `Gov-Session: 1367d4d0-23c5-4fb4-b995-0cd944adc5bf`, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`, and names no unit id.
- Return the sha, the red line quoted from before the fix, and anything owed, with any arm of a `*.test.sh` suite this change makes stale.
