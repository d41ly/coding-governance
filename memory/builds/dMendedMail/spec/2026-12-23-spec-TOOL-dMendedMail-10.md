# TOOL-dMendedMail-10 — the act a post is made under joins its message id as the ninth field

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · order 2 · closes TOOL-dWellOiledMachine-131 · ratified 2026-12-23

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-1-agent-ledger.md) | log | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-build-TOOL-dMendedMail-10-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dMendedMail-10-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dMendedMail-10-deviation-4.md](../build/2026-12-23-build-TOOL-dMendedMail-10-deviation-4.md) | deviation | — |
| [2026-12-23-prompt-TOOL-dMendedMail-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-1-brief.md) | research | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-11 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 TOOL-dMendedMail-16 TOOL-dMendedMail-17 |
| [2026-12-23-prompt-TOOL-dMendedMail-10-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-10-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-10-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-10-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-10-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-10-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-10-4-builder.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-10-4-builder.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-10-5-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-10-5-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dMendedMail-10-6-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dMendedMail-10-6-spec-writer.md) | log | — |
| [2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dMendedMail-1-diff-review-round1.md) | diff-review | TOOL-dMendedMail-1 TOOL-dMendedMail-2 TOOL-dMendedMail-3 TOOL-dMendedMail-4 TOOL-dMendedMail-5 TOOL-dMendedMail-6 TOOL-dMendedMail-7 TOOL-dMendedMail-8 TOOL-dMendedMail-9 TOOL-dMendedMail-12 TOOL-dMendedMail-13 TOOL-dMendedMail-14 TOOL-dMendedMail-15 |

<!-- /gen:spec-records -->

## 1. Goal

`derive_message_id` hashes eight fields, and its comment promises a ninth once acts exist. The
runtime kit now mints acts and hands each act's process its id as `GOV_ACT`, so two acts that post the
same words still share one message id, and the second post is refused as a retry of the first. This
unit makes the function read `GOV_ACT`, check it, and append it as the ninth field. A post made
outside any act keeps the id it has today.

## 2. Scope (IN)

- **S1** — The ninth field. `derive_message_id` in `tools/unattended/unattended.sh` reads `GOV_ACT`
  from its environment. A valid act id is passed to `derive_gov_id` as one more field after the
  content key, so the order is build, item, pass, kind, subject, answers, to, content key, act.
  The function's eight positional parameters do not change, and no caller is edited.
  Observed by AC2, AC5 and AC7.
- **S2** — No act. Where `GOV_ACT` is unset or empty, `derive_message_id` passes the same eight
  fields it passes today and no ninth, so the id is byte-identical to today's (§8 F1).
  Observed by AC1 and AC5.
- **S3** — The refusal. A non-empty `GOV_ACT` that is not `act-` and twelve lower-case hex digits,
  the grammar of `ACT_RE` in `tools/runtime/act.py`, prints one line on stderr,
  `mail — refused · GOV_ACT <value> is no act id, act- and twelve lower-case hex digits`, prints
  nothing on stdout and returns 2. The value is cut at 40 characters and quoted by `%q`. Both
  callers already refuse on a non-zero return, so nothing is posted or built.
  Observed by AC3, AC4 and AC5.
- **S4** — The texts that state the id. The comment directly above `derive_message_id`, the `--mail`
  entry of `tools/unattended/VERBS.template.md` with its installed copy
  `memory/guides/UNATTENDED-VERBS.md`, and the mail paragraph of `help/loop.md` state the ninth field,
  the no-act rule, the refusal, and that a retry is refused only within one act or outside every act.
  Observed by AC6.

## 3. Non-goals (OUT)

- Any edit inside `write_mail_post`, its header comment or `build_landing_notice`. The first is
  TOOL-dMendedMail-9's, and neither needs a change here (§4, the seam with unit 9).
- A ninth positional parameter. The act is a fact of the process, not of the message a caller builds.
- An `act` key in the mail record, and any change to `from-session`, `read_mailbox` or its columns.
- A check that the act named is live or has a pending record. Only the shape is checked.
- Any change to the act grammar, to `derive_act_id`, or to who receives `GOV_ACT`.
- Any rewrite of a message already posted.

