<!-- gov:kit memory-tree@2.218 -->
[memory/TEMPLATE-SPEC.md · Level 3 · The spec format, read before writing a spec or adding a write path; yields to levels 0 to 2]
# TEMPLATE-SPEC — the canonical spec / design-pass format (memory-tree kit)

Every spec file under `<MEMORY_ROOT>/builds/*/spec/` (at any depth — sub-spec folders are scanned
too) whose filename date is on or after this repo's `SPEC_FORMAT_CUTOFF` (`.memory-tree.conf`)
follows this shape. Machine-enforced by check 12 of `check-memory-hygiene.sh`: the status header
must parse; a Tier-2 spec must carry exactly the ten canonical `##` sections in order (§10 is
date-gated by `SPEC10_CUTOFF` — specs dated before it keep the NINE-section canon), with no
empty section bodies, its header `rev-N` logged in §9, and a resolved §8 before a terminal status;
a Tier-1 spec dated on or after `SPEC_TIER1_CUTOFF` must carry the eight micro-spec sections, found
by heading text, in canonical order and none empty; both tiers must be free of skeleton placeholders. Specs dated before the cutoff are grandfathered
by filename date — never retrofit them.

## SPEC10_CUTOFF — how §10 is phased in

`§10 Reuse audit` is required only for specs whose FILENAME date is on or after `SPEC10_CUTOFF`,
DECLARED in `.memory-tree.conf` beside its sibling cutoffs and shipped at `2026-08-04`. Specs
dated before it keep the nine-section canon, so adopting the reuse audit never retroactively reds
landed work. Raising it grandfathers more; lowering it is how you ratchet an existing corpus
forward. It is a merge-bar knob: changing it changes what the gate demands, so change it in a commit
that says why.

Unlike its three siblings, a BLANK declaration does not turn anything off — it resolves FORWARD to
the shipped date. Those three each switch a rule on or off, while this one SELECTS between two
section canons and the check must pick one for every spec it grades; an empty string compares
earlier than every date, so blank-means-off would silently demand the ten-section canon of every
grandfathered spec in the tree.

There is no environment override. There was one until `TOOL-aDeclaredBound-2`, and it was the only
one of the four cutoffs to have it: the read sat AFTER the conf was sourced, so a conf declaration
already won and the env form bought nothing except a second channel that leaves no diff behind.

## SPEC_TAGS_CUTOFF — sections named by tag

A section's number means another section on another tier: Acceptance criteria is `## 6.` in a Tier-2 spec
and `## 5.` in a Tier-1 one. So a section has a TAG as well, and a heading is one of two forms:

```
## <n>. <Title>               # any number; no reader looks at its value
## [section.<seg>] <Title>    # the tag this title has, and no other
```

`python tools/memory-tree/design_lib.py --section-table` prints each title with its tag, and
`--section <tag> <spec>` prints that section's body. A tag that names another title's section, a tag the
table lacks, a tag beside a number, an indented line and a line inside a fence are no section heading, so
a mistyped tag reads as a missing section. The first heading of a tag binds.

Every reader takes both forms, always. What the cutoff moves is the form a NEW spec must use: from
`SPEC_TAGS_CUTOFF` in `.memory-tree.conf`, by FILENAME date, check 12 wants every canonical heading tagged,
on both tiers and in the same order, and `gen_build_index.py --new-spec` writes them so. Before that date,
or with the key BLANK, a spec keeps the numbered headings of the skeletons below. A spec that mixes the
two forms is red on either side of the date. A spec that has landed is never retagged.

## STREAMS_CUTOFF — the discipline is a header field, not a directory

The tree is flat: a build folder is `<MEMORY_ROOT>/builds/<slug>/` and carries no discipline segment.
Which discipline(s) a spec served is declared in its status header as `· streams <value>[+<value>]`,
over the CLOSED enum `.memory-tree.conf` declares as `DISCIPLINES`. The segment is validated whenever
present, on either tier. It is REQUIRED for specs whose FILENAME date is on or after
`STREAMS_CUTOFF`, which is set strictly ahead of the corpus at adoption so no landed spec is
retroactively red — and which means every spec written from that date onward must carry it.

## The records region (GENERATED — do not hand-edit, do not move)

A `<!-- gen:spec-records -->` pair sits between the status header and `## 1. Goal`, listing every
record whose `**Serves:**` line names this spec's id, with its kind and the other ids it also serves.
`gen_build_index.py --write` creates and fills it; `--check` never demands one, so a spec that has
not been rendered yet is legal and nothing has to be back-filled.

It is ABOVE the first numbered section deliberately. Check 12 collects `## ` headings for its
section-equality compare and this pair is not one, and its empty-body walk has not started there — so
the region needs no eleventh section, no new canon and no dated cutoff, and every landed spec can
carry it. A spec no record names renders an explicit empty line rather than an absent region, because
an absent region cannot be told from a spec nobody has recorded against.

## The status header (required, within the first 5 unfenced lines)

```
**Status:** <TOKEN> · rev-<N> · <YYYY-MM-DD> · node <tag> · Tier-<1|2> · base <sha8>[ · streams <v>[+<v>]][ · <pointer tail>]
```

- `TOKEN` is the shared status vocabulary (HYGIENE.md check 8), with these meanings ON a spec:
  `OPEN` drafting · `SPECCED` complete, awaiting owner scope approval · `BLOCKED` waiting on an
  external prereq · `INPROGRESS` approved, build underway · `DEFERRED` approved but parked ·
  `CLOSED` built and landed · `WONTDO` abandoned or superseded — the tail MUST then carry the
  successor id or a reason pointer (machine-checked).
- Update the header **in place** on every state change; the date is the last-change date.
- `rev-<N>` bumps on ANY material content change (review fold-ins included) and every rev gets a
  §9 line — §9 is the rev high-water a resumed session reads; the header rev being absent from §9
  is machine-checked. A pure status flip moves the date, not the rev.
