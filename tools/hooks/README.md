# agent-cap — the hooks kit: the write gate, the turn-end format guard, and the grammar the guards enforce

The kit keeps its registry id `agent-cap` though the hook file it was named for retired (TOOL-dBoundRoles-25):
every rule that file ran moved into the roles kit's spawn guard, `<prefix>/roles/spawn-guard.js`, and its
version moved to `scratch-guard.js`'s `KIT_AGENT_CAP_VERSION`. Where each moved rule lives now:

| Rule | Its home |
|---|---|
| the `--only=` refusal, rule 6 (the rendered handoff, harness admission held to the landed blob), rule 8 (the effort level), rule 7 (the settings in force), rule 9 (the item in flight, `actions.free`), the spec-audit pack's presence | the roles kit's `spawn-guard.js`, in that order; its README's "The spawn guard" |
| the script views, `runBothViews`, `MAX_VERIFIERS`, the writer bound, the harness name | the review kit's `script-views.js`, read by its two merge-bar gates |
| the marker, args and slug readers, the policy helper's locator, `resolveKitDir` | this kit's `scratch-guard.js` exports, which both kits read |

The charter's `[bound]` practice states the two rules; this file states the GRAMMAR the guards recognise, because a
grammar is implementation detail and does not belong in a ruleset every session reads. The sections on rules 6,
7, 8 and 9 below describe the spawn guard's rules as they moved, its deny prefix `BLOCKED by spawn-guard:`.

## The two rules

- **The verify-stage TOTAL is the review kit's `script-views.js` `MAX_VERIFIERS`.** Batching grows the batch, never
  the agent count.
- **Concurrency is a SECOND bound, and since TOOL-dGroundRules-10 it is not this file's.** How many agents
  run at once is the policy key `runtime.agents-in-flight`, which the policy kit renders into the
  harness's own two concurrency settings; the harness enforces them, and rule 7 below holds the
  settings to the landed limit (TOOL-dGroundRules-10). How many run at once is not how many exist;
  they are two rules.

## Wiring

The spawn guard's matcher is the exact pair `Workflow|Agent`. `Workflow` alone leaves direct spawns
unguarded. `settings-merge.py` with no `--fragment` wires it from the roles kit's
`spawn-guard.fragment.json`, and an install whose wired command still names the retired hook moves through the
upgrade step `agent-cap/spawn-guard-to-roles-pack-2`, which wires the pack FIRST and unwires the old command
SECOND, for the reason below, and restores the settings file and the pack table byte-identical on its down.

**ONE COPY SHIPS, and the wired command names it.** Until `TOOL-dRetiredFork-14` this hook was
installed to `{prefix}/hooks/` AND `.claude/hooks/`, byte-identical, and the wired command named the
second. Two copies meant every policy value in the file was stated twice, and every carve-out over
it doubled before anyone edited anything.

`.claude/hooks/` had one property that made it attractive and that nobody wrote down: it is the same
path in every repo, so a wired command naming it was correct for every adopter with nothing to
resolve. Naming the kit directory gives that up, so the fragments declare their path with a `{kit}`
token and both consumers expand it **against the fragment's own location** — two directories up from
the `.fragment.json`. That is the rule on the writing side (`settings-merge.py`) and on the reading
side (`check-wiring.sh`), and it has to be the same rule or one of them wires a path the other
cannot find.

**Migrating an installed tree is two steps, and the order is not optional.** The wired command moves
to the surviving copy FIRST; the second copy is withdrawn SECOND. Reversed, the hook is unwired for
the window between — a security guard silently off, which is the one failure mode this whole change
had to avoid.

    python <prefix>/settings-merge.py              # repaths an already-wired command in place
    bash <prefix>/check-wiring.sh --check          # says which copy is wired, every session

`settings-merge.py` repaths rather than no-ops: a command whose marker matches but whose path
differs is rewritten. It used to return unchanged in that case, which meant every already-wired tree
ignored the new path entirely.

**A second tier the project cannot edit** (DEPL-dShippedRelease-24). The core guards are the packs whose
fragment declares `class` `refuse`, with every other pack that runs the program of one, so a guard is never
half wired. Under the policy key `install.guards` = `managed` an operator installs them into the machine's
managed settings with `settings-merge.py --install-guards`, and the entries above stay as the floor: a
machine nobody opted in runs the same guards from the project's settings. Nothing else writes those files.
`help/managed-guards.md` in gov is the operator's page.

Nothing deletes an adopter's second copy. `govkit update --write-withdrawals` does, on their timing,
and `check-wiring.sh` REPORTS a legacy copy rather than redding so that a half-migrated tree is told
rather than blocked.

**The fragment schema.** Five keys are required — `name`, `event`, `matcher`, `marker`,
`hook_path` — and two are optional, added by `TOOL-aReplayedCard-2`: `interpreter` (`node` or
`bash`, default `node`; a closed pair, because it is the first word of a command Claude Code runs)
and `args` (a list of tokens, default empty, rendered UNQUOTED after the quoted path and held to a
closed character class for that reason). A fragment carrying neither renders exactly as before. The
`hook_path` names its script through one of two tokens: `{kit}`, two directories up from the
fragment, for a kit that ships its directory; and `{here}`, the fragment's own directory, for a
`kind = "flat"` kit whose engine and fragments ship side by side at `{prefix}/`. Both readers and
the hook-destinations gate expand them identically, and the gate refuses when they do not. The
`marker` must be a substring of the rendered command under the merger's plain view AND under
`check-wiring.sh`'s whitespace-stripped view — space-free, therefore — and it may lead with a dash:
the card fragments use `--write` and `--replay` — and BOTH readers join on the marker AND the hook's
basename, so an adopter's own hook carrying `--write-log` is never taken for the card writer. A
SessionStart fragment ALWAYS declares a matcher from `startup|resume|clear|compact|fork`; the merger
re-matches an entry it finds under the wrong one, and `check-wiring.sh`'s card arm reds on a CARD
entry under a matcher that is not its fragment's, because a SessionStart hook that never fires looks
exactly like one that is wired. The `check-wiring.sh --session` and process-monitor session entries
are NOT graded by any arm: their matchers are re-matched on apply and never read afterwards, so a
hand narrowing passes green (the aReplayedCard closing review, F12).

## What the review kit's script checks DENY, and how to satisfy them

