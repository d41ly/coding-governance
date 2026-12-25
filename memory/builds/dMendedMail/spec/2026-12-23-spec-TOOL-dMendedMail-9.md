# TOOL-dMendedMail-9 — the node tick posts mail as this node, under a sender it declares

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 1 · closes KICK-dKeptSession-92

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-9-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-9-acceptance-ledger.md) | journal | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-10 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-9-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-9-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-9-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-9-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-9-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-9-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-9-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-9-4-builder.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-10 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

The node tick runs with no session, and the driver refuses every mail post that has none. So the
tick's owner-item decisions, acknowledgements and raised items never reach the mailbox. This unit lets
the tick declare itself the sender, and the driver then posts as this node. A post from neither a
session nor the declared tick is still refused with exit 2.

## 2. Scope (IN)

- **S1** — The sender rule, in `tools/unattended/unattended.sh#write_mail_post`. A
  `CLAUDE_CODE_SESSION_ID` that is neither empty nor the word `absent` is the sender, as today. With
  none, `GOV_MAIL_SENDER` equal to `node` makes the sender this node: `from-tag` the node's fleet tag,
  `from-session` the word `absent`. Anything else takes the existing refusal, `mail — not written: no
  session id`, exit 2. Observed by AC1, AC2 and AC3.
- **S2** — The declaration, in `tools/runtime/resume-tick.sh`. The tick sets `GOV_MAIL_SENDER=node` on
  each of the four processes it starts that post mail: the owner-item decision, the waits sweep, the
  `restarts` raise and the supervisor. It never exports the variable in its own shell. Observed by AC4
  and AC5.
- **S3** — The reader's distinction, which needs no reader change. A message is the node's when the last
  segment of its ref is `absent`, the ref column of `--mail read`, and its record then reads
  `from-session: absent`. S1's treatment of the word `absent` as no session is what keeps a session from
  ever holding that segment. Observed by AC1 and AC2.
- **S4** — The texts. The `--mail` entry of `tools/unattended/VERBS.template.md` and its rendered copy
  `memory/guides/UNATTENDED-VERBS.md` state S1 and S3. The node writer paragraph of `help/runtime.md`
  states who declares the sender and how a reader tells it apart. The comments above the edited code
  say the same. Observed by AC6.

## 3. Non-goals (OUT)

- No change to the record door, `tools/memory-tree/gov_record.py`. It already admits this post.
- No change to `read_mailbox`, `derive_mail_rows`, `derive_message_id` or `check_mail_duplicate`, and no
  new mailbox column.
- No change to `build_landing_notice`, which prints `notice — none · no session id` for a sessionless
  landing. The lander runs it, not the tick.
- No declaration on the tick's cadence, pick, mirror or journal steps. None of the four programs runs a
  mail verb outside its own fixture. What a registered cadence item's own program posts is UNVERIFIED,
  and such a post stays refused.
- No declaration in `write_launcher`, which starts a resumed session. That session posts as itself.
- No inference from a missing session id, a missing terminal or `GOV_SESSION_KIND`.
- No new suite arm. The owner's standing rule keeps the unattended suites unrun, so an arm there would
  land unobserved. This unit's probes observe the change directly.
- No kit version move, which the landing's mint makes.

### Edges

- **consumes-from** external — `TOOL-dWellOiledMachine-63` S1 to S3, landed: the door's `--node <tag>`
  and its node writer. Without them the door refuses the post this unit admits.
- **consumes-from** external — `KICK-dKeptSession-22` S2 and S3, landed: a message id with no session
  among its fields. Without it, a post retried by another sender would land twice.

## 4. Design

### Evidence

Read at `e0f261ed`. The blobs cited here are unchanged at `e63f57de`.

- `write_mail_post` binds its sender from the environment
  (`tools/unattended/unattended.sh@7de7ef2f72af:3655`) and refuses an empty one
  (`tools/unattended/unattended.sh@7de7ef2f72af:3661`).
- Three verbs reach that function: `--mail post`, `--mail ack` through `#write_mail_ack` and
  `--mail answer` through `#write_mail_answer`. `--quiesce` calls it as well. One rule inside it covers
  all four, and no caller passes a sender.
- The door already names this writer. With no session id, `tools/memory-tree/gov_record.py#read_node_writer`
  answers the sessions `absent` and, where the ref's build has a run this host holds, that run's. The mail
  arm of `#check_writer_binding` admits a ref whose tag is this node's and whose last segment is one of
  them, with `from-tag` and `from-session` matching. `#run_door` reads the id `absent` as no session too.