### Edges

- **consumes-from** external — `GOV_ACT`, which `build_act_launch` in `tools/runtime/act.py` puts in an act's
  environment; without it every post takes the no-act path

## 4. Design

### Evidence

Read at `e63f57de`, where the files cited below are unchanged from the base.

- `tools/unattended/unattended.sh#derive_message_id` passes eight fields to `derive_gov_id`, each
  absent one as `none` (`tools/unattended/unattended.sh@7de7ef2f72af:3505`). It reads no environment.
- `tools/unattended/unattended.sh#derive_gov_id` writes each field followed by one NUL into
  `git hash-object --stdin` and cuts 12 hex digits. An added field therefore changes the id, and an
  absent field differs from an empty one and from `none`.
- `tools/runtime/act.py#derive_act_id` prints `act-` and 12 hex digits of a digest over the node, the
  instance key and the launch time, so each launch of one item is a new act. `ACT_RE` in that file is
  the grammar (`tools/runtime/act.py@ed82812451d3:80`).
- `tools/runtime/act.py#build_act_launch` returns the environment with `GOV_ACT` set. It is the one
  place that exports it to a launched act.
- `tools/runtime/session_binding.py#run_bind` reads the same variable, treats empty as no act, and
  refuses any other value outside the grammar. S2 and S3 take that rule.
- A scratch run on node d on 2026-12-23 sourced the driver and set `GOV_ACT` to a valid id, then to a
  malformed one. Both derived the no-act id, so the base ignores the variable. The same script over a
  prototype of the function below printed what AC1 to AC5 owe.

### Mechanism

```bash
derive_message_id() { # build · item · pass · kind · subject · answers · to · content-key -> the first 12 hex digits; rc 1 when git cannot hash, 2 when GOV_ACT is no act id
  local LC_ALL=C act="${GOV_ACT:-}"
  if [ -n "$act" ] && ! [[ $act =~ ^act-[0-9a-f]{12}$ ]]; then
    printf 'mail — refused · GOV_ACT %q is no act id, act- and twelve lower-case hex digits\n' "${act:0:40}" >&2
    return 2
  fi
  derive_gov_id "${1:-none}" "${2:-none}" "${3:-none}" "${4:-none}" "${5:-none}" "${6:-none}" "${7:-none}" "${8:-none}" ${act:+"$act"}
}
```

`LC_ALL=C` keeps `[0-9a-f]` the ASCII range under any collation, as
`tools/unattended/unattended.sh#check_cadence_segment` does. The refusal goes to stderr because both
callers capture stdout as the id. Each caller then prints its own line and stops:
`write_mail_post` prints `mail — not written · the message id did not derive` and exits 2, and
`build_landing_notice` prints `notice — not built · the message id did not derive` and exits 2, on
which the lander pushes nothing.

The comment above the function keeps its text up to "one recipient's two keys", and its last
sentence, the promise of KICK-dKeptSession-51, is replaced by this:

```
# THE ACT (TOOL-dMendedMail-10) is the ninth field, after the recipient and the content key, read from
# GOV_ACT, which the runtime kit's act.py exports to an act's process. Outside an act, GOV_ACT unset or
# empty, no ninth field is hashed, so such a post keeps its eight-field id. A GOV_ACT outside act.py's
# ACT_RE is refused on stderr, rc 2. So a retry is refused within one act, or outside every act; another
# act saying the same is a new message. WHAT THIS DOES NOT CHECK: that the act named is live.
```

The act id's shape is typed here as it is in `tools/runtime/bindings.sh#derive_act_identity`, because
a copy-installed kit imports no sibling. AC4 compares the function's verdict with a live `ACT_RE`.

### The population

Every caller of `derive_message_id` and every reader that derives, compares or carries a message id.
The search was `git grep` over `tools`, `skills`, `.claude`, `help` and `memory/guides` for
`derive_message_id`, `derive_gov_id`, `gov-mail`, `gov/mail`, `--mail` and `mail — duplicate`, then a
second search for a hash taken over git's blob header, to find a copy in another language. No reader
outside the driver derives a message id, and none parses the count of its fields.