Since `TOOL-dFairHearing-16` (the owner's NT-27) this hook runs no script rule. The verify-stage total
and the loop markers below are the review kit's `check-verifier-fanout.js`, the ref-keyed join ban its
`check-review-join.js`, each run by the merge bar's gate beside it over every committed harness, and
the spec-audit opt-in is its `spec-audit-optin.js`, a `PreToolUse` hook on `Workflow` calls. They read
this hook's views, `MAX_VERIFIERS` and readers through its exports, which is why the grammar is
stated here, beside the constants it turns on. How to run each: `<prefix>/workflows/README.md`.

- Not a raw `parallel(` / `pipeline(` primitive, any more. TOOL-dGroundRules-10 retired that ban, the
  resolution of every concurrency width and the per-prompt slot ledger (TOOL-dGroundRules-10): the
  harness's own settings bound how many run at once. The verify-stage remedy the hook prints still
  fans through `boundedParallel(thunks, 5)`, its width the hook's `MAX_VERIFIERS`, as an example.
- Any `agent(` fanned over a receiver the check cannot PROVE bounded. The batching assignment carries
  a `gov:fixed-verifiers` marker, and EVERY top-level value branch of that assignment must qualify on
  its own — a marked line is admitted only when all of its branches do, never when the first one that
  matches does. A branch qualifies in one of three ways and no fourth: a bounded split, spelling
  `chunk(x, Math.ceil(x.length / K))` or `splitInto(x, K)` with a `K` the check can resolve; an array
  LITERAL whose element count it can count here; or an identifier it has already proven bounded,
  alone or followed by operations that cannot grow it. A branch it cannot delimit never qualifies, so
  an expression the check cannot read lands on the deny side rather than being waved through.
- An `agent(` inside a `for (const x of <identifier>)` body. This is the ONE loop shape the hook
  admits, and only under `gov:sequential-agents(<K>)` written as a line comment on the LOOP HEADER.
  It exists because a ratified `parallelism route: none` verdict forbids the bounded PARALLEL fan the
  hook permits, while the hook forbade the strictly sequential dispatch that verdict requires — a
  harness iterating a build's units sat in the gap and could not be written at all.
  EVERY clause below must hold and the refusal names the first that does not. The marker is read
  from the RAW header line, since both code views break their scan on `//`. It carries a bound token,
  and that token resolves through the same `<K>` definition every other consumer uses. The header
  matches a STRICT `for (const|let|var <name> of <identifier>)` in the literal-blanked view — read as
  a whole from the `for (` itself, never as the first `of <name>)` on the line, and a `while` is
  refused outright because it has no iteration source this scan can size. That identifier must
  already be in the hook's proven-bounded set, which is what makes the marker's number real rather
  than asserted. The call is directly preceded by `await`, and no `=>` or `function` sits between the
  header and it, because a deferred call is a thunk array.
  THREE MORE conditions bound the TOTAL rather than the shape, and each of them was a working bypass
  before it existed. A header line carrying more than one loop opener is refused, because this scan
  cannot tell which loop the call belongs to. The marked loop may have NO enclosing loop, marked or
  not — an outer loop multiplies the bound by a count nothing here can size, and it is never
  evaluated on its own because no `agent(` line is attributed to it. And a script may carry only ONE
  marked loop: the sweep bounds a single body and relates no two headers, so two honest markers
  multiplied or summed with every other clause satisfied.
  Finally, exactly ONE awaited call may resolve to any one header, counted per OCCURRENCE and not
  per line — five calls on one line contributed a single entry once, which turned the bound into a
  line count.
- The marked DERIVATION receiver, which is the third form above and was undocumented until now. A
  marked assignment may derive its receiver from something already proven bounded — a `.filter()` or
  a `.slice()`, which cannot grow an array — and the bound is inherited. Mentioning a bounded name is
  not enough: the whole right-hand side is still vetoed if it can grow, and the derivation must be
  ROOTED on the bounded value rather than merely referring to one. Accepted only WITH the marker —
  spelled `gov:fixed-verifiers`, on the assignment line — so it stays a deliberate claim rather than
  something inferred from a name. Every top-level branch of that right-hand side is judged on its own
  text, and the chain after a bounded root must CONSUME to a close: a tail this file cannot delimit
  is refused rather than assumed shrink-only.
- Any marker `K` the check cannot resolve to an integer ≤5, the hook's `MAX_VERIFIERS`: the `K` of a
  `gov:fixed-verifiers` split or of a `gov:sequential-agents` header. The burden is on the fan-out.
- A `gov:fixed-writers` split whose `K` is above the agent limit (TOOL-dGroundRules-18). A WRITER
  split, the spec stage's in the build harness, is no verify stage, so its bound is
  `runtime.agents-in-flight`, read through the policy kit's `readPolicy`, found by `resolveKitDir`, once
  per call and only for a script carrying the marker. With no policy kit found the bound is
  `MAX_VERIFIERS`, the stricter answer; a reader that refuses denies, naming its line. The shape
  rules are the verifier marker's, a verifier split stays at `MAX_VERIFIERS` whatever the limit, and
  a line carrying both markers is refused as ambiguous. The refusal names the marker, the `K` it read
  and the bound with its key.

- A REF-KEYED VERDICT JOIN. A review harness that joins each finding to its skeptic verdict on a
  `file:line` STRING loses findings to echo drift, and COLLAPSES two findings at one location so both
  inherit whichever verdict landed last. The class has no runtime signal — a mis-keyed harness reports
  a clean bill. Three spellings are refused: an object or Map literal indexed by a `.ref` string,
  `.get`/`.set`/`.has`/`.delete` called on one, and the retired `verdictByRef` identifier in any
  position. Key the join on the integer id the orchestrator assigns before the skeptic sees the
  finding. This rule reads the literal-blanked view, so a mention inside a string is not a hit, and a
  REGEX literal is — which is why the gate excludes `check-review-join.js`, which holds the ban table,
  from its own population.
- An UNDECLARED SPEC AUDIT, the review kit's `spec-audit-optin.js` pack. A `Workflow` call whose
  structured `args` carry `kind: "spec-audit"` is denied unless the build README at `<args.repo>/<parent of args.reviewDir>/README.md` carries
  `spec-audit: <YYYY-MM-DD>` in its FRONT MATTER — the slice between the opening `---` and the next,
  the same scope `scratch-guard.js` reads `authorized-by:` in, through the one reader both hooks
  share. A body mention (a fenced example) is not front matter, and `spec-audit: yes` is a claim
  with no owner date behind it and reads as absent. The pre-code spec audit is OPT-IN by the owner's
  ruling (`TOOL-aBlindedTrial-6`), and this rule is what makes it FORBIDDEN in an attended session
  rather than merely not required; the remedy is the key, dated, on the build README. It reads
  `tool_input.args` ONLY — an object, or the JSON string the Workflow tool often delivers — and
  never the script text, which both shipped harnesses fill with the word. It fails CLOSED for this
  kind alone: a `repo` that is not a string, a `reviewDir` not directly under a `builds/<slug>/`
  folder or climbing through `..`, a `subjects[].path` under any OTHER build than the one `reviewDir`
  places (the declaration is read from where the record lands, so the subjects must sit under that
  same build), and a README it cannot read are each a deny naming the field or the path, and every
  throw inside it is returned as a deny because a hook that crashes at exit 1 admits. `kind` is
  compared as `String(kind)`, the callee's own derivation, so `["spec-audit"]` is a spec audit to
  both; on Windows `repo` is folded from MSYS drive spelling (`/c/…`) before it is resolved, and a
  repo under any other MSYS mount (`/tmp/…`) is not folded — it is denied by name, since Node cannot
  place it. A subject that is absolute or `~`-rooted is denied too: a direct spec-audit subject is
  repo-relative by the harness's contract, and a same-slug `builds/` folder in a second checkout is
  otherwise indistinguishable from this one. A PROJECT-WIDE DEFAULT (`TOOL-aBlindedTrial-7`): when
  the README is readable and carries NO key, the pack reads `SPEC_AUDIT_DEFAULT` from
  `<args.repo>/.unattended.conf` — the worktree copy, last assignment wins, both quote styles and a
  trailing `# comment` read as the shell would — and a date admits, a non-date denies by name, a
  missing file or a blank is no default. The README key wins whatever it says, so a malformed key
  never falls back to the default. THE OPT-IN IS THE OWNER'S (`TOOL-aWardedAudit-4`): a README
  declaring `authorized-by:` other than `slug` admits nothing by its own key, since the run writes
  that README; beside a live run-state file — `RUN.md` whose `phase:` under `## Run facts` is not
  LANDING, LANDED or ABORTED — only its pinned `spec-audit:` fact admits, and the worktree is not
  read. A call whose `args` carry `specAudit` — the build harness, whose nested audit no hook sees —
  is judged the same way, placed by its own `slug` (a `reviewDir` or a `units[].specPath` under
  another build is denied, and an absent or empty `reviewDir` takes the harness's
  `memory/builds/<slug>/reviews` default), and in a live run must equal the fact. TWO LIMITS, stated
  rather than implied. The `workflow()` a running harness calls from INSIDE its script is a runtime
  call and not a tool call, so the pack judges only the call that STARTS the harness, and the rest is
  the unattended driver's to refuse (`TOOL-aBlindedTrial-3`); and in an ATTENDED session the pack
  reads the WORKTREE README and conf while that driver reads the README at BASE and the conf at its
  default-branch side, so the two can disagree for exactly one uncommitted edit. An `args` string that does
  not parse shows the pack no `kind` and is admitted; the harness itself throws on it, so no audit
  runs. The pack finds this kit through its inline `resolveKitDir`, the install receipt's row and then
  the two sibling probes. A pack that finds no hooks kit cannot load those readers, so it denies a call
  whose args may be a spec audit, naming the three places it looked, and admits every other.

## Every `--only=` refuses

Every argument opening `--only=` is REFUSED, exit 2, before stdin is read (`TOOL-dFairHearing-16`).
The selector narrowed this hook to the rules that read a script, rules 2 and 5, for the two review
gates; both rules left for the review kit, so a selector kept here would read a script and run no
rule, a call that could never go red. The refusal names `check-verifier-fanout.js` and
`check-review-join.js`, where the script rules run, so a gate older than this hook reds by name.

**A WIRED command never carries it**: it would now block every call. `<prefix>/check-wiring.sh`
asserts its absence.

An array LITERAL of ≤5 elements — the finder-lens fan — is a RECEIVER the hook can size, which is
one of the three ways a receiver branch qualifies above; it needs no helper. The allowance is a
property of what an `agent(` fan runs OVER, not of the literal.

## Rule 7 — the settings in force

`TOOL-dGroundRules-10`. The harness counts agents in flight and knows when each one ends, which a
`PreToolUse` hook cannot, so the agent limit is enforced there: `policy.py settings --write`, from the
policy kit, renders `runtime.agents-in-flight` into `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` (a direct
spawn over it is refused) and `CLAUDE_CODE_WORKFLOW_MAX_CONCURRENT_AGENTS` (a Workflow agent over it
queues) in `.claude/settings.json`, and every landing regenerates that render. The harness reads the
settings from the working tree, so a hand-raised `env`, or a render left behind a lowering, would run
past the landed limit. Rule 7 refuses that at the next call.

On every `Agent` and `Workflow` call, after rule 6, the hook finds
`policy-mirror.js` through `resolveKitDir`, the install receipt's row and then the sibling `policy`
directory, with no rule where none is found. The limit is landed; the helper that reads it is not:
its location rests on the working-tree receipt, so a forged row chooses the code this rule runs
(TOOL-dFairHearing-48 F1). The hook reads the landed limit through
`readPolicy`, then the settings file in force, `GOV_SETTINGS_JSON` else `.claude/settings.json`,
resolved as `check-wiring.sh` resolves it, and `.claude/settings.local.json`, each at the payload
`cwd`'s checkout root (TOOL-dGroundRules-21 S34). For each variable it takes the value the harness
applies, the local file's where it sets one, else the project file's, and it refuses, exit 2, when
either is absent, not a positive integer, or above the limit, naming the file, the variable, both
numbers and the render command. A refused policy read refuses with its line.
With no policy kit found it adds no rule; with one, a `cwd` in no checkout refuses, a settings file
that does not parse refuses naming it, and a throw at any step refuses naming the step, since a rule
that cannot finish does not admit (S38). After rule 7 come rule 9 and then the pack's presence check below.

**What it does not see**: an environment override of the two variables, which the harness applies
and no hook can read. That a session started before a lowering keeps its settings until it restarts
is UNVERIFIED (help/agent-limit.md). A set `AGENT_CAP` is read by nothing since TOOL-dGroundRules-10. A ready-made harness that satisfies every
rule above ships at `<prefix>/workflows/tier2-review.js`.

## The spec-audit pack's presence — the hook carries no opt-in rule

`TOOL-dFairHearing-22`. The hook carries no opt-in rule, only a presence check: whether a build
declared `spec-audit:` is judged by the review kit's `spec-audit-optin.js` pack alone, the opt-in's
one home. Last, after rules 6, 8, 7 and 9, a `Workflow` call whose structured `args` carry
`kind: "spec-audit"` or a `specAudit` key, the pack's own trigger, is refused, exit 2, unless the
pack is found by `resolveKitDir`, the hook's port of the sibling-kit resolver `resolve_kit_dir`, rung
for rung (`TOOL-dFairHearing-32`): first a row of the install receipt, `.governance/install.json` at
the root the nearest `.git` names,
whose `source`'s last two segments are the review kit's home and the pack's file name (or a
`rendered` row from that home naming the file) and whose `path` is a file inside the tree; then the
probes `<hook dir>/workflows/` and `<hook dir>/../workflows/`. A receipt row whose `path` is missing,
escapes the tree or holds `..` is skipped, never followed and never a deny, so a stale row with the
pack beside the hook admits. Only the resolver's own refusal denies, and the deny quotes it: the
receipt and both probe paths, the three places looked. The port sits between `// >>> resolveKitDir`
and `// <<< resolveKitDir`, and gov's own lib-dir resolver suite holds it to the canonical row for
row; `resolveHarnessName` finds `tier2-review.js` through it too. The refusal names two remedies. The first follows the receipt: `govkit update
--kits review-harness` when its `kits` claims `review-harness`, and `govkit apply --kits
review-harness` otherwise or with no receipt, because `update` refuses a kit the receipt does not
claim. The second is a hand copy wired with `<prefix>/settings-merge.py --fragment`. Why: the hooks
kit cannot require the review kit, which requires it back. The pack carries this kit's `gov:kit
agent-cap@` marker, declared in `kit.toml`'s `marker_carriers`, so a scoped `govkit update --kits
agent-cap` moves a claimed review kit with it; the check stays for a hand copy and a hooks-only
adopter, since a hook landed without its pack must not admit an audit nobody judged. A throw
refuses. **What it does not check**: that the pack is wired, which `<prefix>/check-wiring.sh`
reports, or that it judges correctly, which the pack's own suite does.

## Rule 6 — every agent prompt is a rendered handoff

`TOOL-aOrientedCast-7`. Armed by `.claude/roles.json` at the checkout root of the payload `cwd`,
else of `CLAUDE_PROJECT_DIR` when the cwd lies in no checkout (`TOOL-aOrientedCast-14`), read through
scratch-guard's `resolveRoleRoot` and `loadRoleIndex`, so the two hooks read one index identically.
When neither start lies in a checkout the rule adds nothing, and says so in one stderr line naming
both when `CLAUDE_PROJECT_DIR` is set. Once read, the index is:

- **absent** — no rule, every verdict as before, in a tree that never adopted the roles kit; in a
  GOVERNED tree, one whose `.claude/agents/` keeps a file whose front matter carries both
  `workflow:` and `writes:` (scratch-guard's `checkRoleGoverned`), every `Agent` and `Workflow`
  call is refused, naming the index and its re-render, `render_agents.py --write`
  (TOOL-dBoundRoles-6 S3);
- **broken** — every `Agent` and `Workflow` call is refused, naming the file; a role whose
  `role-sha` is present and not 12 lowercase hex digits makes the index broken;
- **no `agent`-true role** — every `Agent` call is refused as UNARMED; **an empty `harnesses`
  list** — every `Workflow` call is refused as UNARMED.

An `Agent` call passes only when `subagent_type` is an `agent`-true role (a built-in type such as
`Explore` or `general-purpose` never is), and `prompt`, line endings folded and its ends trimmed, is one of
the two forms `handoff.py render --role <name> --build <slug>` prints. Under `--part pointer` it is TWO lines:
the one `gov:handoff` marker line naming that role, and the pointer line, which sends the agent to the file the
marker's `path` names, from the line its `## Task` starts at (TOOL-aCountedHours-25). Under `--part task` it is
the marker line, blank lines, then that `## Task` section itself. A prompt holding a `## Task` line is judged as the
second form, any other as the first, and every check below reads the file under both. The marker is `<!-- gov:handoff role=<slot> build=<slug> unit=<id|->
item=<item.step.name|-> path=<rel> role-sha=<12hex> task-sha=<12hex> -->`, its fields read by name;
`item=` is optional, so a marker written before the renderer wrote it is admitted too
(TOOL-dBoundRoles-17). That path is repo-relative under `builds/<build>/prompts/`; the file must hold
the same single marker, and its section must hash to the marker's `task-sha`, so a file edited after
rendering is refused too. A refusal names the first prompt line that differs, or the pointer line it wanted; resend
the printed bytes. A pointer is read after the spawn, so a file edited between the admission and the agent's read
reaches the agent unchecked, and nothing checks that the agent read it.
Then the role text (TOOL-dBoundRoles-6 S6): the marker's `role-sha` is compared with the `role-sha`
the index holds for that role, the hash `render_agents.py` writes of the `## Role` section the roles
kit's `render_role_section` composes, the same section a handoff carries. An index holding no
`role-sha` for the type refuses, naming the re-render of the index; a differing one refuses, naming
both values, as `role-sha: the handoff was rendered from role text <marker's>, and <type> was rendered
from <index's>; re-render the handoff`. So a handoff rendered before its role's text changed no longer
spawns.
Then the handed facts (TOOL-dBoundRoles-13 S4): every line of the section that is a `gov:fact` line,
`<!-- gov:fact key=<key> class=<class> -->`, an optional ` stale=<source>@<blob12|absent>` or
` stale=unchecked` after the class (TOOL-dFurnishedOrders-1, TOOL-dFurnishedOrders-29), the roles kit's `FACT_RE` spelled again as `FACT_RE` in
`spawn-guard.js`, has its `blob:` or `record:` key re-derived from the bytes at its source now: the first 12 hex
digits of the git blob id with CRLF folded, `card/<session id>` read through scratch-guard's
`readCard` and any other key from the checkout root. A key whose source moved, vanished or names a path
outside the checkout refuses, as `fact: <key> was cut at <old>, and its source now reads <new>:
re-render the handoff, which cuts it fresh`. A `cmd:` key rides the `task-sha` and is not re-run, and a
handoff rendered before the fact line carries none and re-derives nothing. The spawn is the act launch,
so a role is never handed a fact its source no longer holds.
Handed content is fenced (TOOL-dBoundRoles-38): the renderer writes each handed value inside a backtick
fence one longer than the content's longest backtick run, the fact line outside and before it. Every
marker count and the fact re-cut read only the lines scratch-guard's exported `readUnfencedLines` yields,
the roles kit's `read_unfenced_lines` spelled again,
so a fact line or marker line inside a fence is content: a spec that quotes either is never counted or
re-cut. `extractHandoffMarker`, which the format guard's `readHandoffVia` also calls, walks it the same
way. Since handed content is fenced, `readUnfencedLines` is the hooks kit's one fence walker
(TOOL-dBoundRoles-50): the H1 scan `checkBuildable` and the dispatched-unit fallback share,
`readSpecH1Id`, and the format guard's `scanMessageLines` read their lines through it, so a short run
inside a long fence closes nothing, a backtick run whose line holds a backtick after it opens no fence,
and a work order's allowance read by `readWorkOrderAllowance` from a prompt the walk ends inside a fence
denies the write, naming the line. A file whose `## Task` section ends inside a fence would hide every later fact line, so it is
refused, naming the line of the file the fence opened at. A handoff rendered before the fence carries
unfenced content, read as before.
A typed input's block is authored text (TOOL-dBoundRoles-46): in a `### input:<name>` block whose name
is in `TYPED_INPUTS`, `question` and `diff`, `handoff.py`'s `INPUT_NAMES` less its `PATH_INPUTS`, a
fact, marker or `Framed by:` line after the block's own fact line, fenced or not, or a fence the block
leaves open, denies the spawn, naming the block and the line of the file; the section is split into
blocks at each line beginning `### `.
Every block of the task section opens outside a fence, and a handed block's content must lie inside its own,
checked at render and at spawn (TOOL-dBoundRoles-48, `checkBlockFences`): walked once by `readUnfencedLines`,
an unfenced `gov:fact` line that is not the line two below an unfenced `### ` heading denies the spawn, and
such a heading-then-fact pair heads a handed block whose next non-blank line must open a fence, whose lines
up to that fence's closer must all be read inside it, and after whose closer only blank lines may stand up
to the next unfenced heading. After the last handed block the one other line admitted is the task
envelope's closer, `[/<path>]` naming the marker's own `path`, as the section's last non-blank line. A
block headed `### input:question` or `### input:diff`, a typed input, is held to the pair rule alone. So
a section an authored line flipped across its handed blocks, whose walk ends balanced, is denied, naming
the block and the line of the file. What it does not check: a flipped section whose surfaced content
carries no fact line and no heading-then-fact pair.
Then the card check (TOOL-dBoundRoles-3 S5): a marker whose `item=` is a tag, a work order cut for one
item, is admitted only when the payload session's orientation card routes the marker's `unit=`. The card
is read through scratch-guard's `readCard`, its path the kickoff checker's `--card --path --session <sid>`
answer run under `CARD_PATH_BOUND_MS`, and its `## route` units through `extractRouteUnits`; otherwise the
call is refused naming the item, the unit and the card, or `readCard`'s `shown` where no card reads. A
marker whose `item=` is `-` or absent is judged as before. It is the stand-in binding record until
dWellOiledMachine's session binding; it does not see two sessions routing one unit, or a card edited by
hand, which the write gate's card rules govern.
Last, its `description`, ends trimmed, must be the spawn's name `handoff.py render` prints on stderr
as `handoff: description — <name>`: `<build> · <unit> · <workflow>`, from the marker's build and unit
and the index's `workflow` for that role, or `<build> · <workflow>` for a marker whose unit is `-`
(TOOL-aOrientedCast-27). A missing or different description is refused with the expected name
printed, and an index role with no `workflow` refuses, naming the index.

