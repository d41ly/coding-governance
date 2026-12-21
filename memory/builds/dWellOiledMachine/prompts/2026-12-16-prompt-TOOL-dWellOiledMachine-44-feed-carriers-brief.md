**Serves:** journal TOOL-dWellOiledMachine-44
**Caused-by:** TOOL-dWellOiledMachine-44

# Brief: spec 44 aligned to the feed carriers and record events at HEAD, after its builder handed it back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

TOOL-dWellOiledMachine-44's builder handed rev-7 back unbuilt at HEAD `3554bad18`, with no write and no commit.
Three statements of the spec no longer hold. The main loop resolved each by
doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority, and the spec writer rewrites the
spec so that the next builder can build it as written.

1. **The `gov_feed_sh` carriers.** S5 adds one guarded line to `add_feed_event`'s success exit in the
   `gov_feed_sh` block and each of its inline copies, and the block's byte parity is gated by the carrier arm of
   `tools/lib/resolve-python.test.sh` (`read_feed_carriers`, a `git grep` for the block's opening marker). At HEAD
   the block lives in seven files: `tools/lib/gov-feed.sh`, `tools/unattended/lib-unattended.sh`,
   `tools/memory-tree/gov-claim.sh`, `tools/push-main.sh`, `tools/runtime/bindings.sh`,
   `tools/run-gates/post-merge.sh` and `skills/session-kickoff/manifest-check.sh`. Unit 83 moved the driver's copy
   out of `tools/unattended/unattended.sh` into `lib-unattended.sh`. §4 Files touched names all seven carriers for
   S5, and drops `unattended.sh` as a carrier. `unattended.sh` stays in Files touched only for the reads S6 makes
   there, if it still makes any at HEAD; read it to decide.
2. **Record events in the feed.** §3's third non-goal says record writes do not join the feed yet. Since then
   TOOL-dTotalRecall-24 landed `add_record_events` in the same block, and `tools/push-main.sh` calls it at every
   landing. It appends one `kind=record` line per record blob, under `refs/heads/<default>`, many per commit, and
   it writes through `write_feed_lines`, not `add_feed_event`'s success exit. The decision: **the relay skips every
   `kind=record` event.** S4's relay, S5's real-time line and S7's rebuild read only the events the feed carried
   before TOOL-dTotalRecall-24, so a record still reaches the mirror only through a `refs/gov/*` write, as §3
   already states. The alternative, carrying record events, needs a per-blob store key and a put that is not a
   commit tree; that is a separate mechanism (M2), and the spec says so under §4's Alternatives rejected. §3's
   bullet is rewritten to state the skip and cite `add_record_events`. One acceptance criterion observes the skip:
   a fixture feed holding a `kind=record` line beside a `refs/gov/*` event relays the latter and puts nothing for
   the former.
3. **AC3's card lookup.** At HEAD the lookup verb is `manifest-check.sh --card --lookup --build <slug> --session
   <sid>`; `--session` is required. AC3 and S6's fourth reader name the fixture session the lookup re-keys into.

### Items

1. Rewrite S5 and §4 Files touched to name the seven carriers above. Read `read_feed_carriers` and the block's
   marker at HEAD, and cite them as `path#symbol`. Drop `unattended.sh` as a carrier.
2. Rewrite §3's third non-goal, and S4, S5 and S7 where they read the feed, so that the relay skips `kind=record`
   events, citing `add_record_events` by `path#symbol`. Add the rejected alternative to §4. Add one acceptance
   criterion that observes the skip with a fixture of the mirror's own code.
3. Rewrite AC3 and S6's fourth reader to pass `--session` with a named fixture session.
4. Fold the stale citations the builder listed: `memory.mirror` is now at `tools/policy/catalogue.toml` line 1620,
   to be cited by its key, not a line; record show's unknown-key exit is `record_find.read_section`'s `FindError`,
   printed by `gov_record.py#run_read_verb`. Read each cited file at HEAD, and move every line cite to `path#symbol`
   or a blob-pinned line.
5. Bump to rev-8, dated 2026-12-16. Keep the status as it is, and record the revision in §9 with a citation of
   this brief.

### Acceptance

The following checks pass over spec 44:
- `python tools/check-spec-tokens.py --spec memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-44.md` exits 0.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <that path>` exits 0.
- `grep -n "lib-unattended.sh\|gov-claim.sh\|bindings.sh" <that path>` prints S5's carriers and their Files touched rows.
- `grep -n "kind=record\|add_record_events" <that path>` prints §3's rewritten bullet, the relay's skip and the new criterion.
- `grep -n "\-\-lookup" <that path>` prints only lines that also carry `--session`.

### Gates

The spec-token checker and hygiene check 12, over spec 44. No code is written, and no suite runs.

### Non-goals

- No code, and no change to the feed block, `add_record_events` or the carrier parity gate.
- No edit to any other spec.
- S1 to S3, S6's other readers and S8 stand as written, apart from the folded citations.
- §8 gains no open question; the fork above is resolved, and its resolution is recorded in §9.

### Limitations

Write only spec 44, at `memory/builds/dWellOiledMachine/spec/2026-10-26-spec-TOOL-dWellOiledMachine-44.md`.

### Reuse

Spec 91's rev-5 is the shape to follow: forks the main loop resolved under M3, the affected items rewritten in
place, and the revision recorded in §9 citing its brief.
