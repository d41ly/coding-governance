# TOOL-dWellOiledMachine-982 — the roles kit's `handoff.py run-state` verb: a session's Workflow runs and their task notifications, from a byte offset

**Status:** CLOSED · rev-1 · 2026-12-14 · node a · Tier-2 · base 0cf1d69d · streams tooling · order 35 · closes TOOL-dBoundRoles-114
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-982-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-982-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-982-deviation-1625.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-982-deviation-1625.md) | deviation | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-982-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-982-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-982-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-982-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dWellOiledMachine-982-adopt-brief.md](../prompts/2026-12-14-prompt-TOOL-dWellOiledMachine-982-adopt-brief.md) | journal | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-991 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dWellOiledMachine-43 releases a Workflow run's slots once the run's saved result is in. Its S3,
S5, S7, AC4 and AC5 read that through `handoff.py run-state`, the verb its §8 F4 resolved to ask of
dBoundRoles (owner, 2026-10-29). The verb does not exist at the base, and the ask is now
TOOL-dBoundRoles-114. This unit builds it as a thin verb over the parsers the roles kit already holds,
as TOOL-dWellOiledMachine-975 built `stage-rows` and `agents --json`. It prints each `Workflow` call's
tool-use id, run id and task-notification status, then the byte offset read to. With `--from` it
prints only the calls the bytes past that offset touched.

## 2. Scope (IN)

- **S1** — The cache folder, resolved once. The `try` block of `print_agent_lines` that sets its
  session cache folder, `common_git_dir(root) / SESSION_CACHE_DIR`, else None on `OSError` or
  `subprocess.CalledProcessError`, moves to the new `resolve_session_cache(root)` in
  `tools/roles/handoff.py`. `print_agent_lines` and S2 both call it. Observed by AC6.
- **S2** — The verb `handoff.py run-state --session <file> [--from <byte>]`,
  `print_run_state(root, session_arg, start)`. It finds the file through `resolve_session_file`. It
  reads the whole file through `load_session_calls(session, resolve_session_cache(root))`. For each
  `Workflow` call, in call order, it prints one line of sorted JSON through `write_json_line`, holding
  `id`, `run`, `notified` and `status` (§4 "The lines"). Its last line is `{"offset": <n>}`. Observed
  by AC1, AC4.
- **S3** — `--from <byte>`, the cursor (§8 F1). The value must be a line start of the file: 0, or a
  byte at most the file's size whose preceding byte is a line feed. Any other value is a `RolesError`
  naming it. A value above 0 limits the call lines to the calls whose call, result or notification
  sits in a complete line past it (§4 "The cursor"). Observed by AC2, AC3, AC5.
- **S4** — The door. `main` gains the `run-state` subparser, `--session` required and `--from` an
  integer defaulting to 0. It runs `print_run_state` beside `agents --json`, after the git check and
  before the conf, charter and role index are read, since it reads none of them. No session file
  exits 2, a refused `--from` exits 1, and argparse's own usage refusals exit 2. Observed by AC5.
- **S5** — The kit's words. The usage block of `tools/roles/handoff.py`'s docstring gains the form.
  Its verb paragraphs, its exit-code paragraph and its WHAT THIS DOES NOT CHECK paragraph state it,
  and `help/roles.md` names the verb (§4 "The help page"). Observed by AC7.
- **S6** — The symbol map. `memory/map/generated/symbols.json` is regenerated by `python
  tools/codebase-map/gen_map.py --write`, so it holds the two minted functions. Observed by AC8.

## 3. Non-goals (OUT)

- No second transcript parser. S2 and S3 call `load_session_calls` and `parse_session_line`, and
  `NOTIFICATION_RE` stays the one notification reader; none of them is copied or changed.
- No change to the session cache's record. `SESSION_RECORD_KEYS` and `read_session_record` stay as
  they are, so no record the `agents` verb wrote is invalidated.
- No change to the `agents` or `stage-rows` verbs. S1 moves four lines of `print_agent_lines` and
  nothing it prints.
- No `Agent` calls in the output. A direct agent's slot is released at its SubagentStop by unit 43's
  S6, and the brief asks for the `Workflow` calls alone.
- No reading of a run's output file or journal. The notification's `<status>` is the saved result
  unit 43 reads, and a run's agents are `agents --run --json`'s.
- No edit to spec 43. Its own revision already names this unit and its consumes-from edge, which the
  hands-off edge below answers.
- No write in dBoundRoles' folder. TOOL-dBoundRoles-114 is closed by this spec's `closes` verb.