A `Workflow` call passes only by a `scriptPath` listed in `harnesses` (never an inline `script` or a
`name:` run), with `args.roles` a non-empty object whose every value is an `agent`-true role: pass
what `handoff.py harness-args <harness>` prints.

**`prompts.author`** (TOOL-dBoundRoles-10). An `Agent` call reads the policy key once, through
`resolvePromptsAuthor`, which `module.exports` carries: the landed value through the policy kit's
`readPolicy`, found through `resolvePolicyHelper`, or null where no policy kit resolves beside the hook.
Under `requesting-worker-rendered` the rule is the check above, every task a handoff the requesting
session rendered; under `prompt-writer`, the default, it is that check too, and the framing the value
adds is TOOL-dBoundRoles-4's. Every rule-6 refusal of an `Agent` call ends with one line naming the key,
the value in force and the remedy: the driver renders the handoff the value requires, or the owner sets
another value through `policy_edit.py`. No policy kit reads as `prompts.author unarmed`, and a refused
read is named in that line without refusing the call by itself; rule 7 refuses a refused policy read.

ORDER: first, before rule 7. A throw inside the rule refuses.

**What it does not stop**, said rather than implied: a hook-less or `--bare` run; the agents a running
harness spawns through its own `agent()`, which is a runtime call and not a tool call; a
session-to-session message; a hand-written prompt file that agrees with itself and copies the
index's `role-sha`; an index edited by the main loop's shell, or by a role agent's in a shape the
fifth check does not read, since the write gate's step 5a refuses a tool write to it and the policy
kit's commit guard a commit of it, never that shell write itself; a forged name,
since any caller can copy the right one; and a harness agent's label, which its script sets inside a
runtime call no hook sees.

## Rule 8 — the level a call runs at is its model's

`TOOL-aGuardedEffort-1`. Armed by the index's `effort` key, which the roles kit's renderer writes with
every level resolved; an index without it adds no rule and prints nothing, and one whose `effort` is
not the renderer's shape is a broken index. The hook spawns no interpreter and reads no policy file.

On a call rule 6 admitted, the model is an `Agent` call's own `model`, else the `model` of the `message` of the
last main-chain assistant entry of the payload's `transcript_path`, read whole, `<synthetic>`
skipped. Its profile is the one whose `match` holds a word of the id, else the default tables.

- An `Agent` call is refused unless its `effort`, or with none its agent type's level, is the level
  that table gives its role. Pass the role's value in what `handoff.py role-efforts --model <id>`
  prints.
- A `Workflow` call is refused unless, for at least one workflow its harness runs, every stage key's
  level is the table's. The stage level is the `args.efforts` value, or with none the level of the
  agent type the call's `roles` names for the stage, and a stage neither names counts as differing
  (`TOOL-aGuardedEffort-2`). A workflow's stage keys are those the index's `unset` and the matched
  table's `stages` both hold for it. Pass what `handoff.py stage-efforts <workflow> --model <id>`
  prints as `efforts`.

A refusal names the role or stage, both levels, the model and where it was read, and the call that
prints the right value. A level it cannot check is admitted with one stderr line,
`spawn-guard: rule 8 did not check this <tool> call's effort level — <why>`: no `transcript_path`, an
unreadable transcript, no entry naming a model, a model two profiles match, a harness whose
workflows hold no stage key, and an `Agent` call where `CLAUDE_CODE_EFFORT_LEVEL` is set, since that
session's tool offers no `effort`.

ORDER: after rule 6 admits, before rule 7. A throw inside the rule, tables that disagree on a stage
key among them, refuses, naming a re-render of the index.

**What it does not check**: the agents a running harness spawns through its own `agent()`; the
`committer` and `probe` stages, which no `stages` table keys; which workflow a call to a harness
serving two runs, so a call right for one is admitted for both; a configured default subagent model,
and an effort ceiling in settings, which change what an agent runs at and are read by no hook; a
forged transcript and a hand-edited index.

## `.agent-cap.conf` — a legacy home of the agent limit

This hook reads no conf since TOOL-dGroundRules-10. A `FANOUT_CAP=<n>` line in a tracked
`.agent-cap.conf` at the checkout root is read by the policy kit's reader instead, as a legacy home of
`runtime.agents-in-flight`, and it can only LOWER that key: `policy.py get runtime.agents-in-flight
--explain` names the line and whether it lowered anything. A value that is not an integer of at least
1 refuses the reader, naming the line; there is no upper bound, and a value above the key reads as no
lowering at all. The grammar is the one this hook used to read: `FANOUT_CAP=4` or `FANOUT_CAP="4"`, a
byte-order mark and a trailing CR tolerated, the last such line winning.

The verify total does not move with it: that is `MAX_VERIFIERS`, here. The review-harness kit renders
the `{{FANOUT_CAP}}` width of `tier2-review.js`, `unattended-build.js` and both drift-audit workflows
from the same reader, and the policy kit renders the harness's settings from it, so a repo that changes
its limit re-renders both in the same commit: `bash <kit>/check-protocol-parity.test.sh --render` and
`python <policy kit>/policy.py settings --write`.

**Retiring the file is an upgrade step**, `agent-cap/fanout-cap-to-agents-in-flight`, declared as
this kit's `[[upgrade]]` row in `kit.toml` beside this file (TOOL-dSafePassage-1). Its up moves a
`FANOUT_CAP` that lowers the key into `runtime.agents-in-flight` in `.governance/policy.toml`,
leaves the policy file untouched when the line lowers nothing, and removes the file, so the limit
reads the same before and after; its down restores both files byte-identical from the before-image
under `.governance/steps/agent-cap/`. The up refuses, writing nothing, a value that is not an integer
of at least 1, any other assignment in the file, and a file or policy file that differs from its
blob at HEAD. Until gov's walk runs steps, it runs from gov's checkout by its own argv: `python
<gov>/<prefix>/govkit/steps/fanout_cap.py up <target>`, then `witness` (exit 0 once the file is
gone) or `down`. What a step is: gov's help page `help/upgrade-steps.md`.

## scratch-guard's second check: a `git commit` on an un-oriented card

`scratch-guard.js` is the other hook in this home, on the
`Bash|PowerShell|Edit|Write|MultiEdit|NotebookEdit|Read|Grep|Glob` matcher, and for a shell call, after its
scratch verdict it runs ONE more check, `checkOriented` (`TOOL-aReplayedCard-1`). A `git commit`
issued by the main loop is refused, exit 2, while the session's orientation card — the file the
kickoff kit's `manifest-check.sh --card --write` writes at session start into the session binding
`<git-common-dir>/gov/session-bindings/<session_id>.md`, after its `<!-- card -->` line
(`TOOL-dWellOiledMachine-38`) — still holds the writer's sentinel `READY — none yet`,
or names a different tree than the commit targets. The deny names the card path, the condition and
the remedy: `/session-kickoff`, or `cd <target-tree> && /session-kickoff` when the trees differ,
because the kickoff's `--card --append` rewrites the card's `tree —` cell to the tree it runs in.

**The list a refusal ends with.** The deny names the one condition that refused, and then lists every
card precondition the commit does not meet (`KICK-aKeptRoute-2`), so a session does not fix one and
meet the next on its next call:

```
Card preconditions this commit does not meet, each with the command that meets it:
  tree — the card names tree <card tree> and this commit targets <tree>: cd <tree> && /session-kickoff
  item — the card file <tree>/.claude/orientation-card.md holds no item in flight: bash <checker> --card --boundary --build <build> --session <sid>, or run the act inside the item that owns it
```