- `tools/unattended/unattended.sh#resolve_gov_door` passes `--node` from `resolve_fleet_tag`, the same
  reader `write_mail_post` takes `from-tag` from. So the sender's tag and the door's cannot differ.
- The post accepts the word `absent` as a session id today. A probe at `e63f57de` with
  `CLAUDE_CODE_SESSION_ID=absent` and no declaration exited 0 and wrote
  `refs/gov/mail/fxFix/a/absent`. That is a sessionless post nobody declared, so S1 closes it.
- `derive_message_id` takes no sender (KICK-dKeptSession-22 S2). `check_mail_duplicate` reads every
  cached ref of the build, whatever its last segment.
- `read_mailbox` lists every ref under `refs/gov/remote/mail/` and validates the build segment, the id,
  the kind and the build (KICK-dKeptSession-79 S1). It reads neither `from-tag` nor `from-session`, so
  a node post is read, answered and acknowledged as any other.
- The tick's own mail goes through `tools/runtime/owner_items.py#run_driver`, whose child environment
  drops only `GIT_` names (`#run_kit_verb`). So a variable set on the tick's child reaches the driver.

The mechanism below was applied to a scratch copy of the tree on 2026-12-23 and both probes were run
against it and against `e63f57de`. The results in section 6 are those readings.

### The sender rule

Two lines go in directly above the existing refusal, and the refusal itself does not move:

```bash
[ "$sid" != absent ] || sid=""
[ -n "$sid" ] || [ "${GOV_MAIL_SENDER:-}" != node ] || sid=absent
[ -n "$sid" ] || { echo "mail — not written: no session id"; return 2; }
```

Everything below uses `sid` as before, so the ref, the record and the order derive from it.

| `CLAUDE_CODE_SESSION_ID` | `GOV_MAIL_SENDER` | Sender | Ref's last segment |
|---|---|---|---|
| a session id | any or unset | that session | the session, encoded |
| empty, unset or `absent` | `node` | this node | `absent` |
| empty, unset or `absent` | unset or any other value | refused, exit 2 | none |

A session id always wins. A tick started by hand from a session therefore posts as that session, as it
does today. A node with no row in the fleet registry is still refused by the next check, `mail — not
written: <cause>`, because a node post needs a tag.

### The declaration

In `tools/runtime/resume-tick.sh`:

| Site | Edit |
|---|---|
| `#run_owner_items` | `GOV_MAIL_SENDER=node` prefixed to the `owner_items.py decide` command |
| `#run_waits` | the same prefix on `waits.py sweep`, and not on its `--dry-run` form, which posts nothing |
| `#check_supervisor_restarts` | the same prefix on `owner_items.py raise restarts` |
| `#run_supervisor_start` | `printf 'export GOV_MAIL_SENDER=node\n'` in the launcher it writes, beside the `RESUME_ATTEMPTS` line |

The supervisor passes the variable to its own verbs. It does not reach an act it launches, because
`tools/runtime/launch.py#derive_act_env` filters through `LAUNCH_ENV_ALLOW`, which does not name it.

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `GOV_MAIL_SENDER` | environment variable, one legal value, `node` | none |

### The probes

Both are scratch files, never committed. `p9.py <tree>` posts through the driver of `<tree>` in the
scratch world `tools/memory-tree/door_fixture.py#World` builds. It imports that class and runs none of
the fixture's cases.

