# Reuse: the house index, the scout and the reuse slot

Before a unit is built, the reuse scout looks for the seams the new behaviour should extend. It starts
from a generated house index, records what it found, and the work order of every role building that
unit carries the result as its `task:reuse` block. This page says what the index holds, what the scout
returns, the three states the block can be in, the policy key that decides who receives it, and the
benchmark the whole route is accepted on.

## The house index

`house_index.py`, in the codebase-map kit, writes one markdown document per tree. No agent runs it: it
reads the tree. Run it from the repository root, with `--out <path>` to write a file, and `--host <tree>`
to add a second document for a host tree a package installs into.

The document opens with `# House index`, an `**Index:** <sha8>` line naming the tree's commit, and
`## Steps`: sketch the 6 to 15 components a builder would write, take a census of five or more siblings
where the request adds to a kind that has them, search every sketched piece, then return in the shape
"What the scout returns" describes. The sections follow:

- **Shared libraries**: each tracked file in a `lib` directory at the root or one level below it, with
  its head comment.
- **Canonical copies**: each `# >>> <name>` marker and how many files carry it.
- **Symbols and callers**: the symbols whose fan-in reaches the seam threshold, the busiest first, the
  top 45 with up to three caller files each from the playbook kit's `gov_code.py callers`.
- **Gate legs**: the leg names the memory-tree kit's `gotchas.py --leg-names` prints from the manifest
  `.memory-tree.conf` names as `LEG_MANIFEST`.
- **Bug classes**: each class under the memory root's `gotchas/`, with the command that selects them.
- **Dossier seams**: each dossier's `seam:` lines under `## Reuse affordance`.
- **Reuse entries**: each `*.reuse.toml` entry's tag, needs and anchors.
- **Conf listings**: the files of each directory the policy list key `reuse.house-index-dirs` names and
  the captures of each `<path>=<regex>` pair `reuse.house-index-kinds` names, both empty by default, set in
  `.governance/policy.toml`, for example `reuse.house-index-dirs = ["tools/lib"]`.

A section whose source is absent says so, `### <section>: absent — <why>`, so an empty index never reads
as a house with no conventions. Dossier seams and reuse entries rank by the record origin check's rank,
so a `reconstructed` one lists after a `written` one, then by fan-in. The document stays under 34816
bytes: past that, the largest section drops its lowest-ranked lines first and ends `… <n> more`.

## What the scout returns

The `gov-reuse-scout` role reads the index whole before any search and follows its steps. Where its index comes
from is the policy key `roles.orientation.house-index`. Under `handed`, the default, the render of its prompt runs
`house_index.py` and hands the output as the `### house-index` block, so the scout runs nothing. Under `pointer` the
block holds the command, and under `off` there is no block; under either, and where the render's run failed, the scout
runs the program once itself. With no program installed it says so in `evidence` and searches without an index.

It returns the index's `**Index:** <sha8>` line and eight sections, in this order, one line per item. A
section with nothing to say holds the single word `none`.

| Section | One line |
|---|---|
| `## Needs` | `- <need>`, 3 to 10 of them |
| `## Sketch` | `- c<n> — <component>`, the 6 to 15 pieces a builder would write |
| `## Anchors` | `- <named thing> — <path>[ :: <symbol>]`, where each thing the request names lives |
| `## Census` | `- <choice>: <majority> (<n> of <m>)`, how existing siblings set each shared choice |
| `## Matches` | the seams: `- MUST <path> :: <symbol> — <how> · duplicates c<n>` or `- SHOULD <path> :: <symbol> — <how>`, either ending `; not <stale copy>` where one misleads |
| `## Unmet` | `- <need> — searched <what>`, each need nothing serves |
| `## Bug classes` | `none`: a scout is not asked to name bug classes until [an experiment](experiments.md) shows that it names them better than the paths do |
| `## Establishes` | `- seam-<n> · seam · <path> :: <symbol>`, one per match, `<n>` its place under `## Matches` |

A **MUST** is an implementation that already exists and that building the named sketch line would write a
second time. A **SHOULD** is an existing seam worth extending that no sketched piece would copy. A return
lists at most 12 matches (`MATCH_CAP`) and at most 5 MUSTs (`MUST_CAP`), the MUSTs first. A scout past a
cap returns again with the best ones.

The return is recorded under the build's `build/` folder as
`<date>-build-<unit id>-reuse-scout[-<x>].md`, bound `**Serves:** seams <ids>`.
`gen_build_index.py --reuse-scouts <slug>` lists a build's scout records, newest first, each with the ids
it serves and its index sha, or `-` where it carries none. With `--check` after the slug it grades each `seams` record
instead, or every build's where no slug is given: the sections and their order, each line's grammar, both
caps, that no bug class is named, every anchor's path, and that each MUST names a sketch line and an implementation that existed at
the index sha: its symbol defined in the file, not merely named in it. It prints each fault with its record and line and exits 1. Memory-hygiene check 32 runs it
over every build, and over the staged records in the pre-commit hook. A record bound `research`, written
before the sections existed, is listed as before and never graded.