`readCardPreconditions` is the one reader of the four rows, in this order: `ready`, a READY line in
the stored card that is not the sentinel; `tree`, the card's tree cell equal to the commit's
toplevel; `route`, one `- unit:` line or more under the stored card's `## route`, its command
`bash <checker> --card --append --session <sid> < <body>` with the body's shape what
`bash <checker> --brief-skeleton` prints, or `/session-kickoff` where `ready` is unmet too; and
`item`, an instance key on the card file's `item —` line. A row is `met`, `unmet` or `unjudged`, and
`renderCardPreconditions` prints the `unmet` ones alone, with no heading where there is none. A row
is `unjudged` where its read fails or where no arm would refuse for it: the `item` row with no card
file, no `## pointers`, another owner, no routed build, a skipped or malformed line, `actions.free`
reading `recorded-anything`, or, under `read-only-probes`, a commit `checkFreeRoutes` covers, its
witness the row's text (`TOOL-dSettledFork-7`). The reader asks that check only where the second
check hands it the refused commit's payload, so a commit of the routed build's records refused for
its READY line or its tree lists no `item` row, and one staging a product path with the red-fix lane
shut still lists it. The check itself reads the `ready` and `tree` rows alone, so an admitted
commit pays no read it did not pay before; the route and the item are read once the commit is
already refused, and a list that throws adds the one line `Card preconditions not listed: <message>`
under a refusal that stands. The list does not check that a route's unit is buildable, which is the
third check's question at write time, or that a listed command succeeds.

**The grammar.** The command's string-blanked view must hold the argv token `git`, then any number of
dash-prefixed tokens — `-C`, `-c`, `--git-dir`, `--work-tree`, `--namespace`, `--exec-path` and
`--config-env` each take the one value token after them unless written `--x=v`, and a quoted value
is one token — and then the whole token `commit` followed by whitespace or the end. So
`git -C "C:/p q" commit -m y` and `git -c a=b commit` match; `git merge-base`, `git commit-tree`,
`git log --grep commit`, a quoted `commit`, `merge` and `push` never do — the kickoff engine's own
Step 1 is a `git merge --ff-only`, and a deny on it would refuse its own remedy. The toplevel is the
`-C` target when there is one, else the payload `cwd`, both drive-folded through
`buildComparablePath` BEFORE the walk up to the directory holding `.git`, and the card's tree cell
is compared through the same fold — the writer prints `C:/…`, the harness hands `C:\…`, and the
nodes type `/c/…`.

**What ALLOWS, and what it prints.** A payload carrying `agent_id` (a subagent), or lacking
`session_id` or `cwd`, allows silently. An unwalkable target, an ABSENT card, and a card whose
header names `--card --replay` as its writer — one the replay wrote fresh for a session that started
before the writer was wired — allow with ONE witness line on stderr. That line departs from the
print-nothing protocol both hooks otherwise keep, and it reaches the debug log and the self-test
only: the harness discards stderr on exit 0, so nothing reaches the session. A present `--write` card
that passes prints nothing.

**The exemption.** The commit that CREATES a build's authorization: a `README.md` directly under a
`builds/<one>/` segment, NEW — staged as added, or untracked, which covers the single-call
`git add … && git commit` form whose index is empty at PreToolUse — whose bytes carry
`authorized-by:` with a value in the unattended driver's `SECOND_ANCHOR_MODES` (`prompt` or
`recipe`, pinned by a parity arm rather than restated). The staged BLOB is read for a staged file.
A folder already in HEAD exempts nothing, or every commit after a landed prompt-path build would be
exempt forever. This is the only step that spawns git, so the common path pays no spawn.