```python
import pathlib, subprocess, sys
sys.dont_write_bytecode = True
tree = pathlib.Path(sys.argv[1]).resolve()
sys.path.insert(0, str(tree / "tools/memory-tree"))
import door_fixture as D
w = D.World()
w.write_world()

def show(label, sid=None, sender=None, argv=None):
    env = D.derive_node_env()
    env.pop("GOV_MAIL_SENDER", None)
    env.update({k: v for k, v in (("CLAUDE_CODE_SESSION_ID", sid), ("GOV_MAIL_SENDER", sender)) if v})
    argv = argv or ["post", D.FX, "--to", "project", "--kind", "question", "--default", "keep",
                    "--subject", label, w.write_body("body\n")]
    rc, out = w.run_driver("s1", "--mail", *argv, env=env)
    print(f"{label}: exit {rc}\n{out.strip()}")

def show_refs():
    for ref in [r.split()[0] for r in w.read_remote_refs("refs/gov/mail/").splitlines()]:
        print(ref + "\n" + w.run_git(w.top, "--git-dir", str(w.origin), "log", "-1", "--format=%B", ref, "--"))

if sys.argv[2:]:      # decide: the path of t9.sh
    show("item", sid="s1", argv=["post", D.FX, "--to", "project", "--kind", "question", "--default", "keep",
         "--deadline", "2026-12-01T00:00:00Z", "--subject", f"owner item fork {D.FX} k", w.write_body("b\n")])
    p = subprocess.run([w.bash, sys.argv[2], (tree / "tools/runtime/resume-tick.sh").as_posix(),
                        w.clones["a"].as_posix(), (tree / "tools/runtime").as_posix(), "decide"],
                       env=D.derive_node_env(), capture_output=True, text=True, encoding="utf-8")
    print(p.stdout + p.stderr)
    show_refs()
    sys.exit()
show("session", sid="s1")
show("session-declared", sid="s1", sender="node")
show_refs()
print("== sessionless")
show("neither")
show("other-value", sender="tick")
show("absent-id", sid="absent")
show("node", sender="node")
show_refs()
show("read", sid="s1", argv=["read", "project"])
```

`t9.sh <tick file> <root> <runtime dir> [decide]` evaluates the tick's own functions out of the file, so
no real tick runs. Without `decide`, `<runtime dir>` holds a stub `owner_items.py` and `waits.py`, each
printing its arguments and `sender=` with the value it inherited.

```bash
TICK=$1; ROOT=$2; RK=$3; KIT_DIR=${TICK%/*}; DRY_RUN=0; DRIVER=/dev/null
RESUME_ATTEMPTS=1; RESUME_TURNS=1; RC_ADOPT=(); RC_NKILLED=0; RA_ARGV=(claude -p x)
for f in run_owner_items run_waits check_supervisor_restarts run_supervisor_start write_launcher; do
  eval "$(sed -n "/^$f() {/,/^}/p" "$TICK")"
done
RK_PY=python; RK_DIR=$RK
resolve_runtime_kit() { :; }; resolve_kit_dir() { return 1; }
run_owner_items; [ "${4:-}" != decide ] || exit 0
run_waits
d=$(mktemp -d); for i in 1 2 3 4 5; do echo "$EPOCHSECONDS"; done > "$d/s"
check_supervisor_restarts tRun "$d/s"
check_supervisor_restarts() { :; }; check_run_host() { :; }; run_reconcile() { :; }
run_detached() { RD_PID=1; cat "$1"; }; read_pid_image() { echo x; }; bash() { printf 'a\tb\tc\td\te\t7\n'; }
run_supervisor_start tRun "$d/r.pid" "$d/scratch" | grep GOV_MAIL_SENDER
write_launcher "$d/l" "$ROOT" "$d/o"; echo "session launcher: $(grep -c GOV_MAIL_SENDER "$d/l")"
```

### Files touched (estimate)

- `tools/unattended/unattended.sh`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `tools/runtime/resume-tick.sh`
- `help/runtime.md`

Another session, unattended-held of build dRedeemedHarness, edits `tools/unattended/unattended.sh` in
parallel. This unit's hunk there is the two lines above line 3661 and the comment block that opens at
line 3614, both read at blob `7de7ef2f72af`. In `tools/runtime/resume-tick.sh` it is lines 872, 886 and
1096, one new line after 1059, and the comment above `#run_owner_items`, read at blob `3aafc0027db3`.
TOOL-dMendedMail-10 also edits `write_mail_post`, at its `derive_message_id` call on line 3709, so the
two hunks do not overlap. No path here is on the kickoff manifest's `watch:` line, so no `last-audit`
re-stamp is owed.

### Alternatives rejected

- **An explicit flag on `--mail post`, `ack` and `answer`.** The tick never calls those verbs itself. The
  flag would have to be threaded through `owner_items.py`, `waits.py`, `wait_graph.py` and
  `supervise.py`, and a missed raise would be refused silently at a real tick.
- **`export GOV_MAIL_SENDER=node` at the top of the tick.** A resumed session's launcher would inherit
  it, so a process of that session that lost its id would post as the node.
- **A new `from-node` key, or a segment such as `node`.** The door judges the segment and `from-session`
  against `absent`. A second spelling of the same writer would need a door change and a second rule.
- **The hosted run's session as the sender.** The door would admit it, but a reader could not tell the
  tick from that session, and both would write one ref.
- **`GOV_DOOR_NODE`, which the supervisor sets for its binding writes.** It carries a tag to the door for
  one other writer. Reading it here would make every process that writes a binding a mail sender.

