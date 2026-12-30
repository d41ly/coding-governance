# runtime — the one act launcher, and the spike that measured what it launches

<!-- gov:kit runtime@1.17 -->

The runtime kit starts a role agent for one act of the loop. It holds `launch.py`, the one launcher
every act goes through; `spike.py`, the platform spike that measured how a headless act session
behaves and wrote the measurements as capability rows the in-flight ledger and the admission queue
arm on; and the journal: `journal.py`, the line grammar every run-log producer writes and every
reader parses, the runtime's own producer and the journals' retention, with `redaction.py` and its
table beside it; `profile.py`, the node profile at the node's home; and `points.toml`, the point
registry, with its check `points.py`; and `purposes.py`, the review of the hooks' purposes. Contracts:
TOOL-dWellOiledMachine-1, TOOL-dWellOiledMachine-16 for the journal, TOOL-dWellOiledMachine-61 for the
profile, TOOL-dWellOiledMachine-20 for the registry and TOOL-dWellOiledMachine-22 for the purposes.

## The journal

The grammar is implemented once, in the `journal_grammar_py` block of `journal.py`, and stated once,
here. The runlog kit installs without this kit, so it carries that block inline in `runlog_lib.py`,
byte-identical, and the redactor as the `redaction_py` block of `redaction.py`; a parity row of the
resolve-python test holds each copy to this kit's.

### The grammar

One act is one line. A line is TAB-separated fields, every field is `key=value`, and the split is on
the FIRST `=`, so a value may carry `=` and spaces.