**The ceiling.** A commit made by a script, a heredoc or a non-git tool; a deleted, hand-written or
refused card; a `cd`/`-C` target that is not a literal path or does not exist (the last `cd <dir>`
before the git token IS read, and a target the shell would expand or that is absent from disk is a
witness rather than a walk into an ancestor's `.git`); a session that started before the wiring and
never restarted — all escape. The guard stops forgetting, not evasion. A READY line's PRESENCE is
asserted, never its correctness, and there is no waiver.

## scratch-guard's third check: a product write no routed unit owns

`TOOL-aRoutedQuill-2`. One fragment, widened: `scratch-guard.fragment.json` declares the matcher
`Bash|PowerShell|Edit|Write|MultiEdit|NotebookEdit|Read|Grep|Glob`, and `main` sends a shell call to
the two checks above, a write tool to `checkRouted`, and a read tool to the main-loop read arm below
(TOOL-dBoundRoles-10). A second PreToolUse fragment of the same script is not an
option: `settings-merge.py` joins on the script's basename within an event and moves one of the two
out.

**What it refuses.** An `Edit`, `Write`, `MultiEdit` or `NotebookEdit` whose target —
`tool_input.file_path`, else `tool_input.notebook_path`, resolved against the payload `cwd` — lies
under a product path, unless the session's orientation card carries a `## route` naming a unit whose
spec is BUILDABLE, or the red-fix lane below admits it. The product paths are `ROUTED_PATHS` in the `.memory-tree.conf` at the target's
toplevel: whitespace-separated, repo-root-relative, a trailing `/` naming a directory, matched by
whole segment on the comparable form, so `toolsx/` is not under `tools/`. BUILDABLE means the route
line's spec sits under `<MEMORY_ROOT>/builds/<build>/spec/`, exists, has an H1 naming the unit, and
its status header reads Tier-2 at INPROGRESS, Tier-1 at INPROGRESS, or Tier-1 at SPECCED when
`SPEC_TIER1_CUTOFF` is set and the spec's filename date is on or after it. One buildable unit
admits.

**The dispatch fallback** (`TOOL-aSmoothedDispatch-6`). When no unit on the card's route is
buildable, the gate reads the dispatch rows of the build's run-state file, `RUN_STATE_FILE`
(`<MEMORY_ROOT>/builds/<build>/RUN.md`, the build the route's `- build:` line names), the rows the
unattended driver's `--dispatch` writes. Each dispatched unit the card does not route is judged by
the same BUILDABLE rule, against the spec under that build's `spec/` whose H1 names it, and the first
buildable one admits through the role arm below, as a card-routed unit does. So a card whose route
still names a CLOSED unit does not refuse the builder of the unit the driver dispatched next. With
no run-state file, or none holding a dispatch row, the refusal is unchanged; with rows and none
buildable, it gains one line naming the file and how many units it records. What it does not check:
whether the dispatched pass has committed — a pass's spec goes terminal in its own pass commit, so a
pass committed with its spec left INPROGRESS keeps admitting — and a hand-appended dispatch row is
read like the driver's. No other build's run-state file and no rotated `RUN.LANDED.*` record is read.

**The order** is `checkRouted`'s comment, and it is the only statement of it. In short: a target in
no repository, or in one whose common dir is not the session's (`CLAUDE_PROJECT_DIR`, else the
payload `cwd`), is not gated, so a scratch clone's writes never meet its own conf; a repository with
no conf admits with one witness line; a non-product write reads nothing past the conf but step 5a's
test of the role index's renders, below. An absent
card, a card with no `## route`, and a route with no buildable unit each refuse with their own
remedy — `manifest-check.sh --card --write --session <sid>`, `/session-kickoff`, or the status that
admits. A card the replay wrote is read like any other.

**UNARMED.** A conf that declares `MEMORY_ROOT` or `ROUTED_PATHS` blank or absent, or an entry that
is absolute, climbs through `..` or covers `MEMORY_ROOT`, refuses EVERY write in that repository
except one to the conf itself — the edit that arms it. An entry covering `MEMORY_ROOT` would make
writing a spec need a spec first.

**It fails closed**, unlike the two shell checks: a missing path field, an unreadable conf and a
throw each refuse with the reason named. There is no `agent_id` exemption: a subagent's payload
carries the parent's `session_id`, so it reads the parent's card and is judged by the same order.

**The ceiling.** The main loop's Bash or PowerShell write is never seen — `sed -i`, an interpreter,
a redirect — and the push-time leg owns that guarantee; a role agent's is held to this gate's verdict
by the fifth check below, for the shapes it reads, and its other shell writes escape. A hook-less
or `--bare` run fires no hook. A narrowed `ROUTED_PATHS` is a conf diff, not a refusal. A hand-written card is read like the writer's. A spec
status flipped to INPROGRESS without the owner's approval admits, because the gate reads a status
the agent writes: approval is recorded, not proven. The gate stops forgetting, not evasion.

`readConfKey(bytes, key)` is this home's one shell-grammar conf reader; the review kit's
`spec-audit-optin.js` reads it, through `readSpecAuditDefault`.

**The role arm: WHO writes a spec or a product file** (`TOOL-aOrientedCast-6`), and what a
`none` or `review` role writes anywhere else (`TOOL-dBoundRoles-9`). The same gate reads
the payload's `agent_type` against the role index `.claude/roles.json` at the target's toplevel,
which the roles kit generates; `loadRoleIndex(top)` is the one reader, exported for the roles kit's `spawn-guard.js`.
Four write classes are graded:

- **spec** — a target under `<MEMORY_ROOT>/builds/<build>/spec/`, at any depth. Admitted only from
  a role with `agent: true` and `writes = spec`.
- **product** — a target under `ROUTED_PATHS`. The route arm above runs first and unchanged; once it
  finds a buildable unit, the write is admitted only from a role with `agent: true` and
  `writes = product`. A builder with no buildable route meets the route refusal word for word.
- **none** — a role with `agent: true` and `writes = none` writes nothing in the repository: on a
  target in neither class above, step 6b of `checkRouted` refuses it too.
- **review** — a role with `agent: true` and `writes = review` writes only under the review class's
  folder, `<MEMORY_ROOT>/builds/<slug>/reviews/`, `<slug>` one path segment. The folder is read from
  the index's `classes` map, which the roles kit renders from its one table `WRITE_FOLDERS`, so the
  hook spells no class folder of its own (`checkWriteClass(rel, cls, index, memRoot)`). Any other
  target outside the spec and product classes refuses, the review harness's default `reviewDir`
  included: the refusal names the caller's remedy, a `reviewDir` under that folder. An index with no
  `classes` map, rendered before the key existed, refuses every such write of a `review` role,
  naming the re-render (`render_agents.py --write`, or `adopt-roles.sh --scaffold` in an adopter).

Step 6b reads the index only for a payload carrying an `agent_type`. The main loop, an agent type
the index does not name and a `spec`, `product` or `records` role write outside the spec and product
classes exactly as before. `checkRoleClass(writes, cls)` is the one predicate the spec, product and
6b steps share, exported beside `checkWriteClass` for the shell arm. A 6b refusal names the target,
its class, the role and its `writes`, and the driver's remedy: route the write to a role whose class
covers it.

The main loop (its payload carries no `agent_type`) and an untyped harness agent
(`workflow-subagent`) are refused both, with ONE exception: an `Edit`, `MultiEdit` or `Write` on a
spec whose result differs from the file in exactly one line, its `**Status:**` line, and there only
in the status and date cells. That flip is admitted from the main loop on any spec, and from a
`product` role on a spec its card's `## route` names; rev, tier, base, the tail and every section
stay the spec-writer's.

**The renders are out of every writer's reach** (TOOL-dBoundRoles-6 S1). Step 5a of `checkRouted`,
after the conf's arming and before the class step, refuses a tool write to the role index
`.claude/roles.json`, and to `.claude/agents/<name>.md` where the index names the role `<name>`, for
every writer, a role agent and the main loop alike, with `BLOCKED by scratch-guard: the target below is
rendered by render_agents.py --write, and no writer edits it by hand`, the tool and the target on the lines
below it. An adopter's own file under
`.claude/agents/`, named by no index row, keeps the verdict it had. The policy kit's
`guarded-paths.txt` names the same renders, so its commit guard holds a shell write's commit.

**Arming.** No index adds no arm in a repository that never adopted the roles kit, which sees the
route gate exactly as before. In a GOVERNED tree, one whose `.claude/agents/` keeps a rendered gov
agent file (`checkRoleGoverned(top)`: a `.md` file whose front matter carries both `workflow:` and
`writes:`, the keys the roles kit's renderer writes and Claude Code's own agent files never carry),
an absent index refuses every spec and product write, naming the index and its re-render
(TOOL-dBoundRoles-6 S3). An index that cannot be read, is not JSON, or is not the shape
`{ roles: { <name>: { writes, agent } }, harnesses: [...] }`, its optional `classes` a map of
strings, refuses every spec and product write, naming the file. Both verdicts also bind a role
agent's write outside the spec and product classes, at step 6b. An index naming no `agent`-true role for a class refuses that class as UNARMED.
Each refusal names the target, its class, the writer, the roles the index admits, the index, and the
route to such a role: render its handoff with `handoff.py render --role <name> --build <slug> --part
pointer` and pass the output as the prompt of an `Agent` call whose `subagent_type` is that role, or
name the role in its harness's `roles` argument. A spec refusal also names the status flip.

**Its ceiling**, beside the gate's: the main loop's Bash or PowerShell write is never seen, the
renders' included, and a role agent's meets this arm only through the fifth check below;
a tree whose index and every rendered agent file were both deleted reads as never adopted; a session
launched AS a role carries that role's type. The `records` write class alone is declared in the
index and graded by nothing here: a `records` role writes anywhere outside the spec and product
classes, as before. A hook
script is read afresh on every call, so the arm binds a session from its next write once the tree
its hooks run from holds it.

**The red-fix lane: an open red admits a product write** (`TOOL-aNimbleMend-8`, bounded by
`TOOL-aNimbleMend-14`). A product write does
not always need a routed unit. Where the gate is about to refuse one — no card, no route, no
buildable unit, or a writer the role arm refuses — it asks the lane, step 10 of `checkRouted`'s
order. The lane admits with one witness line when all three hold: the policy key
`bar.inline-red-fixes` reads `on`, or no policy kit resolves beside the hook; the gate ledger
`gate-ledger.tsv` under the worktree's own git dir, which the bar runner and a pass-leg run write,
holds an open red (`readOpenReds`); and the writer is the main loop or
a role declaring `writes = product` (`checkRedLane`, whose comment is the decision's rows). A row is
an open red only on the branch's present state, because the runner carries forward every row a run
did not measure: it has the nine-field form with status `fail` or `timeout`, its name is a leg of
the manifest the conf key `LEG_MANIFEST` names, and its head field is `HEAD` or an ancestor of
`HEAD` the landed revision does not reach, which the policy kit's `readLandedRevision` answers. A
blank `LEG_MANIFEST` reads as the commit grader reads it (`TOOL-aNimbleMend-15`): `gate-legs.json`
beside the run-gates kit `resolveKitDir` finds from the hook's own directory, inside the worktree. A
legacy five-field row, a row with no head, a blank `LEG_MANIFEST` with no such manifest found and a
head that is landed or on another line of history each close the lane; a held leg redded at `HEAD`
opens it. The
witness names the open legs and what the commit owes: a `Red-fix: <leg>` trailer, one leg name per
trailer line, beside `Pass: none`, which the commit grader `routed_commits.py` reads in place of a
unit id. With the key `off` the refusal is byte for byte the one the gate composed; a key read that
refused, or answered any other value, leaves the refusal standing and appends its one line, and
only where a red is open and the writer is one the lane admits: the ledger and the role index are
read first, and with no red open, a broken index or any other writer the key is not read and no
line is appended. A
broken role index closes the lane, and so does an absent one in a governed tree (TOOL-dBoundRoles-6
S3); an absent one in a tree that never adopted the roles kit admits as before. The key and the ledger are read on a would-be refusal only, and
a spec write never reaches the lane. What it does not check: whether the write fixes the red, since
any product path is admitted while any row is open and the commit grader bounds nothing here;
whether a later commit of the branch already fixed the red, since a row at an unlanded ancestor
stays open until a run measures its leg again or the branch lands, and this gate writes nothing to
the ledger; whether the tree the run graded was clean; and a ledger edited by hand or a manifest
edited in the working tree, each read as it stands.

**The third event: `SubagentStart`** (`TOOL-aRoutedQuill-4`). A subagent inherits the hooks but not
the parent's card, so `scratch-guard-subagent.fragment.json` wires the same script on `SubagentStart`
with matcher `*`. A second fragment is safe here where a second PreToolUse one is not, because the
merger re-matches a marker only within one event's groups. `main` sends that payload to
`renderRouteContext` before any `tool_name` test and prints
`{"hookSpecificOutput":{"hookEventName":"SubagentStart","additionalContext":…}}`: the card's path,
its `## route` lines byte for byte, one `checkBuildable` verdict per unit, one line per unit the
dispatch fallback would admit (a buildable unit the run-state file records as dispatched), the
`ROUTED_PATHS` value and what the gate refuses under it. Its silence rules: nothing when the session directory
(`CLAUDE_PROJECT_DIR`, else the payload `cwd`) is in no repository or its toplevel holds no conf,
since the gate admits every write there; exactly one line when the conf is unreadable or UNARMED,
or the session routes no unit. Every sentence states what holds and none directs. The text is
capped at `ROUTE_CONTEXT_CAP`, 10,000 characters, the harness's own cap: past it, route lines are
cut at a line boundary, a cut unit line takes its verdict with it, and a closing line names the card
and how many route lines were left out. It never blocks, and a throw prints nothing and exits 0.

## format-guard — the turn end refuses a final message without the BUILD/SPEC pair

`format-guard.js` is the third hook in this home, wired on `Stop` through
`format-guard.fragment.json` (`TOOL-aHeardState-1`). It reads the payload's `last_assistant_message`
and refuses the turn end, `{"decision":"block","reason":…}` on exit 0, when a session routed to a
live build ends without the charter's `BUILD`/`SPEC` pair, breaks rule r1, leaves a commit made
since its previous stop unreported, or leaves out the `agent` or `returned` line of an agent its turn
dispatched or received. The reason reaches the model as `Stop hook feedback:`, names each
defect and quotes the charter definition it breaks.

**When it arms.** All three, or it exits 0 and prints nothing: the session's orientation card, the card
view of `<git-common-dir>/gov/session-bindings/<session_id>.md`, exists; its `## route` carries a `- build: <slug>` line;
and `<MEMORY_ROOT>/LIVE.md` at the payload cwd's toplevel lists `<slug>`, `MEMORY_ROOT` read from the
toplevel's `.memory-tree.conf` with no default. LIVE.md is the generated non-terminal set, so a build
leaves the hook's reach when its last unit reaches a terminal status. The card and route readers are
`scratch-guard.js`'s, imported through its `module.exports`.

**The grammar is the charter's.** The `BUILD`, `SPEC`, `committed` and `merged` shapes are derived
from the `<!-- microformats -->` fence of the toplevel's `AGENTS.md`, the fence `check-microformats.sh`
keys on: a placeholder `<…>` matches a run carrying no ` · `, `[ · …]` is an optional group, and the
line is anchored at a column-0 `- `. Edit the charter and the hook follows. No fence, or no definition
for one of those four heads, allows with one stderr witness line.

**What blocks.** No bare `BUILD` line; no bare `SPEC` line while the route names a unit with a
`· spec` path; a line after the last bare `BUILD` that is not a bare `SPEC` (the `[pair]` rule); either
line backticked, bold, indented, a heading, fenced or missing its `- ` (rule r1); either line off its
derived shape; and a first-parent commit since the previous armed stop that no bare `committed` or
`merged` line names by a 7+ hex prefix. The last HEAD seen lives in
`<git-dir>/format-guard/<session_id>.head`; the first armed stop records it and requires nothing.
Since `TOOL-aOrientedCast-21`, also an agent the turn dispatched with no bare `agent` line, or
received with no bare `returned` line, in its derived shape and ending `/<agent-id>` after its last
` · `: a line that names the agent but is not bare is rule r1, and a bare one off its shape is named
as such. The reason then quotes both definitions and says to paste the lines `handoff.py agents`
prints. This arm runs only when the fence defines both shapes; otherwise a turn holding an agent
writes one witness line and requires nothing.

**The refusal prints the lines it asks for** (`TOOL-dPavedRoad-2`). A blocking reason adds, after the
definitions, the lines this message owes, derived for it and ready to paste: a `committed` line per
unreported commit, rendered through the charter's own shape from the sha, the worktree's branch and
the subject, a ` · ` inside a value folded to `, `; then each missing `agent` or `returned` line as
`handoff.py agents` prints it. The hook runs that verb with no shell and never with `--write`, using
the selector the turn already names: `--run <run-id>` for a harness agent, `--handoff <path>` from
the `gov:handoff` marker of a direct agent's prompt, an absolute or climbing path refused. The roles
kit is found by `scratch-guard.js`'s `resolveKitDir`, and every spawn of one stop shares a 20 s bound.
A line off its derived shape is withheld. An agent with no marker, no script, no launcher, a failing
verb or a spent bound keeps the sentence naming the verb, with one witness line; a derivation never
turns a block into an allow, and an allowing stop spawns nothing.

**How the turn's agents are read.** From the transcript the payload's `transcript_path` names, read
once and parsed from the end. The turn opens at the earliest of the last run of typed `user` records,
the rule `runlog.py prose` uses, with two exceptions since `TOOL-aOrientedCast-24`: a compaction
summary opens nothing, and neither does a meta record in a run of meta records directly after a tool
result, such as a Skill's expansion or an image's size note. Walking from the end, such a record waits
until the next older `user` or `assistant` record that is not a meta record is parsed, and opens the
turn only when that record holds no `tool_result` or there is none. An idle-wake tick or a stop hook's
feedback follows assistant text, so it still opens its turn. An `Agent` result carrying `agentId` owes an `agent` line, and a
`returned` line too when its status is `completed`. A `Workflow` result carrying `runId` owes an
`agent` line for every `started` entry of `<session dir>/subagents/workflows/<run id>/journal.jsonl`,
and a `returned` line for every `result` or `failed` entry unless it was launched in the background.
A delivered task notification — a `user` record of origin `task-notification`, or a `queued_command`
attachment — owes the `returned` line of the agent its `<tool-use-id>` names, or both lines for every
agent of the run it names; a call in an earlier turn is found by the one raw line carrying its id and
`toolUseResult`. That id is read from the notification's header alone: the first `<tool-use-id>`
before its first `<result>`, so an id the agent quotes in its result names nothing. A run id outside
`[A-Za-z0-9_-]{1,64}` is never joined into a path, and the result's own `transcriptDir` is never
followed. No `transcript_path`, an unreadable transcript or journal, or a run id off its shape allows
the arm with one witness line each; lines in the turn that do not parse are counted into one witness
line, and the arm still grades the records that parsed.

**The bound.** It never blocks when `stop_hook_active` is true, so it refuses at most once per turn
end and keeps no count. Every failure path allows, and an uncaught error exits 0.

**The ceiling.** It does not grade emission mid-turn, the ⏳ heartbeat, any other micro-format, any
field value, or where in the message the pair sits. It never sees a sub-agent's stop. It grades no
stop that follows a block in the same chain, whichever hook blocked, so under an unattended run only
the first stop of each chain is graded. Of the agent lines it does not grade field values, an agent a
sub-agent spawned, an agent a harness run starts after this stop, or a notification queued but not
yet delivered; and it cannot tell a changed transcript format from a turn with no agent, since a
renamed field reads as no agent at all. Of a record carrying two notification blocks it reads the
first block's header id only, so the second agent's `returned` line is not required; no measured
delivery carried two. A typed record that is not a meta record opens a turn wherever it sits, a tool
result before it included, so an owner's interjection or an interrupt splits the turn there and an
agent dispatched before it is not required after it. It does not prove it is wired. The
transcript-level measure that covers what it cannot see is `runlog.py prose` (`TOOL-aHeardState-2`),
which still opens a turn at every typed record, so the two readers differ on the two exceptions above.

## scratch-guard's fourth check: a role agent runs no gate

Gates are the main session's, at the merge or push threshold (`TOOL-aOrientedCast-11`). On a Bash
or PowerShell payload carrying an `agent_type`, after the scratch verdict and the orientation check,
`checkRoleGate` splits the command into simple commands, finds each one's script past any
`NAME=value`, prefix word (`env`, `exec`, `command`, `nice`, `nohup`, `export`, `time`), `timeout`
or launcher, and refuses one that is listed below. A launcher's options and a prefix word's options
are stepped past by the rule table `GATE_OPTION_RULES` (`TOOL-aOrientedCast-14`): `bash -o pipefail`
or `python -X utf8` takes its argument, and a shell option cluster takes one word for each `o` or
`O` it carries (`TOOL-aTrimmedWait-6`), so `bash -eo pipefail` and `bash -euxo pipefail` step past
`pipefail`; a shell's `-n`, a Python `-c` or `-m`, a Node `-e` or `-p`
and `command -v` end the command, which runs no script; a shell's `-c` and `env -S` have their body
scanned once, past any arguments its cluster takes. The same arm refuses a role agent's polling
wait, read by `checkPollWait` over the same simple commands with the shell's reserved words (`do`,
`then`, `if`, `while`, `until` and the rest) stepped for these rows alone: the background command's
exit notification is the wait. A gate row refusing the same command wins. In PowerShell the inside of a
block is read as a command of its own (`TOOL-dBoundRoles-93`), so a gate or a `sleep` in a glued
`{...}` is seen, and a loop is told by `while`, `until`, `for` or `foreach` before a parenthesis, in
any case. There too a leading assignment is stepped (`TOOL-aSharpLatch-1`), so `$o = bash <suite>` is
read as `bash <suite>`: past type casts, generic and array ones among them, with `$env:X`, `${x}`, a compound
operator such as `+=`, an index up to three brackets deep, a property that is a word, a `$name` or a quoted
text, a list `$a, $b =` and a chain `$a = $b =`. It is not stepped where the value opens as an expression,
which runs nothing: past any casts, with a quote, `$`, `,`, `!`, `+`, `-`, `@{` or a number and a comma. So
`$p = "<gate path>"` and `$p = 1,"<gate path>"` are admitted.
`checkRoleGate` reads the role index at the checkout root of three starts in turn: the payload `cwd`,
`CLAUDE_PROJECT_DIR`, then the directory of each candidate's launched script resolved against the
payload `cwd` (`TOOL-dBoundRoles-8`), so a gate run by absolute path from outside every checkout reads the
index of the checkout holding the script. When none of the three resolves, `checkRoleGate` still
refuses rows G2 and G3 with an empty allowlist, saying no checkout root was found; G1 and the
polling rows are unarmed, and one witness line names the three starts. The rows:

| Row | Matches | Admitted when |
|---|---|---|
| G1 leg | its argv equals a leg's of the gate manifest the role index names, from the leg's script on | the role's allowlist names that leg |
| G2 runner | the bar runner, the self-test runner, the unattended gates runner or the pass-leg runner `pass-legs.sh`, by basename, any form | never |
| G3 suite | a `*.test.sh` or `*selftest.py` script, or a script carrying `--selftest` | it carries `--render`, `--list` or `--help`, or it is an allowlisted G1 leg |
| P1 tail follow | a `tail` carrying `--follow`, `--follow=<x>`, or a single-dash cluster holding `f` or `F`; binds a role agent only, where the leak rows R1 and R2 below bind every caller | never |
| P2 sleep in a loop | a `sleep` in a command that also holds a `while` or `until` loop, or, in PowerShell, a `for` or `foreach` loop | never |
| P3 sleep at or over 5 s | a `sleep` of `POLL_SLEEP_FLOOR_S` (5) seconds or more, summed as GNU `sleep` sums, or of a duration that does not read | never |

The allowlist is the role index's `gates` list for that type, which the roles kit renders from the
role's `gates` field, else the `[gates]` table of its policy file; a type the index does not name, `workflow-subagent` and every
built-in among them, may run nothing. `checkRoleGate`'s comment is the ONE evaluation order. An absent
index adds no row of its own checkout, except in a governed tree, where it refuses a candidate naming the index and its
re-render (TOOL-dBoundRoles-6 S3); a broken one refuses a candidate; a manifest that does not read leaves G1 unarmed
with one witness line, and G2 and G3 still bind; a throw inside the arm refuses a role agent. The
refusal names the type, the simple command, the row, the leg, the allowlist and the index, and says
to return the need and verify with a fixture or a probe of your own code.

**A script in another checkout** (`TOOL-aDistantLatch-1`). A command no row refuses at that root, and that is
no allowlisted leg there, meets row G1 once more where its script lies in another checkout: `checkHeldLeg`
grades it by the role index, the allowlist and the gate manifest of the checkout holding the script, each read
once per command. The words after the script resolve against that checkout, as its manifest's own rows do.

| The holding checkout | Verdict |
|---|---|
| has no role index | the one the root gave, whether or not it holds rendered role agents |
| has a role index that does not read | refused, naming that index |
| has an index whose manifest is not named or does not read | admitted, one witness line naming the reason |

Rows G2 and G3 are decided before it, so that checkout's allowlist admits no runner and no suite they
refuse. Where the root's own checkout has no index and is not governed, this is the one row that binds, so a
bar runner run from there is still admitted. It does not check whether the holding checkout is of the same
repository, nor see one whose index was deleted, a script reached through a variable, a leg with an argument
its row does not carry, or a Git Bash spelling, `/c/<path>`, of a leg of the root's own checkout.

**Its ceiling.** The match is textual: a gate reached through an interpreter, an alias, a function,
an assembled path or a `$(…)` inside quotes passes it, and so does a scoped variant of a leg that
adds an argument the leg does not carry, or an option missing from the rule table that takes an
argument. The polling rows do not see a poll through a script, an interpreter, a function or an
alias, a `sleep` under 5 s in a Bash `for` loop, a `sleep` under a shorter `timeout` (graded on its own
duration), a file named like a follow option without `--`, or PowerShell's own wait cmdlets; they do
not read `run_in_background`, so a backgrounded poll is refused too, and a PowerShell loop keyword
spelled in a comment refuses a short `sleep` beside it. No PowerShell brace without a partner, block inside
quotes or block a here-string holds is read as a block. Some PowerShell assignments are not stepped, so what
they run is admitted: a left side holding a parenthesis, `$h[(Get-X)] = ...`, or opening with no `$`,
`[Console]::Title = ...` and the key of `@{ k = ... }`; an index over three brackets deep or holding an escaped
quote or bracket; a property that is a block, `$h.{k}`, a braced variable, `$h.${k}`, or stands after a space or
a `?`; a `::` after a property, an index or `${x}`; and a name with a letter outside ASCII. Some values that run
nothing are refused in error: `$p="<gate path>"` with no space around the `=`, `@("<gate path>")`, and a gate
path glued by an operator to a number, `1+"<gate path>"`, or to a type's member, `[T]::P+"<gate path>"`. It
stops forgetting, not evasion, and the push-boundary bar
is still the guarantee. The main loop, which carries no `agent_type`, is never refused by this arm.

**What the field measurement found** (`TOOL-dBoundRoles-8`, gap-orient-09). A field count of typed
gate runs the arm let through was a count of commands that only NAME a gate script: a suite path
assigned to a variable and read with `sed`, a `grep -E` whose quoted alternation names the bar
runner, a `sed` read of a suite file. The arm reads the quote-aware view (`buildCommandView`) and
admits each, correctly; the counting predicate split segments inside quotes and read an assignment or
an argument as a launched script. Replayed at their commits, the recorded commands of the surviving
transcripts held no true gate run the arm admitted. The census instrument is the replay of the
recorded commands through the exported `checkRoleGate` and `scanCommandHeads`, never a regex of its own.

**The leak rows bind every caller**, the main loop too (`TOOL-aTetheredBrood-4`). After the role-gate
arm admits a Bash call, `checkLeak` of the hook's `leak-rows.js` refuses R1, a process substitution holding a
following `tail`, a lone `sleep` or an endless loop with no way out, and R2, a following `tail` with
neither `--pid` nor an enclosing `timeout`. Each always leaves a process behind it, and the refusal
names the process-monitor kit's `wait.py` in its place. It fails open on a fault of its own. Its
ceiling is the header of `leak-rows.js`; `help/process-cleanup.md` is the page for a person.

**The frame caller binds every caller too** (`TOOL-aCountedHours-26`, `TOOL-aCountedHours-29`). After the role-gate
arm and before the fifth check, `checkFrameCaller` refuses a command running the roles kit's `handoff.py frame` unless
the payload's `agent_type` is `gov-prompt-writer`, the main loop refused with the rest: the script cannot see who runs
it. A prompt writer is held to its own work order. `checkFrameOrder` reads the marker its transcript opens with and
refuses any other file, a file rendered again since the spawn, a command naming no file, and a transcript or file that
cannot be read. `handoff.py render` is refused to a prompt writer alone, because `render --framed-by` would mint a work
order its driver never recorded; `check` and `facts` stay admitted.

`scanHandoffCalls` finds the calls. It reads the script behind a prefix word, a launcher held in a variable, `uv run`,
`xargs`, `python -m handoff`, a PowerShell assignment, an unquoted `$( )` and a shell `-c` body at any depth. It reads a
quoted word as a command only where the word stands after a program that runs its argument (`TOOL-aCountedHours-31`), a
name of `COMMAND_RUNNERS` compared without its path: `eval`, `iex`, `invoke-expression`, `start-process`, `trap`, `env`,
`watch`, `ssh`, `su`, `sg`, `bash`, `sh`, `dash`, `zsh`, `ksh`, `pwsh`, `powershell` and `cmd`. The name counts where it
heads its command, or where a command option stands after it (`TOOL-aCountedHours-33`): `COMMAND_OPTION` admits a `-c`
cluster, `-Command`, `/c` and `//c`. So `rg -t sh '...'` passes. In PowerShell a runner's argument in parentheses is
read too, as in `iex ($p + "...")`. Every other quoted word is
text, so a search, a comparison, a commit message or a record that quotes the words passes, and so do the arguments of a
launched script. `xargs` is not on the list: `xargs grep '...'` passes, and `xargs bash -c '...'` is caught by `bash`.

Quotes are read by `buildLexedView`, one left-to-right pass per tool that settles comments, escapes, here-strings,
heredocs and quotes together, so an apostrophe in a comment hides no later call and a framing handed on a heredoc or a
here-string is text. A `#` after whitespace, `;`, `|` or `&` opens a comment. Where the character before it does not
settle that, after a parenthesis in Bash, after any other character in PowerShell, or inside an unquoted `${ }`, the
command is read twice, once with each such `#` a comment and once with each one text. A call in either reading is
refused, and the command counts as left open only where both readings end open. No other arm reads that view. A throw
refuses every caller, and only a command naming `handoff` and one of the two verbs reaches the walk.

What is refused in error, and the remedy:

- an unquoted `handoff.py frame` among the words of any command, `echo` and `grep` included: quote it;
- the quoted words after a runner that only prints or searches them, such as `ssh host "grep handoff.py frame x"`: quote
  the words again inside, `ssh host "grep 'handoff.py frame' x"`;
- the quoted words after a word that spells a runner and a command option, as in `rg -t sh -c "handoff.py frame"`: put the
  pattern first;
- in PowerShell, the quoted words of another command in the parentheses after a runner, or in those of an `if` or an
  assignment whose first command is one, `iex ((gc x) + (rg "handoff.py frame x"))`: run that command on a line of its own;
- a call named in a comment that opens straight after a parenthesis, `(# handoff.py frame x`: put a space before the `#`;
- a command naming the script and either verb that ends inside a quote or a heredoc, for every caller, since a call after
  the open quote cannot be told from text: close it;
- in PowerShell, a command naming both whose typographic quotes hold an odd ASCII quote, `“it's”`: use ASCII quotes.

What escapes it:

- the module imported by a script;
- a renamed copy;
- a verb or a script name assembled at run time or split by quotes;
- a call inside a quoted `$( )` or backticks;
- a quoted command given to a script as its argument, or built inside a `-c` or `-e` program;
- a command piped to a shell, or handed to one as a heredoc, and a substitution inside a heredoc's body;
- a program off `COMMAND_RUNNERS` that runs its argument, such as `git -c alias.x='!...'` or `parallel`, and a shell held
  in a variable, `"$SH" -c "..."`;
- a runner behind another program with no command option after it, `sudo ssh host "..."` or `xargs env -S "..."`;
- a runner's quoted text holding a quote of the other shell's kind, since it is read by the rules of the tool that holds it;
- a command holding two unclear `#`, one a comment and one text, where neither reading alone shows the call,
  `echo ${x}#y; <call>; $z = "a"#don't`;
- in PowerShell, a call between typographic quotes that each hold an ASCII quote, `echo ‘a"b’; <call>; echo ‘c"d’`;
- in PowerShell, a runner's second parenthesis, `iex ($a) ("...")`, and a script block inside its parenthesis;
- `-mhandoff` with no space, and a PowerShell argument array joined by commas;
- a `cd` into another checkout in the same command, since the work order is read under the payload's `cwd`.

A machine without the hook has no such check.

## scratch-guard's fifth check: a role agent's shell write

`TOOL-dBoundRoles-7`. On a Bash or PowerShell payload carrying an `agent_type`, after the role-gate
arm, `checkShellWrites` holds every write target the one scanner, `scanWriteTargets`, finds in the
command to the verdict an `Edit` or `Write` of that target gets, and to the agent's work order's
allowance where one was handed. The scanner reads each operand and each redirect from the simple
command that holds it (`TOOL-dBoundRoles-86`): `scanRedirects` takes every redirect operator and its
word, glued or spaced, `>|`, `&>>`, `<>`, `>&<file>` and PowerShell's `*>` among them, out of the
command, and `scanWriteOperands` reads the operands `scanCommandHeads` leaves, the directory of a
target-directory option of `cp`, `mv` and `install` included. A trailing `2>/dev/null`, a comment or
the next line's command is no operand; a redirect in a `bash -c` body and an unquoted substitution are
read; a duplication, a process substitution, a comparison in `[[ ]]` or `(( ))` and an escaped arrow are
no target. The tool's name says whether the command is PowerShell, where the last two are redirects and
the inside of a block is read as a command of its own, the block standing for no word of the command that
holds it (`TOOL-dBoundRoles-93`): `{cp a q}` writes `q` and never a brace, while `${d}/x` and `@{}` stay whole.
The command is read in one left-to-right walk in the tool's own order, `readCommandWalk`
(`TOOL-dMendedShelf-1`), so a comment, an escape and a here-string are read before quotes pair: an
apostrophe in a `#` or `<# #>` comment, a Bash `\'`, a PowerShell backtick, a `@' '@` here-string and an
arithmetic `(( 1<<k ))` hide no later write, an escaped quote opens none, and a heredoc opens only outside
quotes, comments and an arithmetic span; a Bash `$'` run is ANSI-C quoting, so its `\'` closes nothing.
A `$( )` or backtick pair inside a `"` run is read by the same walk to its own closer, so a heredoc, a
comment, a here-string or an escape inside `x="$(cat <<EOF ...)"` hides no later write either; where
such a substitution is left open, a role agent's call is refused, since the walk cannot read where it ends.
PowerShell's own rules are a backtick escape and a doubled quote.
It reads, beside the shapes the write-target guard below always read:

- the file operands of `sed -i` and `sed --in-place`, and of `perl -i`;
- the string-literal first argument of an interpreter's write call — `open(<lit>, "w")` (any mode
  holding `w`, `a`, `x` or `+`), `Path(<lit>).write_text(`, `Path(<lit>).write_bytes(`,
  `writeFileSync(<lit>` and `appendFileSync(<lit>` — inside a `python`, `python3` or `py` `-c` body,
  a `node -e` body, or the heredoc a `python -`, `python3 -` or `node` with no script reads, and
  PowerShell's `[IO.File]::WriteAllText(<lit>`, `WriteAllBytes(<lit>` and `AppendAllText(<lit>`;