- `base` is the immutable default-branch sha (8+ hex chars) the design was grounded against. On a
  LIVE spec dated at or after `BASE_RESOLVE_CUTOFF` it is RESOLVED against this object database,
  not merely shape-checked — an eight-hex string that names nothing is a finding. A terminal spec
  is exempt, because a landed record is frozen and is not rewritten to clear a hit.
- `streams` names the discipline(s) this spec served, `+`-joined, each one a legal `DISCIPLINES`
  value. See the cutoff section above for when it becomes mandatory.
- The tail holds POINTERS and DECLARED VERBS only — a review workflow id, `ratified <date>`,
  `order <n>` — never prose.
- `closes <id>` and `advances <id>` are the two BACKLOG verbs, legal ONLY where
  `.memory-tree.conf` sets `BACKLOG_MODE` to `builds`. They join a spec to an ask in a
  `builds/<slug>/BACKLOG.md`: `closes` says this unit resolves that ask, `advances` says it moves it
  without finishing it. Under `shards` an ask carries its own status token and neither verb has
  anything to say, so writing one there is a refusal rather than a no-op.
- `order <n>` is the BUILD-ORDER verb: a positive integer, at most once, declaring this unit's step
  within its build. Units sharing a value are the parallel group; gaps are permitted, because a gap
  is how a retired unit leaves an order without renumbering the rest. It is PERMITTED, never
  required, so no landed spec goes retroactively red — and a malformed value is a REFUSAL rather
  than a silent misread: the generator anchors the verb on both sides and raises on anything that
  looks like it and does not conform. The build README's roster and its build-order region are both
  DERIVED from this field, which is why the order belongs on the spec and not in README prose.
- Fleet inventory (merged state only — unpushed specs on other nodes are invisible):
  `git grep -lE '^\*\*Status:\*\* (SPECCED|INPROGRESS)' -- '<MEMORY_ROOT>/builds/*/spec/'` lists
  every open spec; swap the token set to taste. One build's specs on a pushed, unmerged branch are read by
  `python tools/memory-tree/design_lib.py --agreement <slug> --ref <sha>`, which an unattended preflight runs.

## Writing rules (LLM-optimized AND human-readable — both, always)

- One idea per sentence. Complete sentences, normal punctuation and spacing; hard-wrap ~100 cols.
- Brevity comes from **omitting** what doesn't change the build, never from compressing the
  survivors — no `·`-chains in prose, no parenthetical inventories (parens hold ≤3 items).
- Tables for enumerable facts (inventories, field maps, option menus); prose for reasoning;
  fenced blocks for commands, code, and schemas.
- Name things by repo identifier — a file path, flag key, decision id — never "the helper above".
- Number scope and acceptance items (`S1`, `S2`… / `AC1`, `AC2`…) so reviews and build summaries
  can cite them stably — and JOIN them: each scope item names the criterion that observes it, or says
  `NOT OBSERVED` and why. See the §2 body below; machine-checked from `SCOPE_JOIN_CUTOFF`.
- No narration, no restating the heading as its first sentence, no marketing adjectives.
- A claim about existing code counts as verified when this unit's author read that code at writing
  time, or was handed it with its key. Cite it as `path#symbol` for a definition, as the blob-pinned
  line `<path>@<oid>:<n>`, or by that key, and mark the rest `UNVERIFIED`. A bare line number drifts
  as the file is edited, and none of those forms does.
- A measured number a spec pins says whether it is PINNED or DERIVED. The rule above verifies at
  WRITING time, so a number true when written goes stale in place and nothing re-checks it: a pinned
  one names when it was measured, a derived one names what re-derives it. This binds every section,
  §4's inventories and estimates included; §6's `figure:` sub-field is where an acceptance criterion
  answers it.
- A codebase-map dossier claims EXACT inventory keys, so a sentence saying a dossier claims a path,
  a glob or a code symbol books a grader that does not exist. `tools/check-spec-tokens.py`
  refuses three shapes as the object of such a sentence in every spec that is OPEN, SPECCED,
  INPROGRESS or BLOCKED, each for the reason the map's own contract gives. A DEFERRED spec is not
  graded by this join, though check 25 below grades it. A PATH carries `/` and a GLOB carries `*` or `?`, and the map rules path
  globs digest-only and never gated (`<MEMORY_ROOT>/map/README.md`, rendered by
  `tools/codebase-map/gen_map.py`). A CODE SYMBOL carries an underscore between two letters or
  digits in either case, or a parenthesis, and the symbol tier feeds
  `<MEMORY_ROOT>/map/generated/symbols.json` only and never the ratchet
  (`tools/codebase-map/map_extractors.py`). The space clause: a token
  carrying a space is never refused, because every live key carrying punctuation also carries one.
  The check grades SHAPE, and six things are invisible to it: an unbackticked dossier subject, an
  unbackticked claimed object, a claim inside a fenced block, a key-shaped object that is not a key,
  a claim in the wrong dossier, and a filler run longer than the closed arm admits. Name the key the
  dossier will claim, or describe the thing in prose. A refusal is waived by the token
  `claims <- <object>`, so a waiver on the bare string answers only the path join.
- A section that genuinely doesn't apply keeps its heading with the single line `N/A — <why>`.
  A tier profile's required headings never disappear, and empty bodies are machine-rejected: an
  absent or hollow section is indistinguishable from a forgotten one.
- Sub-structure nests as `###` under the ten sections; no additional `##` headings, and no
  annotations on a `##` line (`## 4. Design (rev-2 …)` fails the gate — rev notes live in §9).

## Tier profiles, sub-specs, and where recurring content lives

- **Tier-2** uses the full ten-section skeleton below (§10 date-gated by `SPEC10_CUTOFF`).
- **Tier-1** (micro-spec): a spec dated on or after `SPEC_TIER1_CUTOFF` carries eight `##`
  sections, found by heading TEXT, in canonical order, none empty: Goal, Scope (IN), Non-goals
  (OUT), Design, Acceptance criteria, Gates, Open questions, Revision log. Production-readiness
  checklist and Reuse audit are optional and sit at their canonical place when written; no other
  `##` title is legal, and numbering is free. Goal, Scope and Design say what and how, Acceptance
  criteria says when it is done, Non-goals says what is out of scope, and Acceptance criteria with
  Gates say how to verify it. A Tier-1 spec dated before the cutoff keeps the light profile: the
  status header and placeholder rules only. The skeleton is below.