The rows under `## Establishes` are handed to the agent that splits the design into units, which answers
each one: used, bypassed or not applicable, with a reason.

## The reuse slot and its three states

`house_index.py --slot <slug> <unit> --role <role>` prints the `task:reuse` block for one unit, from the
newest scout record serving it. `handoff.py render` runs it for every work order that names a unit and
hands its answer as the `### task:reuse` block; where the session card's `**Reuse:**` field holds a
value, it follows as `authored: <value>`.

- `matched — <n> seam(s) · <record>`, then the record's match lines.
- `searched — no match · <record>`, where the scout's `## Matches` reads `none`.
- `not searched — <reason>`: no scout record serves the unit; the record has no `## Matches` section, so
  the scout failed; or the index is stale, because a dossier, a reuse entry or the map's symbols changed
  since the commit its `**Index:**` line names.

Where the slot cannot run, or runs past its bound, the work order says `not searched` with the reason.

## Who receives it: `reuse.delivery`

The key has two values. Under `rendered`, the default, every role's work order carries the block, in
whichever state it is, `matched`, `searched` or `not searched`, but the scout's own. Under `on-demand`,
only a role whose `reads` names `field.task.reuse` receives it, such as
`gov-spec-writer`, and every other role receives nothing. Its entry is
[`reuse.delivery` in the policy reference](reference/policy.md#reusedelivery). The slot reads the key
through the policy kit; with no policy kit, the slot refuses and names the key.

## What stands where the lookup stood

The codebase-map kit's behaviour-to-seam lookup, `reuse_lookup.py`, and its agent file
`reuse-lookup.agent.md` are retired: the lookup solved none of the 24 benchmark positives. The scout's
record above is the reuse evidence now, and memory-recall stays the why-search, a plain-English
question over decisions and records; it holds no code, so it is no reuse probe.

- **Your project's files.** The deployer's update runs the upgrade step `codebase-map/retire-reuse-lookup`. It
  takes the two files out of your map kit's directory and re-points a `MAP_CLI` in `.unattended.conf`
  that names the lookup at `house_index.py` beside it, keeping the rest of the file as it was. It writes
  a before-image first, so its `down` puts all three back byte for byte, and over a tree that holds
  neither file and no such `MAP_CLI` it writes nothing. The registry records the retired part as
  `codebase-map/reuse-lookup`, with no successor.
- **The section 10 cutoff.** Check 12 asks a Tier-2 spec's reuse audit for a probe result. The lookup's
  name counts as one only on a spec dated before the lookup left your tree: the cutoff is the committer
  date of the commit that deleted it, derived from history and never typed. A spec dated on or after
  that day cites its reuse scout record, `<date>-build-<unit id>-reuse-scout[-<x>].md`, or says
  "no existing seam fits" with the evidence. While the file is still in your tree there is no cutoff.
  A commit, a merge included, is graded as the tree it records: the pre-commit check reads the staged
  tree and the history of both parents, so a merge that brings in the lookup's deletion is graded past
  the cutoff, and the commit that deletes the lookup is graded with no cutoff yet.
  In a shallow clone the deletion cannot be seen, so the check says it skipped the cutoff and grades as
  before.
- **Two cases to know.** If you deleted the lookup by hand before taking the step, your cutoff is the
  date of that commit. If the kit's files were never committed, no commit deletes them, so every spec
  is past the cutoff.
- **The close.** The unattended kit's `reuse-probed` item reads the build's scout records as
  `house_index.py --graded-scouts <slug>` grades them, never a query log: it is met when a record graded
  `matched`, `searched` or `stale` names a unit of the build, the grade the slot renders, and skipped,
  saying so, where `MAP_CLI` is blank. A record with no `## Matches` section, no `**Index:**` line, or an
  index naming no commit here does not count, and the unmet line says how many such records there were.

## The benchmark bar

The route is accepted by re-running aScoutedSeam's benchmark: its 30 cases and its 12 held-out cases.
`house_index.py --bench <cases> --src-root <dir> --out <dir>` builds each case's tree at its recorded
commit and writes its index beside it. It first checks that each case's `slug`, `short` and `repo` is one
plain path segment, such as `incms` and never `../x`, and exits 2 naming the case and the field that is not,
since those fields name folders the bench builds and removes. It then checks that every repository the cases
name has a clone under `--src-root`, and exits 2 naming each one missing. The experiment entry `reuse-bench` then runs
one scout per case through the experiment harness, at most its table's `fan` at a time, and returns the results the
`scouted-seam` scorer reads: [experiments](experiments.md) gives the commands, in order. The bar is the
M1c trial's: at least 16 of the 24 benchmark positives solved, and at least 8 of the 12 held-out cases.