In the last two columns, (a) omits the field outside an act and (b) hashes an explicit empty one.

| Member | What it does with the id | Under (a) | Under (b) |
|---|---|---|---|
| `unattended.sh#write_mail_post` | derives it, for every post, ack and answer | no-act ids unchanged | every id moves |
| `unattended.sh#build_landing_notice` | derives it, and must equal the post `write_landed_notices` makes | equal, and unchanged with no act | equal, but its id moves |
| `unattended.sh#check_mail_duplicate` | compares it with every cached header | a retry of a message posted before the upgrade is refused | that retry lands twice |
| `unattended.sh#run_quiesce_verb` | takes its question's id back from the duplicate line | finds a question asked before the upgrade | asks again, and its ceiling starts over |
| `unattended.sh#write_landed_notices` | relies on the duplicate refusal when run again | unchanged | one more notice per dependent |
| `owner_items.py#raise_owner_item` | reads the duplicate line as `already open` | unchanged | an open item is raised twice |
| `owner_items.py#notify_dependents` | accepts posted or duplicate | unchanged | one more notice per dependent |
| `intake.py#read_filed_message` | skips a message whose id is already filed | unchanged | a re-post is filed twice |
| `unattended.sh#write_mail_ack`, `#write_mail_answer` | match a row's id and its `answers`, before deriving | unchanged | unchanged |
| `unattended.sh#derive_mail_rows`, `#read_mailbox`, `#read_mail_order` | hold it to 12 lower-case hex, join on it, copy it into `after` | unchanged | unchanged |
| `unattended.sh#derive_mail_answer_outcome`, `#check_lease_witness`, `#print_mail_notice`, `#run_mail_ring` | look up or print a stored id | unchanged | unchanged |
| `unattended.sh#check_interface_notice` | keys on the content key, prints the id | unchanged | unchanged |
| `loop_transition.py` | posts notices, reads rows, acks by id, copies ids into `mailbox-message` records | unchanged | unchanged |
| `position.py`, `claim.py` | print a row's id | unchanged | unchanged |
| `gov_record.py`, the door | compares stored ids with copied ones on a prune | unchanged | unchanged |
| `session_node.py`, `mail-notice.js`, `mirror.py`, `wait_graph.py`, `handoff.py`, `manifest-check.sh` | carry, match or print a stored id | unchanged | unchanged |
| `render_fixture_mail` in `loop_transition.py`, and the plants of `position.py` and `claim.py` | plant literal 12-hex ids | unchanged | unchanged |
| `card-store.fixture.sh`, `mirror.py` and `selftest.py` fixtures | plant literal 12-hex ids | unchanged | unchanged |
| `door_fixture.py`, `owner_fixture.py` | post through the driver, read the id it prints | unchanged | unchanged |
| the mail arms of `unattended.test.sh` | re-derive by calling the function, never by a typed id | hold | hold |

The first eight rows are the ones the choice moves. The rest compare a stored id with a stored id.

### A retry from another act

An act id is new at every launch, so a relaunched act that posts the same words again derives a new
id, and `check_mail_duplicate` lets it land. That is what the ninth field means, and it narrows the
guarantee KICK-dKeptSession-22 gave, which was that a retry from any session is refused (§8 F2).

- An ack and an answer keep their protection. `write_mail_ack` skips an id an ack already answers,
  and `write_mail_answer` stops on a question already `answered`. Neither reads the new id.
- The supervisor's own processes carry no `GOV_ACT`: `build_act_launch` returns it in the act's
  environment alone, and `tools/runtime/supervise.py#run_command_item` runs a command item in the
  supervisor's. The posts they make keep their eight-field ids and their refusal.
- An act hosted inside a session, and a session `resume-tick.sh` resumes, has no `GOV_ACT` in its
  environment either, so its posts are no-act posts.
- What is left is a plain `--mail post` a role act's own session makes twice across a relaunch. Its
  recipient reads two rows.

### The seam with unit 9