### Edges

- **consumes-from** external — the roles kit's landed `load_session_calls`, `parse_session_line`, `resolve_session_file`, `common_git_dir` and `write_json_line` (TOOL-aTrimmedWait-7, TOOL-aOrientedCast-25, TOOL-dWellOiledMachine-975)
- **hands-off** `TOOL-dWellOiledMachine-43` — `handoff.py run-state --session <file> --from <byte>`, which its S5 and S7 run as bounded subprocesses, reading a run as saved where its line holds `"notified":true`

## 4. Design

### Evidence

- `load_session_calls(path, cache_dir=None)` returns `(calls, notified, bad)` for the whole file. Each
  call is `{"id", "name", "input", "result"}`, in call order, `result` the record's `toolUseResult` or
  None. `notified` maps a tool-use id to its notification's `<status>`, None when it carries none,
  delivered or still queued (`tools/roles/handoff.py#load_session_calls`).
- Its cache resumes only from a record whose `prefix` is the sha256 of the file's first `offset`
  bytes. It returns no offset and no byte position for any call, and it takes no start byte
  (`tools/roles/handoff.py#load_session_calls`, `tools/roles/handoff.py#read_session_record`).
- `parse_session_line(raw, state)` folds one line into `{"calls", "by_id", "notified", "bad"}`. A
  `tool_result` sets `result` only on a call `by_id` already holds. A notification is recorded for
  any tool-use id it names, known or not (`tools/roles/handoff.py#parse_session_line`).
- The run id of a `Workflow` call is its result's `runId`, as the `--run` branch of
  `print_agent_lines` matches a run to its call (`tools/roles/handoff.py#print_agent_lines`).
- A live session at this base shows the shapes. A `Workflow` call's `toolUseResult` holds `"status":
  "async_launched"` and `"runId": "wf_f07291da-4ab"`. Its later `<task-notification>` holds
  `<tool-use-id>` naming that call's id and `<status>completed</status>` (PINNED, 2026-12-14, read
  from this session's own transcript).
- `print_agent_lines` resolves its cache folder in a `try` block and passes it to
  `load_session_calls`. It is that function's only caller (`tools/roles/handoff.py#print_agent_lines`).
- `print_agent_objects` is the model for a verb that reads no charter: it returns 2 where
  `resolve_session_file` finds nothing and prints through `write_json_line`
  (`tools/roles/handoff.py#print_agent_objects`, `tools/roles/handoff.py#main`).

### The lines

```text
$ python tools/roles/handoff.py run-state --session <scratch>/s.jsonl
{"id":"t1","notified":true,"run":"wf_1","status":"completed"}
{"id":"t2","notified":false,"run":"wf_2","status":null}
{"offset":721}
```

From §6's fixture. `id` is the call's tool-use id, the one key a call has before its result names a
run. `run` is the result's `runId` where it is a string, else `null`. `notified` is whether
`notified` holds the id. `status` is its `<status>`, `null` where it is not notified or its
notification carries none. A reader takes `"notified":true` as the run's saved result, since a
notification with no `<status>` still means the run ended. A session with no `Workflow` call prints the offset line alone, exit 0.

The offset is the end of the last complete line at or below the file's size, read when the verb
starts. An unterminated last line is not counted, so the next `--from` reads it whole.

### The cursor

With `--from N` above 0:

1. The verb reads the file's size, then refuses `N` unless it is a line start at or below it.
2. It reads the whole file through `load_session_calls`, which reaches at least that size.
3. It parses the complete lines from `N` up to that size through `parse_session_line`, into a state
   whose `by_id` is seeded with an empty `{"id", "result": None}` shell for each whole-file
   `Workflow` call.
4. A call is touched when the slice holds its call line, a result its shell took, or a notification
   naming it. The call lines print the touched calls only, with their whole-file values.

The seed is what keeps the join across the cut: a call before `N` whose result or notification is
past it still prints its run id. Reading the slice no further than the size read first means every
touched id is a whole-file call. A line past the offset can already show in a printed value. The
next read from that offset prints its call again, which a reader that releases by run id absorbs.

### The help page