| rule | value |
|---|---|
| key | `[a-z][a-z0-9_]*`, with an optional `.` suffix of `[A-Za-z0-9_]+`. An all-digit suffix is an INDEX (`fail.1`, `ref.3`); any other is a name (`sess.CLAUDE_CODE_SESSION_ID`) |
| escaping | `\` becomes `\\`, TAB `\t`, LF `\n`, CR `\r`, and nothing else is escaped. Any other byte after a backslash is refused |
| field 1 | `v=1`, the grammar version. A reader refuses a line whose `v` it does not know |
| required | `v`, `t` (epoch seconds, `.` radix, at most six fraction digits), `p` (the producer) and `ev` |
| events | `start` and `end` pair on `n`, the nonce, keyed together with `p`. `once` is an unpaired act and is never an invocation |
| terminator | every line ends in LF. A final line without one is torn and counts as bad |
| length | at most 2048 bytes, not counting the LF |
| unknown keys | kept. A reader never drops a line for an extra key |
| duplicate keys | refused, because two lines run together look exactly like that |

**Truncation, for a producer that would exceed the cap.** Drop WHOLE indexed fields, highest index
first across every family, and count each family's drops into `<base>_more`, adding to any count the
producer already wrote. Only when no indexed field is left, cut the longest non-required value from
its end, never inside an escape. `render_line` is the reference implementation and the self-test runs
it; a shell producer that truncates must produce what it produces.

**Pairing duty.** Every `ev=end` line's nonce has an `ev=start` line in the same file. Each producer's
own suite asserts that over its whole journal, through `build_invocations`: an `orphan-end` is the
failure.

### The producers and the record kind

`PRODUCER_FILES` names five files under `runlog/` in the git common dir: `driver.log`, `gates.log`,
`pushes.log`, `runtime.log` and `health.log`, the last the health log's appenders writing grammar v1
keyed `act=` or `session=` (TOOL-dWellOiledMachine-34 S8). That pocket is `record-kind.journal`, whose
schema is grammar v1; its registry row is the memory-tree kit's landed `runlog-journal` row, unchanged.
The pocket also holds `health.v0.log`, a node's retired `<git-common-dir>/health.log` moved there by
the bar runner's first step, outside grammar v1 and read by nothing.

**What reads the journal** (`point.journal-readers`): a reader opens a producer file only through
`read_journal` and parses no line itself. `runlog` is its first reader. A shell or JavaScript reader
runs the read verb, which prints the matching lines through `read_journal` (TOOL-dWellOiledMachine-34 S7):

```bash
python <this kit>/journal.py read [--producer <p>] [--class <c>] [--key <k=v>]... [--since <epoch>] [--last <n>]
```

Every producer is read where none is named, the lines ordered by `t`; a file's refused lines are counted
on stderr as `journal — unreadable · <file> · <n> line(s)`.

### The runtime's line

```
v=1	t=1793006400.25	p=runtime	ev=once	class=stall	act=act-0123456789ab	why=api-error
```

```python
write_journal_line(cls, fields, root=None)   # -> the line written; ValueError, nothing written, when refused
```

```bash
python <this kit>/journal.py write <class> <key=value>...    # exit 0 written, 2 refused naming the rule
```

The writer sets `v=1`, `t=<epoch>`, `p=runtime`, `ev=once` and `class=<class>`, renders the caller's
fields through `render_line`, and appends the line to `runtime.log` with one write. It refuses, writing
nothing, a class outside `JOURNAL_CLASSES`, a key outside the grammar or one the writer sets, and a
line carrying neither `act` nor `session`. `ev=once` keeps every runtime line out of
`build_invocations`. A shell or JavaScript producer runs the CLI through its resolved interpreter, so
there is one writer and no second renderer. A secret in a field is the caller's to redact with
`render_redacted` first.

`JOURNAL_CLASSES` is closed: `no-progress`, `repeat`, `breaker-open`, `refusal`, `stall`,
`compaction`, `map-read-outside-slice` and `hook-failure`, the supervisor's `act-launch`, `act-adopt`,
`act-killed`, `act-exit`, `relaunch` and `limit-hold`, and the node ledgers' `ledger-refused`. A producer
adds its class there before it writes one; a class no producer writes is not listed
(TOOL-dWellOiledMachine-79 S12).

### Retention

```bash
python <this kit>/journal.py prune [--repo <root>] [--now <epoch>]
```

`prune` reads `runtime.journal` by running the policy kit's `policy.py get runtime.journal` in the
repository, bounded. Under `all` it rewrites nothing. Under `N` days it rewrites each producer file
through `write_retained_lines`, keeping every line whose `t` is at or after `now - N days` and every
line that does not parse, since a line with no readable `t` cannot be judged old, and prints
`journal — pruned · <file> · <pruned> of <total> line(s)`. An absent file is skipped. A refused read,
a `get` exit other than 0, an overrun or no policy kit found, takes the catalogue default of 60 days
and prints the reason; it never reads as `all`. This kit's `resume-tick.sh` runs the prune
once per tick after its worktree scan; its `--dry-run` prints `journal — would prune` and rewrites
nothing.

A prune racing an append can lose that one line: one rename per file, as the health log's trim.

### The redaction table

`redaction.tsv` beside `redaction.py` is the canonical table; its header states its columns. The
runlog kit's copy, which its `load_rules` reads beside itself, is held byte-identical to it, CR
stripped, by `check_table_parity` in this kit's self-test. What the table does and does not catch is
stated in the runlog kit's README, where its consumers are.

## The node profile

`profile.py` holds what describes this node outside every repository (TOOL-dWellOiledMachine-61).
The node home is `resolve_node_home()`: `GOV_NODE_HOME` where set, refused when relative, else
`LOCALAPPDATA` on Windows, `~/Library/Application Support` on macOS, `XDG_STATE_HOME` or
`~/.local/state` elsewhere, then `gov`. It is the `node_home_py` block, canonical in gov's
shared library as `node_home.py` and carried inline here and by the runlog kit's `extract.py`, whose store is the
same resolver under `RUNLOG_STATE_DIR` and `runlog`. The home holds `profile.toml`.

| field | value |
|---|---|
| `schema` | `"<major>.<minor>"`, major `PROFILE_SCHEMA_MAJOR` (1); the one required field |
| `fleet-tag` | one lowercase letter, the fleet registry's tag shape |
| `capacity` | the node's agent capacity, an integer of at least 1 |
| `[hardware]` | `cpus` and `memory-gb`, integers of at least 1 |
| `[[harness]]` | `name`, `plan-tier`, `pool`, each `[a-z0-9][a-z0-9-]*`; names unique |
| `[[project]]` | `name` `[A-Za-z0-9][A-Za-z0-9._-]*`, unique; `share` an integer of at least 1, read as 1 when omitted |

`check_profile` judges a document at write and at read. The schema is closed, so any other key at
any level is refused, and every key and string value goes through `scan_secrets`, a hit named by
its class and never its value. `read_node_profile(home, repo)` returns `(state, profile, reason)`:
`absent`, `read`, or `invalid` for a file that is not TOML, breaks the schema or names a newer major,
never a default in its place. Given a repository, the profile's `fleet-tag` is compared with what
`render_playbook.py --fleet-tag` answers there, and a disagreement is `invalid` naming both; where
no playbook kit or no fleet row answers, nothing is compared.

`python profile.py show [--repo <root>]` prints the profile and exits 0, or `profile — absent` and
1, or `profile — invalid · <path> · <reason>` and 2. `python profile.py set <field> <value>` is the
owner's one write, standing in for `gov profile set`: `fleet-tag`, `capacity`, `hardware.cpus`,
`hardware.memory-gb`, `harness.<name>.plan-tier`, `harness.<name>.pool`, `project.<name>.share`,
`project.<name> equal` and `harness.<name> absent` or `project.<name> absent`. It writes only where
standard error is the owner's terminal (`check_terminal_proof`, the inline `guarded_write_py`
block): an agent's call prints `profile — refused · the owner's terminal proof is absent` and the
proposed document, and exits 1. An invalid profile on disk, or a would-be document `check_profile`
refuses, exits 2 writing nothing; otherwise the file is replaced through a temp file and
`profile — set · <field>` printed. A direct write by an agent's own tools bypasses the command; a
read then refuses what it left malformed or credentialed.