TOOL-dMendedMail-9 edits `write_mail_post` and its sender. This unit's edit to the driver lies
between the lines opening `# A MESSAGE'S ID` and `# A RETRIED POST`. No sender is a field of the id,
so neither unit reads the other's change, and the two can land in either order. The comment of
`write_mail_post` keeps saying the id is derived "over the eight fields", which stays true of what
that function passes.

### Migration

None is run. Messages already posted keep their ids and stay readable, since every reader takes the
id from the record. One window exists: a message an act posted before the upgrade and retries after
it gets a new id and lands twice. Reverting the function restores the eight-field id, and messages
posted under an act stay readable.

### Inventory

No function, file, key or verb is minted. `derive_message_id` gains the return code 2.

### Files touched (estimate)

- `tools/unattended/unattended.sh`: the function and the comment above it
- `tools/unattended/unattended.test.sh`: the arm §7 declares
- `tools/unattended/VERBS.template.md`: the act sentence of the `--mail` entry
- `memory/guides/UNATTENDED-VERBS.md`: its installed copy, the same bytes
- `help/loop.md`: the id clause of the mail paragraph
- `memory/map/generated/symbols.json`: written by its generator, one row, for the `derive_message_id`
  the new arm plants in `tools/unattended/unattended.test.sh`

### Alternatives rejected

- **A ninth positional parameter the callers fill.** It edits `write_mail_post`, which unit 9 is
  editing, and a caller that forgets it derives the no-act id in silence.
- **Ignoring a malformed `GOV_ACT`.** The post would then carry the no-act id and could be refused as
  a duplicate of another sender's message, with nothing said.
- **Calling the runtime kit to check the grammar.** It adds a process to every id, and a repository
  without that kit could not post.

## 5. Production-readiness checklist

- security — `GOV_ACT` is untrusted text from the environment. It is held to a closed shape before it
  is hashed, and printed cut and quoted. It grants nothing: the record door still judges the writer
  by its session binding.
- perf / scale — one shell match per id and no new process.
- error / empty / loading states — empty reads as no act. Malformed refuses with exit 2, nothing
  posted. In `write_mail_post` the refusal comes after its one fetch, so it costs that read.
- observability — the refusal names the variable and the value, and each caller adds its own line.
- risks — a relaunched act can post one message twice (§8 F2). A process that inherits an act's
  environment posts under that act.
- testing — the probe of §6, and the arm §7 declares. The unattended suites are not run in this
  build, by the owner's standing rule.
- migration — none; §4 states the one upgrade window.
- user docs — the mail paragraph of `help/loop.md` and the verbs guide, S4.

## 6. Acceptance criteria

The first five criteria read one probe, saved to a scratch file as `act-probe.sh` and run by `bash`
from the repository's top. It sources the driver, which runs no verb when sourced. For the posts it replaces
the network and lease functions with stubs, so no ref is written.