## 5. Production-readiness checklist

- security — the refusal stays the default, and one exact value lifts it. The variable is this host's to
  forge, which is the door's stated limit for the node writer. The door still judges the ref, the tag
  and the record, and still scans the message for token shapes.
- perf / scale — two shell tests per post and no new process.
- error / empty / loading states — a node with no fleet row, an unreachable remote and a lost write keep
  their existing lines and exits.
- observability — the posted line names the ref, whose last segment says who wrote it.
- risks — the tick and a supervisor can post for one build on one ref at one instant. The
  compare-and-swap lets one land, and the other prints `mail — lost` and exits 1. The next tick repeats a
  lost decision, since the item still reads `expired`. A lost raise from the waits sweep is not repeated,
  because the sweep marks a wait `raised` once.
- testing — the two probes observe the change once. No gate leg keeps it afterwards, because the suites
  that could are the slow ones and this unit adds no arm to them.
- migration — none. No record changes shape, and a node ref already on a remote reads as it did.
- user docs — `help/runtime.md` and the verbs guide, by S4.

## 6. Acceptance criteria

`<base>` is a checkout of `e0f261ed` and `<built>` the tree with this unit. Both probes are section 4's.

- **AC1** — When `python p9.py <built>` runs, `node` exits 0 and prints `mail — posted <id> ·
  refs/gov/mail/fxFix/a/absent`. That ref's record reads `from-tag: a` and `from-session: absent`, and
  the `read` rows show the `node` message on that ref and the two session messages on
  `refs/gov/mail/fxFix/a/s1`.
  Red when: the declaration is not read, as `python p9.py <base>` shows by exiting 2 on `node`.
- **AC2** — When `python p9.py <built>` runs, `neither`, `other-value` and `absent-id` each exit 2, print
  `mail — not written: no session id` and leave no ref.
  Red when: a sessionless post is admitted undeclared, as `python p9.py <base>` shows by exiting 0 on
  `absent-id`.
- **AC3** — When `python p9.py <base>` and `python p9.py <built>` run, `cmp` finds their output identical
  up to the `== sessionless` line. That part holds the exits, the printed lines, the ref and the record
  of a session's post, the second one made with the declaration also set.
  Red when: the declaration displaces a session id, or a session's record gains or loses a byte.
- **AC4** — When `bash t9.sh <built>/tools/runtime/resume-tick.sh <scratch root> <stub dir>` runs with no
  session id and no `GOV_MAIL_SENDER`, the `decide`, `sweep` and `raise restarts` stubs each print
  `sender=node`. The supervisor's launcher prints `export GOV_MAIL_SENDER=node`, and the last line reads
  `session launcher: 0`.
  Red when: one of the four starts loses the declaration or the session launcher gains it. The file at
  `<base>` prints an empty `sender=` three times and no export.
- **AC5** — When `python p9.py <built> <path of t9.sh>` runs, the tick's own decision step prints `owner
  item — decided` with the item's id and `owner items — decided 1 · parked 0`, and the answer sits on
  `refs/gov/mail/project/a/absent`.
  Red when: the declaration does not reach the driver, as `<base>` shows by printing `mail — not written:
  no session id` and `decided 0`.
- **AC6** — When `grep -c GOV_MAIL_SENDER tools/unattended/VERBS.template.md help/runtime.md` runs, each
  file counts at least 1. `cmp tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md`
  exits 0.
  Red when: a page still says a mail post needs a session, or the rendered guide drifts from its source.

## 7. Gates

`lexicon naming predicates` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `recall floor` · `recall floor arms` · `scratch-guard self-test` · `tier2-review self-test`

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.

## 10. Reuse audit

The seam extended is the record door's node writer, `tools/memory-tree/gov_record.py#read_node_writer`,
and its `--node <tag>` wiring in `tools/unattended/unattended.sh#resolve_gov_door`
(TOOL-dWellOiledMachine-63). This unit gives the mail post the sender that writer already admits.
`2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-c.md` names the door over the coordination
writes and the mail ref grammar it judges, the two this unit joins. No reuse scout record of dMendedMail
names this unit. A `grep` for `write_mail_post` over `tools/` shows one function that every mail post
verb goes through.

Recall terms used: `--terms "mail post sender node writer resume-tick owner_items decide from-session fleet tag no-session record door absent deny"`,
with the question "how does the node tick with no session id post a mailbox message under a declared sender".
