**Serves:** journal TOOL-dWellOiledMachine-98
**Caused-by:** TOOL-dWellOiledMachine-62

# Brief: wave 5a of the amendment tree's spec passes — the ordering predicate attributes by content, loads its launcher, and every ordering criterion is settled against the history this run made

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Waves 1 to 4 applied the amendment tree's edits top-down (fe079c7c5, 26dbb147a, b1b9c4771, f6bf65a02, and the
wave 4b and 4c commit). The main loop then read `check_amended_before_built`, whose one home is spec 98's §4, against
that history, and found three faults the specs must settle before any of units 94 and 96 to 126 builds.

First, attribution. The predicate finds the amendment as the first commit touching the target spec whose attribution
tokens hold the amending unit's id, through `read_attribution_tokens`. Every amendment commit this run made carries
`Pass: none`, and `tools/unattended/lib-unattended.sh#read_attribution_tokens` says a `Pass:` trailer replaces the
subject and `Pass: none` names no unit (`python tools/unattended/commit_trailers.py tokens -1 f6bf65a02` prints
`PASSTRAILER` and nothing else). So no amendment commit in this history is attributed to its amending unit. The same
history does record each amendment in the target's own §9: every target spec's revision log names each amending unit
by its full id (the main loop counted at least one whole-token hit for every live pair below).

Second, the launcher. `read_attribution_tokens` refuses with status 2 when no `resolve_python` function is defined,
and the predicate sources only `lib-unattended.sh`, which defines none; its callers inline the canonical copy from
`tools/lib/resolve-python.sh`. Both wave 4 writers saw every call log "found no python launcher", in the repository
and in the fixtures' scratch repositories.

Third, the built units. The main loop listed every `check_amended_before_built <amended> <amending> <built>` call in
specs 96 to 126 with its target's status. Units 90, 91 and 93 are CLOSED, built before any amendment of this tree
landed; unit 92 is WONTDO (retired as moot, RUN.md); units 94 and 96 are not built. So:
- the calls whose built unit is 94 (amended 97, amending 105, 106, 107 and 108) are live and can hold;
- the calls whose built unit is 90 or 93 (for example `115 116 90` to `115 120 90`, `121 122 90` to `121 125 90`,
  `103 113 93`, `96 102 93` to `96 108 93`, `93 96 93`, `91 97 91`) are red by this history: the amendment landed
  after that unit's build commit, and no edit can make them green;
- the calls whose built unit is 92 (`106 114 92`, `108 109 92` to `108 112 92`) can never hold, because 92 is never
  built.

### Items

1. Spec 98's §4 predicate: find the amendment by content. The amendment commit for an (amended, amending) pair is the
   first commit, in `--reverse` order over `floor..HEAD` touching the amended spec, at which the amended spec's §9
   names the amending unit's full id as a whole token. Keep `build_commit` for the built side, keep the call
   signature, and keep the predicate the only copy (every loader still `sed`-extracts it from spec 98).
2. The same predicate defines a python launcher before it calls the kit: source the canonical
   `tools/lib/resolve-python.sh`, resolved from the kit library's own path rather than the caller's working
   directory, so the fixtures' scratch repositories find it too. Check the result by running a loader.
3. Spec 98's own ACs, and the fixtures in specs 104 and 107 that build scratch histories, follow items 1 and 2: a
   scratch amendment commit writes a §9 line naming its amending unit's full id, and each fixture states the
   counts it now prints. Specs 96 and 97 copy those fixtures; wave 5b re-copies them, so do not edit 96 or 97.
4. Every ordering criterion in specs 98 to 126 whose built unit is 90, 91, 92 or 93: settle it by M3, one decision
   per criterion, written where the spec format puts resolved forks. For a CLOSED built unit, read what the
   amendment corrects. If built code is affected, say which file and line, and carry the correction in the amending
   unit's own spec as a supersession with its Files touched; if only spec text is affected, rewrite the criterion as
   the observation that the amended text now holds, and say the ordering was missed and why. For built unit 92,
   retire the criterion as moot, naming the retirement in RUN.md. Never leave a criterion that can only read red.
5. Prose that still says a predicate "loads from spec 95", or places anything "in spec 95's §6", in specs 109 to
   126: point it at spec 98, where the text already lives.
6. Give each spec you edit one rev bump, with one §9 line naming wave 5a and the fault it settles. Leave every
   status word as it is.

### Acceptance

- A loader, run from the repository root against spec 98, defines `check_amended_before_built`, and
  `check_amended_before_built 97 105 94` prints no "found no python launcher" line.
- `grep -c "^check_amended_before_built() {"` prints 1 over spec 98.
- Each fixture in specs 98, 104 and 107, run as its spec states, prints the counts its spec names.
- No ordering criterion in specs 98 to 126 names 90, 91, 92 or 93 as its built unit, unless its spec records the
  M3 decision that keeps it, with the reason it can hold.
- `grep -c "loads from spec 95\|spec 95's §6"` prints 0 over every spec in 109 to 126.
- `python tools/check-spec-tokens.py --spec <path>` exits 0 on every spec you edited.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>` exits 0 on every spec you edited.

### Gates

The spec-token checker and hygiene check 12 over every spec you edited. No code is written, and no suite runs.

### Non-goals

- No edit to a CLOSED spec (P19), nor to specs 94, 96 and 97: wave 5b owns those.
- No change to the predicate's call signature, and no second copy of its text.
- No edit to `tools/`: the predicate lives in spec text, and the kit's attribution rule stays as it is.

### Limitations

Write only specs 98 to 126. Do not commit: the main loop commits the wave with its records, and adds any RUN.md
entry a retirement names.

### Reuse

`tools/lib/resolve-python.sh` is the launcher every kit caller inlines; spec 98's §4 is the predicate's one home.