- **Multi-spec builds:** each sub-spec is its own conforming file (dated recording name, any depth
  under `spec/`); the master overview and the owner decision menu live in the build-root
  `README.md` (hygiene check 5 bans free-named files inside `spec/`).
- **One slug, two families:** a build that served two disciplines is ONE folder. Where two families'
  recordings would collide on a filename, the optional `-<FAMILY>-` qualifier separates them:
  `<date>-spec-<FAMILY>-<slug>-<seq>.md`.
- **Recurring §4 sub-heads** — use these names, don't invent synonyms: `### Data model` ·
  `### Inventory` (name every identifier the unit will MINT, and where this repo declares naming
  cells, name each one beside the cell that grades it) · `### Migration` · `### Rollout` ·
  `### Files touched (estimate)` · `### Bug classes` · `### Alternatives rejected`. `### Bug classes` holds one
  bullet per class, `` - `<name>` — <why this unit can hit it> ``, `<name>` the `name` key of a `kind: class`
  record chosen from `memory/gotchas/INDEX.md`; the builder's work order carries exactly those, and a name
  with no such record refuses its render. A unit that names none leaves the sub-head out. `### Alternatives rejected` holds
  one bullet per candidate, `- <candidate> — lost to <test> · <evidence>`, the evidence a tracked path, with or without a
  `:<line>`, or a backticked command naming a tracked script; `design_lib.py --reuse` grades it from `SPEC10_PROBE_CUTOFF`, §10 below.
- **A watched path brings its manifest.** Where the project keeps a kickoff manifest, a unit that
  edits a path the manifest's `watch:` line names lists the manifest under
  `### Files touched (estimate)` as well, with its `last-audit` re-stamp named beside it. The
  manifest check's staged leg refuses a commit that stages a watched path unless that commit also
  moves the stamp, so a builder held to its declared paths cannot commit the unit without it.