- each path a `git apply` patch names on a `+++ b/<path>` or `rename to <path>` line, read from the
  patch file (resolved against the payload `cwd`) or from the command's own heredoc; `--check`,
  `--stat`, `--numstat` and `--summary` write nothing.

A real device is set aside and never placed (`DEVICE_NAME`, `TOOL-dSettledFork-7`): exactly
`/dev/null`, `/dev/stdout`, `/dev/stderr`, `/dev/tty` and `/dev/fd/<n>`, and `nul` or `con` in any
case. Every other target, `/dev/zero` and `/dev/../<path>` among them, is placed, so a spelling the
set misses is judged as a path. On Windows `buildNativePath` resolves the `.` and `..` segments of an
MSYS spelling that opens with one `/` before it folds the drive, so `/dev/../c/x` is placed at `c:/x`,
where Git Bash writes it; a `//server/share` spelling is left as written.

Each target is placed against the payload `cwd`. One in no repository, or in one that is not the
session's, is left to the write-target guard's rules. Every other is judged by `checkRouted` on a
synthetic `Write` payload carrying the target, the payload's `cwd`, `session_id` and `agent_type`,
so the route arm, the role arm, step 6b with its `classes` map, the policy file's arm and the
red-fix lane class it exactly as they class an `Edit`. The synthetic payload carries no content, so
a shell edit of a spec by a role outside the spec class is refused: the status flip stays the `Edit`
route. `checkShellWrites`'s comment is the ONE evaluation order.

