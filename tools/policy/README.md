<!-- gov:kit policy@1.33 -->
# policy — one file for a repository's policy, and the catalogue that is its schema

A repository's policy lives in ONE file, `.governance/policy.toml`, TOML 1.0, read through `tomllib`
and never sourced. This kit owns that file's schema: the catalogue `catalogue.toml`, one `[[key]]`
row per policy key, taken row for row and in order from the design's `[policies]` table, each row's
`name` and `owner` that table's own, but for `review.opt-in`, `review.unclassed`, `review.twin`
and the two `review.design-audit.*` rows, whose `owner` is the build their reader lands in, dDeclaredLoop,
and not the table's dFairHearing (TOOL-dFairHearing-50 S16). Contract: TOOL-dGroundRules-1.

The kit lands dark: one reader reads `.governance/policy.toml`, `policy.py get` (TOOL-dGroundRules-2),
in one resolution order (TOOL-dGroundRules-3), and an invalid file never reads defaults
(TOOL-dGroundRules-4); no consumer calls the reader yet. The JSON mirror the hooks read,
`.governance/policy.json`, is rendered at every landing and read by one helper (TOOL-dGroundRules-5);
no hook reads it yet. The minimal guard, `guard.py`, refuses an agent's commit to the policy file and
its three neighbours but one shape (TOOL-dGroundRules-6), and later units re-point consumers.

## Files

| File | What it is |
|---|---|
| `catalogue.toml` | the schema: one `[[key]]` row per key, then one `[[namespace]]` row, `name` and `purpose`, per policy namespace that declares its purpose (KICK-dKeptSession-16) |
| `unsummarised-keys.txt` | GENERATED, shrink-only: the rows with no `summary` or no `usage` |
| `unscanned-readers.txt` | AUTHORED: one row `<key> <path> <reason>` per catalogue key whose consumer sits outside the code reader coverage scans, printed on every run and never counted as read (TOOL-dLandedOwners-3); gov's own, withheld from installs by a `project-owned` rule in `kit.toml` |
| `policy.py` | the module: `load_catalogue`, `read_catalogue_row`, `check_value`, `check_shape`, `derive_bounds`, `check_direction`, `derive_unsummarised`, the namespaces' `load_namespaces`, `derive_policy_namespaces`, `check_namespaces`, `derive_unpurposed` and `check_unpurposed_list`, the reader join's `load_design`, `derive_unnamed_keys` and `check_unnamed_list`, the inlined `resolve_compare_base`, `resolve_kit_dir` and `GIT_ENV_LEAKS`, the one blob reader `read_blob_at`, the reader `resolve` over `read_revision` and `resolve_read`, the file's one judge `validate`, the mirror's `render_mirror`, the legacy homes' `derive_legacy_homes`, `check_legacy_homes` and `write_legacy_homes`, the ledger factory's loader `load_ledger` and the lists' registration reader `read_legacy_registration`, the plain-name populations' grade `check_shrink_list` and drain `write_shrink_list` (KICK-dKeptSession-69) over their one guarded registration read `read_shrink_registration` and the finding text `SHRINK_WHY` (TOOL-dWellOiledMachine-974), the census tree's `derive_census_tree` over the registry search `derive_registry_tree`, and the ledger lists' one grading rule `check_legacy_graded`, and the `lists` (`cmd_lists`, `cmd_derive_list` for `--derive` and `--marks`, and `cmd_shrink_list` for `--derived`), `scaffold`, `get`, `check`, `mirror` and `settings` verbs |
| `policy-mirror.js` | the mirror's one reader, for hooks: `readPolicy` and its `get` CLI, and `readLandedRevision(top)`, the landed revision's full sha as the shim's `landed` prints it |
| `policy-shim.sh` | the helper's shell half: the landed revision, and the reader under a resolved launcher |
| `guard.py` | the minimal guard: `guard.py --staged`, the verdict over an agent's staged change to a guarded path |
| `guarded-paths.txt` | the one spelling of the guarded set, read at HEAD by `guard.py` and the pre-commit hook |
| `check_policy.py` | the arms' home: `ARMS` over a repository, and `--fixture`, which runs `CASES` |
| `caps.toml` | the cap census: one `[[cap]]` row per size cap, its class, unit, enforcer, legacy home and family flag (TOOL-dGroundRules-9), and `ships = false` where the deployer's registry exempts the enforcer (TOOL-dGroundRules-17), else the registry entry that installs it, `kit`, and its `{prefix}`-spelled destination, `installed` (TOOL-dGroundRules-22) |
| `budgets.py` | the size caps' half of the reader: `read_cap_census`, `resolve_caps` with the switch and the two-homes rule, `check_cap`, `render_warn_marker`, the runner's `gate-warn<TAB>size<TAB><subject><TAB><detail>` line every size warning prints after its own (TOOL-dWitnessedBar-29), the `[budgets]` schema rule `check_budgets` that `validate` calls, and the `resolve` and `check` verbs, `check` printing the marker after a warned verdict |
| `presets.toml` | the named presets (KICK-dKeptSession-1): one `[preset.<name>]` table per shipped preset, `velocity`, `standard`, `strict` and `guarded`, each assigning every presettable key by a quoted dotted key; the `never` list, the keys presets never touch; the `literal` list, `maintain.fixes` and `review.<stage>`, the derived-default rows the presets assign literal values while every other derived row reads unassigned (KICK-dKeptSession-33); and the `pairs` list of `[<higher>, <lower>]` keys. Its one writer is the preset kind's factory, `core.py new preset <name> --from <preset>` |
| `presets.py` | the presets' module: `load_presets`, `derive_preset_assignment`, `derive_declared_presets`, which the reader's preset step passes it, the store's check `check_presets` and its `check` verb, the repository side `check_repo_presets` that `validate` calls only for a file holding a `presets` table, and the core-only load `load_preset` and its `load` verb, through the loop kit's `guard.py --expansion`, and a scenario's slot, `check_slot` and `derive_slot_assignment` behind the `slot` and `pairs` verbs the loop kit's `scenario.py check` runs (KICK-dKeptSession-20) |
| `adopt-policy.sh` | the adopter: `--scaffold --preset <name>` and `--check` |
| `adopt-policy.test.sh` | the adopter's sibling suite, arming each of its refusal branches; the case `adopter-suite` runs it (TOOL-dGroundRules-21 S4) |

## A catalogue row

```toml
[[key]]
name = "budgets.enforce"          # the design's Key cell, verbatim
allowed = ["warn", "refuse"]      # the grammar below
default = "warn"                  # a TOML value, or { derived = "<the design's Default cell>" }
summary = "Whether a size cap's breach warns or refuses, for every cap not pinned."
usage = 'budgets.enforce = "refuse"'
owner = "dGroundRules"            # the design's Owner cell
```

Required: `name`, `allowed`, `default`, `owner`. Optional: `empty`, `summary`, `usage`, `registry`,
`direction`. Any other field is refused by the shape audit. A loop bound or deadline row must carry
`direction`, below.

A `name` is dotted segments of `[A-Za-z0-9_-]+`; a segment may be a placeholder `<word>`, or `*` as
the last segment. A placeholder or `*` matches exactly one segment of a file key, and an exact name
outranks a placeholder name. File keys are compared as segment tuples, never as joined strings,
because a quoted segment such as `budgets."AGENTS.md"` carries a dot.

## The `allowed` grammar

| The design's cell | `allowed` |
|---|---|
| a closed list of words or numbers | `["a", "b"]`, `[1, 2, 3]` |
| a list ending "or a registered X" | `{ type = "enum", of = [...], registry = "<X>" }` |
| a subset, a set, one or more, none or a set | `{ type = "set", of = [...] }` or `{ type = "set", item = "<regex>" }`, plus `empty` |
| an ordered list | `{ type = "list", ... }`, plus `empty` |
| each of named members, on or off | `{ type = "map", of = ["on", "off"] }` |
| a retry, round, route-back or agent count | `{ type = "retry-count" }`, `round-count`, `route-back-count` or `agent-count`, with `min`, `max` |
| any other count | `{ type = "count", min = 0 }` |
| hours, days or seconds | `{ type = "hours" }`, `days` or `seconds`, with `min` |
| a formatted string | `{ type = "pattern", regex = "<regex>" }` |
| the values another surface defines | `{ type = "name", item = "<regex>", registry = "<the design's words>" }` |

A typed value may also carry `or`, literal alternatives such as `["all"]`, and a count may carry
`pattern`, an alternative string form such as `flow.rework-budget`'s `<base>+<per-unit>`. Counts are
TOML integers, durations TOML numbers. A set-valued row (`set` or `list`) declares `empty = "never"`
or `empty = "allowed"`, and only a set-valued row declares it. A set-valued `allowed` may carry `last`,
members no other member may follow: `runtime.act-auth`'s `last = ["api-key"]` refuses
`["api-key", "setup-token"]` with `"api-key" must be last` (TOOL-dWellOiledMachine-37 S6).

The value check denies by default: a member outside a closed list is refused even where `registry`
names members a registry will add, because no registry exists yet. A cross-key rule the design states
in prose, such as a round count held at or below `review.max-rounds`, is its owning build's to check.

## Loop bounds and deadlines: `direction`

Every loop ends and every wait expires, so raising a loop bound or a deadline loosens the policy.
Each such row declares it: `direction = "raise-loosens"`, the field's one allowed value
(TOOL-dGroundRules-11). The population is derived, never listed by name: `derive_bounds` selects
each row whose `allowed` is a typed range of a noun in `LOOP_BOUND_TYPES` (`retry-count`,
`round-count`, `route-back-count`) or `DEADLINE_TYPES` (`hours`, `days`, `seconds`). A duration that
bounds no loop, such as a retention window, is in the population too, because over-inclusion fails
safe. A row outside it may carry `direction`, and only `raise-loosens`. `check_direction` reds a
member with no `direction` and any row with another value. Nothing reads the declaration yet: the
owner-silence rule that declines a raise is a later build's reader.

## The CLIs

- `python <prefix>/policy/check_policy.py [--repo <dir>]` — every arm over the repository, the git
  top level of the working directory by default. One line per arm,
  `policy-check: <arm> · <n> finding(s) · <population>`, then each finding. What a population of
  zero means each `ARMS` row declares as its `empty`: `finding`, one more finding, or `announce`,
  `policy-check: <arm> · not graded · <why>` and no finding (TOOL-dGroundRules-21 S5); the table
  "Each arm in an adopter" names each arm's choice. Exit 0 green, 1 red.
- `python <prefix>/policy/check_policy.py --fixture [--strict-from <dir>] [<case>]` — one scratch
  repository per case under the system temp directory (`pol-` prefix): each case plants its break,
  its arm must red naming the planted key, and the unplanted copy must be green. It ends with an
  executed-assertion count. A `<case>` runs that case alone; a name no case carries is exit 2.
  `--strict-from` names the directory holding the design record whose `[presets]` table
  `on-invalid-strict` reads: the one file directly in it whose name ends `-architecture-v2.md`, red
  naming the count when there is none or more than one. Without it that case prints `NOT RUN`, never
  a pass. Gov's `policy fixtures` leg always passes it.
- `python <prefix>/policy/check_policy.py --live` — TOOL-dGroundRules-10's live observation: a
  fixture repository whose policy sets `runtime.agents-in-flight` to 2, its settings rendered, and
  headless `claude -p` sessions whose agents each stamp a start and an end around a 20-second sleep,
  under the render and under a control with none. It prints each run's peak overlap and the session
  total, never asserted. It drives real sessions, so no leg runs it; with no `claude` on PATH it
  prints `NOT RUN`, exit 2.
- `python <prefix>/policy/policy.py settings [--write|--check] [<settings-file>]` — the agent limit,
  `runtime.agents-in-flight` at HEAD, rendered into the harness's two concurrency settings,
  `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` and `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`, in the
  settings file in force (TOOL-dGroundRules-10): the file named, else `GOV_SETTINGS_JSON`, else
  `.claude/settings.json` under the repository root, the order `check-wiring.sh` resolves it in, and
  rule 7 of the hooks kit grades the same file (TOOL-dGroundRules-21 S34). `--check`, the default,
  exits 1 printing one line per variable that is absent or differs; `--write` writes only when one
  does, the two `env` keys alone, every other key kept in order, through a temporary file beside it
  and `os.replace`, so no reader meets half a file (S40). Both treat a third key the same way:
  `attribution.commit`, the line the harness ends an agent's commit message with, against the commit
  trailer the root `AGENTS.md` names. Where that file names none, or the memory-tree kit whose reader
  finds it is absent, the key is left alone and one line says why (TOOL-aLighterUnit-4). `kit.toml`'s stage-2 `[[generated]]` row
  runs both at every landing and before a bar, naming `.claude/settings.json` in its argv: the
  variable steers only a call naming no file, so an exported `GOV_SETTINGS_JSON` never moves the
  landing's render off the tracked file, while an operator's own `settings --write` with it exported
  writes the file it names, an environment-steered write. A declared `GOV_SETTINGS_JSON` that is not a
  file refuses, exit 2, as `check-wiring.sh` does (TOOL-dGroundRules-25 S32). The reader lowers the key, never raises it, by a
  `FANOUT_CAP=<n>` line in `.agent-cap.conf` at the revision read, its legacy home.
  **Who owns the `env` keys** (§8 F1 of TOOL-dGroundRules-21): this render owns
  `env.CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` and `env.CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS`;
  `settings-merge.py` keeps the hook entries and writes no `env` key, so neither rewrites the other's.