`help/roles.md` gains one bullet under "What each agent line tells you", after the `--json` bullet,
naming the verb as a bare `handoff.py run-state` span. It says the verb prints one JSON object per
`Workflow` call of the session, its call id, its run id, whether its task notification has arrived
and its status, then the byte offset read to. Passing that offset back as `--from` prints only the
calls that moved since. No span opens with `python`, so the docs leg's verb rows are untouched.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `print_run_state` | function, `handoff.py` | `print`, OK |
| `resolve_session_cache` | function, `handoff.py`, moved from `print_agent_lines` | `resolve`, OK |
| `run-state` | verb of `handoff.py` | none |
| `--from` | flag of `handoff.py run-state` | none |

Each lexicon verdict is `python tools/lexicon/lexicon.py --suggest <name> --as py.function` at the
base.

### Migration

None. The verb is a new read path, and the cache folder S1 resolves is the folder `agents` resolves.

### Files touched (estimate)

- `tools/roles/handoff.py` — S1 to S5
- `help/roles.md` — S5
- `memory/map/generated/symbols.json` — S6

### Alternatives rejected

- **A `start` parameter on `load_session_calls`.** Its cache record is keyed to the bytes before
  its offset, so a read starting elsewhere could neither use nor write one.
- **A byte search for each call id in the slice.** It finds a result or a notification without the
  seed, but it also matches an id quoted in any later text.
- **One JSON array.** One object per line is the shape every read verb of `handoff.py` prints, and
  the offset line closes the stream.

## 5. Production-readiness checklist

- security — a read-only path. `--session` is read from the repository root as `agents` reads it,
  and `--from` is an integer checked against the file before any seek. The only write is the session
  cache record `load_session_calls` already writes.
- perf / scale — one whole read, resumed from the cache record where one is valid, plus a parse of
  the bytes past `--from` and one pass over the file to find the offset. Unit 43 runs it once per
  pack run.
- error / empty / loading states — no session file exits 2; a `--from` that is no line start exits 1
  naming it; no `Workflow` call prints the offset line alone, exit 0.
- observability — each refusal is one `handoff: ` stderr line naming its cause.
- risks — the transcript format is no contract: a renamed `runId` reads `null`, and a renamed
  notification tag reads as not notified. The docstring's WHAT THIS DOES NOT CHECK paragraph states it.
- testing — the direct probes of §6. No suite case is added, since the brief scopes the files to the
  three in §4.
- migration — none, §4 "Migration".
- user docs — `help/roles.md`, §4 "The help page".

## 6. Acceptance criteria

The criteria read one scratch session file. A builder writes it with this script, passing a fresh
directory under the scratchpad as `<scratch>`. It prints three offsets: after the first three lines,
after the first four, and the file's size.

```python
import json, pathlib, sys
p = pathlib.Path(sys.argv[1]) / "s.jsonl"
def call(t): return {"type": "assistant", "message": {"content": [
    {"type": "tool_use", "id": t, "name": "Workflow", "input": {"scriptPath": "x.js"}}]}}
def result(t, run): return {"type": "user", "toolUseResult": {"status": "async_launched", "runId": run},
    "message": {"content": [{"type": "tool_result", "tool_use_id": t}]}}
note = {"type": "user", "message": {"content": "<task-notification>\n<tool-use-id>t1</tool-use-id>\n"
                                               "<status>completed</status>\n</task-notification>"}}
rows = [call("t1"), result("t1", "wf_1"), call("t2"), result("t2", "wf_2"), note]
lines = [(json.dumps(r) + "\n").encode("utf-8") for r in rows]
p.write_bytes(b"".join(lines))
print(sum(map(len, lines[:3])), sum(map(len, lines[:4])), sum(map(len, lines)))
```

It printed `423 576 721` at the base (PINNED, 2026-12-14). Each criterion below reads its offsets
from the script's own output.

- **AC1** — When `python tools/roles/handoff.py run-state --session <scratch>/s.jsonl` runs at the
  repository root, it prints §4's three lines, in that order, and exits 0.
  Red when: `t2` is dropped as not notified, its `status` prints `completed`, or the offset line is
  missing.
  fixture: the scratch file above; the repository holds none.
  figure: DERIVED — the offset is the script's third number.
- **AC2** — When the same command runs with `--from 576`, the script's second number, it prints
  `{"id":"t1","notified":true,"run":"wf_1","status":"completed"}` then `{"offset":721}`, and no `t2`
  line.
  Red when: the slice prints every call, or `t1` prints `"run":null` because its result sits before
  the cut.
- **AC3** — When the same command runs with `--from 423`, the script's first number, it prints a `t1`
  line and then a `t2` line holding `"run":"wf_2"` and `"notified":false`, then `{"offset":721}`.
  Red when: `t2`'s result past the cut is lost because its call sits before it, which the `by_id`
  seed of §4 "The cursor" prevents.