**The allowance.** `readWorkOrderAllowance` reads the prompt the agent was spawned with, the first
`user` record of its transcript, `<session dir>/subagents/agent-<agent_id>.jsonl` or
`<session dir>/subagents/workflows/<run id>/agent-<agent_id>.jsonl`, the session dir being the
payload's `transcript_path` without `.jsonl` and each id admitted only in the shape
`[A-Za-z0-9_-]{1,64}`; it reads the transcript's first 256 KB. The `### allowance` block of that
prompt's `## Task` section, one repo-relative prefix per `- ` bullet, is the allowance: a target
the class verdict admits is admitted only under one of its entries, matched by `checkRoutedEntry`,
the one matcher of the `ROUTED_PATHS` grammar the product class reads too. A block reading `none`
admits no repository write. A pointer prompt holds no section, so `readPointedTask` reads the one in the file its
marker names, under the checkout of `CLAUDE_PROJECT_DIR` and then of the payload `cwd`, and takes it only where it
hashes to the marker's `task-sha`: a file edited or gone since the spawn denies the write, naming the path and the
digest, so an agent cannot widen its own allowance (TOOL-aCountedHours-25). Only an allowance narrows: a target the
class refuses is refused whatever the block says. No transcript, no readable first record or no block holds the write to its
class alone, with one witness line naming `allowance not located` and why.

**The refusal** names the target, the shape that wrote it, the write gate's verdict or the
allowance it fell outside with the file it was read from and the work order's marker line, and the remedy's
actor: the driver, which re-scopes the work order or routes the write to a role whose class covers
it. A throw inside the check refuses a role agent; the main loop, which carries no `agent_type`, is
never judged by it and meets only the write-target guard and the orientation check.

**What it does not check.** A write from inside a script file the command runs; a target computed
at run time (a variable, `os.path.join`, a template literal); a heredoc fed to an interpreter the
list does not name; a `sed`, `perl`, `git` or interpreter that does not head its simple command
(`xargs sed -i`); `rm`, `mv` of a file out of a folder, `git checkout`, `git restore`, `git stash`,
`git merge` and `git am`; a patch read from a pipe, or one whose paths `-p` or `--directory` move,
its paths placed against the payload `cwd`; and a transcript an agent rewrites, since it lives
outside the repository. Of the operands and redirects: one inside a quoted `$( )` or backticks; an
operand after an escaped separator, or after an unquoted substitution whose parentheses do not balance;
a PowerShell operand built in parentheses, a PowerShell block with an unpartnered brace, in quotes or
in a here-string, and a PowerShell alias or cmdlet the list does not name; a
target directory glued to a longer option cluster (`-vtDIR`) or an abbreviated `--target-directory`; and
the `-d` form of `install`, of which the last operand is read. A comparison in more than one nested
parenthesis level, one across lines, and an unquoted arrow inside `${ }` read as redirects, so they
refuse rather than escape; quoting is the remedy. A word such as `install` or `touch` left unquoted as an argument
(`grep -n install x`) still reads as a write, as the write-target guard reads it; quoting it is the
agent's remedy. It stops forgetting, not evasion.

The same walk has a read side, which refuses nothing (`TOOL-dFurnishedOrders-14`). `scanShellReads` answers the one
file a Bash command reads and the lines it prints, from the table `SHELL_READERS`: `cat <file>`, `head` and `tail` with
`-n <k>` or `-<k>`, `tail -n +<k>`, `sed -n '<a>,<b>p' <file>`, and `grep <pattern> <file>`, which counts as the whole
file. Each takes one file and no other option. A command of more than one simple command, an output redirect or an
unquoted substitution among them, is no read, and neither is any other program. A read scan claims no write
shape: `sed -i` is `scanWriteTargets`' alone. The roles kit's `answered-calls.js` is its reader.

## scratch-guard's sixth check: the main loop's read tools

`TOOL-dBoundRoles-10`. On a `Read`, `Grep` or `Glob` payload, `main` calls `checkDriverRead` after its
`SubagentStart` branch and before its write-gate branch, then exits, so a read never reaches
`checkRouted` or the Bash checks. It reads the policy key `driver.reads` through the policy kit's
`readPolicy`, found through `scratch-guard.js`'s `resolvePolicyHelper` as the red-fix lane reads its key, at the
toplevel of the payload `cwd` (else `CLAUDE_PROJECT_DIR`), at the landed revision. First match wins:

- a payload carrying an `agent_type` is admitted: a worker keeps its read-only probes;
- a start in no repository is not this check's, and is admitted;
- no policy kit beside the hook admits with one witness line, `driver.reads unarmed`;
- `read-only-probes` admits all three; `state-reads-only`, the default, admits `Read` and refuses
  `Grep` and `Glob`, the two whose every use is a search; `none-scout-only` refuses all three;
- a refused key read refuses, naming the reader's line, since an arm that cannot read its key does not
  admit, and so does a throw inside the check, for the main loop.

**The refusal** names the key, its value, the driver's remedy, a scout (the `gov-researcher` role)
dispatched through a rendered handoff, and the owner's, another value set through the policy file's
one door, the loop kit's `policy_edit.py`.

**What it does not check.** Which file a `Read` names: no record says what the driver was handed, so
`state-reads-only` cannot hold a `Read` to it; and the main loop's `grep`, `find` or `cat` run through
Bash, which this check never sees. Each `Read`, `Grep` and `Glob` launches the hook, and a main-loop
one spawns the policy reader.

## Rule 9 and scratch-guard's seventh check: `actions.free`

Every write, spawn, commit or push belongs to the item in flight (`KICK-dKeptSession-8`). scratch-guard
runs the check on an Edit, Write, MultiEdit or NotebookEdit once the write gate admits it, and on a
Bash or PowerShell call once the role-gate and shell-write arms admit it, before the item-boundary step; the roles kit's
spawn guard runs it as rule 9 on every `Agent` and `Workflow` call, after rule 7, through scratch-guard's
exported `checkFreeAction`. The item in flight is the `item —` line of the `## pointers` section of
the card file `.claude/orientation-card.md` at the payload's checkout root, read by
`readItemPointer` with no spawn. The check is armed when that section stands, the file's
`card-owner —` line names the payload's session, and its route names a build. A role agent's
payload carries the parent's session id, so its acts read the parent's pointer.

The act class is `deriveActClass`'s, strongest first: `push` where the command matches
`PUSH_SHAPED`, `commit` where it matches `COMMIT_SHAPED` (both built by `buildGitShaped`, one
grammar), `write` for a write tool or a command naming a write target, `spawn` for an `Agent` or
`Workflow` call, and `read` otherwise. With an instance key on the `item —` line every act is
admitted. With `item — none` the policy key `actions.free` decides, read in process by
`readPolicyValue`:

| Pointer | Class | `read-only-probes` | `item-reads-only` | `recorded-anything` |
|---|---|---|---|---|
| an item | any | admit | admit | admit |
| `none` | `read` | admit | refuse, unless a boundary command | admit |
| `none` | `write`, `commit` | refuse, unless a route below covers it | refuse | admit, one log line |
| `none` | `push`, `spawn` | refuse | refuse | admit, one log line |

A boundary command is a call each of whose simple commands has the head `position.py`, the loop
kit's position engine, or `manifest-check.sh`, the kickoff checker (`BOUNDARY_HEADS`), so a strict
session can always move to its next item. The log is `gov-free-actions.log` under the git common
dir, one line per recorded act: `<iso> · <session> · <class> · <tool> · item none`. A value outside
the three refuses, naming it. An absent policy kit, or a key read that refuses, reads the default
`read-only-probes` and prints one `NOTE —` line saying which.