- `python <prefix>/policy/policy.py lists --check` — red on a row the catalogue owes and the list
  lacks, a row the list carries that the catalogue no longer owes (stale), and a row the list at the
  compare base did not carry. The base is the merge-base of HEAD and the remote default branch where
  that is a proper ancestor of HEAD, else the remote tip; no fetched ref is no base, and a list
  absent at the base is no comparison, never an empty one. `cmd_lists` reads `resolve_compare_base`
  once for the summary list, the block the codebase map's baseline inlines too (TOOL-dGroundRules-21
  S7, S23). It grades the legacy list too, below, the ledger row at `memory/project/legacy-homes.txt`,
  through the baseline ledger factory, whose `compare_to_base` reads the same merge-bar base
  (TOOL-dWitnessedBar-20). It grades that list only where `check_legacy_graded` answers true, and
  otherwise prints `policy lists: legacy-homes.txt · not graded · <why>` (TOOL-dGroundRules-76).
  It grades the two ledger populations of plain names the same way, each at its home under the
  memory tree and each only where `check_legacy_graded` answers true for it, through
  `check_shrink_list` (KICK-dKeptSession-69): `unnamed-keys`, at `memory/project/unnamed-keys.txt`,
  the catalogue keys no clause on their owner build's row of the design view names
  (KICK-dKeptSession-19), the design read once by `load_design` through the memory-tree kit's
  `design_lib`, and `unpurposed-namespaces`, at `memory/project/unpurposed-namespaces.txt`, the
  policy namespaces, the first segments of the dotted key names, that no `[[namespace]]` row of the
  catalogue purposes (KICK-dKeptSession-16). Each prints `policy lists: <file> · <note>`, its note
  the factory's `compare_to_base` reason, or `policy lists: <file> · not graded · <why>` where the
  rule does not hold, no memory-tree kit is found or every `DESIGN_*` key is blank; any other
  refusal of the design is printed, exit 2. A derived name the list lacks is `unnamed and not
  listed` or `a new policy namespace declares no purpose: add a [[namespace]] row`, a listed name
  no longer derived is stale, and a listed name the list at the base lacks with no `widened`
  disposition is `added to a shrink-only list above the base`.
  Exit 0 green, 1 red, 2 usage or a refused read.
- `python <prefix>/policy/policy.py lists --write` — drain the list: it keeps the rows the catalogue
  still owes and never adds one. An absent list is seeded with every owed row. It drains the legacy
  list too, under the same `check_legacy_graded` rule, through the factory's row writer `write_rows`:
  a row no home yields leaves and every other row keeps its count, sha and disposition. It writes
  neither list, exit 1, while the legacy list holds a derived key it lacks, a row the list at the base
  lacks with no `widened` disposition, or a malformed row.
  It drains the two plain-name populations through `write_shrink_list`, each where its rule holds:
  every listed name still derived keeps its count, sha and disposition, and the rest leave,
  printing `policy lists: wrote <file> · drained <n>: <names>`; neither is ever created by it.
- `python <prefix>/policy/policy.py lists --derive <population>` — for `legacy-homes`, print one `<conf> TAB <key> TAB 1`
  line per row `derive_legacy_homes` yields, sorted, its notes on stderr: the seed argv of the list's
  `[[ledger]]` registration. `lists --marks legacy-homes` prints `<conf> TAB <key> TAB <mark>`
  instead, the mark read from `GATE_ENV_MARKS` and the home's kind, never stored in the list. Any
  other list name exits 2. For `unnamed-keys` and `unpurposed-namespaces` it prints one `<name> TAB
  1` line per derived name, the seed argv of each population's registration; a design that does not
  read exits 2 with its reason, so a seed over it is left unarmed. `--marks` names `legacy-homes` alone.
- `python <prefix>/policy/policy.py lists --check|--write <population> --derived <file>` — the
  shrink-only list of any plain-name population a `[[ledger]]` registration names, run in the
  repository to grade (TOOL-dWellOiledMachine-974): `cmd_shrink_list` reads `<file>`, one `<name> TAB 1`
  row per derived name, through the factory's `read_rows`, then `--check` grades through
  `check_shrink_list`, printing `policy lists: <population> · <note>`, each finding and
  `policy lists: RED|green · <n> finding(s)`, exit 1 or 0, and `--write` drains through
  `write_shrink_list`, printing `policy lists: wrote <home> · drained <n>: <names|none>`, exit 0.
  `read_shrink_registration`, the registration read both functions share, refuses a population no
  registration names, one keyed by more than one field and one whose direction is not
  `shrink-only`; that, no repository, and a derived file that does not read or holds a malformed row
  exit 2 writing nothing. It checks no census rule and does not check the file is a true derivation.

## The legacy policy homes

Policy still lives outside `.governance/policy.toml` in three legacy homes: each tracked root file
named `.*.conf`, the gate file `.githooks/gate-env.sh`, and the roles kit's house file, homed
`<tool-root>/roles/house/policy.toml` and found through the inlined `resolve_kit_dir`, home `roles`
and anchor `house/policy.toml`, never by joining a name to the tool root (TOOL-dGroundRules-21 S25).
`derive_legacy_homes`
parses each, never sources one, into rows of a home, a key and a mark: every key a kit conf assigns but a
`_CUTOFF` or `_PIN` (the retrofit converts those), `owner-policy`; every key the gate file assigns,
documents in its header, or is read from it by a `read_policy_key "<expr>" KEY` call in a tracked
shell file outside `memory/` and `help/`, less a key a kit conf holds, marked from `GATE_ENV_MARKS`
in `policy.py`, else `unmarked`; and one `[<table>]` row per top-level table of the house file,
`owner-policy`. An absent home yields no rows and one `legacy homes: no <home> ...` line.

THE LIST IS A LEDGER POPULATION (TOOL-dWitnessedBar-20). `memory/project/legacy-homes.txt` holds
the population `legacy-homes`, which one `[[ledger]]` table in gov's govkit registry registers: key
kind `key`, fields `conf` and `key`, drain `key`, direction `shrink-only`, its seed argv `lists
--derive legacy-homes` and its leg `policy check`. Each row is the baseline ledger grammar,
TAB-separated: the home, the key, the count `1`, the sha it was seeded at and its disposition, under
the one header line the factory renders from the registration. That header is the file's only `#`
line, since the factory's `write_rows` writes the header and the rows alone, so the file says nothing
more about itself: it is written by `lists --write` and the factory's `seed`, never by hand. The mark
is not stored: `lists --marks legacy-homes` prints it, read from the derivation. `policy.py` never
spells the list's path: `read_legacy_registration` reads the registration through the factory's
`read_registrations`, and the factory itself is the memory-tree kit's copy, `legacy_ledger.py`,
loaded by `load_ledger` through `resolve_kit_dir` under this kit's `requires`. `.gitattributes` routes
the file to the row-keyed merge driver, `merge=rows`, whose ledger class keys a row by its fields.

`lists --check` grades the population by the factory's calls for its registration, each report under
the `legacy homes:` prefix: a first line that is not the registration's header; a malformed row;
both ways through `compare_counts`, the derived keys measured at count 1, a row no home yields
(`unmeasured row <conf> <key>: no scan of the legacy homes finds it`) and a derived key the list
lacks (`undeclared site`); through `compare_to_base` under `shrink-only`, a row the list at the base
lacks with no `widened:<record>` disposition, which reads `<conf> <key> is a new legacy home and the
list is shrink-only; carry it as a key in <the catalogue> instead` where a home yields the key, and
`gained <conf> <key>` where none does; and an `unmarked` row. With no base, no list at the base, or a
row that does not parse there, `compare_to_base` answers no findings, and the check prints its reason
as one `legacy homes: no base compare: …` note and still grades both ways. A branch opened before the
default branch dropped a key is graded at its merge-base, so the key it still carries is no new home
(TOOL-dGroundRules-21 S23). A key enters the list only by the factory's `seed` at an absent home or
its widen route, which writes the row `widened:<record>`, as `retrofit.widen` allows; `lists --write`
adds none.

The list is gov's own: its rows are gov's homes, so it sits outside every kit, at a home under the
memory tree that no descriptor ships, and its registration is in gov's govkit registry, which no
install tracks. Both verbs and the arm ask one predicate, `check_legacy_graded`: `derive_census_tree`
answers `source`, a `legacy-homes` registration is read at the tree, and its home is a file. The
census is asked first, so an install, whose census answers `adopter`, never loads the factory.
Wherever it answers false `arm_legacy_homes` prints `policy-check: arm_legacy_homes · not graded ·
the list is gov's own and is withheld from installs; …` and finds nothing, a list an adopter wrote at
the installed kit's directory included, since no adopter's list holds gov's rows (TOOL-dGroundRules-25
S11); gov's source-mode receipt reads as no receipt does (TOOL-dSafePassage-103). There `lists
--check` prints `policy lists: legacy-homes.txt · not graded · …` and grades the summary list alone,
and `lists --write` writes the summary list alone, printing `legacy-homes.txt · not written`: it
updates the legacy list where the predicate holds and never creates it. On gov's tree the case
`legacy-homes-present` reds a list deleted or unregistered.

THE TWO PLAIN-NAME LISTS ARE LEDGER POPULATIONS TOO (KICK-dKeptSession-69).
`memory/project/unnamed-keys.txt` holds the population `unnamed-keys` and
`memory/project/unpurposed-namespaces.txt` the population `unpurposed-namespaces`, each registered
by one `[[ledger]]` table in gov's govkit registry beside `legacy-homes`: key kind `key`, one field,
`name` and `namespace`, drain `key`, direction `shrink-only`, its seed argv `lists --derive
<population>` and its leg `policy check`. Each row is the name, the count `1`, the sha it was seeded
at and its disposition, under the factory's header. They are gov's own for the legacy list's reason:
the unnamed keys derive from gov's design view, which no adopter declares, and both derive from
gov's catalogue, so no kit ships either and an install never grades one. `check_shrink_list` grades
a population and `write_shrink_list` drains it, through the factory's `read_ledger`,
`compare_counts`, `compare_to_base` and `write_rows`, each where `check_legacy_graded` holds for
that population. A name enters a list only by the factory's `seed` at an absent home or its widen
route; `lists --write` adds none. `.gitattributes` routes each home to `merge=rows`.
- `python <prefix>/policy/policy.py scaffold --preset <name> [--kept <file>]` — print the starter policy
  file: `preset = "<name>"` as its first key, then each row this kit's build owns that has a literal
  default, one table per first segment, written as UTF-8 bytes with LF line ends on every platform, so
  it equals the blob git stores (TOOL-dGroundRules-21 S1, KICK-dKeptSession-4 S2). A row the named
  preset assigns is written as a comment, `# <key> = <value> (preset <name>)` with the preset's value,
  never as a literal that would beat the preset (KICK-dKeptSession-32). A call naming no
  preset is the usage line, and a name the catalogue's `preset` row refuses is that row's reason on
  stderr, exit 2, nothing on stdout, as is `presets.py` not importing or the preset store not reading. `--kept <file>` writes nothing: where the file's preset, the
  default `standard` where it names none, is not `<name>`, it prints the kept-file line
  `policy: <file> keeps its preset "<its>", not the answer "<name>": …`, exit 0; a file that does not
  decode or parse prints nothing (S3).
- `python <prefix>/policy/policy.py get <key> [--rev <rev>] [--build <slug>] [--explain] [--json]` — run in the repository to
  read: the key's value on stdout, a string as itself, a number or a boolean in TOML's spelling, a
  list one member per line, LF-ended. `--build` reads it as that build reads it, under the slot of
  the scenarios it is placed under (KICK-dKeptSession-20). `--json` prints one JSON object of `reason`, `source` and
  `value` instead, the form the mirror helper reads. `--explain` adds `policy: <key> · <source> · <reason>` on
  stderr, the reason naming the sha8 and how the revision was found. Exit 0, or 2 with one
  `policy: refused · <path>:<line> · <why>` line and nothing on stdout.
- `python <prefix>/policy/policy.py mirror --write | --check` — run in the repository: the mirror,
  below, rendered at HEAD. Both refuse, exit 2 with `uncommitted changes`, while an input the mirror
  records, the policy file, the catalogue or a `legacy_blobs` file such as `.agent-cap.conf`, differs
  in the working tree from its blob at HEAD (TOOL-dGroundRules-25 S20). `--write` writes
  `.governance/policy.json` only when its bytes differ and prints `policy: mirror written · <n> keys
  · policy <blob8> · catalogue <blob8>` or `policy: mirror fresh`. `--check` exits 0 with
  `policy: mirror fresh`, or 1 with `policy: mirror stale · .governance/policy.json · <what> · run: ...`,
  `<what>` being `absent`, `unparsable`, a blob field, or the first key that differs. `--print`
  writes the render's bytes to stdout and no file, the form `guard.py` compares a staged mirror with.
- `node <prefix>/policy/policy-mirror.js get <key> [--repo <dir>] [--explain]` — the helper's CLI:
  the value as `get` prints it, `--explain` adding the same stderr line. Exit 0, or 2 with the
  refusal line.
- `python <prefix>/policy/policy.py check [--rev <rev>]` — run in the repository to check: the policy
  file in that commit, `HEAD` by default, the candidate a push lands. Exit 0 with one
  `policy: check · ...` line when the file is valid, absent, or invalid with a last valid revision
  under `last-valid`, the line saying which; exit 2 with the refusal line otherwise.

## The reader

`resolve(key, repo=".", rev=None, build=None)` is the one reader every consumer calls, `get` its CLI. It carries
`read_policy_key`'s contract (the unattended kit, `THE POLICY IS READ AT R AND NEVER FROM THE TREE`)
to TOML: the file as committed at a revision, read with `git show`, parsed with `tomllib`, never
sourced and never opened from the working tree. The shell parser and its copies stay as they are
for the legacy homes: `read_policy_key` keeps its `KEY=value` contract, the LAST `<key>=` line's
value cleaned, in four byte-identical copies, each the function `read_policy_key()` and named here by
symbol, never by line, so no later edit strands the citation (TOOL-dGroundRules-21 S6):
`read_policy_key()` in `.githooks/pre-push`, in `<tool-root>/push-main.sh`, in
`<tool-root>/run-gates/post-merge.sh` and in `<tool-root>/unattended/unattended.sh`.