- **Resolved forks:** mark each fork in §8 in place — from `FORK_ITEM_CUTOFF`, each F-item in its
  own span — naming the RESOLVER: `RESOLVED (owner,
  <date>): <pick>` for the owner's own decision, `RESOLVED (agent, <date>, delegated): <pick>` when a
  standing mandate delegated the resolver authority. Never sign as the owner for a decision the owner
  did not make; the two are indistinguishable afterwards otherwise. The mark is a SHAPE both §8
  readers grade (the skeleton's §8 says how),
  and add the `ratified <date>` pointer to the header tail. §8 must read `none` or be fully
  RESOLVED before the status may go CLOSED/WONTDO (machine-checked).

The Tier-1 skeleton — copy the fence's contents; `gen_build_index.py --new-spec <ID> --tier 1`
writes the same eight headings:

```markdown
# <FAMILY-slug-seq> — <title>

**Status:** OPEN · rev-1 · YYYY-MM-DD · node <tag> · Tier-1 · base <sha8> · streams <value>

## 1. Goal

What changes and why, in one or two sentences.

## 2. Scope (IN)

- **S1** — What this unit builds, verifiable at done. Observed by AC1.

## 3. Non-goals (OUT)

What an eager builder might include but must not.

## 4. Design

How it works, in a few sentences.

### Files touched (estimate)

`<path>`

## 5. Acceptance criteria

- **AC1** — When `<command>` runs, <the observable result>.
  Red when: <the break that turns it red>.

## 6. Gates

`<leg>`

## 7. Open questions

none

## 8. Revision log

- rev-1 · YYYY-MM-DD · initial draft.
```

## §3 Edges — what this unit takes, and what it leaves

Required on a Tier-2 spec whose FILENAME date is on or after `SPEC_EDGES_CUTOFF` (`.memory-tree.conf`;
blank turns it off). A `### Edges` sub-head inside `## 3. Non-goals (OUT)`, holding one bullet per
edge or the single word `none` — an absent declaration and a declared absence are different bytes.

```markdown
### Edges

- **consumes-from** `<unit-id>` — what this unit takes, and what breaks without it
- **hands-off** `<unit-id>` — what this unit leaves for that unit to do
- **consumes-from** external — the precondition this unit does not build
- **hands-off** external — the work this unit defers outside this build
- **overlaps** `<unit-id of another build>` — both write one path, and why that is sequenced or additive
- **overlaps** `<path>` — every live design declaring this path, acknowledged at once
```

The third verb, **overlaps**, takes one of two backticked payloads, a unit id of another build or a path. It is no
edge: it acknowledges that a live spec of another build declares a path this one declares too, the id for that pair
alone and the path for every pair sharing it. Either side's bullet is enough, so nothing demands a mirror. The policy
key `design.overlap` says what an unacknowledged pair does, and the build index's `LIVE.md` lists them by build.

For the other two verbs, one payload rule: a backticked unit id whose spec sits under the same
`builds/<slug>/spec/` prefix, or the bare token `external` followed by prose. The marker bytes are
ASCII on purpose — a multibyte dash crosses the writing tool, the shell and the gate's regex parser,
and only the last of the three has an opinion about encoding.

`order` is not an edge. It expresses SEQUENCE, and the defects this closes are edges: a criterion
resting on something the unit does not build. The measured case is one spec whose AC1, AC2, AC3 and
AC5 all rested on a verb the owner had cut from its scope; two of the four never spell the verb,
which is why an edge is DECLARED and not grepped.

**Three of the four arms are JOINS, and under `--staged` they read each staged spec's whole build**:
the staged spec is joined against its build's specs as they stand in the worktree, and an edge is
reported when either end of it is staged, so the commit that leaves a declared edge one-way is the
commit that reds. The shape arm reads one file and grades only the staged specs. A join whose
target is outside the graded
population — a Tier-1 sibling, or a spec the cutoff grandfathered — is silent by design: absence is
not disagreement. And reciprocity proves the other author WROTE the line, never that their scope
covers the work; a rubber-stamped reciprocal passes, and it is worth having because writing the line
requires reading the handoff.

## `**Edges:**` — a spec's typed edges

A spec says what it implements and what it decides on lines a reader takes whole, one line per type, at
column 0, under the `**Carries:**` and `**Derived:**` binding lines of its header:

```markdown
**Edges:** implements=<target>[,<target>]
**Edges:** decides=<target>[,<target>]
```

- `implements=` takes three forms and no other: a unit id (`FAMILY-<slug>-<seq>`), a feature tag
  (`feature.<seg>`), or a pinned clause id (`cl-d<Build>-NNNN@<hash8>`).
- `decides=` takes any target the edge grammar reads: the node, record or section the decision is about.

The line may also sit under a section's heading, where it speaks for that section alone, and a line inside
a fence is no edge. `**Carries:**` stays the clause binding of a chain spec, and only it can carry a part of
a clause. `implements=<clause>@<hash8>` names a WHOLE carrier of the clause, the same fact as a `whole`
`**Carries:**` line: a spec writes either, and both at one hash are one carrier.

`python tools/memory-tree/design_lib.py --edges <spec>` prints each edge with its target's form and its section,
or the lines it refuses. The parser is the playbook kit's `edge_grammar.py`, the only one, so without that
kit the command refuses and names it. The `### Edges` bullets above are another grammar, for hand-offs
between units, and neither replaces the other.

## The structured fields — five parts a check reads

A spec states five parts, each in one place a check reads. Three of them are sub-heads of their own:

| Part | Where it lives | Grammar |
|---|---|---|
| definitions | `### Definitions`, in the Design section | `- **<term>** — <definition>`, one bullet per term |
| design | the Design section's body | prose, tables and the recurring sub-heads |
| boundaries | `### Files touched (estimate)` for what the unit may touch, `### Invariants` in the Non-goals section for what must hold, and the Non-goals body for what it must not change | `- **V<n>** — <invariant>. Held by AC<n>.`, or `NOT OBSERVED` and the reason in place of `Held by` |
| interfaces | `### Interfaces`, in the Design section | the table `Interface`, `Direction`, `Spelling`, `Counterpart` |
| acceptance | the Acceptance criteria section | a label, a backticked command and `Red when:` |

In an Interfaces row the direction is `takes` or `produces`, the spelling is one name in backticks, and the
counterpart is a unit id or `external`. A sub-head with nothing to hold carries the single word `none`.
Prose explains a field and never stands in for it.

The three sub-heads are opt-in: a spec that carries one owes all three, on either tier. From
`SPEC_TAGS_CUTOFF`, by FILENAME date, every Tier-2 spec owes them, and while that key is BLANK none does.
`gen_build_index.py --new-spec` writes them with fill slots under `--fields`, or once the date is reached.
From the skeleton below, keep all three or delete all three.

The `fields` join of `tools/check-spec-tokens.py` grades each LIVE spec that carries or owes them. It refuses a
sub-head that is absent, outside its section, there twice or empty; an entry off its grammar; a term defined
twice, or used nowhere else in the spec; an invariant held by a criterion the spec does not define; and an
Interfaces row whose counterpart is a unit of the same build with no `### Edges` bullet naming that unit and
carrying the row's spelling, `takes` answered by **consumes-from** and `produces` by **hands-off**. It reads
shape alone: it does not ask whether a definition is right, or whether the criterion observes its invariant.

## §7 Gates — the shape the leg join reads, and where a new arm lives

`tools/check-spec-tokens.py` resolves a §7 gate name against its own repo's gate-leg manifest, and
it reads only lines that ARE the list: a line carrying nothing but backticked names and `·` or `,`
separators. A line with a `- ` bullet marker, a prose prefix or a trailing clause is NOT read. Prose
may sit above or below that line freely.

The section is found by its HEADING TEXT, not by its number. A Tier-1 spec that drops the
production-readiness checklist slides every later section up one, so an ordinal read would grade
whatever sits seventh. A spec carrying no Gates heading at all is not graded; a Gates section at
another ordinal still is.

Only a NON-TERMINAL spec is graded. A landed record is frozen and this repo does not rewrite one to
clear a hit.

Once a spec's filename date reaches `SPEC_LEGLINE_CUTOFF` (`.memory-tree.conf`; blank turns it off),
a spec that DOES carry a Gates heading must carry such a line. From that date the shape is a
requirement rather than only a reading rule — and the heading precondition is the whole of the
Tier-1 accommodation, so the only spec this can red is one that wrote a Gates section and named no
leg in it.

Once a spec's filename date reaches `SPEC_GUARD_LEGS_CUTOFF` (`.memory-tree.conf`; blank turns it
off), the leg line must also name every leg in `tools/gate-legs.json` whose `guard` any
backticked path under §4 `### Files touched (estimate)` trips — the exact path, or anything under
the guard as a directory; a directory token of two or more segments declares everything under it
and trips symmetrically, while a one-segment root such as `tools/` is prose and declares nothing.
The join reads the ESTIMATE as written and the leg's guard pathspecs, nothing else: a path named in
prose outside that sub-head is not read, a spec with no Gates heading is not joined, and a BROAD
guard — one carried by more legs than the checker's floor, as the printed set shows (a rule that
owes a shared guard's every leg per spec is obeyed by paste) — is excluded, the set printed with
its counts on every run. The hit names the leg and the path together, `<leg> <- <path>`, and a
waiver row must carry that whole token. The checker is a repo-root tool of the shipping repo; an
adopter receives this paragraph and the blank key in the example conf.

**Where a new arm lives.** When a unit adds or moves a gate arm, §7 carries one line per arm:

```
New arm: <suite path> · covers <AC ids|none> · <what stages its failing case> · <floor to move, or none>
```

