<!-- gov:kit unattended@1.172 -->
# The unattended-run kit

The binding contract is not here. It is `UNATTENDED-PROTOCOL.md` together with
`UNATTENDED-VERBS.md`, both installed under the project's memory root by this kit's adopter. This
file covers only what a reader cannot get from those: what the adopter installs, and which of those
artifacts are generated rather than copied.

## What the adopter installs

Run `adopt-unattended.sh` from this directory; `--check` verifies without writing and is a gate leg.

| artifact | how it is produced |
|---|---|
| the `unattended` Skill | **rendered** from `SKILL.template.md` + `.unattended.conf`: a ROUTER, size-gated, into the verb carrier's `The paths, in order` section |
| the protocol | copied from `PROTOCOL.template.md` |
| the verb carrier | copied from `VERBS.template.md` |
| the playbook template | copied from `PLAYBOOK-TEMPLATE.template.md` |
| the playbook **fixture** | **rendered** from `playbook.fixture.template.md` |
| the fixture **records** | **rendered** from `fixture-record-one.template.md` and its sibling |

Copied artifacts carry no placeholder, so rendering them would be a second spelling of `cat`. The
rendered ones do carry placeholders, and for them a render is the only correct install.

**A kit declares the outputs its generators write, and check 23 reads the declarations.** Each is a
`[[generated]]` table in the kit's `kit.toml`, every key at column 0 as a double-quoted string:
`path` (tokens `{memory_root}`, `{map_root}` and `{kit}` only), `generator` (a file beside the
descriptor), `why`, and an optional `when` of one of two forms: `"<conf>:<KEY>=<value>"` applies the
row only when that repo-root conf assigns exactly that value, and `"exists:<path>"` only when that
path exists under the repo root, its `{prefix}`, `{kit}`, `{memory_root}` and `{map_root}` resolved
as run-gates' `regen.py` resolves them (TOOL-dWitnessedBar-54). An `exists:` path that is empty,
left holding another token, absolute (`/…`, `X:…`) or holding a `..` segment, and a `when` of
neither form, is refused by govkit selfcheck and by `regen.py`, and the shell reader names it on
stderr with its descriptor and its `when` and skips the row (TOOL-dWitnessedBar-62). An `exists:`
path absent from the tree is a silent skip, as a false conf `when` is: the row does not apply.
govkit selfcheck refuses any other shape for the four keys, because the shell reader would mangle
or drop it. A row may also carry `write` and
`check`, argv arrays, and `stage`, an integer, all three or none, at column 0: the shell reader
ignores them, and the run-gates kit's `regen.py` reads them to regenerate the output or prove it
fresh before a bar (that kit's README, "Generated outputs"; TOOL-aPrimedIndex-1).
`GENERATED_INDEXES` in `.unattended.conf` only ADDS pairs to these (`TOOL-aWindowedPass-4`).

**One hook line is yours to wire, and no kit ships it.** Add
`bash <kit>/unattended.sh --check-commit "$1"` to your own `commit-msg` hook, ahead of anything that
exits early, and let exit 1 block the commit while any other exit lets it through. It refuses an
open pass's commit that stages a path outside its declaration where something holds that path, and
admits any other such path with a line naming it (`TOOL-aWindowedPass-3`, `TOOL-aCountedHours-38`). This
repo's `.githooks/commit-msg` is the reference; it is not shipped because a hook file is copied whole
and would overwrite yours. Its limits: a `--no-verify` commit
skips it, `Pass: none` is taken at its word, and check 23 grades both at the close.

**The same hook refuses a pass commit without its unit's brief row** (`TOOL-aPunctualBrief-1`), since the
`brief-recorded` leg reads the row at that commit, and only a row already stamped by then can settle it
later. `brief_row.py at <slug> <unit>` is the one Python reader of a brief row: it answers over the index
git hands the hook, or over `--tree <commit>`, and exits 0 for a row that is usable or not owed, 1 for one that is neither, 2 where it
could not tell. The refusal prints one of two repairs. A row left out of the commit: stage the run record by
name, and commit without naming paths. Any other: run `--brief`, stage the run record and the brief, and commit
again without naming paths. At exit 2 the commit goes through with a line saying the brief row was not checked. A commit in a pass worktree
is not asked, because no run record names its branch.

**One predicate says whether an undeclared path is held** (`TOOL-aCountedHours-38`): `check_path_held` in
`lib-unattended.sh`. A path is held by `SHARED_RECORDS`, by another open pass that declared it, or as the
generator of an index another open pass declared, letter case ignored where `core.ignorecase` is true.
`--dispatch` takes a `--writes` path only in the spelling git uses. `--check-commit`, `pass-tree.sh --merge` and check 23
each ask it, so a write admitted at the commit is not counted at the close: check 23 prints it as
`UNHELD` and leaves it out of `UNDECLARED_WRITE_BUDGET`. The merge and check 23 also count a path the
run's branch changed while the pass ran in its own tree. A git read that fails refuses the commit or the
merge, and counts at the close. A record whose base does not resolve is not
asked, and every undeclared write of it is counted.

**A pass's own deviation records need no declaration** (`TOOL-dFreeFlow-2`). Under the policy key
`build.divergence: proceed-recorded` a typed builder records each spec mismatch as a deviation record,
`<build>/build/<date>-build-<unit>-deviation-<n>.md`, in its pass commit. The library predicate
`check_deviation_path` admits exactly the pass's own unit's records in its own build, the build being
the folder of the run-state file, and `--check-commit`, check 23 and `pass_commit` each ask it beside
their brief-row subtraction, so the commit check, the close and the pass selector forgive one set;
check 23 prints a `report` line naming each record it excluded. It admits under both key values, and
reads no git and no file, so it does not check that the file is a well-formed record: the memory
hygiene leg and the deviation join grade that. A unit harness call whose `roles` names a `builder`
also carries `divergence`, the value `policy.py get build.divergence` prints, as the verbs guide says.

**`--plan <slug> --paths` names the units a run may start now** (`TOOL-aCountedHours-39`), on one `start:`
line, for a build whose run-state file is live. At most two are in flight, the open passes counted. A READY
unit is kept out by an unfinished unit of an earlier order, a `consumes-from` producer that is not finished, no declared
path, or a path that an open pass or the other unit holds by `check_path_held`. The paths are the spec's
Files touched and the suite of each `New arm:` line, read through the memory-tree kit; without that kit the
line reads `start: none · unreadable: <why>`. It is not a permit: `--dispatch` still decides.

**Parallel passes come back through `pass-tree.sh`** (`TOOL-aTwinnedPass-2`), which the main loop runs
in the run's own tree, paired with the unit harness's `passBase` key. `--merge <slug> --pass <unit>
--branch <branch> --from <sha>` takes the branch the harness returned and the commit that key carried,
merges it `--no-ff` with a `Pass: none` merge commit whose second parent is the pass commit, resolves
only a conflict on an effective generated output or a gen-region-only change, refuses a held path the
pass did not declare before it starts, re-renders the outputs
over the merge as it will be committed, so a renderer that reads the committed revision, as the policy
mirror does, reads the pass's inputs, and takes the pass's worktree and branch away; `--remove <slug> --branch <branch>` takes away those of
a pass that committed nothing. The tool writes no python bytecode, so a merge leaves no `__pycache__/`
for the next one's clean-tree check to refuse. It finds `regen.py` beside the run-gates kit, and
without it announces the skip and merges what the resolution left. Its header states the order the
main loop runs it in.

**Why the verb entries are not in the protocol.** The move was a BYTE decision and is recorded as
one. That document had reached its cap EXACTLY, and a contract with no room left to state its next
rule has stopped being amendable — which is a failure mode of the contract, not of whoever wrote the
rule that would not fit. The sentence lived in the protocol itself until `TOOL-dDerivedDocket-3`
needed the bytes; it is the kit's own history rather than a rule any run follows, so it belongs
here, where nothing is capped.

**One Skill placeholder is probed rather than read.** The Skill names the memory-tree kit's
`migrate_backlog.py` by path, and the conf stamp that kit's index generator, so the adopter needs the
directory that kit sits in, found by its `gotchas.py`. An adopter may install the memory-tree kit flat in its tool root, so the adopter takes the first TRACKED of the
nested and the flat spelling, and refuses when git tracks neither. Nothing is written in that case.
`MEMORY_TREE_DIR=<dir>` in the environment overrides the probe, and it must name a directory whose
`gotchas.py` is tracked. The review-harness kit's build harness probes for the same directory the
same way.

**The Skill's harness citations resolve through the install receipt first** (`TOOL-dRenderedAnchor-6`).
Its `{{TOOL_ROOT}}<home>/<file>` citations name the review-harness kit's build harness and the child
it hands out, and govkit homes that kit by its entry id, so the tool root plus gov's home for them
names nothing in an adopter. The adopter derives them with `derive_kit_paths` over the Skill's
template, the receipt row first, and applies each held one whole before the plain `{{TOOL_ROOT}}`.
`--check` derives the same way, so it grades exactly what a render writes. A harness the
review-harness kit's hand render has not written yet is not held, so run this adopter after that
render; run before it, `--check` reads the Skill out of sync and names the re-render.
A held citation whose path is empty or holds a character outside `[A-Za-z0-9._/+@-]` is refused at
exit 2, in both modes and before anything is written, with one line naming the citation and its
path (`TOOL-dRenderedAnchor-7`): the Skill tells an agent to run it, where a space splits the
command. Fix the install receipt row that places it.

## The fixture is rendered, and this is the one thing to know about it

`playbook.fixture.md` is a **generated artifact**. Do not edit it — edit
`playbook.fixture.template.md` and re-run the adopter, or `--check` reds.

It became rendered in `TOOL-dRetiredFork-12`. Before that it shipped verbatim with this kit's own
directory spelled out five times in its `outputs`, `grain`, `records` and `legs`, so an adopter who
installed the kit anywhere other than the default prefix got a fixture describing a tree they did
not have: `check-playbook.sh` exited 1, reported both pieces as unrecorded, and the suite above it
could not follow a variable the fixture did not have.

**It carries exactly ONE token, `KIT_DIR`**, and deliberately not a second. All five spellings sat
under this kit's own directory, so one token covers every one of them. `TOOL_ROOT` is *not*
declared here and must not be: only the memory-tree kit's adopter computes that value, so declaring
it would ship an unresolved `{{TOOL_ROOT}}` brace to every adopter of this one.

**The fixture RECORDS are rendered with it.** Each is named for the piece it describes with `/`
written as `~`, so the prefix lives in their filenames as well as their bodies, and the adopter
derives both from the same value it renders the body with. This kit's own two copies are withheld
from every install, so nothing arrives under a foreign prefix and nothing is renamed over anything —
which is what the rename this replaced did to a target's own copy on every update. A record whose
body names a piece the tree does not hold is an orphan record to `check-playbook.sh` — coverage
nobody has.

**An unresolved token is a refusal, and no file is written.** Catching it at `--check` time alone
would still leave a rendered artifact on disk carrying a literal brace, and something reads that
file before anything runs `--check`.

## The act is refused at the tool call, not only forbidden

`gate-guard.js` is a `PreToolUse` hook on
`Bash|PowerShell|AskUserQuestion|mcp__ccd_turn__wrap_up`, the runtime kit's since
`TOOL-dWellOiledMachine-28` with `stop-guard.js`, `stall-recorder.js` and `mail-notice.js` (see
`help/runtime.md`), wired by `gate-guard.fragment.json` through the settings merger as a pack that
`check-wiring.sh` grades. While the run-state record on the CURRENT branch
is in any phase before `VERIFYING`, it exits 2 on a command that would run the flagged bar
(`GATE_FULL=` or `GATE_SELFTESTS=` with a non-empty value) or a self-test suite (a word ending
`run-selftests.sh`, `run-unattended-gates.sh`, `.test.sh` or `selftest.py` at command position,
`bash -c` bodies included). It also refuses a script the gate manifest declares a suite by cost:
a `chunk = selftests` leg of the `gate-legs.json` in the directory above the kit, run in a
direct-check form (`--selftest`, `--fixture` or a bare `fixture` word) and with a `ceiling`
above the direct-check bound the hook exports. A leg above the bound with no such word in its argv,
a bare `python <script>`, is refused too, where its script is the word the command runs and the words
from there on are the leg's whole argv, so `cat` or `git add` of that script passes. For a
direct-check form, any word of a simple command may name the leg's
script, whatever launcher stands in front of it, with `\` folded to `/`, case ignored and leading
`./` taken off, by a trailing path in either direction: the script under a longer path and its
bare file name after a `cd` both do. A shorter spelling that still reaches that word is refused,
and so is one whose option value differs from the leg's; a longer one, or one with another option
name, a single fixture case say, is the direct check and passes, as does every leg
at or under the bound and every such script the manifest does not declare. A word ends at a glued
`>` or `<`, so a redirection hides neither this form nor a suite word. The gaps this row keeps:
two files that share a file name, or a trailing path, read alike; an unquoted mention of a script
and its direct-check word at an argument position reads as a run; a bare script behind a launcher
the hook does not skip (`"$PY"`, `python -u -B`, an `if`) walks past; a path assembled at run time, a
module name after `-m` with no path, and a python heredoc walk past it; a spelling whose option
name differs from the leg's is read as scoped, whatever the script does with it; a redirection
carrying `&` ahead of the direct-check word cuts the command there (`<script> 2>&1 --selftest`),
so the script and its word fall into two commands though bash runs the suite; a suite the
manifest does not declare, or declares in another chunk, is not seen, and the manifest is read
uncommitted. The spec lint's bar join holds the same rule for the direct-check forms alone, so it
reads no bare script, and it reads these spellings the hook does not: a redirection carrying `&`
ahead of the direct-check word, a glued variable prefix (`${DIR}<script>`), a quoted mention, a quoted operator character before a redirection
(`'&'>x.log`, `'>'>x.log`), which this row keeps as an argument, and a `bash -c` body inside
another. The
read-only verbs — `--list`, `--check`, `--rank`, `--help`, `--render` — pass, the
plain bar passes, and a quoted mention of any shape is invisible. It keys the record to the branch
through the `run-branch:` fact `--preflight` writes on both anchors (protocol fact 13), falling
back to `branch-ref:` for a record written before that fact existed, and it fails open on every
unreadable input. Its suite, `gate-guard.test.sh`, is withheld like the others and runs at
`VERIFYING`; the predicate's coverage over real usage is the corpus probe in the build record of
`TOOL-aDeferredBar-3`.

The same hook refuses an unattended run's QUESTION (`TOOL-aOrientedCast-22`). An `AskUserQuestion`
call exits 2 when a run-state record leased to the payload's `session_id` — its `session:` fact,
read through `run-lease.js` — is in a phase outside `LANDED` and `ABORTED`, `HELD` included, and
the run is not finished. A lease is finished when the driver's `--liveness` reads TERMINAL
(`TOOL-aOrientedCast-24`), read through `stop-guard.js`'s own reader, so the two hooks ask one
question and get one answer; any other verdict denies and is named, and a liveness that cannot be
read leaves the recorded phase standing and says so. The deny names the run, its phase, liveness and
record, and `unattended.sh --park` with the question and its option labels quoted from the payload,
once with `--pick` for a fork the run decides and once with `--withheld <class>` for an act of the
protocol's "What still waits for the owner" (`TOOL-dSettledFork-2`);
at `FINISHED-UNSTAMPED` it names `unattended.sh --landed` instead, the one act left. It keys on the
session, not the branch, so an owner's attended session in the same checkout holds no lease and may
still ask. The desktop app's `mcp__ccd_turn__wrap_up` is refused the same way when it asks: a
non-empty `ask`, quoted in the deny, or `blocked: true`; a wrap_up carrying only its `recap` passes
(`TOOL-aMutedBox-1`). The hook's `ASK_TOOLS` maps each question tool to that predicate, and its
suite holds the matcher equal to `TOOLS` plus those names. It does not judge whether the question is
one the protocol lets the run decide, and it fires only where the harness routes the tool through
`PreToolUse`, which the suite cannot see because it feeds the hook its payload directly: whether the
app routes a wrap_up there is unverified. The widened matcher reaches every session from its
next tool call, one already running included, because the harness re-reads the hooks settings on
each call (measured 2026-08-10, and recorded as a bug class in the memory tree).

At `VERIFYING` or `LANDING` the same hook GRANTS a touched kit's slow suite (`TOOL-dEarlyRed-4`),
so the close runs the suites it owes with no typed `slow suites:` line. On a suite command, a word
ending `.test.sh` or `selftest.py` or a manifest leg's script word, it resolves the word against
the payload's `cwd` to a file inside the repository, and grants it when the file carries
`check_suite_grant`, the nearest `kit.toml` above it marks a kit, `git diff --name-only <base>
HEAD -- <kit dir>` prints a line, `checkSuiteOwned` finds the file tracked at HEAD with no tracked
path outside its kit sharing its file name (`TOOL-dEarlyRed-12`; the block keys a grant by name, so
a shared name such as `selftest.py` keeps needing the owner's line), and the payload's `session_id`
has the block's shape. The run's branch, phase and base come from the driver's grant authority,
`<git common dir>/suite-grants/runs/<slug>`: `write_grant_authority` writes its `run-branch:`,
`phase:` and `base:` lines at `--phase`, `--close` and a take-over that releases a hold, under a
path scratch-guard already refuses to an agent's write, and the hook grants for a record only when
those three equal the record's own, the branch is the worktree's and the phase is `VERIFYING` or
`LANDING`. The `<base>` above is the one the authority file holds, so a hand-written `RUN.md`
grants nothing; a failed write prints one `unattended: grant authority` line and the verb goes on.
The grant is one line, `<epoch> TAB <session> TAB <file name>`, appended to
`<git common dir>/suite-grants/<session>.tsv`, the file the block reads, and the hook prints
`gate-guard: granted <name> to session <id> — kit <dir> touched since <base> at <phase>` on stderr
and exits 0. Every other suite still needs the owner's line: a runner of many kits' suites, a suite
with no kit above it, an untouched kit's suite. Before `VERIFYING` the deny fires first and nothing
is granted. It does not check that the session it grants is the one the suite reads, that the kit's
diff is the unit's rather than a merge's, a suite launched through a path assembled at run time or
outside the payload's `cwd` tree, or that the session holds the run's lease. A grant lives the
block's twelve hours in that session. `help/slow-suites.md` is the page.

The driver's `--pay-leg <slug> --leg "<leg name>"` verb (`TOOL-dSettledFork-5`) pays a held leg a
red-fix record of the run's range names `OWED` or `RED`: at `VERIFYING` or `LANDING`, on a tracked tree
equal to `HEAD`, it runs the leg's manifest argv under its ceiling through `run_bounded` and writes one
row to the worktree's gate ledger in the bar's nine-field form, so `seen red-fix` then reads it `SEEN`
or `RED`. It refuses a leg no record names, a leg the plain bar runs, and a tree that moved during the
run; a suite's exit 77 writes no row and the verb exits 77. The move into VERIFYING names the paying
command once per held leg. `gate-guard.js` treats the verb's command as a suite command:
`resolvePaidLeg` reads the `--leg` value from `gate-legs.json` beside the driver's kit and hands the
suite's path to the grant above, on its conditions. Before any grant `readSuiteRefusal` reads the
owner's `suite-grants/refusals.log`, which scratch-guard writes from a typed `no slow suites`; while
the last row for the session or the branch refuses, the hook grants nothing and prints one
`gate-guard: no grant` line, and a log that does not read refuses too.

`govkit update` and `govkit apply` wire every fragment an install lands, before the kit's own
`[check]` runs, through the target's `settings-merge.py` (a required kit since 1.33); a verify
rollback unwires what that run added. `GOVKIT_RERENDER=0` declines the step and says so.

## Two things the validity gate does not treat as playbooks

`check-playbook.sh` grades every tracked markdown carrying a `step_selector` and a `toml` block,
minus two exclusions. `PLAYBOOK-TEMPLATE.md` is the canon, whose values are a specimen. And **any
`*.template.md`** is excluded for the same reason one level up: a template for a rendered artifact
necessarily carries unresolved braces, so grading one reds on a target that is not meant to resolve
until render time. That second exclusion was widened from the first the moment a second template
existed.

## Two arguments moved out of the protocol's section 2

`TOOL-dDerivedDocket-22` needed protocol bytes for the derived terminal, and it funded them by moving
the REASONING behind two section 2 rules here, where nothing is capped. Both RULES stay in the
protocol: the roster at landing is frozen by `--landed` alone (by `--close` under `in-place`), and
facts 5-7 and 9-11 are evidence that is never read back as an input. What follows is why.

**Why the roster is frozen at landing.** While a run is LIVE the unit list derives from the build
README, which cannot go stale between reads. But a FINISHED record must still say which units the
run covered, and that README is mutable: a later build adding a unit would change a landed run's
answer retroactively. Freezing the ids keeps a terminal record a record.

**Why the evidence facts are never inputs.** A verb branching on the recorded anchor kind would take
a security decision from a value its subject wrote, the class this kit has been burned by three
times; the derivation is monotone instead. They exist so a party outside this process can re-derive
the pin without trusting a byte the run wrote, which is the only form of verification §9 concludes
actually binds.

**Why the local anchor is the exception.** Under `ANCHOR_SCOPE="local"` (`TOOL-aHomedAnchor-1`) the
recorded `base:` IS the input: the run started from local history with no push, so no observation
off this node exists to derive one from. The driver still refuses a base off HEAD's history and a
run that built nothing, and the leg admits such a BASE only when the conf at the remote's
default-branch tip declares `local`, a byte the run cannot write without landing.

## Why `brief-recorded` anchors on the build commit

`TOOL-dDerivedDocket-28` needed a protocol key-table row for `PROCMON_CMD` and funded it by moving
the ARGUMENT out of the `BRIEF_RECORDED_CUTOFF` row. The rule is this: the leg reads the brief row at
the build commit and NOT at its first parent. Why, unlike its `PASS_ORDER_CUTOFF` sibling: `--brief`
STAGES its row, so the row lands in the same commit as the pass, and a first-parent anchor would red
the CONFORMING runs. The two terms are jointly satisfiable — a spec in an earlier commit, the brief
row alongside the code.

**What history settles** (`TOOL-aPunctualBrief-3`). A row can be written in time and committed a commit late, and the
pick can be a records commit. Neither can be repaired afterwards, so each once cost an exception row. Now the leg
hands every violation to one `brief_row.py settle` call before it reads the exception list:

| The answer | When | The leg |
|---|---|---|
| `late` | the unit's newest row stamped at or before the build commit, in the record at HEAD or a retired one, joins at that commit | counts the unit, and names it on the `SETTLED BY A LATE ROW` line |
| `misread` | the build commit has one parent, no `Pass:` value, and wrote only under the memory root; and the first later commit with the unit in its `Pass:` value and a path outside the build's folder is good, by its own row or a late one, and no commit between the two that is untrailered, or says `Pass: none`, names the unit and wrote outside the memory root | counts the unit, and prints both commits on a `GRADED AT ITS PASS COMMIT` line |
| `stands` | neither | reads the exception list, then reds |

An older row that joins does not rescue a newer one that moved. The leg takes a row's stamp on trust, as it takes the
run's base and phase. A settled unit the exception list still names is a stale row: the leg reds and says to delete it. So an
adopter's first whole-history run after the update can red once, naming each row to delete. A `settle` call that
fails, or leaves a violation out, is exit 2.

## The process ledger — why the driver's death defines an orphan

Every command the driver starts is recorded by identity in a per-slug ledger, and only a recorded
process whose driver is gone is reaped (`UNATTENDED-STOPS.md` §14 is the rule). Two narrower
definitions were rejected. "Any recorded process alive" kills the bar a background `--close` is
still waiting on. "Recorded under a different keepalive id" never reaps a same-session orphan, which
is the case that was observed: the harness killed the driver mid-bar and the session lived on.
Matching by command line was rejected outright, because five of the six same-named processes one run
found belonged to another repository. The driver never kills the pid itself either: a bare `kill -9`
on a tree's top left every descendant alive, and a native process ignores the MSYS signal, which is
why the declared reaper walks leaves first and verifies by a second census.

## Why `RECALL_CLI` and `MAP_CLI` are declarations

Both name a repo-relative path in `.unattended.conf` rather than carrying one in the driver, and the
argument for that form lives here rather than in the protocol's key table, which states what each key
IS. A kit literal in shipped bytes resolves to nothing in a tree installed at another prefix — the
carried-prefix ratchet reds on exactly that. `MAP_CLI` is a declaration for the same reason its sibling
is one. It names the codebase-map kit's house index, `<prefix>/codebase-map/house_index.py`, and it is
the declaration that the map is adopted: where it names a file, `reuse-probed` runs it as
`house_index.py --graded-scouts <slug>` and counts a record graded `matched`, `searched` or `stale`, the
grade the slot renders, so a record with no `## Matches` section, no `**Index:**` line, or an index naming
no commit here does not count (`TOOL-dLinkedLibrary-116`); where it is blank the item takes its announced
skip. The stale-dossier list reads `map_diff.py` as the file beside it. `reuse-probed` reads no query
log, so no Definition-of-Done item reads `RECALL_CLI` any more (`TOOL-dLinkedLibrary-3`).

## The resume tick — the runtime kit's

The tick and its suite moved to the runtime kit (`TOOL-dWellOiledMachine-28` S4); its registration
lines, its HELD restart and the forwarder this kit keeps at `resume-tick.sh` are in the runtime kit's
README and on the help page `help/runtime.md`, section "The unattended kit dissolved". The forwarder
runs the runtime kit's tick with every argument, so a task registered at this path keeps ticking
until `install.deprecation-window` closes over the upgrade step `runtime/resume-tick-to-runtime`.

## The sidecar

`<git-dir>/unattended/` is where the keepalive actors write, and it is the WORKTREE's git dir,
never the common dir, because a run lives in one worktree. Four kinds, one file per run each:
`stop.<slug>.log`, one JSON line per stop the stop-guard decided (unit 3); `resume.<slug>.log`, one
attempt line per tick, with the launcher `resume.<slug>.<utc>.sh` and its `.out` beside it (unit 5).
Those two are append-only and never tracked; read by `--liveness`, `--status`, `--landed` and the tick.
The stall-recorder no longer writes `stall.<slug>.log` here: each API-error end it sees is one
`class=stall` line keyed `session=`, `slug=` and `error=` in the runtime kit's journal
(`runlog/runtime.log`), and `--liveness` prints the slug's newest as `last-stall:`
(`TOOL-dWellOiledMachine-34` S7). An old `stall.<slug>.log` is read by nothing and may be deleted.
The third, `liveness.<slug>.json`, is the stop-guard's cache of the driver's `--liveness` stdout
(`TOOL-aLightenedLoop-5`): one entry, rewritten whole, keyed on a hash of every input that verdict
reads, a LIVE entry expiring before a fresh read could say STALE. Only the stop-guard reads it, and
`STOP_GUARD_LIVENESS_CACHE=off` in the hook's environment stops it being read or written.
The fourth, `mail-notice.<slug>.log`, is the notice stamp (`KICK-dKeptSession-21`): rewritten whole by
`--mail notice` after every notice that fetched, its first line the `mailbox.notice` and
`mailbox.fetch-seconds` values that notice read and the bash that ran it, then one line per unread
message; its mtime is the age of the build's local mail copy. Only the `mail-notice.js` hook reads it,
at every tool call, and its `<stamp>.fetching` marker beside it lasts for one detached fetch: a notice
that fetched, an `off` notice and a `--local` notice remove it, and a notice whose fetch failed keeps
it, touched at its end, so the hook starts no fetch until it is twice `mailbox.fetch-seconds` old
(`KICK-dKeptSession-79`).

## The bar `--close` runs

The bar runs only over a Definition of Done whose other items are met (`TOOL-dLeanLanding-4`).
`check_dod_items` judges every item but `gates-green`, the one item that reads the bar's result or its
writes, before the bar. Where one is unmet the close prints each unmet item with the text and remedy
it always printed, then one line, `unattended: --close refused before the merge bar — <n>
Definition-of-Done item(s) above are unmet, so the bar did not run and gates-green was not judged;
nothing was written. Meet them, then close again`, then the drift delta, and exits 1. It writes no
`gates-run` fact, stages nothing and parks nothing. Where every one is met, the bar runs and every
item is judged again after it, so nothing the early pass met is trusted after the bar; a met item
announces itself in that second pass only. An overridden item is skipped by both passes and parked
once, and a close that overrides `gates-green` runs one pass, as before. A met close judges the slow
items twice: `asks-disposed` starts the ask generator once more, and `reuse-probed` runs
`--graded-scouts` once more.

`gates-green` runs `GATE_CMD` under a run id the driver pins, attributes a red against the tip the
remote advertises, and hands the bar the inherited-red policy it read at that tip. It then reads that
bar's own run record: an inherited-only red is met under `land`, the kit default, at any age; it
parks as the `inherited-red` hold under a declared `park`; and it files an ask for each inherited leg
once `ASKS_CMD` is declared, at SEV BLOCKER for a leg older than the age bound
(`TOOL-dUnstuckLanding-16`). After the bar, on every return code, it also reads the daily scheduled
held job of the workflow `HELD_CI_WORKFLOW` names and files one HIGH ask per red held suite the same
way, reusing an OPEN one in any build. Every reuse lookup of a close, for a held suite, an inherited
leg, a flaky, contended, pin or deviation ask, reads the declared generator's live listing,
`ASKS_CMD --tsv` with no `--ready`, once, and scans every tracked `BACKLOG.md` once in one `awk`;
both reads are held in the driver's shell and dropped by every write to a `BACKLOG.md`, so the next
lookup reads the tree as it then stands (`TOOL-dLeanLanding-1`). A write still reads its own ask back
through `--ready`. A listing that does not read, empty, refused, malformed or miscounted, prints one
line, `<prefix>: the declared ask generator's listing did not read, so each candidate is read back
alone, as before: <why>`, and each candidate is then read back alone through `--ready`, so it never
files a duplicate. The contract is `UNATTENDED-STOPS.md`. One residual moved here from the protocol's §3 when
that arm grew its decision table (`TOOL-dDerivedDocket-24`): two runs CLOSING together in one clone
contend on the bar's turnstile. Where the project declares a profile, the queue wait has its own term
in the bar's backstop and the second run waits it out; where it does not, the wait is charged
against `GATE_BOUND`, so the second can fail `gates-green` for contention.

`--close` renders its own views (`write_close_views`, `TOOL-aSelfIndexedClose-1`): once its record is staged,
it re-renders the generated views through the memory-tree generator and stages what moved, before its own
commit under `in-place` and before it names the commit the operator owes under `primary`. It never reads
`memory.staged-render`, so it does so with that key off and leans on no hook. A render input with an
unstaged change stops the render and not the close: one line names the input and the repair, and the exit
does not move. A missing or failing generator, and a stage git refuses, read the same way, the last with the
staging of the named paths as its repair. The pre-commit hook still grades the commit and decides. Under
`in-place`, a re-close that changed no byte of the record renders nothing.

After a clean `--close` or `--abort`, the driver writes that call's END line itself and then renders
the run record through the runlog kit, re-renders the index and stages both (`TOOL-aMendedFleet-63`);
under `in-place` the close commits them. A miss is one line, and no exit moves.

The close is decided at `VERIFYING`, so the move into that phase, and a resume that finds the record
there, prints what the close should carry, report-only: the open asks whose pointer names a file the
range from the pinned base to HEAD touched, read through `ASKS_CMD --json --path <paths> --limit 0`,
the asks companion's fourth call shape (`TOOL-aMendedFleet-66`), and then whether that range owes the
flagged bar, and then the stale-dossier list: the dossiers that range touched and did not refresh,
read through `map_diff.py <base>..HEAD --stale-dossiers --json` from the directory of the declared
`MAP_CLI`'s kit (`TOOL-aMendedFleet-83`). Each list is a disposition worklist; none refuses and no
exit moves.

## The close's deviation asks

On a landing node, once every Definition-of-Done item is met and before the override parks and the
phase write, `--close` runs `write_deviation_asks` (`TOOL-dFreeFlow-3`). It lists the build's tracked
deviation records, `<build>/build/<date>-build-<unit>-deviation-<n>.md`, selects those whose `Risk`
line reads `loosening` or `breaking` with one `git grep`, and reads each candidate through the
memory-tree kit's `build_records.py read`, which decides. For each it files one HIGH ask through the
leg-ask factory `write_leg_ask`, naming the unit, the record's file stem and `git revert --no-edit
<sha>` of the oldest commit adding the record; a second close reuses the OPEN ask and writes nothing.
Its lines open `deviations:`, the prefix `ASK_SAY` hands `write_ask_rows`, `write_leg_ask` and
`write_ask_views`, which print `gates-green:` for a caller that sets none; `--repaired` sets `repaired:`. One line per candidate and one count line,
`deviations: <n> record(s) of <slug>, <c> loosening or breaking, <f> filed or reused`, then the close
goes on. It never refuses the close: an unresolved kit, a blank `ASKS_CMD`, a record in no commit and
a risk outside the set each print one line and file nothing. The asks are staged, so under `in-place`
they ride the close commit and under `primary` the records commit the close's OK line names. A refused
close and a hand-off node file none. It does not check whether a record's risk is honest, or whether
the owner approved it: the owner approves a record with a decision row naming its unit, or reverts
its pass.

## The bar's bound — wall, queue and margin

`TOOL-dDerivedDocket-27`, under owner ruling D12-i7. The unattended bar has ONE declared number,
`GATE_WALL`, the runner's whole-run wall, and `GATE_PROFILE_CMD` is the command that prints the
runner's resolved profile. `--preflight` runs that command under `GATE_BOUND` and pins the bar's
bound as the `gate-backstop` fact: the wall, plus the turnstile's queue bound, plus a margin that
is a source constant of the driver. The runner arms its wall only after the queue, so a bound that
charged the queue to `GATE_BOUND` killed a close for contention with its bar never started.

- **Blank `GATE_PROFILE_CMD` is where every adopter starts.** The bar has no backstop and stays at
  `GATE_BOUND`, announced at `--preflight` and at every `gates-green`. A profile that answers without
  a usable `wall` or `queue` falls back the same way and names the key it lacked. Probing
  `$GATE_CMD --print-profile` instead would guess that the declared gate is this repository's
  runner, and a gate that ignores its arguments would run a whole bar at preflight.
- **Blank `GATE_WALL` leaves the profile's own wall in force**, and the driver's NOTE says so. A value
  that is not a positive integer refuses at conf load, on `GATE_BOUND`'s terms. The driver hands a
  declared wall to `$GATE_CMD` and to no other command, so the push-boundary bar keeps the profile's.
- **A wall below the largest leg ceiling is refused**, by `--preflight` and by the kit gate, naming
  both numbers: it fires on a healthy bar that dispatches that leg. Where the profile cannot answer,
  the kit gate announces on its report channel that it cannot compare, and does not red.

`gates-green` then reads how the bar ended. An exit 3, TREE MOVED, runs it once more; an exit 4,
HOST, prints a `host-degraded` hold released by `probe host`. A kill at the backstop before the bar
printed `gate queue: acquired` prints a `host-degraded` hold released by `probe gate`. A kill after
that line is the bar never returning, which no hold fits.

## Two declared ceilings — the wiring check and preflight

`TOOL-aBriskPreflight-7`, under the owner's ruling "Name it, refuse only wiring": cost is a verdict,
but a refused preflight costs a whole re-run, so only the wiring check is killed. Both ceilings are
file constants of the driver, `WIRING_CEILING` and `PREFLIGHT_CEILING` in seconds, beside
`CEILING_SPAWN_MS`, the per-spawn cost both were derived to tolerate.

- **`WIRING_CEILING` kills.** The wiring child runs under the smaller of it and `GATE_BOUND`. When
  the ceiling is the smaller and fires, check 4 refuses naming it, the time the child was killed
  after, and one spawn's cost measured at the kill beside `CEILING_SPAWN_MS`, and prints whatever
  the check said before it died, indented. When `GATE_BOUND` is the smaller or equal, its own
  refusal fires unchanged; `GATE_BOUND` still bounds the wiring check, and the ceiling is a second,
  smaller kill beside it.
- **`PREFLIGHT_CEILING` names.** A `--preflight` whose wall from the driver's first statement passes
  it prints `unattended: preflight over its ceiling` with the wall, the ceiling and the same spawn
  figure, after the verb's own verdict, on every return path. It kills nothing, refuses nothing,
  leaves the exit status and the run-state file as the checks decided them, and under the ceiling
  prints nothing.
- **The spawn figure says load or regression.** One spawn far above `CEILING_SPAWN_MS` reads as this
  host's load; one near it reads as the check's own cost. It is measured only on a breach, five
  spawns of the external `true`, so a run that does not breach pays nothing.
- **The values are derived, never typed.** Per subject, from after-arm rows: the slowest untraced
  wall `W`, plus every traced exec `E` and fork `K` re-priced from that run's own per-spawn `S_m` and
  per-fork `K_m` to the worst on record, `S_w` (at least 2.5 s) and `K_w` (at least 0.91 s), plus `U`,
  each timed wait's bound less its traced window. `W`, `S_m` and `K_m` come from after-arm rows;
  `S_w` and `K_w` from every host row on record, any arm and any exit status
  (`TOOL-aBriskPreflight-11`). The sum rounds up to a multiple of 30 s:
  `W + E*max(0, S_w - S_m) + K*max(0, K_w - K_m) + U`. `CEILING_SPAWN_MS` is `S_w`. Only
  `WIRING_CEILING` must sit below `GATE_BOUND`, since it races that bound on one child;
  `PREFLIGHT_CEILING` kills nothing and may sit above it. The rows and the instrument that prints
  the three constant lines sit in that unit's build record, and a changed value is a re-derivation
  there.
- **Why no conf key.** A key owes a row in the protocol's key table, a governance carrier, and an
  environment read is a new public surface; a ceiling raisable from either leaves no diff behind.
  An adopter whose wiring check legitimately runs past `WIRING_CEILING` has no override until one is
  added there. On a node with no working `timeout -k` the ceiling is inert, and a second NOTE says so
  beside the one naming `GATE_BOUND`.

## Two restatements moved out of the protocol's key table

`TOOL-dDerivedDocket-27` widened the key table's `GATE_CMD` cell to carry the two keys above and
funded the bytes by moving one RESTATEMENT and one ARGUMENT here. The RULE stays in the table:
`UNIT_STALL_BOUND` and `TASK_STALL_BOUND` are OPTIONAL on `GATE_BOUND`'s terms. The argument's key,
the spec audit's old round bound, is retired into the policy keys of the review bounds (TOOL-dDeclaredLoop-21), and
the loop kit's `review_bounds.py` refuses a fixed count above `review.max-rounds` and admits one equal
to it.

**What `GATE_BOUND`'s terms are, for `UNIT_STALL_BOUND`.** The row keeps the pointer, and the sibling
`GATE_BOUND` row states the terms in full. Spelled out, on one line so a reader can grep for the
passage the row gave up:
absent takes the kit default and says so on stderr; non-numeric or zero is a refusal.

## The overlap probe at `--preflight`

`--preflight` announces every unmerged remote ref that touches what this run touches, beside its
count of concurrent run-state files. That count sees only the records this clone tracks, and a
slug-keyed claim sees one slug; neither sees two builds on one subject, which would otherwise be
learned when the second one merges. The summary line always prints, opening
`unattended: overlap probe — `, so a clean result reads differently from a probe that did not run.

- **What it reads.** Every ref under the single remote's `refs/remotes/<remote>/` reachable from
  neither the observed default-branch tip nor `HEAD`, the remote's `HEAD` symref skipped. For each,
  the paths its diff from the observed tip changes, and the backticked paths under
  `### Files touched` of every spec that diff changes whose status is not `CLOSED` or `WONTDO`. It
  joins them with this run's own diff from that tip and its build's live specs: two paths are shared
  when equal or when one is a directory holding the other. Each shared path is tagged `diff` or
  `declared`, because a declared path is a spec's estimate rather than an edit.
- **It never fetches.** It reads the refs as of this clone's last fetch, and its summary line says so.
- **What it excludes.** A ref whose tip is older than the driver's `OVERLAP_AGE_DAYS`, counted on the summary line as aged
  out. A path under a `SHARED_RECORDS` entry or a `GENERATED_INDEXES` index: those reconcile
  additively or re-render, and are never contested. A diff path whose every added and removed line
  carries a kit version marker, unless a spec on the ref also declares it.
- **It refuses nothing.** A remote-tracking ref is a local write any process can move, so the
  overlap probe can add or remove an announcement and never a refusal; preflight's outcome is the
  same with or without it. With no observed tip it prints `overlap probe UNAVAILABLE` and the reason,
  and a ref whose diff cannot be read is counted as unreadable, never as clean.
- **An attended session reads it too.** `unattended.sh --overlaps` runs the same probe with no slug
  and exits 0 on every path. Its anchor is the local tracking ref of the branch
  `refs/remotes/<remote>/HEAD` names, or of the one that branch names in `.governance/landing-branch`,
  never the remote's advertisement, so it reads no network; its own
  declared paths are the live specs its diff from that tip changed. Other than one remote, or that
  symref unset, prints `overlap probe UNAVAILABLE`. The session-kickoff kit's orientation card calls
  it once per session start, bounded, and prints its answer as the `overlaps —` cell
  (`KICK-aMendedFleet-2`).

## The replay verb

`replay.py` (`TOOL-dEarlyRed-7`) is for a landing that waits on one commit's trailer. It rewrites
`<base>..HEAD` from `--commit` on, keeping every tree. In the target's trailer block it replaces the
`--trailer-from` line with `--trailer-to`, and an optional `--body` line goes in before the block.
Each later commit keeps its tree, author, committer and message, with its parents mapped and each
commit hash its message cites remapped. A hex token of 7 to 40 characters that prefixes exactly one
rewritten commit becomes the same-length prefix of its new hash. This is dFreeFlow's replay program,
byte for byte, and it reproduces that program's head and map in a clone. The old head is kept at
`refs/heads/backup/<branch>-pre-replay`, and the branch moves only over its old value. Then every
tracked text file under `MEMORY_ROOT` is remapped by the same rule, unless a class of the declared
`FROZEN_CLASSES` holds it: a spec, a `prompts/` record or an acceptance ledger. Those keep their old
hashes, and each is printed with its stale count. It refuses a dirty tracked tree, a detached HEAD, a
target outside the range, a missing trailer line, a signed or non-UTF-8 commit and an existing backup
ref, each before any write. `--plan` writes nothing, and `--fixture` stages every refusal and one
rewrite. It never pushes and never commits the remap. Git reads go through `commit_trailers.run_git`,
the kit's pinned runner. The user's page is gov's `help/replay.md`.

## The landing run

`landing_run.py` (`TOOL-dSettledFork-6`) carries one small build through a whole unattended run, from
preflight to LANDED, with no owner turn in it. It is for whoever edits this kit, and it is withheld
from `govkit apply` with the self-tests.

```
python landing_run.py --fixture               # the kits of this working tree, uncommitted edits included
python landing_run.py --fixture --kits <rev>  # the same run over that commit's kits, by git archive
```

It builds a throwaway repository in the system temp directory with a bare remote beside it, and copies
in eight kits at the tool root this repository has: this one, loop, memory-tree, policy, hooks,
run-gates, runlog and playbook. Then it drives one unit through the shipped verbs. A delegated decision
is parked with `--park --pick`, and the position engine must answer `act`. The unit is dispatched,
built and closed. A held leg is fixed through the scratch-guard hook at a card reading `item — none`,
and the fix gets its red-fix record. The run moves to VERIFYING, closes with the held leg landed OWED,
lands in place and runs `--landed`. Last, it reads what the run left: one `pick —` line per picked row,
and no `handoff`, `hold` or `override` row, no `hold-code` fact and no disposition record. A red step
does not end the run. Each step prints one line, and one summary line closes the run:

```
landing-run: <step> · ok | RED · <what was read>
landing-run: LANDED | STOPPED · <green> of <all> steps · first red <step> | none · <n> driver calls · <s> s · kits <the tree | sha>
```

Exit 0 is every step green and exit 1 any step red. Exit 2 is a fixture that could not be staged,
an unknown `--kits` revision included, with one line naming what failed. Over the kits of an older
commit, the summary shows where that commit stopped. One invocation is one full run: nine driver
calls on a green run, about a minute on a quiet node. Its row in `<prefix>/run-gates/selftest-budgets.txt`
schedules it. It is no gate leg, as the self-tests are not.

**What it does not check.** The lander and the bar are stubs: the stub lander pushes and the stub bar
exits 0, so a landing that `push-main.sh`, the pre-push hook or the real bar would refuse is not seen
here. It is no proof of the real lander. It does not check that the planted card and gate ledger have
the shapes the kickoff engine and the runner write. It does not run the primary landing mode, where
`--landed` writes the phase. It does not test the withheld half of a decision row or the owner's keys:
the fixture has no policy file, so each key takes its default. It does not show that an agent would
choose to pick, only that the verbs let it.

## Running the kit's own checks

```
adopt-unattended.sh --check      # the installed artifacts are in sync, the hook wired
check-unattended.sh              # the kit gate, HELD off the bar: --checks or GATE_SELFTESTS=1
check-playbook.sh                # playbook validity, including the fixture
check-playbook.sh --sets         # reds a superseded, failed or orphaned set record
check-pass-order.sh              # refuses a unit built before it was specced
check-brief-recorded.sh          # refuses a closed unit whose build commit records no brief, unless history settles it
                                 # both grade only the run's commits past the remote's tip, else all
check-driver-populations.sh      # every driver verb has a parity row, every free-text verb a matrix run, every conf key a default;
                                 # a usage placeholder in neither class, free text nor closed form, reds
run-unattended-gates.sh --serial # the kit's self-tests, only on the owner's typed opt-in; the mode
                                 # is declared, --pooled withholds every cost verdict, bare REFUSES
run-unattended-gates.sh --pooled # the verdict work touching this kit owes: parity against the calibrated
                                 # evidence, run on the owner's typed opt-in, else named OWED
```

The self-tests are deliberately **not** on the merge bar. A suite that stages breaks into a copy of
a checker has a job only when that checker's source changes, and none at all in an adopter's repo
that copy-installs this kit and never edits it. So those suites left both the merge bar's leg
manifest and this kit's own `kit.toml`, and adopters stop receiving them too. The legs whose
subject is the *repository* stayed on the bar, because those go stale with nobody editing the kit;
`<prefix>/gate-legs.json` names which. The kit gate is the exception: it is held off every automatic
bar by owner ruling (2026-11-10) for its cost, and runs only through `run-unattended-gates.sh --checks`
or a bar run with `GATE_SELFTESTS=1`. `GATE_SELFTESTS=changed` selects it by this kit's shipped
sources only, never by the records its `doc_reads` names, so a change that moves only those records
leaves it held. Every route runs only on the owner's typed opt-in, `slow suites:` in chat, as gov's
help page `help/slow-suites.md` describes; without it an agent warns that the run is owed, and the
landing report names the verdict OWED, which is never read as coverage.