- **The revision.** `rev` given: the commit it names, else a refusal. `rev` absent, the landed
  revision: `refs/remotes/<remote>/<branch>`, the remote and branch the inlined remote ladder
  resolves (`GOV_REMOTE`, the branch's remote, the only remote; `GOV_DEFAULT_BRANCH`, the remote's
  HEAD, else `main`); with no remote at all, the local `refs/heads/<branch>`, which the reason says.
  A ladder refusal is the reader's. Nothing is fetched, so a clone that never fetched reads a stale
  tip, and the reason's sha shows which.
- **The key.** `parse_key` admits one TOML key, bare or quoted segments, and walks tomllib's load of
  `<key> = 0`, so `budgets."CLAUDE.md"` is two segments. `read_catalogue_row` finds its row by the
  name rule above; no row refuses, naming the catalogue.
- **The value.** `parse_policy` maps each leaf's segment tuple to its value; a table is never a
  value. `resolve` runs `RESOLUTION_ORDER`, the one order of four sources, the file, the build's
  scenario, the file's preset and the default, and the first step to answer wins; each step takes
  `(path, row, table, rev_phrase)` and the keyword `build`, `table` None for an absent file and
  `build` None for a read naming no build, and names the revision read only through `rev_phrase`,
  the read's `<sha8>, <how>`. `read_file_value`
  answers `Resolution(value, "file", reason)` where the file sets the key; `read_scenario_value`
  (KICK-dKeptSession-20), for a read naming a build, answers from the slot of the scenarios the build
  is placed under: an override the slot sets, `scenario <scenario> override at <rev_phrase>`, else
  the slot's shipped preset's value, `scenario <scenario> preset <name> at <rev_phrase>`, each with
  source `preset`; it answers None with no build, a `null` slot, before importing `presets.py`, and a
  `never` key. The slot is `read["build"]`, `{"slug", "slot"}`, which `read_revision(repo, rev, rows,
  build)` reads once per read by running the loop kit's `scenario.py slots --build <slug> --rev
  <sha>`, found through the inlined `resolve_kit_dir`; the loop kit not found, and the verb exiting
  non-zero, a conflict between two placed scenarios under `flow.scenario-conflict = "refuse"` among
  them, are each a Refusal, so a build's posture that cannot be read is never read unscoped.
  `get <key> --build <slug>` names the build. `read_preset_value`
  (KICK-dKeptSession-2), where the file names a `preset`, answers that preset's value with source
  `preset` and the reason `preset <name> at <rev_phrase>`, looked up by exact path in
  `read_preset_assignment`, `presets.derive_preset_assignment` over the store `read_kit_presets`
  parses once per process and the file's `[presets]` table that `presets.derive_declared_presets`
  rebuilds from the flattened leaves, each kept in a one-slot cache; it answers None for an absent
  file, a file naming no preset, before importing `presets.py`, and a key the assignment lacks, a
  `never` key among them. A `presets.py` that does not import, an absent or unparsable store and a
  name no preset holds are each a Refusal `get` prints. `read_default_value` answers the row's
  `default` with source `default` and a reason naming the case, absent or not set. A row with no
  `default` refuses, naming it in the catalogue.
- **An invalid file** (TOOL-dGroundRules-4). `validate(text)` is the file's one judge, and
  `arm_schema` grades through it: a list of `Problem(line, key, why)`, empty for a valid file. Text
  that is not TOML is one problem at the decoder's line, key `""`; text that parses has one per leaf
  `check_value` refuses and one per leaf no catalogue row matches, at the line `derive_key_line`
  finds (`0` inside an inline table). `resolve` parses valid text only. For text with a problem it
  takes `read_last_valid_value`: `read_last_valid` walks `git rev-list --first-parent <sha> --
  .governance/policy.toml` to the newest revision whose file is present and valid, an absent file
  counting as no valid revision. `policy-file.on-invalid` is read from THAT revision by
  `RESOLUTION_ORDER`, never from the invalid file, so an out-of-set value of it is one more problem.
  With no valid revision, or with `refuse`, the read refuses at the first problem's line. With
  `last-valid`, the default, the WHOLE file falls back, never one key: the key resolves over the
  valid revision's table, with source `last-valid` and a reason naming the invalid sha, the line,
  the problem and the valid sha. An absent file is not invalid and reads defaults.
- **Git's environment.** Every git call drops `GIT_ENV_LEAKS`, the eight location variables git
  exports to a hook and the four pathspec-mode variables, so a reader started inside a hook or a
  fixture reads the repository it was pointed at. The tuple is the memory-tree kit's, inlined between
  `git_env_leaks_py` markers and held to its canonical by the resolver self-test (TOOL-dGroundRules-21 S9).
- **The blob read.** `read_blob_at(repo, rev, path)` is the kit's one blob reader, the policy file's
  and the limits file's (S11), decoding strict UTF-8. A policy file that is not UTF-8, as a PowerShell
  redirect writes it, is one problem keyed `""` whose why opens `not UTF-8:`, read as text that is not
  TOML is (S10). A walk to the last valid revision that ends at a shallow clone's boundary refuses
  `history is shallow at <sha8>; fetch more history`, never the false "no valid revision" (S13).
- **A derived default.** A row whose `default` is `{ derived = "..." }` refuses where the file does
  not set it, naming the row and `a derived default no reader computes yet`; the mirror omits such a
  key, so the helper reads it through the reader and refuses alike (S12). The refusal is the type
  `DerivedDefault`, which `resolve_caps` alone reads as no file value (TOOL-dGroundRules-62).
- **A sibling kit.** This kit reaches a sibling through the inlined `resolve_kit_dir` and a declared
  `requires`, and a miss refuses, naming where the resolver looked: reader coverage reads the
  memory-tree kit's `tree_lib`, which `kit.toml` requires (S26).
- **One read per revision.** `read_revision(repo, rev)` reads the revision, its text, `validate`'s
  problems and the parsed table once, and spells the revision once as its `rev_phrase`, which
  every reason names; `resolve_read(path, row, read)` is the one composition of
  `RESOLUTION_ORDER` and the invalid-file branch over it, the last valid revision walked to once per
  read. `resolve` calls the two in turn.

## The mirror

A hook is JavaScript and cannot parse TOML, so it reads policy through `.governance/policy.json`,
pinned LF in `.gitattributes`. `render_mirror(repo, rev)` renders it for one revision over one read:

```json
{
  "catalogue_blob": "<blob id of this kit's catalogue at the revision>",
  "keys": {"budgets.enforce": {"reason": "...", "source": "file", "value": "warn"}},
  "legacy_blobs": {".agent-cap.conf": "<its blob id at the revision, or null when absent>",
                   ".governance/instructions.toml": "<the same>",
                   "<this kit's path>/presets.toml": "<the same>"},
  "policy_blob": "<blob id of .governance/policy.toml at the revision, or null when absent>"
}
```

**Every input the resolution reads is pinned** (TOOL-dGroundRules-21 S17). `legacy_blobs` maps each
legacy input `resolve_read` reads, `LEGACY_INPUTS` in `policy.py`, today `.agent-cap.conf`, whose
`FANOUT_CAP` lowers the agent limit, and the instruction overlay `.governance/instructions.toml`, whose
`[[policy]]` rows are the rows of the repository's own `adopter.` keys (PLAY-dOrderedCharter-32), and
then this kit's preset store `presets.toml`, which the preset step reads (KICK-dKeptSession-40), by
the kit's prefix in its repository as the catalogue is, `derive_mirror_inputs` in `policy.py`, each
to its blob id at the rendered revision or null. The helper takes the inputs it compares from its
own code (KICK-dKeptSession-49): beside the policy file and the catalogue, every name of
`MIRROR_KIT_INPUTS` in `policy-mirror.js` by the kit's prefix, then every path of its
`MIRROR_LEGACY_INPUTS`, a copy of `LEGACY_INPUTS` (KICK-dKeptSession-62), never the keys the mirror
records, and reads STALE a mirror whose recorded id differs at L, that lacks an expected key, a
legacy input's included, or that carries no `legacy_blobs`, so a landing that changes the conf alone
is never read through a mirror holding the old limit, and a mirror rendered before the store joined
reads stale. THE RULE: a unit adding a repository-relative resolution input adds its path to
`LEGACY_INPUTS`, so its blob joins this map, and to `MIRROR_LEGACY_INPUTS` in `policy-mirror.js`; a
unit adding a kit-relative input adds its name to `derive_mirror_inputs` in `policy.py` and to
`MIRROR_KIT_INPUTS` in `policy-mirror.js`; and `python check_policy.py --fixture mirror-input-parity`
(KICK-dKeptSession-59, KICK-dKeptSession-62) reds either pair of lists apart.

`keys` holds every catalogue name with no `*` or `<...>` segment, and every key the file sets that a
pattern row matches, each with its `Resolution`. The bytes are sorted, two-space indented, ASCII and
LF, so one revision renders one byte string. A value JSON cannot spell refuses naming its key; a read
the reader refuses, an invalid file under `refuse` say, refuses the render, so a landing carrying
one stops naming the line. The blob ids pin the mirror to its policy, never a commit id: a commit
cannot carry its own id, and the lander renders before the merge commit exists.

**No commit in the bytes** (TOOL-dGroundRules-65). The render sets the read's `rev_phrase` to the
placeholder `{rev}`, so every reason names the revision read as `{rev}`; a `last-valid` reason keeps
the last valid revision's own sha8, history no rewrite changes. The invariant: two commits with the
same policy blob, the same catalogue blob, the same legacy blobs and the same first-parent history
render byte-identical mirrors, so the mirror the lander renders into a merge stays fresh after its
`git commit-tree` rewrite.

**Regenerated at every landing.** `kit.toml`'s `[[generated]]` row, stage 2, names `mirror --write`
and `mirror --check`, so the run-gates kit's `regen.py --write` renders it into each landing the
lander makes, and the bar's preflight runs the check. A branch carrying a policy change carries a
stale mirror until it lands or until a commit of its own carries the regenerated one, which the
guard admits (below). A mirror rendered before `presets.toml` became an input is re-rendered at the
next landing by the `[[generated]]` row here, and in an adopter by the `[[regenerate]]` row on every
update unless `GOVKIT_RERENDER=0` is exported; with it exported the mirror stays as it was,
`adopt-policy.sh --check` refuses it, and the hooks read it stale (KICK-dKeptSession-49).

**Read from the landed blob only.** `policy-mirror.js`'s `readPolicy(key, { repo })` finds the
landed revision L through `policy-shim.sh landed`, reads the mirror's blob at L and the two blob ids
there, the catalogue's by the kit's place, which is the kit's path in the reader's own checkout where
that checkout and `repo` share one git common dir, as two worktrees of one repository do, and its path
relative to `repo`'s top otherwise (TOOL-aKindredCheckout-1). It takes a key from the mirror only while both ids match, each `{rev}` in its reason filled
with `<L8>, the landed revision`. A stale or absent mirror, or a key
it does not hold, is read through the reader by `policy-shim.sh get <key>`; a mirror failure first
reads `policy-file.on-invalid`, and any value but `last-valid` refuses naming the mirror. A fallback's
reason opens `mirror absent at <L8>` or `mirror stale at <L8>`. The checkout, L and
the mirror with its blob ids are each read once per process for the same arguments, L for each
repository top (TOOL-aSharedAnswer-1, TOOL-aBusyIdler-2). A refusal or a failed read is not kept, so
the next read asks again, and a landing during the process is seen by the next process. The answer of
`policy-shim.sh get` is never kept. The working-tree mirror is never
opened. The shim carries the remote ladder and the python resolver inline, byte-identical to their
canonicals, and runs under the bash `readPolicy` finds once per process by running each candidate,
`GOV_BASH`, each bash PATH names in PATH order, then Git for Windows' two and the bare name, the first
that can see the shim kept, and `export GOV_BASH=<path>` names one where none can; every shim outcome
but exit 0 and its own exit-2 refusal, exit 1 or 127, a null status, a signal or a spawn error, is a
`PolicyRefusal` naming the status, the signal and the shim's stderr (TOOL-dGroundRules-21 S16).
Python and shell consumers call the reader, never the mirror.

## A default-on switch

The contract for a mechanism an adopter turns off with one line of the policy file
(TOOL-aNimbleMend-1). Two rows carry it today, each `allowed = ["on", "off"]` and `default = "on"`:
`bar.inline-red-fixes`, whose `off` means no inline red-fix lane, every product write then needing
its specced unit, and `pass.fast-legs`, whose `off` means a unit pass runs no gate leg. A mechanism
asks its key once, immediately before the act the key switches, and never at load.

| The reader's answer | What the mechanism does |
|---|---|
| `on` | acts |
| `off` | is absent: it does what the tree did before the mechanism, and prints nothing new |
| no policy kit resolves beside the asker | acts, and prints one NOTE line on stderr naming the key and `on` |
| the reader refuses, exit 2 or a `PolicyRefusal` | is absent, and prints the reader's own refusal line |
| any other value | is absent, and prints one line naming the key and the value |

The third row holds because the catalogue is this kit's: a repository without the kit has no switch
and keeps the mechanism. The fourth and fifth fail to the earlier behaviour, because a switch that
cannot be read must not loosen anything. `read_spec_audit_switch` in the unattended kit's driver is
the precedent for all three.

The call shapes, one per language, each passing the key as a literal so reader coverage,
`scan_reader_keys` in `check_policy.py`, counts it. A call may instead pass a name bound to the key
in the same file: a module constant, `resolve(KEY)` under a column-0 `KEY = "pass.fast-legs"` or
`readPolicy(KEY, { repo })` under a column-0 `const KEY = 'pass.fast-legs'`; a name bound inside a
Python function, `key = "pass.fast-legs"` or `source = "roles.effort." + slot`; or a Python `for`
over a tuple of literals, `for source in (f"roles.effort.{slot}", "roles.effort.default"):`. A key
passed through a name bound in another file, or returned by a call, reads as unread:

| Asker | Call | Policy kit found by |
|---|---|---|
| shell | `"$py" "$d/policy.py" get pass.fast-legs` | the asker kit's inline `resolve_kit_dir` |
| Python | a call whose first argument is the key literal, running `policy.py get` as a subprocess | the asker kit's inline `resolve_kit_dir` |
| JavaScript hook | `readPolicy('pass.fast-legs', { repo })` from `policy-mirror.js`, or `readPolicy(KEY, { repo })` under a column-0 `const KEY = '...'` | `resolveKitDir`, as the agent-cap hook's `resolvePolicyHelper` does |

With no `--rev` both readers take the landed revision, so a run cannot flip its own switch on its
branch, and a key set to `off` on a branch has no effect until it lands.

## The guard

The minimal guard: the shapes an agent's commit is admitted in, owner-only outside a live unattended
run's branch, and for the policy file inside it too unless the landed `policy-file.guard` opens that file
to a run (TOOL-dBoundRoles-95). It reads that one key, for that one admission, and `policy-file.proof`
not at all: `guard.py` imports no reader. The verdict it now serves is the loop kit's `guard.py --staged` (TOOL-dDeclaredLoop-2),
which reads both keys and the `floor` at the landed revision, refuses a change to the guard's own
switch off a live run's branch, and one to its keys on such a branch under `owner-only`, asks a change
record of every change, and runs this file as a subprocess for every shape it admits, so the raise, the
mirror's render and the run admission each have this one implementation; the loop kit calls its helpers, `derive_leaf_changes`,
`check_decisions_row`, `check_parent_sides` and `check_run_mandate` among them, in process. Where the
loop kit is not installed, this file is the verdict, alone. gov's `.githooks/pre-commit` carries the
block, above the legs; it runs the loop kit's guard wherever that resolves, this one where it does
not. The policy file's write path is the loop kit's `policy_edit.py`, and the hooks kit's write gate
denies a tool write to `.governance/policy.toml`, finding the path as `policy-mirror.js` exports it,
`POLICY_REL`. When a path
`guarded-paths.txt` lists at HEAD is staged, the block admits on the owner's terminal proof,
`[ -t 2 ]`, since git leaves a hook's stderr as the committer's; otherwise it runs
`guard.py --staged`, and any exit but 0 refuses, as does a tree whose tracked python resolver yields
no launcher, and a `guard.py` that resolves nowhere while `guarded-paths.txt` at HEAD, under the
declared `GOV_KITROOT`, lists a staged path: that refusal names every rung the resolver missed
(TOOL-dGroundRules-21 S21). A commit staging no listed path spawns no Python.

`guard.py --staged`, from the top level: the list at HEAD (none, or no HEAD: exit 0); the touched
set, `git diff --cached --no-renames` against it (empty: exit 0); while `MERGE_HEAD` resolves, a path
whose staged blob is its blob at HEAD or at `MERGE_HEAD` leaves the set, since a merge taking a side
writes nothing new. Then the mirror shape (TOOL-dGroundRules-19): `.governance/policy.json` leaves
the set when every input the staged mirror records is staged as HEAD holds it, each absent on both
sides counting as equal: the policy file, this kit's catalogue and each key of its `legacy_blobs`,
read from the mirror's own record, so an input the render adds needs no guard edit
(TOOL-dGroundRules-25 S19, S21); and its staged bytes are the stdout of `policy.py mirror --print` run
under the guard's own interpreter, a subprocess, so no reader is imported, compared as bytes. It prints
`policy-guard: admitted · .governance/policy.json · equals its render at HEAD`, and an emptied set
exits 0. Otherwise the mirror stays, refused with
`the mirror renders HEAD and its input <path> is staged changed: commit <path> first, then regenerate`, with
`differs from its render at HEAD`, or with the render's own refusal line. So an agent's catalogue or
policy change is one commit and its regenerated mirror the next. What remains must be exactly
`.governance/policy.toml`, modified, where:

- both sides parse as TOML, and exactly one leaf differs, present on both sides;
- that leaf is under `budgets`, neither `budgets.enforce` nor `budgets.pinned`, and its last segment
  is a file tracked at HEAD, so a class row such as `memory/builds/*/spec/` is no measured-file cap;
- both values are integers, booleans excluded, and the new one is larger;
- the text change is one old line replaced by comment lines and then one other line, one comment
  carrying `RAISED <old> -> <new>`;
- `memory/DECISIONS.md` is staged with at least one `- ` row added and no line removed.

**The rendered-paths shape** (TOOL-dBoundRoles-6 S2). `guarded-paths.txt` also names the roles kit's
renders: the role index `.claude/roles.json` and one `.claude/agents/<slot>.md` line per agent-true
role, since every reader of the list matches a staged path to a whole line. A touched set lying wholly
among those lines, with no other guarded path beside it, is admitted, printing
`policy-guard: admitted · <paths> · each equals its render: render_agents.py --check exits 0`, when
every such path is staged present and equal, carriage returns stripped, to its working-tree bytes, and
the roles kit's `render_agents.py --check`, found by `guard.py`'s inlined `resolve_kit_dir` and run
under the guard's own interpreter as a subprocess, exits 0 over the working tree. So the committed
renders are what the working tree's catalogue renders. A hand edit refuses with the check's drift
line, a deletion or a rename with `deleted or retyped`, a working tree moved after staging with
`the staged bytes are not its working-tree bytes`, and no roles kit with `no roles kit to re-render
it`; a render staged beside another guarded path leaves the shape and takes that path's refusal. An
agent file the list does not name, an adopter's own or a role's added after the list's last edit, is
not guarded: the list gains its line in the role's own commit. The loop kit's verdict reaches the
shape under every value of `policy-file.guard`, through its step that runs this file.

A change those conditions refuse is still admitted on a live run's branch (PLAY-dOrderedCharter-84),
asking for no decision row. `check_run_mandate(paths)` takes the guarded paths the caller would write and
reads `HEAD` alone, each step stopping at its first miss: the branch, `git symbolic-ref -q HEAD` (none: `HEAD is detached`);
the candidates, the run-state files `git grep -l` finds naming it over `:(glob)**/builds/*/RUN.md` at
`HEAD`, kept where `read_run_fact`'s `run-branch`, `refs/heads/` off, is the branch (none:
`no run-state file at HEAD names <branch> as its run-branch`), so a run-state file staged in the same
commit grants nothing; the terminal set, the `PHASES_TERMINAL="..."` line of each
`unattended.sh` at `HEAD` at any depth, parsed and never imported (none:
`no unattended driver at HEAD declares PHASES_TERMINAL, so no phase reads live`; more than one set, or
a token not `[A-Z]+`: `the PHASES_TERMINAL declarations at HEAD read <values>, not one set of phase
tokens`); and the phase, the first candidate in path order whose `phase` is a phase token outside
that set admitting (else, per candidate, `<path> names <branch> and its phase at HEAD, <PHASE>, is
terminal`, or `'<value>', is no phase token`). Where that run is live and `paths` holds the policy file,
however it changed and whatever stands beside it, one more read decides (TOOL-dBoundRoles-95):
`read_guard_value("policy-file.guard")` must answer a value in `RUN_WRITABLE`, `agents-with-reason` or
`agents-within-mandate`. It runs this kit's `policy.py get <key> --json` as a subprocess, once per
process, and answers the value the LANDED policy file sets, source `file` alone. An unset key is
`owner-only` whatever the working tree's catalogue gives as its default, and so is every `last-valid`
answer, whatever the older revision set (TOOL-dBoundRoles-96): while the landed file reads invalid, by
its own text or by a catalogue row or a cap census row moved in the working tree, the reason names the
invalid line. So neither a switch on the run's branch nor a moved default, row or census opens anything.
A reader that refuses answers no value, which admits nothing. The refusal is one reason,
`<run-state path>, phase <PHASE>, names this
branch, and policy-file.guard = <value> leaves .governance/policy.toml to the owner, who commits it from a
terminal (<why>)`, `does not read, so it` in place of `= <value>` where nothing was read; the other
guarded paths, committed apart, are admitted. The loop kit's guard and its `policy_edit.py set` call the
same two functions. `read_run_fact` follows the driver's `fact` grammar:
one trailing CR off each line, the `## Run facts` section to the next `## ` line, the first
`<key>:` line winning, leading spaces off the value. An admission prints
`policy-guard: admitted · <paths> · the run-branch of <run-state path>, phase <PHASE>`.

Exit 0 prints `policy-guard: admitted · budgets.<cap> <old> -> <new> · its change record attached`.
Exit 1 prints every failed condition as `policy-guard: refused · <path> · <why>`, then each reason no
run admits it as `policy-guard: no run admits it · <why>`, then one remedy line, which
names `git restore --staged --worktree` for the mirror, since the landing renders it with no hook
firing. Exit 2 is a git read that failed. It stops forgetting, not evasion: `--no-verify`, a pty
wrapper, a list line removed one commit before the change, another clone, a cherry-pick or rebase, a
guard file deleted from the working tree, and a run-state file committed naming the agent's own
branch with a live phase all pass it, as does each further limit `guard.py`'s header lists: this kit's
code edited in the working tree, the landed revision moved by hand, a merge taking an old
parent's blob, a value written while the key was open, and a run closing an opened key behind its own
change. The push-time bar does not re-judge authorship. The block is gov's own; the runbook's copy instructions do not carry it.

## The arms

| Arm | Reads | Finds |
|---|---|---|
| `arm_schema` | `.governance/policy.toml`, the catalogue | each problem `validate` finds: each key `check_value` refuses, each key no row matches |
| `arm_shape` | the catalogue | a set-valued row with no `empty`, `empty` on any other row, a missing required field, an unknown field, a literal default or a `usage` its own row refuses, a `usage` that does not parse |
| `arm_summaries` | the catalogue, the list, the list at the base | each `lists --check` finding |
| `arm_direction` | the catalogue | each `check_direction` finding; its population is the loop bound and deadline rows |
| `arm_on_invalid` | `.governance/policy.toml` as committed at HEAD, its history | the refusal `policy.py check` prints: an invalid file with no valid revision before it, or one whose last valid revision sets `policy-file.on-invalid = "refuse"`. A HEAD naming no commit, or holding no policy file, is announced (TOOL-dGroundRules-21 S15) |
| `arm_mirror_parity` | the working-tree `.governance/policy.json` against `render_mirror` at HEAD | a mirror that differs, named by its first difference, or one that is absent where HEAD carries the policy file or a mirror; otherwise, a HEAD naming no commit included, it is announced (TOOL-dGroundRules-21 S15) |
| `arm_mirror_landed` | `node policy-mirror.js get <key>` against the reader's `resolve`, for each key the policy file at the landed revision sets | a value the two answer differently, or one refusing where the other answers |
| `arm_mirror_readers` | the tracked `*.js`, `*.mjs`, `*.cjs`, `*.py`, `*.sh` and `.githooks/*` outside this kit, the memory root, `help/` and the self-tests | a file READING `policy.json`: a line, not a comment or a Python docstring, spelling `readFileSync`, `open(`, `cat` or `git show` followed on the line by the name, `arm_single_reader`'s row for the mirror (TOOL-dGroundRules-21 S18, S20) |
| `arm_legacy_homes` | the kit confs, the gate file and the house file, the `legacy-homes` ledger row at `memory/project/legacy-homes.txt` its govkit registration names, the list at the compare base | each `lists --check` report on the legacy homes, graded by the ledger factory; a refused read or registration. Where `check_legacy_graded` answers false, the census not `source`, no registration or no file at its home, it is not graded and says so |
| `arm_reader_coverage` | the catalogue's `owner` fields, each owner's build folder at the landed revision and, for an owner whose specs are not all terminal, its run records, their bases and the landing merges, read with the memory-tree kit's `tree_lib`, `gen_build_index`, `backlog` and `row_grammar` (`derive_landed_builds`), the tracked `*.py`, `*.js`, `*.mjs`, `*.cjs`, `*.sh` and `.githooks/*` outside the memory root, `help/`, tests and this checker (`derive_scanned_files`), and `unscanned-readers.txt` with `git ls-files` over its paths, and, for an owner with an unread, undeclared key, the status headers and `**Carries:** node:policy-key.<key>` lines of its tracked specs in the working tree, read with the memory-tree kit's `design_lib` (`read_key_carriers`) | each key whose owner build has landed, or that the branch adds over the compare base for an owner with a spec here (`read_added_keys`, TOOL-aPunctualDriver-4), that no call reads, no row of the list declares, and that no tracked spec of its owner carries or that has a carrier whose status is not `DEFERRED`, a key whose every carrier is `DEFERRED` printing a disposition line holding `every spec carrying it is DEFERRED`, not a finding (TOOL-aDeferredReader-1), and an added key a live unit carries printing `has no reader yet`, not a finding; a declared row the tree no longer supports, and a list line that is not a row, names no catalogue key or repeats one (TOOL-dLandedOwners-3); a refused landed revision, or a memory-tree kit that does not resolve, naming where the resolver looked (TOOL-dGroundRules-21 S26); a git read of reader coverage that fails, a Refusal naming the read (TOOL-dLandedOwners-4) |
| `arm_reader_join` | the catalogue's `owner` fields, the design view `load_design` reads from the repository's `DESIGN_*` keys, the `unnamed-keys` population at `memory/project/unnamed-keys.txt`, the list at the compare base | each `lists --check` finding on the population; a memory-tree kit that does not resolve, or a design refusal other than every `DESIGN_*` key blank. With every key blank, or where `check_legacy_graded` does not hold for the population, it is not graded and says so (KICK-dKeptSession-19, KICK-dKeptSession-69) |
| `arm_limits_readers` | the same tracked code files outside this kit, the memory root, `help/` and the self-tests | a file READING the template-size limits file by the same read shape, or naming `LIMITS_NAME`, `arm_single_reader`'s row for that file: `budgets.py` is its one reader (TOOL-dGroundRules-21 S20, S29) |
| `arm_kit_copies` | the same tracked code files and the self-tests, and the import statements of `policy.py` | a statement naming `policy.py` and at least one, not all, of the modules it imports from this kit, keyed `<file>:<line>` with the modules left out: a typed copy whose reader refuses every committed policy file. A statement is a Python logical line, or a line with its backslash continuations; a comment ends it, and a comment and a docstring are none. A typed list names every module in one statement, so a whole copy over several statements is a finding by design, and a copy by pattern leaves the kit's `kit.toml` out. JavaScript is not read. A `policy.py` importing fewer than two is one finding (TOOL-dFullSatchel-2, TOOL-dFullSatchel-3) |
| `arm_adapter_defaults` | the module-level `POLICY_DEFAULTS` table of each tracked Python file outside this kit, the memory root, `help/` and the self-tests, and the catalogue | a row whose value is not its catalogue row's `default`, a key no row with a default names, a row that is no literal and no constant of its module, a file that holds the name and does not parse (DEPL-dShippedRelease-125) |
| `arm_cap_census` | `caps.toml`, each row's enforcer, the requests the same tracked code makes, the limits file in the tree | a row whose enforcer is absent where it is graded (its `enforcer` path on the source tree, which holds the deployer's registry, its `installed` path in an adopter whose receipt names its `kit`, and nowhere in a tree holding neither, which announces it), asks the policy kit nothing, or never names it (a `limits:` row names it by subject), an outside row its enforcer requests a mode for, a row with no `budgets-cap-` case or a case with no row, a request naming no row, a limits row no census row names |
| `arm_purposes` | the catalogue's `[[key]]` and `[[namespace]]` rows, the `unpurposed-namespaces` population at `memory/project/unpurposed-namespaces.txt`, the list at the compare base, and `memory.map-purpose` through `resolve` at the landed revision | each `check_namespaces` finding: a `[[namespace]]` row naming no policy namespace, a name written twice, an empty or absent `purpose`, an unknown field; each `lists --check` finding on the population, so a new namespace that declares no purpose reds. The listed namespaces print as `policy purposes: <a> awaiting review · <names>`, no finding; where `check_legacy_graded` does not hold for the population it prints `policy purposes: unpurposed-namespaces.txt · not graded · <why>` and every unpurposed namespace awaits review (KICK-dKeptSession-69); any `memory.map-purpose` value but `review` prints that it is dTotalRecall's to arm and is graded as `review`, and a refused read prints a NOTE line and takes the catalogue default (KICK-dKeptSession-16) |
| `arm_presets` | `presets.toml` beside this kit, the catalogue, the loop kit's `loop.toml` `[[selects]]` rows and its `guard.py --expansion` | each `check_presets` finding, `preset.<name> · <key>`: a presettable key a shipped preset lacks, a key no presettable row matches or `never` names, a value its row refuses, a value equal to, or holding as a member, its row's derived default text, a review stage key one preset assigns and another lacks, a `standard` value off its row's default, a table the `preset` row's `of` lacks or a name with no table, a `never` entry naming no row, a `literal` that is not an array of strings or an entry naming no derived row `never` lacks (KICK-dKeptSession-33), a broken pair; then, per preset, the by-key half, a load refusal whose key and value no `[[selects]]` row names, and the row-named half, a row-named pair the expansion rule refuses and the load admits. A row-named pair the rule admits prints `presets-core-only · not graded · TOOL-dDeclaredLoop-2 S8 admits <value>`, no finding, until TOOL-dDeclaredLoop-101 (KICK-dKeptSession-1 S5) |

## The size caps

`budgets.py` (TOOL-dGroundRules-9) answers every size cap through one switch. `caps.toml` is the
census: each cap's name under `budgets.*`, its class (`switch`, or outside it as `consumer`,
`correctness` or `exempt`), its unit, its enforcer, its legacy home and whether it is a family, and
`ships = false` on a row whose enforcer the deployer's registry exempts, so no install holds it
(TOOL-dGroundRules-17); absent means `true`. An enforcer asks once per run, `budgets.py resolve <cap>[=legacy:<n>|=default:<n>]` from a shell or
`budgets.resolve_caps` from Python, handing in the value its own home holds; a `limits:` home, the
template-size limits file, is read by `budgets.py` alone at the landed revision. The answer's value is
the policy file's `budgets.<cap>` where it sets one, and a value held in both homes refuses. Its mode
is `refuse` where `budgets.pinned` names the cap or `budgets.enforce` is `refuse`, else `warn`: a
breach under `warn` prints `BUDGET WARN — <cap> · <subject> · <measured> <unit> over <value>` and
passes. `validate` calls `check_budgets`, which refuses a pin outside the switch or naming no row, and
a value naming no row, on a family cap, or not a non-negative integer; 0 is unchecked, as every
enforcer reads it and the census's homes hold it (TOOL-dGroundRules-21 S28). An enforcer with no
policy kit beside it refuses as before and says so once. ONE RULE FOR A REFUSED READER, kept in
`budgets.py` (S31): a refusal the reader makes inside `resolve_caps`, of the landed revision, of the
switch's keys or of a cap's value, gives the cap `mode = refuse`, its rule `the policy reader refused,
so a breach refuses as before`, and the CLI prints the refusal once, after its answers; a subject over
its cap refuses and is never read as `warn`. An unset cap's derived default is no such refusal: its
`DerivedDefault`, caught on the cap's value read alone, is no file value, so the cap keeps its home's
value and the pin's or the switch's mode (TOOL-dGroundRules-62). Where the landed revision's own read refuses, the cap's
value is the `legacy:` or `default:` value handed in, as the enforcer read it. The four shell
enforcers take the branch they take with no policy kit when no Python launcher resolves, and say so
once. help/size-caps.md is the user's page.

`arm_reader_coverage` (TOOL-dGroundRules-8) grades a key once its owner build has LANDED, as
`derive_landed_builds` reads it at the landed revision L `policy.py get` reads (TOOL-dLandedOwners-1).
A build has landed when either half holds. (1) The build folder `<memory root>/builds/<owner>/spec/`
holds at least one spec and every spec's status header is terminal, read with the memory-tree kit's
`tree_lib` (`HDR_RE`, `TERMINAL`, `read_blobs_at`, `parse_conf`). (2) For a build (1) leaves
unlanded, one of its run records at L, `RUN.md` or a rotated `RUN.LANDED.<8 hex>.md`, carries a
`base:` in its `## Run facts` that names a commit, `derive_run_kind` answers `build` at that base,
and a merge on L's first-parent history touches the build's `RUN.md` with the `RUN.md` at that merge
carrying the same base: the dTrackedAtlas build-state instrument's landing. `derive_run_kind` is
README rule 1, the test `unattended.sh`'s `check_spec_run` applies: `spec` when the base's
`BACKLOG.md` holds an open ask of the build and the README's `roster:units` pair a unit no spec
defines, else `build`. So a build run that carried a unit forward `DEFERRED` has landed, and a spec
run, which carries every unit `DEFERRED`, has not. Half 2 loads the run readers, `RUN_READER_MODULES`,
once per call, from the kit root it was given, at the first build that reaches it, after checking
that the memory-tree directory holds each one's `.py`, and hands them with `tree_lib` to every
`derive_run_kind` call, which resolves no kit of its own (TOOL-dLandedOwners-4); a missing file, a
failed import or a conf declaring no `FAMILIES` is a refusal. A git read of reader coverage that
fails, the scan's `rev-parse --show-prefix` and `ls-files` or the declared paths' `ls-files`, is a
Refusal naming the read (`read_git_or_refuse`), never an empty tree. It does not see a
landing this clone has not fetched, reads a merge touching `RUN.md` with a run's base for another
reason as that run's landing, lists no run record rotated outside the driver, and under
`BACKLOG_MODE="shards"` reads every run as build-kind. A key is READ where a tracked file passes it to a reader in one of
the shapes of `READER_SHAPES`, one row each: a call whose first argument is the key as a string
literal (`resolve("k")`, `mirror.get('k')`, the literal free to hold the other quotes) in a
`CALL_SUFFIXES` file, a `.py`, `.js`, `.mjs` or `.cjs` one, a key joined around a name inside a
quoted segment (`resolve('budgets."' + name + '"')`, read as `budgets."{name}"`), `policy.py get k` or the shim's `policy-shim.sh get k`,
the key optionally quoted, in a `.sh` file or under `.githooks/`, and, in a `CALL_SUFFIXES` file, a
call passing a bound name, `resolve(KEY)` (TOOL-dLandedOwners-2, TOOL-aDeferredReader-3). That row
matches zero-width at every call opening not preceded by a word character, `$` or `.`, or preceded
by `).`, so a call nested in another call's arguments is read on its own and
`require(helper).readPolicy(KEY, ...)` is read at `readPolicy`. Each argument that is a name or
`<keyword>=<name>` reads as every text a binding gives that name in the same file; the row's own
match never reads. Three bindings fill that map: `MODULE_CONSTANT`, a column-0 `NAME = "text"` line
or `const NAME = 'text'` in JavaScript, each form free to end in `;` and a `#` or `//` comment,
`const NAME = 'text'; // a comment`; and in a `.py` file `LOCAL_BINDING`, an indented
`name = "text"`, the literal free to carry an `f`, `r` or `b` prefix and a `#` comment to follow it,
`name = r"text"  # a comment`, or `name = "text" + other`, bound as `text{other}`; and `FOR_BINDING`, a one-line
`for name in (...):`, the name bound to each string literal of the tuple. A binding answers every
call in its file, in any function, and a `def` line naming a parameter of the same name. A key built by a `%s`
template in a `.py` file, `read("release.env.%s.%s" % (segment, fact), root)`, is read too where the template is the
call's first argument (`scan_template_keys`, DEPL-dShippedRelease-170). Its fixed parts are read as they stand. A hole
filled by a parameter reads as each string literal a call in the same file passes there, through a caller that passes
its own parameter on, and any other hole stands for a `<name>` segment alone. So `release.env.<environment>.engine` reads
where a call passes `"engine"`, and a key whose last part no call passes reds. The arm
does not check that a bound name reaches a reader, nor which of a name's bindings reaches the call,
and a binding inside a triple-quoted string binds as code does. A constant from another file, a name
returned by a call, a JavaScript `let`, `var`, `export const`, indented `const`, template-literal
binding or `for`, a list `[...]`, a tuple spanning lines, a join with the name first or with more
than one `+`, `+=`, and a call whose arguments span lines read as unread, and a constant passed to a
call that is no reader, `print(KEY)`, reads as a reader. A comment line never reads. A key with a `*`
or `<name>` segment reads where that segment is spelled as one quoted segment, which may hold `.` and
an interpolated name (`f'budgets."{cap}"'`), or as one run with no quote, space, `.`, `(` or `)`,
`"budgets.$cap"` say, unless the text spells another catalogue key exactly (TOOL-dGroundRules-21
S27). It prints `reader coverage: graded <n> of <m> catalogue key(s); landed owners: <slugs or
none>` on every run, and with nothing graded `reader coverage: graded 0, so this arm checked nothing
at <rev8>`; its population is the keys it graded, so before any Owner build lands the arm announces
`not graded`, never a finding (S5). A memory-tree kit that does not resolve from this kit's own
location is a refusal naming where the resolver looked, never "no build landed" (S26). It does not see a reader in another
language, or a key built at run time from parts in any other way, a template bound to a name first say, which reds as unread; and a call that only names
the key, in a message say, reads as a reader.

A key whose consumer sits outside the scanned code takes a declared disposition (TOOL-dLandedOwners-3):
a row of the authored `unscanned-readers.txt` in this kit's directory, `<key> <path> <reason>`, split
on the first two runs of whitespace, `#` lines and blank lines skipped, read by
`read_unscanned_readers` on every run. An absent list, as in every install, is no rows. The list's
shape is graded whether or not any key is: a line that is not a row
(`reader coverage: unscanned-readers.txt:<n> is not a row: a row is <key> <path> <reason>`), a key no
catalogue row names (`... names <key>, which no catalogue row names`) and a key on a second row
(`... declares <key> a second time, first at line <m>`) are each a finding, and the first row of a
duplicated key is the one kept; with nothing graded such a finding meets `run_arm`'s zero-population
finding, so a malformed list reds before any owner lands. A graded key with no reader that a row
declares is disposed, never counted as read, where its path is a tracked file, exact membership of
one `git ls-files` over the declared paths, that `derive_scanned_files`, the scan's own file
selection, does not select: the arm prints
`reader coverage: <key> (owner <owner>) declared outside the scan at <path>: <reason>` after the
summary line and records no finding. A declared graded key is a finding instead when the scan reads
it (`... is declared outside the scan, and the scan reads it: drop its row`), when its path is not a
tracked file (`... is declared read at <path>, which is not a tracked file`, a directory included),
or when its path is a file the scan reads (`... which the scan reads: give the scan its shape
instead`). It does not check that the declared file consumes the key or its value, nor the path of a
row whose owner has not landed, and a path cannot hold whitespace. Gov's list holds one row,
`deviation.approval`, which the dClosedLoop deviations instrument applies at the value
PLAY-dClosedLoop-4 fixed and no tracked code passes to a reader.

A key whose reader is specced and parked takes a deferred disposition (TOOL-aDeferredReader-1): a
graded key no call reads and no row declares is read against its owner's carriers, the tracked spec
files (`carrier-untracked`) of `<memory root>/builds/<owner>/spec/` that
`build_spec_file_re` matches (`carrier-unmatched-name`), each read from the working tree for its
status token and its unfenced (`carrier-fenced`) `**Carries:** node:policy-key.<key>` lines,
`parse_binding_lines` with `strict=False`, so a malformed line carries nothing and refuses nothing
(`carrier-malformed`). Where at least one spec carries the key and every carrier reads `DEFERRED`,
the arm prints
`reader coverage: <key> (owner <owner>) has no reader, and every spec carrying it is DEFERRED: <paths>`
after the summary line, the paths sorted and joined by `, ` (`carriers-both-deferred`), and records
no finding. No carrier, or a carrier with any other token, a header that does not parse included
(`carrier-unparsed-header`), leaves the `has no reader` finding. The header is read from the
spec's first five unfenced lines, the rule `gen_build_index.parse_spec_head` owns, so a fenced
status line is not the spec's status (`carrier-fenced-header`), and nor is one past the fifth
unfenced line (`carrier-late-header`). So the branch that moves a carrier
out of `DEFERRED` reds until it adds the reader. Carriers in another build are not read
(`carrier-other-build`), and an owner with no unread key is never read. Each name in parentheses is the
`reader-coverage-deferred` sub-case that reds when its rule is dropped (TOOL-aDeferredReader-2 S5).

A key the branch ADDS is graded before its owner lands (TOOL-aPunctualDriver-4), so the pass that adds it
hears what the bar would say after the merge. `read_added_keys` takes the catalogue's rows whose key the
catalogue at `resolve_compare_base` lacks (`added-on-main`), and whose owner has a tracked spec here
(`added-foreign-owner`). An adopter's kit update adds keys whose owners are gov's builds, so it grades
none of them. A key whose owner is misspelled is not graded either. Every run prints
`reader coverage: <n> key(s) added since <base8>` after the summary line, or
`reader coverage: no added key was graded: <why>` where no base answers, or the catalogue is absent there or
does not parse (`added-no-remote`, `added-no-catalogue`, `added-not-toml`, `added-not-utf8`). An added key
that is read, declared or deferred is answered as a landed one is
(`added-read`, `added-deferred`). One that a live unit will read is announced and is no finding
(`added-live-reader`): `derive_live_readers` keeps a carrier that is `OPEN`, `SPECCED`, `INPROGRESS` or
`BLOCKED`, and whose Files touched declares a path (`added-no-path`) and neither the catalogue nor a
directory above it. A pass that adds a key declares the catalogue, so its own spec never answers for its
key (`added-by-own-spec`, `added-under-own-directory`, `added-under-own-glob`). The line is
`reader coverage: <key> (owner <owner>, added since <base8>) has no reader yet, and a live unit carries it: <paths>`.
Anything else is a finding (`added-unread`, `added-closed-beside-deferred`), which names the three ways out:
`reader coverage: <key> (owner <owner>, added since <base8>) has no reader: ship its reader in this unit, or leave the row out and file an ask, or let a DEFERRED unit alone carry the key`.
A landed key keeps its own text, whether or not the branch added it. Each name in parentheses is a
`reader-coverage-added` sub-case.

`arm_on_invalid` is how an invalid file with no fallback reaches the push and landing gates: the
`policy check` leg carries no guard, so the pre-push bar and every landing run it on a push that
changes only the policy file.

The fixture's cases: one `schema-empty-<name>` per never-empty row, then `shape-no-empty`,
`shape-unknown-field`, `usage-out-of-set`, `summary-new-key`, `usage-new-key`, `list-grew`,
`direction-missing` (the first selected row loses its `direction`), `direction-new-bound` (a new
`retry-count` row `zz.loop` with none), `direction-wrong-value` (the first selected row declares
`raise-tightens`), `adopter-fresh-target`, an outcome case with no plant, below, and the reader's two
outcome cases. `reader-landed` builds a bare remote whose `main` sets `warn` and a clone whose
unpushed commit and working tree set `refuse`: `get` must print `warn`, `--rev HEAD` `refuse`, and
refuse an unknown key, a malformed key and a revision naming no commit; then a two-remote clone,
which refuses with `GOV_REMOTE` unset and reads the second remote with it set, and a remote-less
repository, which reads its local `main`. `reader-parsed` commits a policy file whose first line is
`touch <marker>`, which must refuse naming line 1, and one whose comments carry `$(touch <marker>)`
and a backticked `touch`, which must read its value; the marker must not exist after both.
`resolution-order` reads one repository per scenario at `--rev HEAD`: a file setting
`budgets.enforce = "refuse"` must read `refuse` from `file` and `runtime.agents-in-flight` its
default `6` as `not set in`; a commit with no file must read `warn` as `is absent at`; a file setting
only `preset = "strict"` must read `hooks.bypass` as `refused` from `preset`, the reason naming
`strict`, in `get` and as `preset strict at {rev}` in `mirror --print`, and `allowed` from `file`
once it sets `[hooks]` `bypass = "allowed"` too; a file declaring `[presets.ours]` extending
`strict` with `"hooks.bypass" = "allowed"` and naming `ours` must read that `allowed` and `strict`'s
`leases` `refuse`, each from `preset` naming `ours`; and a copy of this kit carrying `presets.py` and
no `presets.toml` must refuse the `strict` file's read with one line naming `presets.toml`, and,
its `budgets.enforce` row carrying no `default`, refuse that key, naming `catalogue.toml` and the
row. `preset-every-key` (KICK-dKeptSession-2) reads, per shipped preset, a repository whose file
sets only `preset = "<name>"` and one with no file, in process: every key the preset assigns must
read its value from `preset`, and every `never` key but `preset` as the absent file reads it, a
placeholder segment read at `fixture`. `on-invalid-classes` plants each failure class of the
invalid-file branch in its own repository, V a valid revision and C the one after it: an absent
file reads defaults; a malformed C after V reads V with source `last-valid` and `check` names the
fallback; a malformed revision with nothing before it refuses `get` and `check` naming its line,
and `arm_on_invalid` reds over it and goes green once the file is made valid; a missing key reads
its default; an out-of-set C and a C setting `runtime.agents-in-flite`, a key no row matches, read
V whole; V setting `policy-file.on-invalid = "refuse"` refuses a malformed C; and C setting that key
to `"never"` refuses every read after a V that sets `refuse`, and reads V after a V that sets
nothing. `on-invalid-strict` reads v2's `[presets]` table from the one `-architecture-v2.md` file in
the directory `--strict-from` names, keeps each key whose
`strict` cell its catalogue row admits as a value other than its default, names every excluded row
with why (no row, a placeholder key, a cell that is no value, the default, a dotted prefix of a kept
key), and reads each kept key at a malformed revision after a valid one setting them all: every read
must be strict's value from `last-valid`, and an empty population reds.

The fixture's repository also carries `consumer/consumer.js`, a tracked consumer that reads policy
through the helper, and the mirror rendered at its commit. `mirror-hand-edited` sets the working-tree
mirror's `runtime.agents-in-flight` to 8 with its blob ids kept, and `mirror-absent` deletes it: each
must red `arm_mirror_parity` naming the key, then `absent`. `mirror-direct-reader` makes the consumer
read the mirror with `readFileSync`, which must red `arm_mirror_readers` naming it. The outcome cases
copy `policy.py`, `policy-mirror.js` and `policy-shim.sh` into the kit copy and push a landed revision
L to a bare remote: `mirror-worktree-loosened` lands a limit of 2 with its fresh mirror and loosens
the working-tree mirror to 8, where a four-line fixture hook asked for 3 must refuse and the helper
print `2`; `mirror-stale-last-valid` lands 3 with the mirror rendered at 2, read as `3` from `file`
with a reason opening `mirror stale at`; `mirror-stale-refuse` lands the same under `refuse`, which
must refuse naming `.governance/policy.json:0` and red `arm_mirror_landed`; `mirror-absent-refuse`
lands no mirror, refused under `refuse` and read as the reader reads it under `last-valid`;
`mirror-linked-worktree` reads one fresh mirror from the primary checkout over a linked worktree and
from the worktree over the primary, both fresh, then from a separate clone, `mirror stale at`, from
the primary over a link outside the repository to its kit directory, fresh, and from the primary once
the preset store alone has landed a change, `mirror stale at` (TOOL-aKindredCheckout-1);
`mirror-landed-once` reads three keys and calls `readLandedRevision` in one process over a stale L, then
calls it over a linked worktree of the same repository, then reads a clone holding an earlier L whose
first lookup is refused: the shim's `landed` must start once for the first, once for the worktree's own
top and again after the refusal, each answer naming its own L (TOOL-aSharedAnswer-1). The first read of
the blob ids fails, so each `git cat-file` form must start twice over the repository, and `git rev-parse`
once for it and once for the kit's own directory. Two keys are read over the clone, whose landed revision
carries no mirror, and each `git cat-file` form must start twice there too, with the clone's id reads
answered with exit 0: an absent mirror is never kept (TOOL-aBusyIdler-2). Every
other outcome case must leave `arm_mirror_landed` green. `mirror-landed-parity` runs the shim's
`landed` beside `derive_landed_revision` in six states, with two remotes and `GOV_REMOTE`, two
without, one, none, none on `master`, and one on `master` with no remote HEAD: the same sha, or both
refusing with the same whole line, in each (TOOL-dGroundRules-73, TOOL-dGroundRules-80).
`mirror-commit-rewrite` runs `mirror --write` at a
commit, commits the mirror, and rewrites that commit with `git commit-tree` over its tree and
parents, once per reason kind (TOOL-dGroundRules-25 S1): a file setting the key, a file without it,
no file, and an invalid file over a valid ancestor, `last-valid`. `mirror --check` must print
`policy: mirror fresh` at both, each line naming its kind, and the helper, reading the
rewrite pushed as L, must name L's sha8 as the landed revision with no `{rev}` left.

The thirty-four `guard-*` cases copy `guard.py`, `guarded-paths.txt` and `policy.py` into the kit copy and commit a
policy file whose `[budgets]` table caps a tracked `.claude/skills/x/SKILL.md`, a key with slashes and
a leading dot, at 100, a tracked `small.md` at 50 and the spec folder's class row
`memory/builds/*/spec/` at 10 (TOOL-dGroundRules-21 S22), behind a
runtime table setting agents-in-flight to 4, then stage one plant each from
`GUARD_PLANTS` and judge `guard.py --staged` by its exit code and reasons. `guard-admits-raise`, that
dotted, slashed key to 120 with its `RAISED` comment and one decision row, must exit 0. Exit 1, naming the reason: `guard-lowered`, `guard-two-raised`,
`guard-class-row`, `guard-beside-change` (`budgets.enforce` set beside the raise),
`guard-beside-path` (a line added to `.governance/deploy.toml` beside it), `guard-no-record`,
`guard-no-argument`, `guard-no-row` (each naming only what is missing), `guard-other-paths` (the
mirror, the instruction manifest and `.governance/deploy.toml`, each alone), `guard-new-row`,
`guard-removed-row`, `guard-other-line` (a comment line added away from the cap
beside an argued raise), `guard-not-budgets` (`runtime.agents-in-flight` raised with its argument)
and `guard-not-a-count` (a cap set to a string); the mirror plant of `guard-other-paths`, a hand edit, must print
`differs from its render at HEAD`. `guard-merge-side` concludes a conflicted merge with the branch's
policy file, exit 0, then with a third text, exit 1. The mirror shape's three commit a catalogue row
and run `mirror --write`: `guard-mirror-render` stages the mirror alone, exit 0 printing
`equals its render at HEAD`; `guard-mirror-beside-catalogue` moves the row back into the index with
`git reset --soft HEAD~1` and stages the mirror beside it, exit 1 naming the catalogue as an input
`staged changed`; `guard-mirror-branch-green` does it on a branch, commits the admitted mirror, and
`mirror --check` at the new HEAD must print `policy: mirror fresh`. `guard-mirror-beside-conf` stages
`.agent-cap.conf` beside a mirror rendered at HEAD, and `guard-mirror-inputs-join` first commits a
render recording one input more than today's and stages that input beside its mirror: each must exit
1 naming the input (TOOL-dGroundRules-25 S19, S21). The live run's three (PLAY-dOrderedCharter-84),
`guard-run-live`, `guard-run-terminal` and `guard-run-other-branch`, stage the deploy and instructions
edits on a branch whose committed run-state record and driver decide, as `check_policy.py`'s header
states, and none stages the policy file. That file's own four (TOOL-dBoundRoles-95): `guard-run-policy`
stages it in each shape under a landed file that sets no `policy-file.guard`, and after a commit of the run
moving the key or the catalogue's default, then one moving the cap census or a catalogue row so that a
landed `owner-only` reads invalid over an older opened revision (TOOL-dBoundRoles-96), exit 1 each;
`guard-run-policy-open` exits 0 under each `RUN_WRITABLE` value as landed and, under `owner-only`, on the
argued raise; `guard-run-policy-merge` exits 0 on a merge taking the branch's side and 1 on a third text;
`guard-run-policy-reader` (TOOL-dBoundRoles-96) exits 1 on each output of a stub reader that is no answer,
and reads no value from a reader that does not start. The rendered-paths shape's six (TOOL-dBoundRoles-6
S2) commit a `.claude/roles.json`, which the copied list names, and stage one change of it, the
renderer a stub beside the kit copy where the guard's `resolve_kit_dir` probes, exiting as its `rc`
file says: `guard-render-admitted` exits 0 on a stub exiting 0, printing `each equals its render`;
`guard-render-drift` exits 1 naming the stub's drift line; `guard-render-unstaged` exits 1 on a working
tree moved after staging; `guard-render-deleted` on the index removed; `guard-render-no-kit` on no
renderer to find; and `guard-render-beside` on the index staged beside `.governance/deploy.toml`, which
leaves the shape. The hook block's arms are in gov's pre-commit suite.

`legacy-homes` is one outcome case over one repository per name in `LEGACY_CASES`, each a copy of `policy.py` with
gov's govkit registry under the copy's tool root, the memory-tree kit's `legacy_ledger.py`,
`coverage_join.py` and `backlog.py` beside it, a `.unattended.conf`, a gate file and a house file,
pushed to a bare remote with the list seeded; it prints `case <name>: red|green` and judges the
copy's `lists` verbs by exit code and exact reports: `today` green; `planted-row` a row typed for a
key no home holds, the unmeasured-row report naming it as one no scan finds; `growth` a conf key and
its row typed in `seeded`, the new-home report, and `lists --write` exiting 1 with the list
unchanged; `widened` the same row typed `widened:<record>`, green; `shrink` a conf key removed, the
unmeasured-row report, then green after `lists --write` with that row gone and every other line
byte-equal; `retrofit` a `_CUTOFF` and a `_PIN` key, green and unlisted; `unmarked` a gate key
`GATE_ENV_MARKS` lacks, red, and `lists --marks legacy-homes` printing it `unmarked`; `absent-homes`
no gate or house file, green with one announce line for each; `withheld` the list deleted at its
home, the shape of every tree but gov's, green with the not-graded line and no report
(TOOL-dGroundRules-76); `drain-merge` two branches each draining one of two adjacent rows, merged with
`merge.rows.driver` configured and the list's `merge=rows` attribute, both rows gone and no conflict
marker. Each copy's list is seeded by the copy's `legacy_ledger.py seed --population legacy-homes`,
which runs the registration's seed argv against the copy, since `lists --write` never creates one.

`legacy-homes-present` and `budgets-ships-join` (TOOL-dGroundRules-17) read only this kit and its
source repository, so they hold on gov's tree. The first reads gov's govkit registry and reds one
that does not register `legacy-homes` once with its home a file, or a `legacy-homes.txt` in this
kit's directory (TOOL-dWitnessedBar-20), or a `kit.toml` whose `project-owned` rules do not include
`unscanned-readers.txt` (TOOL-dLandedOwners-4): an absent list is an announcement in the arm, so this
case is what reds a list deleted or unregistered on gov's tree. The second reads
`<tool-root>/govkit/registry.toml` and reds, naming the row, a census row whose
`ships = false` disagrees either way with the registry's `[[exempt]]` paths, an exempt directory
covering every enforcer under it, and a registry that exempts no census enforcer.

`settings-after-charter` (TOOL-aLighterUnit-4) reads this kit's descriptor and the playbook kit's, and reds a
settings row whose stage is not later than that of the row writing `AGENTS.md`.

`census-adopter-receipt` (TOOL-dGroundRules-22) is an outcome case over one scratch repository: a
planted receipt whose `kits` names `policy`, `memory-tree` and `kickoff-manifest` and whose `prefix`
is not gov's tool root, each of those kits' census enforcers at its `installed` path, and no
deployer. `arm_cap_census` must print `line-length · kit check-line-length not installed` and no
finding; it must red naming `manifest-bytes` and its installed path once the planted
`manifest-check.sh` is deleted, and read green again once it is restored.

`census-receiptless-target` (TOOL-dGroundRules-29) is an outcome case over one scratch repository
holding no receipt and no `<tool-root>/govkit/registry.toml`: `arm_cap_census` must print one `not installed`
or `not shipped` line per census row and no finding; with this kit's registry copied in under its
tool root it must print no announce line and a finding for every row, each enforcer absent there.
`budgets-census-join` copies the registry in too, since its repository stands for gov's tree.

`census-source-receipt` (TOOL-dSafePassage-103) is an outcome case over one scratch repository
holding this kit's registry under its tool root and a source-mode receipt, the keys govkit's
source-mode update writes. The case's tree tracks that registry and holds the list's home, an empty
file at the `home` of its `legacy-homes` registration, read from the scratch tree, so
`check_legacy_graded` can answer true (TOOL-dWitnessedBar-20). `derive_census_tree` must answer
`source` at that tool root and `check_legacy_graded` true; with the receipt's `mode` removed the
tree must read as an adopter and the list not graded; with the registry deleted the derivation must refuse naming the receipt; and
with two registries in the window it must raise the search's own Refusal naming both.

`reader-coverage` is one outcome case over one repository per case, each a kit copy whose catalogue holds
the planted key `fixture.planted`, a spec under `memory/builds/bPlanted/spec/` and the case's planted
files, pushed to a bare remote; it judges `check_reader_coverage` by the key it reds and the count it
grades, printing `case <name>: red|green`. Red: `landed-no-reader` (the spec `CLOSED` at the landed
revision, no consumer), `not-a-reader` (the key named only in a `.md` file, a `*.test.sh`, a `.py`
comment line, a copy of `check_policy.py`, the JSON mirror and the catalogue), `history-not-tree`
(`CLOSED` landed, `OPEN` in the working tree), `pattern-only-sibling` (`fixture.*` red while the
only call names its sibling `fixture.exact`), `reader-template` (DEPL-dShippedRelease-170: of three keys
under one `%s` template, the one whose last part no call passes)
and `constant-unread` (TOOL-dLandedOwners-2: a column-0
`KEY` named only in a message tuple, `resolve(KEY)` in a file binding no `KEY`, and, TOOL-aDeferredReader-3,
`"%s".format(KEY)`, a method opened after a quote and `.`). Green: `unlanded` (`OPEN` landed), `no-build` (owner
`bAbsent`, no build folder) and `tree-not-history` (`OPEN` landed, `CLOSED` in the working tree), each
grading nothing and printing the announce line; `reader-python`, `reader-cli`, `reader-shim` and `reader-js`, one
shape each; `pattern-read` (`policy.py get "fixture.$name"` reads `fixture.*`); and `reader-constant`
(a column-0 `KEY` passed to a call nested in another call's arguments); and, each plant its key's
only read (TOOL-aDeferredReader-3), `reader-js-constant` (a column-0 JavaScript `const KEY` passed
as `require(helper).readPolicy(KEY, ...)`), `reader-js-constant-commented` (the same `const KEY` line
ending in `;` and a `//` comment), `reader-local` (a function-local `key` passed to a call),
`reader-local-prefixed` (the local `key = r"fixture.planted"  # the key`, an `r` prefix and a `#` comment),
`reader-local-joined` (`key = "fixture." + name` reads `fixture.<name>`) and `reader-for-tuple`
(`for key in (f"fixture.{slot}", "fixture.planted"):`, the key the tuple's second literal).

`reader-coverage-declared` (TOOL-dLandedOwners-3) is one outcome case over eight repositories, each
`reader-coverage`'s repository for `fixture.planted` with the case's list written to
`unscanned-readers.txt` in the kit copy; the planted instrument is
`memory/builds/bPlanted/build/instrument.py`. It judges `check_reader_coverage` by its findings, its
graded count and its stdout, printing `case <name>: red|green`. Green: `declared-outside` (the
instrument tracked, the list a `#` line, a blank line and the key's row at the instrument) grades 1
key and prints the disposition line, and `declared-unlanded` (`OPEN` landed) grades nothing and
prints the announce line. Red, each with its one finding: `declared-and-read` (a `consumer.py` call
reads the key too), `declared-untracked` (no instrument planted), `declared-scanned` (the row names
`consumer.py`, a file the scan reads), `declared-unknown` (the row names `fixture.absent`) and
`declared-twice` (the row twice); `declared-malformed` (the row with no reason) reds as the line that
is not a row and as `has no reader`.

`reader-coverage-carried` (TOOL-dLandedOwners-1) is one outcome case over one repository per
sub-case of `RC_CARRIED`, each a
kit copy whose catalogue holds `fixture.planted` owned by `bPlanted` with no consumer, a
`.memory-tree.conf` declaring `FAMILIES`, and `tree_lib.py` with each of `RUN_READER_MODULES` copied
untracked beside it. The base commit B on main holds the build README's `roster:units` pair; a branch
`run` commits `RUN.md`, `base: <B>`, with the spec edits, merged into main with `--no-ff` and pushed.
It judges `check_reader_coverage`, printing `case <name>: red|green`: `carried-landed` (units 1 and 2
specced at B, unit 1 `CLOSED` and unit 2 `DEFERRED` on `run`) grades 1 key and reds it;
`spec-run-landed` (an open ask and unit 2 unspecced at B, both `DEFERRED` on `run`), `run-unlanded`
(`run` fast-forwarded, so no merge touches `RUN.md`) and `base-unresolved` (the `base:` forty `e`
characters) grade nothing and print the announce line; `kit-modules-absent` (`tree_lib.py` alone
beside the kit copy) refuses, naming the memory-tree kit, `gen_build_index.py` and the kit copy's
memory-tree directory. Five more give each arm of the landed predicate a case that fails without it
(TOOL-dLandedOwners-4): `kit-root-threaded`, `carried-landed`'s repository judged with
check_policy's and policy's `resolve_kit_dir` both refusing every root but the kit copy's, grades 1
key and reds it, so a module resolved from any other root, the `design_lib` load included, reads as
a Refusal; `landing-other-base`, whose run record at L carries
the landing merge itself while the only merge touching `RUN.md` carries B, grades nothing;
`rotated-landed`, whose record at L is `RUN.LANDED.<B's first 8 hex>.md` alone, grades 1 key and
reds it; `disposed-ask-landed` (an ask and the `WONTDO` row disposing of it at B, unit 2 unspecced,
both units `DEFERRED` on `run`) and `roster-specced-landed` (an open ask at B with every roster unit
specced) each grade 1 key and red it.

`reader-coverage-added` (TOOL-aPunctualDriver-4) is one outcome case over one repository per sub-case of
`RC_ADDED`: `reader-coverage`'s repository, its owner build not landed, then a branch whose commit adds
`fixture.planted` to the catalogue with the sub-case's carriers. It judges the count graded, the count the
added line prints, the finding with its three ways out, and the announcement or the disposition. Each
sub-case of `RC_UNCOMPARED` adds the key over a main no catalogue is read from, and is judged by 0 keys
graded, no finding and the one line that gives its reason. A kit in no repository has no sub-case.

The minors batch's cases (TOOL-dGroundRules-21), each an outcome case: `adopter-suite` runs
`adopt-policy.test.sh`, a pass only at exit 0 with its closing count naming an arm passed and none
failed, an absent suite or a bash that cannot see it a `WRONG` (TOOL-dGroundRules-25 S29);
`on-invalid-utf16` reads V's value from `last-valid` at a C written as UTF-16LE, its reason holding
`not UTF-8`; `on-invalid-bom` reads a valid file written with a UTF-8 BOM as its own value, source
`file` (TOOL-dGroundRules-25 S30); `on-invalid-shallow` asserts its `file://` clone prints
`is-shallow-repository true`, refuses `history is shallow` there and falls back in a full one; `resolution-derived-default` refuses `get` on a row
whose default is `{ derived = "x" }` and renders a mirror without it; `mirror-stale-legacy` reads a
conf-only landing's mirror STALE; `mirror-shim-exit-one` refuses, naming the status, a shim exiting 1
and one killed by a signal; `mirror-absent-adopter` announces the parity and on-invalid arms over a
HEAD carrying neither file and over no commit; `legacy-homes-main-dropped` reports no new legacy home
on a branch opened before main dropped a key; `reader-coverage-relocated` grades the landed owner at
a tool root unlike gov's, then refuses naming where the resolver looked once `tree_lib.py` is gone;
`reader-quoted-pattern` reads `budgets.*` through `resolve(f'budgets."{cap}"')` and through a joined
quoted segment; `limit-settings-elsewhere` renders and grades the file `GOV_SETTINGS_JSON` names,
and a hard link to it keeps the old bytes while the file is a new inode with no temporary left
(TOOL-dGroundRules-25 S33); `limit-settings-env-stale` runs a copy of the run-gates kit's
`regen.py --check` with the variable naming a fresh scratch file over a stale tracked one, which must
exit non-zero naming `.claude/settings.json`, and a variable naming a directory refuses (S32);
`limit-hook-settings-malformed` and `limit-hook-reader-throws` deny with exit 2 naming the file or the
step, and a cwd in no checkout too; `limit-fresh-target-spawn` admits an adopter's first spawn after
`--scaffold`; `budgets-zero-cap` reads a cap of 0 as valid and unchecked; `budgets-reader-refused`
refuses over a ladder refusal, saying it once, and with no launcher; `limits-reader-docstring` leaves
a docstring and a comment unread and reds a line that opens the file.

`limit-hook-landed-unread` (TOOL-dGroundRules-73) moves the limit fixture to `master` and sends one
Workflow call through rule 7 four times: with no remote it must deny naming `refs/heads/main` and
`export GOV_DEFAULT_BRANCH=<branch>`, and admit under `GOV_DEFAULT_BRANCH=master`; pushed to one bare
remote with no remote HEAD it must deny naming that remote's `main` and `git remote set-head`, and
admit after `git remote set-head <remote> -a`. Neither denial may name `settings --write`.

The second minors batch's cases (TOOL-dGroundRules-25), each an outcome case:
`legacy-homes-withheld-install` runs `govkit.py plan` over a target the deployer is about to install,
then `apply`, and checks every withheld file, each name the `project-owned` rules of `kit.toml`
include (TOOL-dLandedOwners-4): the plan must hold each as one `ORDER [project-owned]` row and as no
write or `SIDE` row, and no row naming `legacy-homes.txt`, since that list lives outside every kit
(TOOL-dWitnessedBar-20); after `apply` the target holds no withheld file, the receipt must hold this
kit, and a `kit.toml` withholding nothing is a `WRONG` (S9);
`census-default-adopter` installs this kit, its `requires` closure and `kickoff-manifest` with the
answers that entry asks for and no `check-line-length`, and `arm_cap_census` must announce
`kit check-line-length not installed`, grade `manifest-bytes` at the receipt's destination and find
nothing (S12); `arms-empty-declared` reds an `ARMS` row declaring no `empty` or no reason (S26); and
`arms-empty-target` runs `--repo` over a target with one committed README, where `arm_schema`,
`arm_reader_coverage` and `arm_mirror_readers` must print `not graded`, then over its scaffold, where
`arm_schema` must grade the scaffold's keys with no finding (S27).

The two end-to-end cases of the pass legs and the red-fix lane (TOOL-aNimbleMend-12), each an outcome
case run by `run_pass_lane_case` and each printing one line per step. `pass-and-lane-adopter` installs
this kit, `run-gates`, `agent-cap` and `memory-tree` into a fresh target, writes what its adopter
writes by hand (the routed path, the leg manifest and its conf key, one build folder with one spec)
and observes, in order: the adapter's empty-list line before any row carries the pass-leg field; the
write gate refusing a product write while no red is open; a pass commit that breaks the planted leg
recorded `fail` in the run record and the gate ledger; the gate admitting the same write with the
lane's one witness line; the refusal byte for byte the first one with `bar.inline-red-fixes` off; a fix
commit carrying `Red-fix:` beside `Pass: none` inside the lane's limits; the leg `ok` and the lane
closed again; the fix's record written by the record door and joined, none owed; the commit grader
counting `1 red-fix` over the pushed range, and listing the fix commit as `names no unit` with the key
off; and, with `pass.fast-legs` off, the adapter exiting 0 and printing nothing with the run record
and the ledger hashing as before. `pass-and-lane-gov` runs the same order in a clone of the tree under
test, under gov's own conf, role index, policy file and mirror, with one planted row as the whole
pass-leg list; it drops the adapter's empty list and the grader's two steps, and adds the harness
template's `PASS_LEGS` naming the invocation the steps run and the gate refusing a role that declares
no product write while the red is open. Neither observes an arm a building unit owns, one of gov's
real legs red, the harness or a role agent's refusal at the hooks, the derivation's own list, or that
the unchanged path kept the base commit's bytes: each comparison is between two outputs of the built
tree. Both run the adapter under `GATE_REGEN_CHECK=0`, since the runner's freshness preflight refuses
a pass-leg field the derivation rule did not write, so neither observes that preflight.

## Each arm in an adopter

The `policy check` leg ships, so every arm in `ARMS` runs in an adopter's tree as well as in gov's.
The table says what each one grades there. `check_policy.py --fixture adopter-fresh-target` joins its
first column to `ARMS` both ways, so an arm added with no row reds as unlisted and a row whose arm
left reds as stale. The same case installs this kit the way an adopter gets it: a fresh `git init`
with a `.governance/deploy.toml`, committed once, then `govkit.py apply` with this kit and the closure
of its `kit.toml` `requires`, each read as a registry id through the deployer's registry, never as a
home, with `run-gates` selected too (TOOL-dGroundRules-25 S6, S7). The deployer installs its checkout's HEAD, so the case runs the
`govkit.py` of a scratch clone whose HEAD commits the working tree under test, and prints
`installing from snapshot <sha8> of the working tree over HEAD <sha8>`; an uncommitted edit is graded,
and the source's object store gains nothing. A refused `apply`, a failed snapshot step, or a `govkit.py`
absent from the snapshot's tool root, reds the case. This case's, `legacy-homes-withheld-install`'s and
`census-default-adopter`'s deployer runs all go through `run_govkit`, which refuses a snapshot root equal
to the source's own, so no case can grade the tree under test's HEAD, and `govkit-source-root-refused`
observes that refusal (TOOL-dGroundRules-27). Every file under the target's tool root must be a path the receipt records, and every engine or
seed row of the receipt must be present, and no withheld file installed, each name the
`project-owned` rules of `kit.toml` include (S5, TOOL-dLandedOwners-4). The case then
runs the installed adopter, `adopt-policy.sh --scaffold`, which must exit 0 printing `mirror deferred`
and write no mirror (TOOL-dGroundRules-31), and `--check` with the install staged; it
commits the install, re-runs the memory-tree adopter, which seeds its conf and stops on its first run,
and `--scaffold`, which renders the mirror once its inputs are committed, and the installed
`policy.py mirror --check`, exit 0, commits both, runs `--check`
again and then the installed `regen.py --check`, the bar's preflight, which must exit 0 (S7); and a
last `--check` with an adopter-written `legacy-homes.txt` at the installed kit's directory (S11).
Every `--check` must exit 0, and every arm must print a graded line with no finding or an announce line,
`policy-check: <arm> · not graded · <why>`. Over the scaffolded target `arm_schema` must grade the
scaffold's keys and `arm_mirror_readers` the memory-tree kit's staged code files, each with no
finding, `arm_reader_coverage` must print `not graded`, and `arm_legacy_homes`
`not graded · the list is gov's own`; and an `Arm` planted with a population of
0 must print one finding under `finding` and `not graded` under `announce` (TOOL-dGroundRules-21 S5).
The last column opens with the arm's `empty`, the choice its `ARMS` row declares with its reason,
and the case reds a row whose opening word differs from it (TOOL-dGroundRules-25 S8).

| Arm | In an adopter it grades | When its subject is absent |
|---|---|---|
| `arm_schema` | the target's `.governance/policy.toml`, each key against the installed catalogue | announce: no policy file, or one setting no key, is a population of 0 and a legal state before `--scaffold`, so it prints `not graded` (TOOL-dGroundRules-21 S5); a file that does not parse or decode is a finding |
| `arm_shape` | the installed kit's catalogue, row by row | finding: the catalogue ships in the kit, and one that does not read or parse reds |
| `arm_summaries` | the installed shrink-only list against the installed catalogue, and against the list at the target's compare base | finding: a finding per row an absent list owes; no remote or no fetched ref is no base, which its line says, and the catalogue alone is compared |
| `arm_direction` | the installed catalogue's loop bound and deadline rows | finding: the catalogue ships in the kit, and one that does not read or parse reds |
| `arm_on_invalid` | the target's `.governance/policy.toml` as committed at HEAD, against the installed catalogue | finding: its population is HEAD, never 0; an absent file at HEAD, which reads defaults, and a HEAD that names no commit, before the first commit, are announced `not graded` (TOOL-dGroundRules-21 S15) |
| `arm_mirror_parity` | the target's `.governance/policy.json` against its render at HEAD | finding: an absent mirror reds where HEAD carries a policy file or a mirror; where HEAD carries neither, before the first landing renders one, or names no commit, it is announced `not graded` (TOOL-dGroundRules-21 S15) |
| `arm_mirror_landed` | the installed helper against the reader, for each key the target's policy file sets at its landed revision | announce: a landed revision that does not resolve, as before a first landing or on a target whose first branch is not `main`, or one whose policy file sets no key, is a legal state, so it prints `not graded` (TOOL-dGroundRules-25 S26) |
| `arm_mirror_readers` | the target's tracked code outside the installed kit, its memory root, `help/` and the self-tests, for a read of the mirror | announce: a target with no tracked code is a population of 0, a legal state, so it prints `not graded` (TOOL-dGroundRules-21 S5) |
| `arm_legacy_homes` | nothing: `legacy-homes.txt` is gov's own list, a ledger row under gov's memory tree that gov's govkit registry registers and no descriptor ships (TOOL-dWitnessedBar-20) | finding: a list that derives no row is a zero population; with no list at its home, no registration, or wherever the tree holds an adopter's install receipt, any but gov's source-mode one (TOOL-dSafePassage-103), a receipt `derive_census_tree` answers `invalid` included (TOOL-dGroundRules-32 S11), it is announced: `policy-check: arm_legacy_homes · not graded · the list is gov's own and is withheld from installs; …`, and `lists --write` never creates it. `govkit plan` shows no row for the list, and the list is not the adopter's to author (TOOL-dGroundRules-25 S11) |
| `arm_reader_coverage` | each installed catalogue key whose owner build has landed in the target, or that the target's branch adds for a build with a spec there, against the target's tracked code | announce: before any owner build lands it grades 0 keys and prints `not graded` (TOOL-dGroundRules-21 S5), and a landed revision that does not resolve is announced too (TOOL-dGroundRules-25 S26); a memory-tree kit that does not resolve is a finding naming why |
| `arm_reader_join` | nothing: the `unnamed-keys` population, the catalogue keys no clause on their owner build's row of the design view names (KICK-dKeptSession-19), is gov's own ledger, which no kit ships, and an adopter's conf leaves every `DESIGN_*` key blank | announce: with every `DESIGN_*` key blank, or in any tree but gov's source tree, it prints `policy-check: arm_reader_join · not graded · <why>`. In gov's tree it grades the population as `policy.py lists --check` does and prints `<n> of <m> catalogue key(s) named on their owner's row · population unnamed-keys · <note>` |
| `arm_limits_readers` | the target's tracked code outside the installed kit, its memory root, `help/` and the self-tests, for a second reader of the template-size limits file | announce: a target with no tracked code is a population of 0, a legal state, so it prints `not graded` (TOOL-dGroundRules-25 S26) |
| `arm_kit_copies` | the target's tracked code outside the installed kit, its memory root and `help/`, the self-tests included, for a typed copy of the kit's files that leaves out a module `policy.py` imports; JavaScript is not read, and a file the install receipt records as `engine`, another installed kit's, is left out and counted | announce: a target with no tracked code is a population of 0, a legal state, so it prints `not graded` (TOOL-dFullSatchel-2) |
| `arm_adapter_defaults` | the defaults each installed kit holds of its own, in a `POLICY_DEFAULTS` table, against the installed catalogue | announce: a target where no kit holds one is a population of 0, a legal state, so it prints `not graded` |
| `arm_cap_census` | the installed cap census against the target, by one of four answers (TOOL-dGroundRules-29, TOOL-dGroundRules-32 S11): the target's `.governance/install.json` makes it an adopter, and each shipped row whose `kit` its `kits` names is graded at its `installed` path, `{prefix}` read as its `prefix`; a source-mode receipt, gov's own, its top-level `mode` being `source`, reads as no receipt does, and with no registry beside it is the one finding, naming the receipt (TOOL-dSafePassage-103); with no receipt, exactly one `<tool-root>/govkit/registry.toml` with the tool root 0 to 2 deep makes it gov's source tree, each row graded at its `enforcer`, `{prefix}` read as that tool root, since no install carries the deployer's registry; neither receipt nor registry makes it unadopted, every row announced and none graded; a receipt whose `kits` is not a list of strings, or whose `prefix` opens with `/` or `\`, names a drive or holds a `..` segment, makes it `invalid`, no row graded; the requests its tracked code makes, and the limits file's rows | finding: a census that reads no row is a zero population; two or more `<tool-root>/govkit/registry.toml` with no receipt is a finding naming each, never a guessed root; the rows are graded by what ships (TOOL-dGroundRules-17, TOOL-dGroundRules-22): a `ships = false` row is announced, `cap census: <name> · enforcer not shipped`; a row whose `kit` the receipt's `kits` lacks, or any shipped row of an unadopted tree, is announced, `cap census: <name> · kit <kit> not installed`; an installed kit's enforcer absent at `installed` is a finding naming that path; a receipt that does not parse is a finding naming it; under `invalid` the one finding is `.governance/install.json: its <field> is not of the shape the deployer writes` |
| `arm_purposes` | the installed catalogue's `[[namespace]]` rows against the namespaces its dotted keys derive | finding: the catalogue ships in the kit, so its dotted keys always derive a namespace; the `unpurposed-namespaces` population is gov's own ledger, which no kit ships, so the arm prints `policy purposes: unpurposed-namespaces.txt · not graded · <why>` and every unpurposed namespace prints `awaiting review` (KICK-dKeptSession-69), and `memory.map-purpose` reads as `review` until dTotalRecall lands it (KICK-dKeptSession-16) |
| `arm_presets` | the installed kit's `presets.toml` against the installed catalogue, then each preset's load through the installed loop kit's `guard.py --expansion` | finding: the presets ship in the kit, so a store holding no preset is a zero population and one that does not read or parse reds; where the loop kit does not resolve, as in a target installing none, both load halves print `not graded · the loop kit does not resolve` and neither is a finding (KICK-dKeptSession-1 §8 F7) |

## The adopter

`bash <prefix>/policy/adopt-policy.sh --scaffold --preset <name> [--target <repo>]` writes
`.governance/policy.toml` from `policy.py scaffold --preset <name>` only where no file exists, and
says "kept" otherwise: the file is the repository's own from its first write. `kit.toml`'s `[adopt]`
argv passes `--preset {preset}`, so `govkit intake` asks for the preset and records it under the
target's `[answers]` (KICK-dKeptSession-4 S1). With no file and no `--preset` it refuses, exit 2,
before any write. Over a kept file, `--preset` runs `policy.py scaffold --preset <name> --kept
<file>`, which prints the kept-file line where the file's preset is not the answer and rewrites
nothing; its exit 2, an unknown or unresolved name, ends the adopter before any render (S3). Kept or
written, it then renders the harness's settings,
`policy.py settings --write`, and then the JSON mirror, `policy.py mirror --write`
(TOOL-dGroundRules-25 S7), wherever HEAD resolves, so an adopter's first spawn passes rule 7 without a
render by hand and its bar's preflight finds the mirror; with no commit yet it prints one line naming
the re-run. While an input the mirror records is uncommitted, as on install day, the mirror's
`uncommitted changes` refusal is deferred, one line
`adopt-policy: mirror deferred · <input> has uncommitted changes · commit, then re-run --scaffold`,
and every other refusal of it stands (TOOL-dGroundRules-31). `kit.toml`'s
`[[regenerate]]` runs the same verb on every update unless GOVKIT_RERENDER=0 is exported
(TOOL-dGroundRules-21 S37). `--check [--target
<repo>]` runs `check_policy.py --repo`. Each refusal of the adopter, a `.governance` that cannot be
made, a scaffold that cannot be written, a settings render that fails and a mirror refusal that is
no `uncommitted changes`, is armed by `adopt-policy.test.sh`,
which the case `adopter-suite` runs, and `ARMS_FLOORS` holds its census. The `policy check` leg ships
to adopters; `policy fixtures` is gov's own.

## What this kit does not check

It proves each file key is a value its row admits and each row is well formed. It does not prove a
row's `allowed` and `default` say what the design means: that is the build's acceptance probe, which
compares the catalogue with the design's table. No consumer reads the file yet, so a valid value
changes no behaviour until a later unit re-points its consumer.