**The two routes at `item — none`** (`TOOL-dSettledFork-3`). Under `read-only-probes` a `write` or a
`commit` is admitted where every path it names is covered, by `checkFreeRoutes`:

- the records of the routed build: a path below `<MEMORY_ROOT>/builds/<build>/`, and, in a commit's
  staged set alone, an index the memory-tree kit's `kit.toml` declares for `gen_build_index.py`
  (`readGeneratedIndexes`);
- a red fix: any other path of this tree outside `<MEMORY_ROOT>/builds/`, or a file in no repository,
  while the red-fix lane is open to the writer. `readRedLane` is the lane's one reading, the write
  gate's too, so the two checks cannot disagree.

Another build's folder, another repository or worktree, and a path that cannot be placed, one
holding a `$` or a backtick, or a relative one in a command that changes directory, are covered by nothing.
Only a real device is set aside before the routes, the same `DEVICE_NAME` set the shell-write check
reads: `/dev/null`, `/dev/stdout`, `/dev/stderr`, `/dev/tty`, `/dev/fd/<n>`, and `nul` or `con`
(`TOOL-dSettledFork-7`). A command whose only target is one of them names no path this check can
judge and is refused. Any other target, `/dev/zero` or `/dev/../<path>`, is placed where the shell
writes it and needs a route, so a record beside it does not carry the command.

A commit is judged by its staged paths, and only where the index answers for it (`scanCommitShape`):
one plain `git commit` in the card's tree, `-C` its only option before the verb, after it only
`-m`, `-F`, `--trailer`, `--author`, `--date`, `--cleanup`, `-q`, `-v`, `-s`, their long forms and
`--no-edit`, and beside it only `git status`, `diff`, `log`, `show` and `rev-parse`. So `-a`,
`--amend`, `--no-verify`, a pathspec, a `git add` on the same line, a second `cd` and a word naming a
`GIT_` variable are each refused. Stage first, in a call of its own, then commit.

An admitted act prints one line naming its route, and a refused one adds two lines to the refusal:

```
scratch-guard: actions.free admits this Bash commit at item — none — the records of tFix
Two acts are admitted at item — none: a red fix, while a leg is recorded red on this branch, and the records of tFix, below memory/builds/tFix/.
This one is neither: git add runs beside the commit; stage first, then commit in a call of its own.
```

What the routes do not check: that a write fixes the red, that its commit carries the `Red-fix:`
trailer, which the commit grader asks, that a record is true, or what a script the command runs writes
or stages.

The refusal, from scratch-guard, its head line rendered from this kit's `messages.json`; rule 9 prints
`checkFreeAction`'s same two lines under the roles kit's own head line, `hooks.spawn-guard.free-action.deny` in that
kit's `messages.json`, `BLOCKED by spawn-guard: rule 9 (KICK-dKeptSession-8) refused this call: …`, and the tool's
name:

```
BLOCKED by scratch-guard: the session's `actions.free` arm refuses this act. Below, in order: its refusal and remedy, any note, and the card preconditions a refused commit does not meet.
actions.free (item-reads-only) refuses this Bash read — the card of tFix reads item — none.
Run the act inside the item that owns it, or file it as an intake.
rule — free-action
```

scratch-guard's refusal of a `commit` ends with the list of the second check, after those lines
and the `NOTE —` line where there is one (`KICK-aKeptRoute-2`): the heading
`Card preconditions this commit does not meet, each with the command that meets it:` and one line
per unmet row of `readCardPreconditions`, the `item` row among them with
`bash <checker> --card --boundary --build <build> --session <sid>`. That list is read with
`itemRefused` set, so its `item` row reads unmet whatever the routes say; the second check's list,
read with the payload, gives no `item` row for a commit the routes cover. The refusal of a write, a push or
a read carries no list, and rule 9 prints none for a spawn.

No card file, or one with no `## pointers`, adds no check and prints nothing. A card that carries
pointers and does not arm, owned by another session or routing no build, admits with one line:
`scratch-guard: actions.free unarmed — <why>`, or `spawn-guard: rule 9 unarmed — <why>`. An armed card
whose `item —` line reads `skipped: <why> · at <sha8|unborn>`, the line the card engine prints when
its position read does not answer, admits the same way, its why read whole to the line's last
` · at` tail (`KICK-dKeptSession-43`):
`scratch-guard: actions.free unarmed — item pointer skipped: <why>`, or
`spawn-guard: rule 9 unarmed — item pointer skipped: <why>`, so a missing loop kit never blocks the
commit that installs it. Once armed, a missing `item —` line refuses, and so does any
other line that is neither an instance key nor `none`, as `item pointer malformed: <line>`, and every
throw: scratch-guard's `the actions.free arm threw`, and rule 9's `threw`. A card file that exists
and cannot be read refuses too.

**Its ceiling.** The class reads the command line as text, so a write the shell-write check's scanner
does not see, and a commit or push made through an interpreter, a script, an alias or the lander, passes as
a read, and the push-time leg keeps that guarantee. The `Read`, `Grep` and `Glob` tools never reach it. A hand-edited card file is read like
the engine's. Between a commit and the boundary verb's rewrite the pointer still names the item just
finished, so acts pass under it; a role agent still running when the pointer moves to `none` is
refused under the default. A skipped `item —` line disarms the check for as long as the engine
prints it, saying so on every call. It stops forgetting, not evasion.

## scratch-guard's prompt branch: the owner's slow-suite grant and refusal

On `UserPromptSubmit`, wired by `scratch-guard-prompt.fragment.json`, `writeSuiteGrant` reads the
prompt the owner typed line by line, skipping a line quoted with `>`. A `slow suites: <names>` line
appends a grant to `<git common dir>/suite-grants/<session id>.tsv`, the file `check_suite_grant`
reads. A refusal line, `no slow suites` and the wordings `SUITE_REFUSALS` lists, empties the names
collected so far, and the prompt's last line decides (`TOOL-dSettledFork-5`). A standing refusal is
recorded by `writeSuiteRefusal`: one `<epoch> TAB refuse TAB <session id> TAB <branch ref>` row in
`<git common dir>/suite-grants/refusals.log` for each distinct branch of the project directory's and
the payload directory's worktrees, then the session's `.tsv` emptied. A later phrase line grants as
before and, where `refusals.log` exists, appends `lift` rows. The unattended kit's `gate-guard.js`
reads the log through its own `readSuiteRefusal` and grants nothing while the last row for the
session or the branch refuses; the two spell `SUITE_REFUSAL_LOG` apart and its suite pins them equal.
`checkGrantWrite` refuses an agent's write to any `suite-grants/` path, the log included. The branch
never blocks a prompt; it prints one line only when a refusal could not be recorded. It does not read
a refusal in other words, and `help/slow-suites.md` is the page.

## The authoring rule for kit files

*Here because the charter template had no room for it: it sits within a few hundred bytes of its
gated ceiling and already past its recorded high-water, so adding a rule there would price it
against the ceiling rather than against its value. This README and the repo charter carry it.*

**A kit file names nothing outside itself by literal.**

- Its own kit directory and the tool root are DERIVED at run time. An empty derivation is a
  REFUSAL — never a fallback to a guessed prefix, which is the shape that makes a broken install
  look like a working one.
- A sibling kit is a token the render channel fills. So is anything a non-program document must
  SAY rather than execute. An unresolved token is a refusal, not an emitted brace.
- An ENGINE is not rendered, so it reaches a sibling kit through `resolve_kit_dir`: the install
  receipt first, then two probes beside its own directory, then a refusal naming all three.
- A replicated policy value is extracted or rendered from the one file that owns it. Retyping it
  creates two answers to one question, and the copy is always the one that rots.

**Why it is a rule and not a preference.** The deployer writes gov's bytes VERBATIM. A literal
naming a kit path therefore arrives unchanged in a target that installed at its own prefix, where
it resolves to nothing — silently, at the moment somebody needed it.

**How it is enforced.** The install-prefix gate, a PURE BAN since `TOOL-aRepatriatedFork-30`: one
predicate over every tracked file under the kit surface, zero tolerance, and a hit named by
`<path>:<line>`. It carries no list of grandfathered literals, no waiver registry, no line marker
and no mode that writes anything, because each of those was an exemption a pass could grant
itself. A render of a shipped template is left out only while it matches that template whole, and
the template is graded in its place. A path a fixture must lay out at a foreign prefix names each
kit through a variable holding that kit's derived directory name, which is the one spelling the
gate cannot see and says so in its header.

## scratch-guard — the write-target guard, and what it cannot see

The second hook in this home, wired on `Bash|PowerShell`, reads each tool call's TEXT for write
targets (redirects in every spelling the fifth check names, the operands of `tee`/`touch`/`mkdir`, the
last operand of `cp`/`mv`/`install`/`rsync` or the first three's target directory, each read from its
own simple command since `TOOL-dBoundRoles-86` and with no tool name, so as Bash; a
`TMPDIR=`/`TMP=`/`TEMP=` assignment, and since `TOOL-dBoundRoles-7` the file operands of `sed -i`
and `perl -i`, an interpreter's literal write call and the paths a `git apply` patch names, the
fifth check's list above) and denies one that lands where agent scratch does not belong.
Deny is stderr plus exit 2; allow prints nothing. The sanctioned roots are DERIVED, never authored:
`TMPDIR`, `TEMP` and `TMP` at run time, `<home>/.claude`, and the CLI's own scratch base
`<os.tmpdir()>/claude`. A target under one of those is allowed before any rule runs.

**The five rules**, each a `kind` the deny message names in its own sentence:

- `home` — a target under the operator's home directory that is not under a sanctioned root.
- `drive-root` — a target that creates a NEW top-level entry at a drive root, `C:/gvi`; the
  conventional names are `DRIVE_ROOT_CONVENTIONAL` in the hook.
- `empty-var` — a target opening with `$TMPDIR`, `${TMP}`, `$TEMP` (any of the three, braced or
  not) whose variable is empty or unset in the hook's environment, so the bytes land at the
  filesystem root. A non-empty variable is expanded and grading continues on the result; a
  `${TMPDIR:-default}` form expands to its default when the variable is empty; a variable the SAME
  command assigns (`TMP=$(mktemp -d); echo x > $TMP/f`) is not graded, because its value is
  unknowable textually.
- `tmp` — a target at or under `/tmp`, denied by owner ruling on 2026-09-14 even on a Git-Bash host
  where `/tmp` is a mount onto TEMP, because the habit is what is being ended. A temp variable
  whose value is exactly `/tmp` contributes NO allowed root, or `TEMP=/tmp` would re-open every
  write the rule closes; `/tmp/sub` as a value still does. `<os.tmpdir()>/claude` stays allowed
  INSIDE the prefix, so a POSIX host whose scratchpad sits under `/tmp` keeps its one destination.
- `posix-root` — a target that creates a new top-level entry at the POSIX root, `/mir/x`; the
  conventional names are `POSIX_ROOT_CONVENTIONAL`, with `tmp` and `temp` deliberately absent so
  the two rules cannot disagree about `/tmp`.

**What the predicate does NOT catch, because it is textual and stays so.** Four shapes walk past
it, and the upgrade path if they stop being rare is a real tokenizer rather than more regexes:

- Variable indirection beyond the three temp spellings and `~`/`$HOME`: `D=/tmp; echo x > $D/f`
  is graded as an unresolved token that misses every rule.
- A `cd`: `cd /tmp && echo x > y` writes a relative path the hook reads as repo-relative.
- A heredoc'd script: a Python `open('/tmp/x','w')` inside a `<<EOF` body is blanked before
  scanning, so nothing inside it is a target, except in the heredoc a `python -`, `python3 -` or
  `node` with no script reads, or a `git apply` reads (`TOOL-dBoundRoles-7`). A script written to a
  file and then run is not read.
- A PowerShell variable spelling: `$env:TEMP\x` opens with `$env:`, which none of the three
  spellings match; the corpus measurement that motivated the rules was Bash-shaped, so this is
  stated rather than closed.

The suite is `scratch-guard.test.sh`. Its arms hand every environment override to the hook from
INSIDE node — a JavaScript prelude on `process.env`, the hook spawned as that node's child — because
on a Git-Bash host the MSYS runtime rewrites a POSIX-shaped `TEMP=/tmp` on its way to native
`node.exe`, and GNU `env` refuses `-u` after an assignment.