The `covers` field is the one part of the line a checker reads. It lists the criteria of THIS spec
the arm re-observes, space-separated, or `none` for an arm that observes only scope items no
criterion names; every id must be a label this spec's §6 defines, and `none` stands alone, never
beside an id. A line without the field is legal and ungraded. The rest of the line is prose, it is
not machine-graded, and it never satisfies the rule above — the `New arm:` prefix is exactly what
keeps it out of the leg join. A §7 carrying only an arm-home line still names no leg.

## §10 Reuse audit — the two facts, and what satisfies each

Required on a Tier-2 spec whose FILENAME date is on or after `SPEC10_EVIDENCE_CUTOFF`
(`.memory-tree.conf`; blank turns it off). Check 12 refuses the section naming whichever is absent.
It lives HERE rather than in the skeleton because the skeleton is COPIED, and a body explaining the
predicate necessarily contains the words that satisfy it.

- **The probe result** — one of: a citation of the reuse scout's record,
  `<date>-build-<id>-reuse-scout-<x>.md`, which the scout writes from the house index
  `tools/codebase-map/house_index.py`, naming the seam this unit extends; the phrase "no existing
  seam fits" with the evidence; or a named `reuse-first` waiver, where a run was granted one. The
  retired lookup's name counts only on a spec dated before the commit that deleted it.
- **The recall terms you used**, on a line naming them (`Recall terms used: ...`, or the `--terms`
  invocation). Composing 8-14 terms in this corpus's own jargon is the expensive half of the probe,
  and step 5 of `doc.build-method#m7-regrounding` re-runs the query FROM that line — a §10 without it makes
  that step resolve to nothing.

**From `SPEC10_PROBE_CUTOFF`** (`.memory-tree.conf`; blank turns it off) the probe result is ONE line at column 0, in place
of a phrase, and `python tools/memory-tree/design_lib.py --reuse <cutoff> <spec>`, which check 12 runs, joins it to its record:

- `**Outcome:** seam <record path>` — the scout's `seams` record lists a match.
- `**Outcome:** no existing seam fits <record path>` — that record lists no MUST; each SHOULD it lists is a rejected
  candidate named by path under `### Alternatives rejected`. With no candidate at all, the one bullet admitted there is
  `- none — lost to only one mechanism exists · <evidence>`.
- `**Outcome:** reuse-first <record path>` — a tracked record that spells the waiver.

The record serves this unit in this build, and every rejected candidate names its test and evidence that resolves. What the
join cannot see: that the scout searched well, that the evidence shows what the bullet says, that a command still runs, which
unit a match of a shared record belongs to, or whether the code the unit writes uses the seam.

**RECORD THE PROBE RESULT BEFORE THE TERMS.** That order is the rule, not a style note: the probe
half is scanned over the section TRUNCATED AT THE FIRST TERMS MARKER, so a probe token written after
that marker is not seen. The ordinary one-line form — the finding, then the terms — satisfies both,
and so does a finding paragraph followed by a terms line.

Why the truncation exists: a terms list is 8-14 words of this corpus's own jargon and those words
routinely include `reuse-first` or a seam's name, so scanning the whole section let a terms line
alone satisfy BOTH arms and the probe half could not fail. Cutting only to end-of-LINE was tried and
leaked, because a terms list that WRAPS puts its tail on a line carrying no marker.

What it still cannot see, said plainly rather than left for a reader to discover: a section that
writes the terms VALUES first and the marker last puts those values in the probe blob, so one such
line can satisfy both arms. Nothing in this corpus is written that way and no gate catches it.

Before this arm existed the section was graded on presence and non-emptiness alone, which made
`N/A — none` a passing reuse audit. Before `SPEC10_PROBE_CUTOFF` the check cannot see whether either fact is TRUE:
a citation naming the wrong seam satisfies it. Whether the recall ran is unseen on either side: that
liveness belongs to whatever observes that a probe actually ran, which is outside this file.

## REV_SCOPE_CUTOFF — a revision entry names what it MOVED

Required on a spec of EITHER tier whose FILENAME date is on or after `REV_SCOPE_CUTOFF`
(`.memory-tree.conf`; blank turns it off). An entry is one rev line plus every non-blank line that
follows it, so a scope token may sit on a wrapped continuation and still counts.

```
- rev-<N> · <YYYY-MM-DD> · <scope> · <what moved>
```

`<scope>` is one or more `§<n>`, `section <n>`, `S<n>` or `AC<n>` tokens, separated by spaces, commas
or the `·` this corpus already writes its status fields with. The separator is house style rather
than grammar: the gate reads PRESENCE. The field sits AFTER the date and never before it —
`drift_report.py` anchors its revision-log signal on the rev number followed by the date, so a scope
field inserted ahead of the date drops the entry out of that population.

The words form `section <n>` matches in any case, `<n>` a digit run, and may wrap between the word
and the number; the word alone, or `sections`, names nothing.

**rev-1 is exempt.** A first draft moved the whole document, so a scope list on it names everything
and says nothing. Every entry numbered rev-2 or higher is graded.

**SHAPE ONLY.** The arm asserts an entry NAMES a section, a scope id or an acceptance id — never
that the fold actually touched what it names, exactly as the acceptance-witness arm grades a
backticked token and not the thing the token points at. What it buys is that a resumed session, or
the next round's folder, can re-read what a fold invalidated instead of re-reading the whole spec.

## FORK_ITEM_CUTOFF — §8 is F-item shaped, and each fork is graded alone

Required on a spec of EITHER tier whose FILENAME date is on or after `FORK_ITEM_CUTOFF`
(`.memory-tree.conf`; blank turns it off). It supersedes the section-wide reading
`FORK_MARK_CUTOFF` gives the specs it reaches, so no landed spec changes verdict.

From `SPEC_FORK_RECORD_CUTOFF` (`.memory-tree.conf`; blank turns it off) a resolved F-item on either tier also owes a `fork`
record, one file `<date>-build-<unit id>-fork-<n>.md` in the build's `build/` folder, bound `**Serves:** fork <unit id>`, with
the fields `Fork`, `Level`, `Class`, `Resolver`, `Options` and `Pick`. `design_lib.py --decompose` joins the two: the
`Resolver` is the mark's, and `Options` and `Pick` repeat the span's fork record where the span carries one.