```bash
set +u; . tools/unattended/unattended.sh >/dev/null 2>&1
unset GOV_ACT; RUN_CLAIMS=on CLAUDE_CODE_SESSION_ID=s1
f=(fx none 1 question I16 none build:fz none) A=act-0123456789ab B=act-0123456789ac
echo "none $(derive_message_id "${f[@]}") empty $(GOV_ACT= derive_message_id "${f[@]}") eight $(derive_gov_id "${f[@]}")"
echo "act $(GOV_ACT=$A derive_message_id "${f[@]}") again $(GOV_ACT=$A CLAUDE_CODE_SESSION_ID=s2 derive_message_id "${f[@]}") nine $(derive_gov_id "${f[@]}" $A) other $(GOV_ACT=$B derive_message_id "${f[@]}")"
for v in $A act-0123456789AB act-0123456789a act-0123456789abc none act- "x$A" "$A"$'\n' " $A"; do
  out=$(GOV_ACT=$v derive_message_id "${f[@]}" 2>/dev/null); rc=$?
  printf '%q rc %s out [%s] lines %s py %s\n' "$v" "$rc" "$out" "$(GOV_ACT=$v derive_message_id "${f[@]}" 2>&1 >/dev/null | grep -c '^mail — refused · GOV_ACT ')" \
    "$(V=$v python -c 'import os, sys; sys.path.insert(0, "tools/runtime"); import act; print(0 if act.ACT_RE.fullmatch(os.environ["V"]) else 2)')"
done
resolve_fleet_tag() { echo d; }; read_lease_policy() { LP_VALUE=72; echo 72; }; resolve_claim_remote() { CR_URL=none; }
observe_remote() { :; }; add_feed_sightings() { :; }; run_mail_ring() { :; }; check_mail_duplicate() { :; }
read_mail_order() { MO_TIP=""; MO_SEQ=1; MO_AFTER=none; }; run_loop_verb() { _bd_rc=0; _bd_out=mendedMail; }
write_mail_ref() { echo "wrote ${3%%$'\n'*}"; }; build_mail_chain() { echo "chain ${2%%$'\n'*}"; }
sha=$(printf '%040d' 1); b=$(mktemp); echo "$sha" >"$b"
for v in "" $A act-0123456789AB; do
  export GOV_ACT=$v
  out=$(write_mail_post swiftFox build:mendedMail landed "landing swiftFox" none 00000000 none "$b" 2>/dev/null); echo "post [$v] rc $? ${out//$'\n'/ | }"
  out=$(build_landing_notice swiftFox "$sha" 2>/dev/null); echo "landing [$v] rc $? ${out//$'\n'/ | }"
done; rm -f "$b"
```

The last criterion reads a second scratch file, `seam-check.sh`, run the same way before the unit's
commit. It compares the driver with its committed copy, both without the one region this unit edits.

```bash
d=tools/unattended/unattended.sh; cut="/^# A MESSAGE'S ID/,/^# A RETRIED POST/d"
diff <(git show "HEAD:$d" | sed "$cut") <(sed "$cut" "$d") && echo "seam held"
```

- **AC1** — When `bash act-probe.sh` runs, its `none` line prints `408379eedd8f` three times: with
  `GOV_ACT` unset, with it empty, and from `derive_gov_id` over the eight fields.
  Red when: a no-act post hashes a ninth field, an empty one or `none`, so its id moves.
  figure: the id is PINNED, printed by the base driver on node d on 2026-12-23 in this SHA-1 repository.
- **AC2** — When `bash act-probe.sh` runs, its `act` line prints one id for `act`, `again` and `nine`,
  that id is not `408379eedd8f`, and `other` prints a third id. So the act changes the id, a second
  derivation under another session repeats it, it equals `derive_gov_id` with the act as the ninth
  field, and another act derives another id.
  Red when: `GOV_ACT` is ignored, as at base, where `act` prints `408379eedd8f`, or the act is hashed
  at any position but the ninth, so `act` and `nine` differ.
- **AC3** — When `bash act-probe.sh` runs, each of the eight malformed values prints `rc 2 out []` and
  `lines 1`: exit 2, nothing on stdout and one `mail — refused · GOV_ACT` line on stderr.
  Red when: a malformed `GOV_ACT` is ignored, as at base, where each prints `rc 0` and an id.
  figure: eight is DERIVED from the loop's list, its first value being the valid one.
- **AC4** — When `bash act-probe.sh` runs, the `rc` and `py` cells of each value's row are equal, `py`
  being the verdict of a live `ACT_RE` imported from `tools/runtime/act.py`.
  Red when: either grammar moves alone, or the shell match admits the trailing newline or the
  upper-case hex that `ACT_RE` refuses.
- **AC5** — When `bash act-probe.sh` runs, the `post` and `landing` lines name one id with no act, and
  one other id under the valid act. Under `act-0123456789AB` both print `rc 2`, one
  `mail — not written · the message id did not derive` and one
  `notice — not built · the message id did not derive`, with no `wrote` and no `chain`.
  Red when: either caller posts or builds under a malformed act, as at base, or the landing's id and
  the post's id differ, so a dependent hears of one landing twice.