## The launcher

```python
argv, env, backend = launch_act(item, work_order, harness, env)
```

`launch_act` builds a launch and starts nothing; the caller runs the argv. The work order carries
`role`, `fan` (default 1), `schema` (a JSON Schema object), `text`, `script` for a Workflow act, and
`permissions`, the act's grant in the settings file's `permissions` shape (`allow`, `ask`), absent by
default. `claude-code` is the one harness it launches; any other is refused.

- **The backend** is `runtime.spawn-backend`, read at each launch by running the policy kit's
  `policy.py get runtime.spawn-backend` as a bounded subprocess in the repository. The policy kit is
  found by the inline `resolve_kit_dir` block, since a kit imports no sibling kit. An act whose
  `fan` exceeds 1 is `in-session` under every value.
  - `in-session`: the prompt names `script` and its args (the act's `item`, `role`, `text` and
    `schema`), and tells the session to wait for the Workflow's result before it answers through
    StructuredOutput. The role-typed `agent()` runs inside the act session.
  - `headless`: the prompt is the act's `text`, typed by `--agent <role>`.
- **The argv** is `claude -p <text> --output-format json --json-schema <schema JSON>`, plus `--agent
  <role>` under `headless`, plus ONE `--settings <JSON>` holding `{"permissions": <permissions>}`
  when the work order carries a grant, and none without one. That is the one grant source: an
  untrusted workspace ignores its `.claude/` settings' permissions, and of two `--settings` the binary
  keeps the last. The argv never carries `--dangerously-skip-permissions`,
  `--allow-dangerously-skip-permissions` or `--permission-mode`.