```
F-item open = "- **" [ "FACT-QUESTION · " ] "F" <digits> ( "**" | " " )  |  "### " [ "FACT-QUESTION · " ] "F" <digits>
F-item span = its open line + every line after it, up to the next F-item open or the end of §8
resolved    = the span, code spans and double-quoted spans removed, whitespace squeezed, carries the mark
```

Both spellings in use are admitted, `- **F1** — <question>` and `- **F1 — <question>**`: the fork id
at the head of the bold label is the discriminator. An option bullet's label does not begin with one,
so it belongs to the span above it and never needs a mark of its own. A mark may wrap; a mark QUOTED
in backticks or double quotes resolves nothing.

A §8 carrying no item and opening with `none` or `n/a` is the none form. Any other §8 opens its first
item as an F-item: a column-0 bullet or sub-head before the first F-item, or items with no F-item at
all, is a finding. Check 12 reports that shape on a Tier-2 spec at ANY status, `--staged` included,
and grades each F-item's mark at a terminal status on either tier. The unattended planning verb
prints FORKED for the same bytes, reading this one declaration as text.

**What it cannot see.** A fork written as a plain bullet INSIDE another F-item's span belongs to that
span. The shape makes a declared fork gradeable; it cannot find an undeclared one.

## Tiers — which review a change owes

Carried from the charter's v3.5 review section when v4.0 cut it to one `[risk]` practice
(PLAY-aDistilledCharter-2), and moved here from the review protocol so every adoption carries it
(PLAY-aDistilledCharter-5).

- **Tier 1** — a mechanical or additive change: no new write path, migration, auth, sanitization or
  egress surface, and no shared-contract change. It owes the gates and one focused self-review of the
  diff, and NO multi-agent review.
- **Tier 2** — any of the above, or a cross-stream merge. It owes the adversarial find, verify and
  synthesize pattern of `memory/guides/REVIEW-PROTOCOL.md`, with the project's recurring bug-class checklist run as part of it.
- Part of the rule is a predicate over a spec's Files touched, `derive_tier_classes` in
  `tools/memory-tree/design_lib.py`, and a Tier-1 spec in one of its three classes is a finding of check 12 from
  `SPEC_AGREEMENT_CUTOFF` (`.memory-tree.conf`; blank = off). `cross-kit`: paths under two or more directories
  that hold a `kit.toml`. `kit-contract`: a path that is a `kit.toml`. `declared`: a path in `TIER2_PATHS`. A
  Tier-2 spec is never one, and a class the paths cannot show stays the review's to judge.
- A Tier-2 review reads the diff at an immutable sha plus its immediate callers and callees, ONCE, at
  the integration boundary: the cumulative diff landing on the default branch. Per-increment reviews
  re-scan overlapping code and never see the seam between two increments.

## Security boundaries — the checklist for a new write path or surface

Carried from the charter's v3.5 security section, one line per boundary. A Tier-2 review of a change
that adds a write path, a stored-content class, an outbound call or an automation surface checks each.

- Sanitize untrusted input at the WRITE boundary, once, and trust storage at render; re-check size
  and shape caps AFTER any transform that can grow content, because sanitizers add attributes.
- ONE composite write-guard — scrub, capability gate, sanitize — on EVERY path that stores renderable
  or dangerous content, sibling paths included: templates, imports, saved or shared components.
- The most dangerous sanctioned content class sits behind an explicit per-principal permission
  checked at write time, distinct from and additional to sanitization.
- One canonical URL normalizer shared by client AND server: strip control characters and whitespace,
  fold `\` to `/`, reject protocol-relative `//host` and `/\host`, deny `javascript:`, `data:` and
  `vbscript:`, and pin those evasions in tests on both sides.
- Every outbound request is SSRF-guarded: https only, public IPs only, no redirect-following, signed
  payloads, the same guard on retry and queue paths, and DNS resolution off the event loop.
- Authorization lives in the shared core, deny-by-default and defined as code, so every adapter
  inherits it; a service function a future adapter can reach re-checks authorization itself.
- Automation runs as a dedicated non-login service principal with a deliberately narrow grant, never
  a human or admin role, and its writes are draft-only until an explicit default-off gate allows more.
- Keep PII and secrets off the automation surface structurally: payload and return types that cannot
  carry a sensitive value, and an audit of value-bearing fields flowing to automated readers.
- Full-document writes carry an optimistic-concurrency precondition and answer 409 when stale.
- Document which production protections are OFF in the test environment, confirm each defaults ON in
  production, and exercise each directly in a dedicated test.
- Each guarded surface's written security model is the §5 `security` row of every spec that built or
  extended it, which check 12 requires on a Tier-2 spec past `READINESS_ROWS_CUTOFF` where
  `READINESS_ROWS` declares it; read those rows BEFORE extending that surface.

## The skeleton (copy everything below this line)

```markdown
# <FAMILY-slug-seq> — <title>

**Status:** OPEN · rev-1 · YYYY-MM-DD · node <tag> · Tier-<1|2> · base <sha8> · streams <value>

## 1. Goal

One or two sentences: the change and why it's worth building.

## 2. Scope (IN)

What this unit builds, as a bounded numbered list (S1, S2, …). Every item is verifiable at DoD.

Once a spec's filename date reaches `SCOPE_JOIN_CUTOFF` (`.memory-tree.conf`; blank turns it off),
every item here NAMES the acceptance criterion that observes it, spelled `AC` followed by digits —
or carries the marker `NOT OBSERVED` and the reason none does. One escape spelling and no synonyms:
a false red names its own remedy, a false pass is silent. An item is the column-0 bullet plus every
line beneath it, so listing the criteria as sub-bullets satisfies it. The arm is silent unless the
spec carries BOTH this heading and an Acceptance criteria heading, found by heading TEXT rather than
by number, so a Tier-1 spec that legitimately writes no acceptance section is untouched. SHAPE only:
it asserts the item names a label, never that the criterion so named actually observes it.

An item that retires a name, a row kind or a vocabulary member answers for its readers, on its own
lines: `**Readers:**`, then `by name:` and the readers that spell the name, then `by value:` and the
readers that compare, count or derive from its value. One escape per half, each with a reason:
`NO VALUE READERS` on the by-value half, and `READER NOT IN TREE` on the by-name half for a name that
lives outside this tree. Hygiene check 25 asks it of every spec that is not CLOSED or WONTDO, with
no cutoff: an item
triggers when a retirement verb, matched ignoring case and in the past tense too, sits beside a
backticked identifier, a markdown path included, and a clause is graded wherever it appears. Each
name the by-name half lists must be spelled by a reader, not merely quoted by a record. SHAPE and
RESOLUTION only: nothing asks whether the list is complete, which is the author's question to answer.

## 3. Non-goals (OUT)

The explicit cut-line: what an eager builder might include but must not. Name follow-ups.

### Invariants

- **V1** — what must still hold after this unit. Held by AC1.

Or the single word `none`. Opt-in with `### Definitions` and `### Interfaces`: the structured fields section
above this skeleton.