- **AC4** — When `printf '{"type": "user"' >> <scratch>/s.jsonl` appends an unterminated line and the
  command of AC1 runs again, the last line is still `{"offset":721}`.
  Red when: the offset counts the torn line, so the next `--from` starts inside it.
- **AC5** — When the command runs with `--from 1`, stdout is empty, stderr names `--from 1`, and it
  exits 1; with `--from 99999` it exits 1 the same way; with `--session <scratch>/none.jsonl` it exits
  2; and with no `--session` it exits 2.
  Red when: a mid-line cursor parses a torn line as a call, or a missing file exits 0.
- **AC6** — When `grep -c "common_git_dir(root) / SESSION_CACHE_DIR" tools/roles/handoff.py` runs,
  it prints `1`, inside `resolve_session_cache`. When AC1 has run, `python -c` printing
  `hashlib.sha256(<the scratch file's resolved posix path>).hexdigest()[:16]` names a `.json` file
  present under `$(git rev-parse --git-common-dir)/handoff-calls/`.
  Red when: the verb reads with no cache folder, or `print_agent_lines` keeps its own copy of the
  block.
- **AC7** — When `grep -n "handoff.py run-state" help/roles.md tools/roles/handoff.py` runs, each
  file prints at least one line; and `python tools/roles/handoff.py run-state --help` lists `--from`
  and `--session`.
  Red when: the page or the docstring omits the verb.
- **AC8** — When `grep -c '"id": "print_run_state"' memory/map/generated/symbols.json` runs, it prints
  `1`, as `grep -c '"id": "print_agent_objects"'` does at the base.
  Red when: the map is not regenerated after the two functions are minted.

## 7. Gates

`memory hygiene` · `lexicon naming predicates` · `docs` · `unattended-build self-test` · `spawn-guard self-test` · `policy fixtures` · `recall floor` · `recall floor arms`

No suite arm is added or moved. Every criterion above is a direct probe of the verb over the scratch
file.

## 8. Open questions

- **F1 — What does `--from <byte>` read?** The code does not decide it. `load_session_calls` takes no
  start byte and returns no byte positions. Its cache offset is its own, verified by a prefix hash no
  caller can supply. And `parse_session_line` attaches a result only to a call it already holds.
  Options: (a) the whole read through the cache for every value, with a parse of the bytes past
  `--from` whose `by_id` is seeded from the whole read, choosing which calls print (§4 "The cursor");
  (b) a slice alone, parsing the bytes past `--from` with no cache and printing the calls and the
  notified ids it holds, so a call before the cut prints its notification with `"run":null` and the
  reader joins by tool-use id. (a) keeps the run id joined to every printed call and reuses the cache,
  at the cost of one whole read per call. (b) reads less, but moves the join into unit 43's ledger,
  which keys a converted reservation by run id (spec 43 S4). Recommendation (a).
  RESOLVED (agent, 2026-12-14, delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`), as
  `handoff.py owner-question --kind fork` answered `resolve` for this run.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft, by the brief 2026-12-14-prompt-TOOL-dWellOiledMachine-982-adopt-brief,
  after unit 43's builder handed its pass back in run wf_9d86d316-066 at base 0cf1d69d7.

## 10. Reuse audit

The seams extended: `load_session_calls`, the whole read and its session cache; `parse_session_line`,
the per-line body it already shares between its cold and resumed reads, run again over the slice;
`resolve_session_file` and `write_json_line`, as `print_agent_objects` uses them; and the cache-folder
block of `print_agent_lines`, moved into `resolve_session_cache` for its second caller. The
reuse-scout record `2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a` names `handoff.py`'s
sorted-JSON read verbs as the seam for this build's roles reads. The probe `python
tools/codebase-map/reuse_lookup.py "a read verb printing a session's Workflow runs and their
task-notification status from a byte offset"` ranked generic names (`read_text`, `run`, `read`,
`read_bytes`, `run_git`), none of which reads a session's calls, so no seam outside `handoff.py` fits.
`tools/runlog/extract.py` also reads task notifications, but it is a sibling kit's, and spec 43 §8 F4
chose the roles kit's parser.

Recall terms used: `python tools/codebase-map/reuse_lookup.py "a read verb printing a session's
Workflow runs and their task-notification status from a byte offset"`, and the terms run-state
load_session_calls parse_session_line NOTIFICATION_RE runId task-notification tool-use-id
handoff-calls session cache offset --from
