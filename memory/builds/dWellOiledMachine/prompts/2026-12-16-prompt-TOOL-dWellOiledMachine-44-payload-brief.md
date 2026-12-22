**Serves:** journal TOOL-dWellOiledMachine-44
**Caused-by:** TOOL-dWellOiledMachine-44

# Brief: spec 44's mirror payload is the event's message or record bytes, after its builder found every governance commit's tree empty

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

TOOL-dWellOiledMachine-44's builder handed rev-8 back unbuilt at HEAD `1b93a1dea`, with no write and no commit. S1's
`put` carries "the path and base64 bytes of each file of the event's commit tree". But every governance commit is
built over an empty tree: `tools/unattended/unattended.sh#build_gov_commit` runs `git mktree </dev/null` and
writes the payload as the commit message. The mail reader parses that message (`unattended.sh#read_mailbox` reads
`%B`), and so does the card reader (`skills/session-kickoff/manifest-check.sh#resolve_build_card` reads the
lines after the fifth). As written, the mirror would carry nothing a reader or the secret scan needs, and AC3, AC6
and the two record reads cannot pass.

The main loop resolved the fork by doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority.
It takes the most capable option that keeps git the store of record and keeps all four reads of §1, because the
owner's direction is not to narrow. Rev-9 states the design below.

1. **The payload.** A `put` carries an event's six feed fields and its payload, and the `files` field is dropped.
   For a `refs/gov/*` event the payload is `message`, the commit message as `git log -1 --format=%B <commit>`
   prints it. For a `kind=record` event the payload is `path` and `bytes`: the record's tracked path, read from the
   event's commit by its blob (`git ls-tree -r <commit>` under the memory root), and the blob's base64 bytes.
2. **Record events are carried, reversing rev-8's skip.** Rev-8 skipped `kind=record` events on the grounds that
   a record reaches the mirror through a `refs/gov/*` write. No `refs/gov/*` commit holds a file, so under the skip
   `record show` and `record find` would read a mirror that never holds a record. With the payload above, the
   relay sends every event the feed holds, `tools/lib/gov-feed.sh#add_record_events`'s included. §3's bullet,
   §4's Alternatives rejected and AC8 change to match. AC8 now observes that a landed record, relayed from A, is
   printed by B's `record show` marked `via mirror` before B fetches.
3. **Real time for both appends.** The guarded relay-start line sits at `add_feed_event`'s success exit and at
   `add_record_events`' success path. Both are in the `gov_feed_sh` block, in all seven carriers, so a landing's
   records reach the mirror without waiting for a tick.
4. **What the store holds and answers.** For `refs/gov/*` events the store holds every event, not only the
   newest per ref, because one session's mail ref is a chain with one commit per message
   (`unattended.sh#build_mail_chain`). `get <ref-prefix>` answers every held event under the prefix in `seq`
   order. For record events it holds the newest per path, and `scan <path-prefix>` answers the newest record event
   per path under the prefix. `dump` stays every held event in `seq` order. `check` compares the set of `(ref,
   commit)` pairs held with the feed's, and for record events the newest blob per path with the feed's.
5. **The scan.** The relay runs `tools/runtime/secret_scan.py#scan_payload` under `mirror` over the payload text:
   the message, or the record bytes decoded. `mirror.py` is in the runtime kit, the same kit as `secret_scan.py`,
   so it calls the function directly. A refused event is withheld as S4 already states.
6. **The readers.** The mail reader builds its rows from the held messages of the events whose commit B lacks,
   parsed the way `read_mailbox` parses `%B`. The card reader takes the newest held card event's message lines
   after the fifth, as `resolve_build_card` does. `record show` and `record find` read `scan memory/` answers,
   whose `path` and `bytes` are the record.
7. **The stand-in's argv.** S3's `run = ["python", "mirror_standin.py"]` is read by `mirror.py`, which swaps a
   leading `python` for `sys.executable` and resolves the file beside `points.toml`. A bare `python` can be the
   MS-Store stub (the charter's Toolchain fact).

### Items

1. Rewrite S1's `put`, `get`, `scan` and `dump` per goal points 1 and 4, dropping `files`.
2. Rewrite §3's record bullet, S4, S5 and S7 per goal points 2 to 5. Replace rev-8's rejected alternative with
   the two now rejected: carrying the commit tree (empty for every governance commit, citing `build_gov_commit`),
   and skipping record events (two readers with nothing to read).
3. Rewrite S6's four readers per goal point 6, citing `read_mailbox`, `resolve_build_card`, `read_section` and
   `run_find` by `path#symbol`.
4. Rewrite S3 per goal point 7.
5. Rewrite AC8 per goal point 2. Check AC2, AC3, AC5 and AC6 against the new payload and keep each observable
   with the fixture. In AC2, ten mail events on one session's ref give ten held events, so `check` names the five
   dropped `(ref, commit)` pairs.
6. Update §4's flow diagram, Inventory and Files touched to match. `tools/memory-tree/record_find.py` stays in
   Files touched, and so do the seven carriers.
7. Bump to rev-9, dated 2026-12-16. Keep the status as it is, and record the revision in §9 with a citation of
   this brief.

### Acceptance

The following checks pass over spec 44:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-44.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "commit tree\|\`files\`" <that path>` prints only the rejected alternative and the §9 line.
- `grep -n "build_gov_commit\|read_mailbox\|resolve_build_card" <that path>` prints the alternative, S6's readers and the rev-9 line.
- `grep -n "kind=record" <that path>` prints no line that says the relay skips a record event, outside §9.

### Gates

The spec-token checker and hygiene check 12, over spec 44. No code is written, and no suite runs.

### Non-goals

- No code, and no change to `build_gov_commit`, the feed block's existing lines or the carrier parity gate.
- No edit to any other spec.
- S2, S8 and S9 stand as written.
- §8 gains no open question; the fork is resolved, and its resolution is recorded in §9.

### Limitations

The record path is read from the event's commit by its blob. A blob held at two paths in one commit maps to both,
and the spec states that the payload carries each.

### Reuse

The readers reuse the parsers their local reads already use: `read_mailbox`'s `%B` layout and
`resolve_build_card`'s line offset. The scan reuses `scan_payload`.