### Edges

- **consumes-from** `<unit-id>` — what this unit takes, and what breaks without it
- **hands-off** `<unit-id>` — what this unit leaves for that unit to do

Or the single word `none`. Rules: the §3 section above this skeleton.

## 4. Design

The mechanism: data shapes, contracts, flows. Use the canonical ### sub-heads (Data model ·
Inventory · Migration · Rollout · Files touched (estimate) · Alternatives rejected) as needed.
The backticked paths under `### Files touched (estimate)` are machine-read: each is joined to the
gate manifest's guards, and a guarded leg they trip is owed on the §7 leg line (the §7 section
above this skeleton). Review corrections fold in here; bump the header rev and log it in §9.

### Definitions

- **<term>** — what the term means in this spec.

### Interfaces

| Interface | Direction | Spelling | Counterpart |
|---|---|---|---|
| what crosses | takes | `<name>` | `<unit-id>` |

## 5. Production-readiness checklist

The cross-cutting sweep, one line each (what's needed, or N/A — <why>). The ROW SET is declared,
not written here: `READINESS_ROWS` in `.memory-tree.conf`, a `|`-separated list in skeleton order,
rendered into the bullets below. It is the ADOPTER's to change — edit that one string and re-render.

- security
- perf / scale
- error / empty / loading states
- observability
- risks
- testing
- migration
- user docs

For Tier-2, unresolved items become the owner scope menu.

## 6. Acceptance criteria

Numbered (AC1, AC2, …). Phrase each as "When <action>, <observable result>" — an observation that
proves THIS change works: a test it adds, a gate it moves, a browser observation. Never an
unrelated green gate.

Once a unit is BUILT, each criterion here is answered by a line in that unit's acceptance ledger — the grammar is `HYGIENE.md`, "Acceptance ledger", and it is not restated here. Numbering the criteria is what makes that answerable.

Once a spec's filename date reaches `SPEC_WITNESS_CUTOFF` (`.memory-tree.conf`), every acceptance
bullet must carry at least one **backticked token** — the command, file, flag or test that makes the
observation. The gate reads SHAPE only: it asserts the bullet names something, never that the named
thing exists or that the build satisfied it. The label may be written `- **AC1** — `, `- AC1. ` or
`**AC1** `; the rule does not care which, and does not require the bold.

Once a spec's filename date reaches `SPEC_FAILURE_MODE_CUTOFF` (`.memory-tree.conf`; blank turns it
off), every numbered criterion also names the BREAK that would turn it red, in a clause marked
`Red when:`. The clause may sit on the bullet's opening line or on any continuation line beneath it,
which is the latitude the witness rule already grants and matches this corpus's wrap style. There is
no `N/A` and no second form: a criterion whose break is merely its own negation costs one clause to
write, and an author discovering that the negation is all there is has found something.

```markdown
- **AC1** — When `check-memory-hygiene.sh` runs over the fixture tree, it names `tFixture-120`.
  Red when: the fixture carries no clause and the arm stays silent.
```

Once a spec's filename date reaches `SPEC_AC_ORDER_CUTOFF` (`.memory-tree.conf`; blank turns it
off), a LIVE spec's criterion labels must ascend in the order this section lists them, and the
`ac-order` join of `tools/check-spec-tokens.py` names the spec and the first label listed before a lower
one (`AC2` of `AC2, AC1`). A repeated label is no descent, and a spec dated before the key keeps its
order ungraded.

Once a spec's filename date reaches `SPEC_DIRECT_CUTOFF` (`.memory-tree.conf`; blank turns it off),
no backticked token in an acceptance bullet — nor on the §7 leg line — may spell a merge-bar or
self-test-suite invocation: the runner, a `*.test.sh` at command position, or a non-empty
`GATE_FULL=`/`GATE_SELFTESTS=` assignment. A bar or a suite is not an acceptance observation. The
substitute is the DIRECT check: observe the checker on a staged break, a `--selftest` flag or a
fixture, and name the suite under `New arm:` in §7, where it is a declaration and not an
instruction. The bar runs once, after the build is complete, and a slow suite only on the
owner's typed opt-in, its new arm observed RED by a direct check. The gate is the spec-token checker's
`bar` join, which reads invocations as written in backticks and cannot see one built at runtime,
inside `sh -c`, in a fenced block or in prose — those are the act, refused elsewhere.

A criterion that cannot be observed for free, by this run, or against today's tree says so with the
criterion instead of leaving the next session to discover it. Four things go unsaid and get paid for
in build-time amendments. Declare whichever of them apply as named lines under the criterion's own
bullet:

- `cost:` — what the observation costs, when it is not seconds.
- `permission:` — the suite, boundary or credential that observes it is one THIS run may not execute.
- `fixture:` — the live instance or path the observation needs, and whether the tree holds one today.
  A criterion observing a gate arm names every cutoff key its fixture conf arms: an arm sitting
  inside a second key's guard is graded by nobody when that second key is blank, and the fixture
  that arms both cannot tell you so.