- **AC6** — When `grep -c "once dWellOiledMachine's" tools/unattended/unattended.sh` runs it prints `0`,
  and `tr -s ' \n' ' ' <tools/unattended/VERBS.template.md | grep -c "once dWellOiledMachine's Runtime mints one"`
  prints `0`. `grep -c 'GOV_ACT' tools/unattended/VERBS.template.md` and
  `grep -c 'GOV_ACT' help/loop.md` each print at least `1`, and
  `cmp tools/unattended/VERBS.template.md memory/guides/UNATTENDED-VERBS.md` exits 0.
  Red when: a text still promises the act for later, says nothing of it, or the installed guide drifts.
- **AC7** — When `bash seam-check.sh` runs before this unit's commit, it prints `seam held` alone.
  Red when: the unit edits `write_mail_post`, its comment or any other line of the driver.

## 7. Gates

`unattended kit gate` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `unattended skill wiring` · `scratch-guard self-test` · `tier2-review self-test` · `recall floor` · `recall floor arms` · `docs` · `lexicon naming predicates` · `memory hygiene`

New arm: tools/unattended/unattended.test.sh · covers AC1 AC2 AC3 · one block beside the KICK-dKeptSession-22 block of region 8, sourcing the driver as that block does, with the base function planted as its failing case · the effective `FLOOR_ASSERTIONS` and `FLOOR_SHARD_8` rise by the arm's counted assertions

The suite holding that arm is OWED: it runs only on the owner's typed `slow suites:` line. The arm
does not check the grammar against `ACT_RE`, so a grammar that moves in the runtime kit alone is seen
by AC4 at this unit's build and by nothing after it.

## 8. Open questions

- **F1 — What does a post made outside any act hash as its ninth field?** The population of §4 shows
  eight members whose behaviour the choice moves.
  - (a) Nothing: the field is omitted and the post keeps its eight-field id. A retry of a message
    posted before the upgrade is still refused, and two nodes on two driver versions derive one id.
    The cost is one exception to the rule that an absent field is written `none`.
  - (b) An explicit empty ninth field. The field count is uniform, but every no-act id moves at the
    upgrade, so a pending quiesce question, an open owner item and a landing notice can each be posted
    twice, and nodes on different versions disagree until all are upgraded.
  - (c) The word `none`, as the other absent fields are written. It costs what (b) costs.

  Recommendation: (a). The fields are NUL-terminated, so an eight-field input and a nine-field one are
  never the same bytes, and uniform arity buys no safety.
  RESOLVED (agent, 2026-12-23, delegated): (a), under `handoff.py owner-question --kind fork`, which
  printed `resolve`.
  options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
- **F2 — Is a retry from another act refused?** An act id is new at each launch, so with the act in the
  id it no longer equals the first post's.
  - (a) No. Another act saying the same is another message, as the ask and the brief state it. A role
    act relaunched after a crash can post one message twice, and the reader sees both.
  - (b) Yes, by a second check that compares the eight-field ids of cached messages from other acts.
    It restores the old refusal, and it refuses again the two acts the ninth field exists to tell apart.

  Recommendation: (a). The brief's acceptance asks for an id that differs by act, and acks, answers and
  the supervisor's own posts keep their protection (§4, a retry from another act).
  RESOLVED (agent, 2026-12-23, delegated): (a), by the same `owner-question` answer.
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-23 · §4 · folds `2026-12-23-build-TOOL-dMendedMail-10-deviation-4`, Files touched
  naming the regenerated `symbols.json` with the one row of the arm's planted function.

## 10. Reuse audit

The seam is `derive_message_id` over `derive_gov_id` in `tools/unattended/unattended.sh`. The scout's
record `memory/builds/dKeptSession/build/2026-10-26-build-KICK-dKeptSession-1-reuse-scout-b.md` names
that derivation for KICK-dKeptSession-22, its fields ending "and later the act". This unit extends it
and adds no function. No scout record of dMendedMail names this unit. The refusal follows
`check_mail_recipient` in the same file, one `mail — refused` line on stderr and return 2, and the
empty-is-no-act rule follows `run_bind` in `tools/runtime/session_binding.py`.

Recall terms used: `python tools/memory-recall/query.py "act joins the mail message id as its ninth
field" --terms "derive_message_id derive_gov_id GOV_ACT act id ninth field content-key recipient
duplicate retried post mailbox"`