- **A refusal** raises `LaunchRefused`, its message `launch — refused · runtime.spawn-backend <value> ·
  <reason>`: a value the catalogue refuses (the reason is `get`'s stderr line), no policy kit found,
  or a `get` that overran its bound.

`build_headless_argv(prompt, output_format, schema=None, agent=None, settings=None)` is the argv
core. A caller in another kit reaches it through the verb, never by loading the module:

```bash
python <this kit>/launch.py argv --prompt <p> --output-format <format> [--settings <JSON>]
```

It prints the argv as one JSON array and spawns nothing. The policy kit's `check_policy.py --live`
is that caller: its sessions carry `LIVE_GRANT` as their one `--settings`.

## The spike

```bash
python <this kit>/spike.py --live [--write]
python <this kit>/spike.py --transcript <dir> [--write]
python <this kit>/spike.py --check [--catalogue <path>]
```

`--live` copies `fixtures/spike/repo/` (the role `spike-role`, a Workflow script running one
role-typed `agent()` with a schema, and capture hooks for SubagentStart, SubagentStop, PreToolUse and
PermissionRequest) into a scratch repository under the system temp directory, launches every case
through `launch_act` with its grant in the work order's `permissions`, and keeps one case directory
per case: `hooks.jsonl`, `stream.jsonl` (the session transcript the payloads' `transcript_path`
names), `result.json` and `case.toml`. `--transcript` decodes such directories offline, the same
way. Both print one `spike — <row> · <value>` line per row the cases read, and exit 0 when every row
is measured and holds, 1 naming each red case, 3 when a case could not be triggered (`NOT MEASURED`,
never a pass). `--write` writes the rows to `harnesses/claude-code.toml`. `--check` exits 1 naming
both values when `single-agent-backend` differs from the catalogue's `runtime.spawn-backend` default.

The rows: `subagent-start`, `subagent-stop`, `subagent-stop-owner-stopped`, `subagent-stop-stalled`,
`subagent-stop-killed`, `return-byte-match`, `schema-return`, `hook-hold-seconds`,
`hook-hold-timeout`, `permission-request` and `single-agent-backend`. Owner-stopped and stalled have
no trigger a program reaches, so a live run writes them `unmeasured` and exits 3.

## The point registry

`points.toml` declares every extension point once (I4). A `[[point]]` row carries `name`
(`point.<seg>` and further segments), `purpose`, what registers there, and `contract`, what an adapter
at it must do. An `[[adapter]]` row carries `point`, naming a `[[point]]` row; `name`, a tag segment
unique within its point; `tenancy`, `local`, `project` or `shared`; `retention`, `none`, `forever` or
`<days>d`; `region`, `local` or a lowercase token; `grant`, TOOL-dWellOiledMachine-17's; and any field
its point's own unit declares. The unit that owns a point writes its row and its adapters.

The seed holds `point.spawn-backends` and `point.journal-readers`, and one row per `point.*` word a
`declares` array of the playbook kit's `layers.toml` holds. The tag resolver mints `point.<...>` from
each row and reads each `declares` word as a citation of it, so a layer that declares a point with no
row here is red in `gov_tag.py check`; a `uses` word is the layer check's to join.

```python
read_points(path=None)             # -> (points, adapters), the two row lists
check_points(points, adapters)     # -> one finding per broken rule, each naming its row
```

```bash
python <this kit>/points.py check [<path>]    # exit 0 none · 1 a finding, each printed · 2 unreadable
```

The `runtime points registry` leg runs `check` over the tree's registry and ships with the kit. A
point's `purpose` is a string of one line and at most 120 bytes (TOOL-dWellOiledMachine-22 S2); the
check does not grade whether it is true of the point, nor an adapter's `grant`.

The transport points (TOOL-dWellOiledMachine-55): `point.lease-stores`, its one adapter `git-refs`, the
unattended kit's lease verbs and their one ref writer; `point.doorbells`, with no adapter, whose names the
policy kit's `check_value` admits for `deps.messaging` once a row registers one; and `point.offer-sources`,
its adapter `node-pick`. Each host row declares `custom-refs`, `auth-class` and, without custom refs,
`fallback`, which `hosts.py`'s `check_host_row` refuses a row missing. `lease_store.py` grades a remote:

```bash
python <this kit>/lease_store.py conform --remote <url> [--host <name>]   # fence, tombstone, atomic-landing[, host]
python <this kit>/lease_store.py mode     # <run.host> TAB refs|branch|none, read by the driver's derive_store_ref
```

`session-start` is the one host row with no scheduled task (DEPL-dShippedRelease-3): `session-tick.sh`, wired by
`session-tick.fragment.json`, starts `cadence.py tick` then `kits_cut.py session` in a child that holds nothing of the
session's, and names the host in `GOV_TICK_HOST`, by which `hosts.py ready` answers. The dispatcher runs an event's packs in the order
of their fragments' paths, so that name puts the tick after the binding a lease needs. `kits_cut.py` hands the cadence row
`kits-cut` to the deployer's `govkit.py cut --tick`, and says that there is none in an install without one. A row whose `events` names
`landed` is woken once for each landing it sees: `cadence.py`'s `read_newest_landing` is the newest commit of the default branch's
first-parent line that a landing record is kept for, so the records a build lands on top of its landing hide none.
The rows `kits-currency` and `kits-adopters` (DEPL-dShippedRelease-7) run the run-gates kit's `check_currency.py`, their period
`kits.watch-cadence`'s value; the second hands itself to the deployer's `adopter_reading.py` where one is installed.

## The owner's answer

An owner item is a mailbox question, and any push grant can post a reply to one. `owner_items.py`'s `derive_item_answer` is the one test of
whether a reply is an answer (DEPL-dShippedRelease-144), and `read <kind> <build>` is how a program of any kit asks it. The reply is sent
as `project`, its first line is the whole answer, and the item offers the option. The owner's word, `owner <option> · proof tty-cli`,
carries the terminal proof that `answer` writes. The silence rule's, `decided <default> · witness deadline <utc> ·
run.on-owner-silence <value>`, is the item's own default, posted past the item's deadline, on a kind silence may decide. Any other reply
reads `-`, as an open item does, and `read` says on standard error what it lacks. It does not check who typed at that terminal, nor stop a
session that writes the proof's words by hand past every verb.

## Hook purposes

A hook's fragment may carry `purpose`, a string of one line and at most 120 bytes or
`{"pending": "<ask id>"}`; `settings-merge.py` refuses any other shape and never renders it.
`purposes.py` reviews every tracked fragment that has none (TOOL-dWellOiledMachine-22 S3, S4):

```bash
python <this kit>/purposes.py review [--write [--ask <id>]]   # exit 0 reviewed · 2 refused
```

It prints `derived hook.<name> · <sentence> · <script>:<line>` where the fragment is the one naming
its script and the script's header opens `<name> — <sentence>` within 120 bytes, else
`none hook.<name> · <what was found>`. `--write` writes each derived sentence and the pending form,
naming `--ask`, on each `none` fragment, and refuses with a `none` fragment and no `--ask`.

## The act bindings

Every act publishes one binding to the remote, so a check on another node can read it the moment it
is pushed (TOOL-dWellOiledMachine-39). `bindings.sh` writes it and names the identity an act commits
under; `bindings.py` is the one reader:

```bash
bash <this kit>/bindings.sh write_binding <act> <epoch> <node> <task-sha> [<digest>]  # 0 written · 1 lost · 2 refused
bash <this kit>/bindings.sh derive_act_identity <act>      # GIT_COMMITTER_NAME=gov-act, GIT_COMMITTER_EMAIL=<act>@gov-act.invalid
python <this kit>/bindings.py --check [--repo <dir>] [--default-tip <sha>]   # 0 every act-made commit bound · 1 not · 2 refused
python <this kit>/bindings.py --read <act> [--repo <dir>]                    # one act's binding and where it came from
python <this kit>/bindings.py --fixture [--plant <case>]                     # every case in a bare remote and its clones
```

A binding is `refs/gov/bindings/<act>`: one parentless commit over the empty tree, written through the
one governance-ref writer leased on an empty tip, so a second write for one act is lost and a written
binding never changes. Its message is `gov-binding <act>`, a blank line, then `act:`, `epoch:`, `node:`,
`task-sha:` and, only where `trace.identity` is `salted`, `digest:`. It holds no session id, host or
path. Each field is validated before any commit is built: `act` is `act-<12 hex>`, `epoch` a positive
integer, `node` a fleet tag, `task-sha` 12 to 64 lowercase hex, and `digest` 64 lowercase hex, required
under `salted` and refused under any other value; a refusal exits 2 naming the field.

`--check` grades the commits of `<current default>..HEAD`, read with `--no-merges`: the default is the
commit `refs/remotes/<remote>/<branch>` names, from the remote ladder, or the tip a caller has just read
and passes as `--default-tip`. A commit is act-made when it carries a `Gov-Act:` trailer or the act's
committer identity, and both must name one act. It prints one `range —` line, one `act —` line per
act-made commit, its verdict `bound local`, `bound ref` (after the run's one fetch of the namespace),
`not-local`, `no act`, `unmarked` or `malformed`, and one `bindings — <k> bound · <j> not-local · <r> red`
line. It exits 0 only when nothing reads `not-local` and nothing is red: a binding nobody can read is
never passed. A commit with neither mark is an owner's own and is not graded.

The lander runs the same check over the landing's `R..HEAD` at `--carry` and `--land`, after the carry
lines, and refuses on any exit but 0. The `runtime bindings fixtures` leg runs `--fixture`.

## The session node

`session_node.py` derives a session's node from the bindings alone and writes nothing
(TOOL-dWellOiledMachine-35): its I17 session binding, the act records whose `Session` names it and the
commits whose `Gov-Session` trailer names it, read through the inline trailer reader `bindings.read_commits`.

```bash
python <this kit>/session_node.py show <session|act>   # the node's lines, or not-local: node <x>; 0 · 1 unresolved · 2 refused
python <this kit>/session_node.py ring <ref> <id>      # the live inbox: one ring — line, exit 0 always
python <this kit>/session_node.py sessions <slug>      # the card's one sessions — line, exit 0
```

`show` prints `session — <id> · node <tag> · build <slug> · owner <yes|act|machine>`, one `runs-in — <act>`
per act, `after — <session|none>` and one `commit — <sha8>` per commit. `ring`, which the unattended driver's
`run_mail_ring` runs, reads the message's `to:` on its mail ref and posts `mail — <id> · <ref>` through
the `[inbox] argv` of each bound session's harness whose `live-inbox` row reads `yes`. `sessions` reads
the `[sessions] argv` listing of each session's harness, an id-to-status map. The `act` and `session`
native-id classes are the memory-tree kit's `record_causes.py --print-act-ids` and `--print-session-ids`.

## The build push

`commit_queue.py` pushes the build's branch as `build.push` says (TOOL-dWellOiledMachine-40).
`write_return_commit(repo, build, workspace, act, paths, event)` commits a role return through `enqueue_commit`,
`Pass: <unit>` at a `pass-commit` event and `Pass: none` at any other, and pushes where
`derive_push_due(value, event)` answers true: each value on its own event (`item-witness`, `pass-commit`,
`transition`) and every value on `landing`. `run_build_push(repo, branch, event, build=None)` is one
`git push <remote> HEAD:refs/heads/<branch>`, the remote the ladder `facts.resolve_remote` carries, printing
`build push — <branch> <sha8> · <event>` or `build push — not pushed: <why>`. Given `build`, it reads the
build's fence once (TOOL-dWellOiledMachine-60): a fence line pushes the branch and the lease beat in one
`git push --atomic` under `--force-with-lease`, after the record door (`gov_record.py door`, under
`GOV_DOOR_VERB=build.push`, TOOL-dWellOiledMachine-58) admits the beat; a refusal of either pushes nothing
and is the `<why>`. It reads no lander file and
waits on no lock; the hook runs a declared branch bar or none. Who calls it at each witness is the
supervisor's act loop.

## The resume tick — registration is the owner's

`resume-tick.sh`, this kit's since `TOOL-dWellOiledMachine-28` S4 (the unattended kit keeps a forwarder at its
old path), is the one keepalive actor that does not share the session's process: an
OS-scheduled task that walks every worktree, asks the driver `--liveness` about every run whose
lease names a session, and on a verdict the protocol's section 5 names as acting appends an attempt
line under `<git-dir>/unattended/resume.<slug>.log` and launches `claude -p --resume <session>`
detached, with `CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0` so the resumed session's background
Workflows outlive its turn ends. It kills only what it launched: a recorded pid that is alive with
no live launch of the tick's own is reported as `STALE OVER A LIVE PID`, and nothing is killed or
launched (`TOOL-aSparedHolder-1`). It reads the lease from the INDEX, never the working copy
— an untracked run-state file is announced and skipped, and so is a tracked one whose working copy
differs from its index blob, because a file write must buy neither a skip-permissions session nor
a kill aimed by hand — stands off a lease another node took, kills only a pid whose recorded image
still holds it and whose holder started before the lease, and treats the pid it launched as in
flight until the tree moves or the stale bound passes, after which it is killed as hung and the
run is launched again. The kit never registers it — `schtasks /create` and
`crontab` are the owner's acts, once per node, under the login whose CLI is authenticated — and
until it is registered the tick is inert; `--preflight` and the adopter's `--check` both say which,
through the library's one probe, `read_tick_registration`, with a `WARNING` line when it is not
registered or cannot be asked, and neither refuses on any answer.

Windows, from cmd or PowerShell (Git-Bash needs every `/` option doubled, `//create`, `//sc`, …):

```
schtasks /create /sc minute /mo 10 /tn gov-resume-tick /tr "\"<bash.exe>\" -lc \"<runtime-dir>/resume-tick.sh --repo <root>\""
```

POSIX, one crontab line (the trailing comment names it the way the Windows task is named, and
`--check` finds either spelling in the listing):

```
*/10 * * * * <runtime-dir>/resume-tick.sh --repo <root>  # gov-resume-tick
```

`<runtime-dir>/resume-tick.sh --repo <root> --dry-run` prints the decision a tick would take for every
bound run and does nothing else — no kill, no launch, no attempt line, no login probe. The two knobs
it reads, `RESUME_ATTEMPTS` and `RESUME_TURNS`, are the root `.unattended.conf`'s and are announced
on stderr when absent.

`resume-tick.sh --repo <root> --build <slug>` serves that build's lease alone: `run_supervisors` starts its
supervisor or finds it live, and no other step runs, not the worktree walk, the owner items, the waits, the
cadence items, the mirror, the pick or the prune. It composes with `--dry-run`. A value that is no slug is
refused, exit 2, and a slug this node holds no live or held build lease of prints one `not started` line,
exit 0. `run.py <slug>` passes it, so starting a build never starts another's supervisor; the registered task
passes none (`TOOL-aNarrowedTick-1`).

For each run it reads `LIVE` or `STALE`, before that verdict's own row, the tick calls `owner_items.py stopped <slug>
<transcript>` (`TOOL-aNarrowedTick-2`): a transcript whose last main-chain reply is a login or usage-limit API error
raises one owner item `session-stopped`, one per unbroken run of errors, with one `session-stopped` health event. The
post carries `GOV_MAIL_SENDER=node`, so a tick with no session id posts as this node (`TOOL-dMendedMail-9`). A failed call prints one line on standard error and, where it posted nothing, leaves
`session-stop-unreported` with its exit and none of its text. The report is
inert until the owner registers the tick, and pushed nowhere until a row is at `point.notification-adapters`.

A HELD run is the tick's too (`TOOL-dWellOiledMachine-28` S6): once the `resume-owed` fire instant the hold
recorded has passed, it launches one fresh session with the three lines `unattended.sh --restart-prompt
<slug>` prints, writing the attempt line `<utc> held <held-at> attempt <n> out <path>` first, so a second
tick over the same `held-at` prints `skip · HELD · restart launched <pid> at <utc>` and launches nothing.
An adopter opts out of every restart by not registering the tick.

The tick launches its session from the PATH CLI, which may be older than the one that launched the
run. So `--preflight` pins `cli-version` ONCE, read from `AI_AGENT` in its `claude-code_` shape
(`absent` when it carries none), beside the lease and never inside it; every resume that proceeds
compares the running session's version against it as integers and prints one line — the same, a
`WARNING` when this CLI is older, a `NOTE` when it is newer, or `UNKNOWN` naming the missing side.
It is a warning and never a refusal, and so is the tick line beside it.

A relaunch appends one `run-resumed` line, a launch that failed one `resume-failed` line, and a
live pid the tick spared one `stale-live-pid` line per tick, to the
health log, `runlog/health.log` under the git common dir, the journal's `health` producer that the
orientation card counts (`TOOL-dWellOiledMachine-34`); the driver appends
`claim-taken-over` when it takes over a stale claim (`TOOL-aGraftedHelix-8`), and
`spec-tokens-lock-broken` when it breaks a stale `spec-tokens.<slug>.lock` a dispatch took, under that
lock's guard, or `spec-tokens-guard-cleared` when it removes a guard a crashed writer left
(`TOOL-aGraftedHelix-37`, `TOOL-aPiecewiseGrade-6`); the node locks, `gov-feed.lock`,
`gov-queue.lock` and `--request`'s `requests.lock` in the common dir, append `node-lock-broken` and
`node-guard-cleared` on the same terms (`TOOL-dPlacedRequest-24`, `TOOL-dPlacedRequest-43`); and a flush of
the offline queue appends `lease-yielded` for each queued write it yields because the remote moved
first (`TOOL-dPlacedRequest-41`). The line format is the
header of the `health_log_sh` block in `lib-unattended.sh`.

## What it does not do

It runs no launch: the supervisor that does is a later unit. It keeps no act record, mints no act id
and grades no launch environment. The capability table's schema and reader, and re-measuring the rows
per binary, are later units too.

## Self-test

`python <this kit>/selftest.py` arms the decoder over the planted case directories under
`fixtures/spike/`, the launcher under each backend value in a scratch repository, `--check` over a
catalogue copy with a moved default, the policy kit's live launcher under a recorder, the journal's
writer, prune and tick in scratch repositories, the two redaction tables' parity, the node
profile's `show` and `set` under a scratch `GOV_NODE_HOME`, `points.py check` over the point
registry and copies holding a dangling adapter, a duplicate point, each malformed adapter field and each
malformed point `purpose`, `purposes.py review` over a scratch repository of fixture fragments, and
`lease_store.py conform` against five planted bare remotes with the driver's lease fallback. It is
withheld from adopters (`project-owned`), and runs on gov's bar as the `runtime selftest` leg.