- `figure:` — whether a number the criterion states is DERIVED at observation time or PINNED as a
  literal. The writing rule on measured numbers states the obligation; this field is where a
  criterion answers it.

Write only the fields that apply and OMIT the rest. A field written as `none` is a blank being
filled rather than a question being answered, and a criterion whose preconditions are all trivial
carries no fields at all — the common case. Nothing grades these lines.

## 7. Gates

The named gate legs this unit must keep green, plus any new gate it adds. Put the names on a
line of their own carrying nothing but backticked names and separators — that line is what the
leg join reads, and from `SPEC_LEGLINE_CUTOFF` onward a spec with this heading must have one.
From `SPEC_GUARD_LEGS_CUTOFF` onward that line must also name every leg whose manifest `guard`
a path under §4 `### Files touched (estimate)` trips. Add `New arm: <suite path> · covers <AC ids|none> · <what stages its failing case> · <floor to move, or none>` per arm
this unit adds or moves. The rules are the §7 section above this skeleton.

## 8. Open questions

One fork per F-item, a `- **F<n> — <question>**` bullet or a `### F<n>` sub-head at column 0 (the
FORK_ITEM_CUTOFF section above); options and tradeoffs span the lines under it. Each fork carries a
recommendation. When resolved, mark it in place: RESOLVED (owner, <date>): <pick>, or
RESOLVED (agent, <date>, delegated): <pick> under a mandate. Write `none`
when clear.

**The fork record.** From `FORK_RECORD_CUTOFF`, an F-item an `agent` mark resolves carries, in its own
span after the mark and unquoted, its record: options: (a) > (c) > (b) · pick: (a) · admitted-by: principle.p18
— the options the core admits in ranked order, the most feature-rich first and then the most
expandable, the pick, and the `principle.` tag of the registry that admits the set (`principle.p18`,
the decision principles, unless another admits it). Both readers grade it: a record missing, a pick
that is not one of its options, a pick that is not the first of them, or an `admitted-by` that is not
a `principle.<seg>` tag is unresolved, and the hygiene gate also checks the tag is one the principle
registry holds. One option is a legal ranking. An `(owner, …)` mark is never graded, since the owner's
pick is the owner's. `widens:` and `relaxes:` fields may follow the tag and are not read. A record in
backticks or double quotes records nothing, as a quoted mark resolves nothing.

**The fork record file.** From `SPEC_FORK_RECORD_CUTOFF` each resolved F-item, by an `agent` mark or an `owner` one, also has a
`fork` record in the build's `build/` folder, naming what the span cannot: its `Level`, `unit` or `feature`, its `Class`,
`fact`, `preference` or `goal`, and its `Resolver`. The policy key `design.forks` decides which resolver's mark is admitted for
a class: every class for the agent under its default, `fact` and `goal` alone under `preference-forks-park`, none under
`owner-decides-all`. A mark it does not admit is the owner's to give, or the fork is parked and stays open.

**Mark it in place**, naming resolver and authority, never `(owner, …)` for a decision the owner
did not make. The mark must be the documented SHAPE — the word, then
`(<owner|agent>, <date>[, delegated])` — and it may WRAP. From `FORK_ITEM_CUTOFF` both readers grade
each F-item's span alone. Before it they grade the SECTION: with any item present ONLY a conforming
mark resolves it, the first line does not vote, and the paragraphs below say what that cannot see.

**The mark is a SHAPE a machine reads.** Two readers grade it — the
hygiene gate for a spec at a terminal status, and the planning verb for a live build — and both
require the word followed by a parenthesised attribution whose first field is `owner` or `agent`,
whose second is a date, and whose optional third is `delegated`. Anything else is prose: a bare
`RESOLVED:` resolves nothing, and neither does a resolver name outside that pair.

The mark may sit ANYWHERE in the section — an item's opening line or any continuation line, and it
may WRAP across a line break, which is this corpus's house style at its width. What the readers grade
is the section as one whitespace-squeezed string: a section carrying items and no conforming mark
anywhere is unresolved, and a first line that merely CONTAINS the word no longer resolves it. A §8
with neither an item nor a `none` form is a refusal, not a pass.

**What they do NOT grade before that cutoff, stated because the obvious tightening was wrong
there.** They do not grade PER ITEM. That needs a fork bullet to be distinguishable from an OPTION
bullet, and that corpus does
not distinguish them — measured: of 287 §8 bullets, 69 carry descriptive labels, and among those are
both resolved forks and genuinely open ones. So a label-shape discriminator UNDER-counts and lets a
real open fork pass, which is worse than the over-counting it would replace; the over-counting was
measured too, calling a RESOLVED fork unresolved on a live tracked spec whose three option bullets
each demanded their own mark. The consequence to know: an unresolved fork sitting below an honest
`none` opening line is NOT detectable, and is pinned as a gap in both readers' fixtures rather than
implied away. The F-item shape is the regular shape that closes it, forward from its cutoff.

A fork that a stated PROBE decides, rather than a judgment call, may carry `FACT-QUESTION · ` at the
head of its bolded label, before the fork id. The prefix is transparent to resolution: it never marks
an item resolved and never suppresses a mark on the same item.

## 9. Revision log

- rev-1 · YYYY-MM-DD · initial draft.
- rev-2 · YYYY-MM-DD · §4 · AC3 · folded review wf_<id> corrections.   <!-- example shape -->

## 10. Reuse audit

Two facts, and check 12 refuses this section naming whichever is absent, for any Tier-2 spec dated
at or after `SPEC10_EVIDENCE_CUTOFF`. **What each is, and what satisfies it, is the section ABOVE
this skeleton — deliberately, and the reason is worth one line: every word that satisfies this
predicate is a word an explanation would have to contain, so an instructional body sitting inside
the copyable skeleton passes the gate on its boilerplate alone and an author who never fills the
section is never told. Read the rules there; write your own findings here.**

REPLACE both bullets. Delete this paragraph.

- The seam, by path, or that none fits, with the evidence.
- The retrieval arguments you actually passed, verbatim, so the next session can re-run them.
```
[/memory/TEMPLATE-SPEC.md]
