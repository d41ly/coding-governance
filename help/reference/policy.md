<!-- gov:rendered from tools/playbook/references.toml doc.reference.policy; edit the registry, not this page -->
<!-- unit: unit.policy-schema -->
# Policy

## `charter.override`
<!-- usage: policy:charter.override 0cd8bb7f -->
Which wins when a live instruction conflicts with the charter: the charter unless the owner overrides it in so many words, the live owner instruction, or the charter always; an override taken is recorded in the build's folder.

```text
charter.override = "absolute"
```

## `charter.practices`
Documented on [help/charter.md](../charter.md).

## `core.bypass`
<!-- usage: policy:core.bypass 110702af -->
Whether a permitted bypass skips the core checks with every other leg, its core red reported or blocking after, or never: under never the meta-check reds a core leg that carries a leg guard.

```text
core.bypass = "never"
```

## `core.exceptions`
<!-- usage: policy:core.exceptions d1e9338d -->
Which exception records excuse a core red: any well-formed record a session wrote, only an owner-written one whose expiry is still ahead, or none, every record then red.

```text
core.exceptions = "owner-only-expiring"
```

## `design.forks`
<!-- usage: policy:design.forks e527b0d6 -->
Who may resolve a spec's open fork: an agent, whatever the fork's class; an agent for a fact or a goal, while a preference waits for the owner; or the owner alone.

```text
design.forks = "preference-forks-park"
```

## `design.reentry`
<!-- usage: policy:design.reentry cc2c80e9 -->
What sends a changed feature back to its feature design instead of one unit's spec: a breaking interface change, changes that touch two or more units, a review that found a flaw across units, or a flag by the planner or the owner.

```text
design.reentry = ["interface-change", "planner-or-owner-flag"]
```

## `attendance`
Documented on [help/loop.md](../loop.md).

## `policy-file.on-invalid`
Documented on [help/policy.md](../policy.md).

## `hooks.bypass`
<!-- usage: policy:hooks.bypass c687519d -->
Whether a hook bypass is only recorded or also refused. Under both values each one is recorded as a decision=bypass line in the git common dir's runlog/pushes.log: a landing the pre-push hook never allowed, which the lander reports landed UNGATED, and a pushed pass commit with no Commit-Checked: trailer, which the unattended commit check never saw. Under allowed the push proceeds and the pass-order leg lists such commits as a note. Under refused the pre-push hook refuses them, the pass-order leg reds on them, and the lander and the hook refuse every landing until verdict names an off-node backend, since a hook on the bypassing node cannot refuse its own bypass. Read at the default branch's tip by the hook, at the landed revision by the lander, and at the graded commit by the leg.

```text
hooks.bypass = "refused"
```

## `deps.messaging`
Documented on [help/loop.md](../loop.md).

## `landing.order`
Documented on [help/loop.md](../loop.md).

## `actions.free`
Documented on [help/orientation-card.md](../orientation-card.md).

## `roles.effort.<role>`
<!-- usage: policy:roles.effort.<role> 1369dc13 -->
The reasoning effort one role's agent runs at, the second step of the effort order: it beats roles.effort.default and the roles kit's house file, and loses only to a harness stage's own key. Unset, the level falls to roles.effort.default, the house file, then the role's declared effort.

```text
roles.effort.gov-builder = "high"
```

## `roles.effort.<workflow>.<stage>`
<!-- usage: policy:roles.effort.<workflow>.<stage> 28a188d0 -->
The reasoning effort one stage of a harness workflow runs at, the first step of the effort order: it beats the stage's role key, roles.effort.default and the roles kit's house file. Unset, the stage takes its role's level.

```text
roles.effort.spec-review.skeptic = "medium"
```

## `roles.effort.default`
<!-- usage: policy:roles.effort.default 894f4c65 -->
The reasoning effort every role agent runs at, the third step of the effort order: it beats the roles kit's house file and the role's declared effort, and loses to a role's or a stage's own key. Unset, the house file's levels apply, then each role's declared effort.

```text
roles.effort.default = "medium"
```

## `roles.model.<role>.<harness>`
<!-- usage: policy:roles.model.<role>.<harness> 29078b7c -->
The model one role's agent runs on one harness, keyed by the harness so a key for another harness never moves this one's; the claude-code render writes it as the agent type's model. Unset, the role's declared model applies.

```text
roles.model.gov-builder.claude-code = "opus"
```

## `reuse.delivery`
<!-- usage: policy:reuse.delivery 1a9f0e2d -->
How a work order receives its unit's reuse slot, the scout record's matches read by the codebase-map kit's house_index.py --slot: rendered into every role's work order but the reuse scout's, or only into the work order of a role whose reads names field.task.reuse.

```text
reuse.delivery = "on-demand"
```

## `reuse.propose`
<!-- usage: policy:reuse.propose a0274306 -->
Which units of a build owe a reuse entry when they close: each unit whose reuse audit found no existing seam fits, every unit of the roster, or none, the owner naming the features to enter.

```text
reuse.propose = "every-unit"
```

## `annotations.grammar`
<!-- usage: policy:annotations.grammar 587e8842 -->
Whether a code comment must carry a gov:note head line: only blocks that carry one are graded, or every comment block a change touches must open with one; pushed-at-read grades as voluntary.

```text
annotations.grammar = "required"
```

## `asks.acceptance`
<!-- usage: policy:asks.acceptance 4225e190 -->
Whether the record door files an ask whose clauses state no acceptance, neither an accept clause nor a seen clause with a run command: refuse it unwritten, or file it and report it not ready, the memory hygiene check grading it after.

```text
asks.acceptance = "grade"
```

## `decisions.major`
<!-- usage: policy:decisions.major f6c0d2aa -->
Who settles a row of the decision log the two raters class major: their agreed class, the owner ratifying each agreed major row, or the owner ruling every major or split row; a split row is the owner's under every value.

```text
decisions.major = "author-owner-ratifies"
```

## `builds.slug-words`
<!-- usage: policy:builds.slug-words 849f618e -->
How many capitalised words a new build slug carries after its node letter, as lo-hi; a changed range binds new mints only, and every slug minted before it still reads.

```text
builds.slug-words = "2-2"
```

## `builds.slug-style`
<!-- usage: policy:builds.slug-style b3a295eb -->
Where a new build slug's words come from, a humorous pick or a description of the build; the style is recorded with the slug and never changes its shape.

```text
builds.slug-style = "descriptive"
```

## `builds.slug-date`
<!-- usage: policy:builds.slug-date 643d0750 -->
Whether a build's opened date is left out, shown beside its slug in the generated views, or written into a new slug after the node letter, as eight digits or a hyphenated date.

```text
builds.slug-date = "shown"
```

## `runtime.agents-in-flight`
Documented on [help/agent-limit.md](../agent-limit.md).

## `notify.owner`
<!-- usage: policy:notify.owner 42cdf26c -->
Which events report the build's progress to the owner as one progress line.

```text
notify.owner = "park-and-landing"
```

## `deps.landing`
Documented on [help/loop.md](../loop.md).

## `mailbox.reads`
Documented on [help/loop.md](../loop.md).

## `mailbox.notice`
Documented on [help/loop.md](../loop.md).

## `mailbox.fetch-seconds`
Documented on [help/loop.md](../loop.md).

## `context.on-full`
Documented on [help/orientation-card.md](../orientation-card.md).

## `context.threshold`
Documented on [help/orientation-card.md](../orientation-card.md).

## `card.pointers`
Documented on [help/orientation-card.md](../orientation-card.md).

## `instructions.checks`
<!-- usage: policy:instructions.checks 24ae9920 -->
What a render does when a reader's load set lacks a unit its required-by names: refuse the render, render with a missing-unit line the reader sees, or render and record the gap in the prompt record.

```text
instructions.checks = "warn"
```

## `instructions.edit`
<!-- usage: policy:instructions.edit 37b2ab67 -->
Who writes an instruction unit: the owner through the write command with agents only proposing, any caller of it, or only the flow's item.

```text
instructions.edit = "command-for-all"
```

## `instructions.proof`
<!-- usage: policy:instructions.proof 13cf41a9 -->
What shows the write command's caller is the owner: standard error being a terminal, with the signed proof and both refused until that component lands.

```text
instructions.proof = "tty-cli"
```

## `instructions.exclude`
<!-- usage: policy:instructions.exclude 16feadce -->
Which of gov's instruction units and registered rows your repository leaves out: each listed gov tag is absent from the composition and its state reads excluded; a tag no unit or row of gov's holds is refused.

```text
instructions.exclude = ["unit.push-after-review"]
```

## `instructions.stale`
<!-- usage: policy:instructions.stale c32256b2 -->
What update does when gov changed the meaning of a unit your overlay pins: render both texts and write an outbox order, hold the update until you re-pin, or render both and journal the edge with no order.

```text
instructions.stale = "warn"
```

## `review.spec-audit.disposal`
Documented on [help/spec-audit.md](../spec-audit.md).

## `review.spec-audit.chain-stop`
Documented on [help/spec-audit.md](../spec-audit.md).

## `review.spec-audit.chain-ceiling`
Documented on [help/spec-audit.md](../spec-audit.md).

## `bar.inline-red-fixes`
Documented on [help/red-fix-lane.md](../red-fix-lane.md).

## `pass.fast-legs`
Documented on [help/pass-legs.md](../pass-legs.md).

## `memory.staged-render`
Documented on [help/commit-render.md](../commit-render.md).

## `tests.without-cadence`
<!-- usage: policy:tests.without-cadence e2b76654 -->
What a landing does with the product-test levels outside tests.landing-levels where no cadence runs them: runs them at landing anyway, reports them unrun, or waits for a cadence to be set up.

```text
tests.without-cadence = "report-unrun"
```

## `verdict`
<!-- usage: policy:verdict 0427cc96 -->
Which backend's verdict a landing stands on, a name a [[verdict_backend]] row in a kit descriptor declares: local-hook, this node's own hook's full per-tree verdict; peer-node, a second node's verify-peer tag for the commit's own tree; or remote-ci, a push run of the remote CI workflow under verdict.remote.trust. Read at the landed revision by the lander before each landing push, which under any backend but local-hook lands only on GREEN; a value no row declares refuses before any push.

```text
verdict = "peer-node"
```

## `verdict.blocks`
<!-- usage: policy:verdict.blocks 2f0b7c25 -->
Which red of a red bar blocks its landing, by the class the runner's attribution reads each red at: under own-only an OWN or DEAD PROBE red blocks, under own-mixed-contended a MIXED or CONTENDED red blocks too, and under every-red an INHERITED or ENVIRONMENT red blocks as well. Read at the default branch's tip by the pre-push hook and the unattended driver; a red bar lands only when every red passes.

```text
verdict.blocks = "own-mixed-contended"
```

## `verdict.held`
<!-- usage: policy:verdict.held dff3fa99 -->
When a held leg runs, read at the default branch's tip: under on-demand it is held at every bar unless GATE_SELFTESTS asks for it; under push-selected the pre-push hook exports GATE_SELFTESTS=changed for its bar when the pusher set nothing, so the held legs the push moved run; under peer-or-cadence it is held at the push and runs elsewhere, a HELD_CI_WORKFLOW in .unattended.conf or a registered peer backend, and the selection refuses where neither is declared.

```text
verdict.held = "push-selected"
```

## `verdict.flakes`
<!-- usage: policy:verdict.flakes cbd3373b -->
What a red bar's flakes do, read by the run-gates kit's `verdict_flow.py flakes` after a bar run under GATE_RERUN=1, which re-runs each red leg once on the same tree: under retry-only nothing is written; under record each such run writes one `flake` record, a row per executed leg with its first rc and its re-run rc; under quarantine it also holds each leg whose flakes reach verdict.flakes.entry and no OPEN held-flaky-leg ask names, and the unattended close files that ask, which holds the leg through the selection's quarantine row: the held leg still runs at least once a day, outside the verdict, so its greens accrue in the flake records, and it is released, its ask closed, after verdict.flakes.release consecutive greens.

```text
verdict.flakes = "record"
```

## `verdict.flakes.entry`
<!-- usage: policy:verdict.flakes.entry abdb1ee4 -->
How many flakes in a leg's last window of verdicts hold it under verdict.flakes quarantine, counted across the tracked flake records, newest first and after the leg's last release: a declared count/window such as 3/10, or measured, the Measured field of the newest gate-health record, and 2/10 until one exists.

```text
verdict.flakes.entry = "3/10"
```

## `verdict.flakes.release`
<!-- usage: policy:verdict.flakes.release 81b1e216 -->
How many consecutive greens release a leg held under verdict.flakes quarantine, read at the default branch's tip by the run-gates kit's `verdict_flow.py select`: the leg's executed rows in the tracked flake records since its held-flaky-leg ask was filed, newest first, must open with this many greens, a red resetting the count; a leg whose manifest row changed since that filing is released too. The unattended close then writes the ask's CLOSED row.

```text
verdict.flakes.release = 5
```

## `tests.product`
<!-- usage: policy:tests.product a994fddb -->
Which product-test legs, the legs carrying a level, the manifest holds: the repository's own declared ones, those plus one leg per level each detected runner adapter declares, or none at all.

```text
tests.product = "declared"
```

## `tests.landing-levels`
<!-- usage: policy:tests.landing-levels a3cbde00 -->
Which product-test levels a landing runs, from unit, integration, e2e and performance, or every level the manifest declares; the slower levels left out are tests.without-cadence's.

```text
tests.landing-levels = ["unit", "integration", "e2e"]
```

## `verdict.tree`
<!-- usage: policy:verdict.tree e2b80358 -->
Which tree Test verifies: the merge `push-main.sh --prepare` makes of the build onto the advertised tip, or the build's own tip pinned with no merge, `--land` then making the landing merge.

```text
verdict.tree = "build-tip"
```

## `verdict.red-route`
<!-- usage: policy:verdict.red-route ad9f8979 -->
Where the tester's judgment of a blocking OWN or MIXED red sends it: under fix-pass-or-design a code-miss goes to a fix pass and a spec-wrong to a new unit through Design, and under always-new-unit both go to a new unit. Read by run-gates' verdict_flow.py judge.

```text
verdict.red-route = "always-new-unit"
```

## `verdict.remote.trust`
<!-- usage: policy:verdict.remote.trust 562844dc -->
What the remote-ci backend does with the source check of its witness rule: under pinned-workflow pinned files that differ from verdict.remote.pin read HELD and an owner item asks to re-pin or to refuse; under owner-reviews-workflow-change the owner item opens at the first differing read and the slot stays HELD until the owner re-pins; under app-only the source check is skipped and a passing run reads GREEN with witness claimed, never witnessed.

```text
verdict.remote.trust = "owner-reviews-workflow-change"
```

## `verdict.remote.pin-scope`
<!-- usage: policy:verdict.remote.pin-scope 48608634 -->
Which files verdict.remote.pin pins: workflow, each declared workflow the commit holds, the remote-ci backend's .github/workflows/remote-ci.yml and the emitted .github/workflows/gov-bar.yml whose jobs platforms.verify = ci reads; or dispatch-closure, those workflows, the run-gates kit's run-gates.sh, the leg manifest and .githooks/gate-env.sh, the files that decide the bar's dispatch, never every script the bar job runs.

```text
verdict.remote.pin-scope = "dispatch-closure"
```

## `verdict.remote.pin`
<!-- usage: policy:verdict.remote.pin fc4016ee -->
The pin the source check of the remote-ci backend and of platforms.verify = ci compares against, one for both: one object id, git hash-object --stdin over one &lt;path&gt; &lt;blob id&gt; line per file verdict.remote.pin-scope names, sorted by path, each ending LF, which the run-gates kit's remote_verdict.py pin prints at HEAD. The owner's: set from a terminal, or by policy_edit.py set on a live run's branch where the landed policy-file.guard is agents-with-reason or agents-within-mandate, and the loop guard refuses an agent's change to it anywhere else. Unset, both read HELD, no pin.

```text
verdict.remote.pin = "1fe706824a048fd582f17ef18b4ec6b2d9898d46"
```

## `verdict.peer.signers`
<!-- usage: policy:verdict.peer.signers 6c292dc2 -->
Which node keys may sign a peer-node verdict: one allowed-signers line per node, its node tag, its SSH key type and its base64 public key, with no options field. The peer-node reader reads it at the landed revision, verifies the refs/gov/verdict/&lt;sha&gt; tag with git verify-tag against it, and lets the verdict stand only when the signing key's node tag is the tag's node line and not the reading node's own. The owner's: set from a terminal, or by policy_edit.py set on a live run's branch where the landed policy-file.guard is agents-with-reason or agents-within-mandate, and the loop guard refuses an agent's change to it anywhere else. Unset, every peer-node read is NONE, no signer table.

```text
verdict.peer.signers = ["b ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIA01XHzWJLfi5hyD6zkT39tg7Apyf1k93ZQ2h2VvlYuK"]
```

## `design.handoff`
<!-- usage: policy:design.handoff d93b8930 -->
What a unit's spec must show before Design hands it to Build: a READY derived state, that and a spec audit of its current revision for Tier-2, or today's floor.

```text
design.handoff = "ready-plus-audit"
```

## `design.overlap`
<!-- usage: policy:design.overlap f4430fa0 -->
What two live specs of different builds declaring one path do while no overlaps bullet acknowledges it: warn at spec-write and kickoff, fail the spec-token check, or show in LIVE.md alone.

```text
design.overlap = "refuse"
```

## `design.streams-when`
<!-- usage: policy:design.streams-when 6c2af703 -->
Whether Design's planner runs the planning workflow to group a build's units into streams: only where the build asks, on every build, or never.

```text
design.streams-when = "always"
```

## `design.coverage`
<!-- usage: policy:design.coverage 900c96e8 -->
What a design clause no spec carries, or a stale or dropped carrier, does at each spec revision and each Design exit: refuses it, warns with an ask to file, or is not read.

```text
design.coverage = "warn"
```

## `design.coverage.semantic`
<!-- usage: policy:design.coverage.semantic cd2cccc8 -->
When the coverage lens reads each spec against the clauses it carries: owed at every Design exit, owed only where the build declares a spec audit, or never.

```text
design.coverage.semantic = "with-spec-audit"
```

## `help.enforce`
Documented on [help/docs-leg.md](../docs-leg.md).

## `deploy.runs`
<!-- usage: policy:deploy.runs ae515a66 -->
Where a release's actors run: the landing node, the adopter's CI, or the operator by hand.

```text
deploy.runs = "landing-node"
```

## `deploy.promotion`
<!-- usage: policy:deploy.promotion cfb49a9c -->
Who approves promoting a SHA into an environment.

```text
deploy.promotion = "auto-on-green"
```

## `deploy.on-verify-fail`
<!-- usage: policy:deploy.on-verify-fail 7061c0e0 -->
What a failed verify does: roll back and ask, halt and alert, or roll forward.

```text
deploy.on-verify-fail = "roll-forward"
```

## `deploy.currency`
<!-- usage: policy:deploy.currency bd612de9 -->
What gov does about an adopter that is behind: report it, offer an update on a branch of an adopter that granted a push, or only record it.

```text
deploy.currency = "push-branches"
```

## `currency.max-behind`
<!-- usage: policy:currency.max-behind 7a4e6868 -->
How many releases of the kits an install may be behind before anything is done about it.

```text
currency.max-behind = 1
```

## `currency.on-behind`
<!-- usage: policy:currency.on-behind ea52b36a -->
What an install over that bound does: print a line, ask its owner once per release, or fail the bar.

```text
currency.on-behind = "red"
```

## `currency.max-age-days`
<!-- usage: policy:currency.max-age-days bb4a635f -->
For how many days a measure of how far behind an install is still answers, where being too far behind fails the bar: an older one fails with its age, so a machine that stopped measuring does not stay green on an old answer.

```text
currency.max-age-days = 7
```

## `install.from`
<!-- usage: policy:install.from b4a039d5 -->
Which commits of the kits an install or an update may take: a release's alone, any other being refused by name, or any commit, the receipt then saying that it came from no release. Until the first release is cut, every install is recorded as any commit.

```text
install.from = "any-commit"
```

## `install.guards`
Documented on [help/managed-guards.md](../managed-guards.md).

## `build.closes`
<!-- usage: policy:build.closes 9f971a9a -->
When a build closes: once its commit has landed; or once a release that carries that commit was verified, read off the release's exit record; or at the landing, with what breaks afterwards left to Maintain. The value is read when the landing is recorded, so a later change does not move a build that has landed.

```text
build.closes = "after-release-verifies"
```

## `build.release-hold`
<!-- usage: policy:build.release-hold 52a88cbb -->
What waits while a build that closes after its release has no verified one: its close alone, its leases ended and its mail closed at once, so any node may close it later; or the whole build, whose holder keeps its leases until the release answers.

```text
build.release-hold = "whole-close"
```

## `build.release-ceiling`
<!-- usage: policy:build.release-ceiling d2cc261e -->
How many hours a build that closes after its release waits before its owner is asked, once, whether to close it without a release or to keep waiting. Counted from the landing record, and again from each answer to keep waiting. Raising it loosens.

```text
build.release-ceiling = 24
```

## `build.divergence`
Documented on [help/roles.md](../roles.md).

## `kits.cadence`
<!-- usage: policy:kits.cadence 8dc90aed -->
When the kits' release tag is cut: once a day or week that saw a landing, once per landing, or when its owner says so.

```text
kits.cadence = "daily"
```

## `kits.host`
<!-- usage: policy:kits.host 1f6dcf11 -->
Which host runs the kits' own programs: the release cut, an install's currency, the reading of every adopter and the copy of the asks to a tracker.

```text
kits.host = "os-scheduler"
```

## `kits.watch-cadence`
<!-- usage: policy:kits.watch-cadence 48d6a600 -->
How often currency is measured and the adopters are read, and how often an owner is asked about a cut under `owner-cut`.

```text
kits.watch-cadence = "weekly"
```

## `release.environments`
<!-- usage: policy:release.environments 4256f44a -->
The environments a landed SHA is promoted through, in order; empty runs no release.

```text
release.environments = ["staging", "production"]
```

## `release.env.<environment>.engine`
<!-- usage: policy:release.env.<environment>.engine 4269928b -->
The deploy-engine adapter that promotes into this environment.

```text
release.env.staging.engine = "compose-systemd"
```

## `release.env.<environment>.verify`
<!-- usage: policy:release.env.<environment>.verify 4269928b -->
The verify adapter that judges a SHA once it is promoted into this environment.

```text
release.env.staging.verify = "http-health"
```

## `release.env.<environment>.production`
<!-- usage: policy:release.env.<environment>.production c536229b -->
Whether this environment is production, whose promotions owner-approves-prod leaves to the owner.

```text
release.env.production.production = "true"
```

## `release.engine.compose-systemd.<environment>.host-kind`
<!-- usage: policy:release.engine.compose-systemd.<environment>.host-kind 5133b392 -->
How the compose-systemd engine changes what runs in this environment: a compose project brought up again, or a systemd unit started again.

```text
release.engine.compose-systemd.staging.host-kind = "systemd"
```

## `release.engine.compose-systemd.<environment>.image`
<!-- usage: policy:release.engine.compose-systemd.<environment>.image d6b47b04 -->
The repository of this environment's image, with no tag; empty, no promotion runs.

```text
release.engine.compose-systemd.staging.image = "registry.example/team/app"
```

## `release.engine.compose-systemd.<environment>.unit`
<!-- usage: policy:release.engine.compose-systemd.<environment>.unit 4fd63239 -->
The compose project or the systemd unit that runs this environment's image; empty, the engine reads nothing.

```text
release.engine.compose-systemd.staging.unit = "app"
```

## `release.engine.compose-systemd.<environment>.state-dir`
<!-- usage: policy:release.engine.compose-systemd.<environment>.state-dir 5ca484fc -->
The directory on the host that holds this environment's lock and, for a compose project, the env file that names the image.

```text
release.engine.compose-systemd.staging.state-dir = "/srv/app/release"
```

## `release.engine.compose-systemd.<environment>.tag`
<!-- usage: policy:release.engine.compose-systemd.<environment>.tag cfa4274a -->
How a commit names its image's tag: {sha} is the full commit id and {sha12} its first twelve digits.

```text
release.engine.compose-systemd.staging.tag = "main-{sha12}"
```

## `release.engine.compose-systemd.<environment>.transport`
<!-- usage: policy:release.engine.compose-systemd.<environment>.transport e56ab6e0 -->
The command that reaches this environment's host, a shell call after it; empty, the host is the node itself.

```text
release.engine.compose-systemd.staging.transport = "ssh deploy@staging.example"
```

## `release.engine.compose-systemd.<environment>.verify-signature`
<!-- usage: policy:release.engine.compose-systemd.<environment>.verify-signature 36bf7fd6 -->
The command that checks an image's signature before it is promoted, {image} its name and digest; empty, no image is promoted.

```text
release.engine.compose-systemd.staging.verify-signature = "cosign verify --key /etc/gov/app.pub {image}"
```

## `release.engine.compose-systemd.<environment>.service`
<!-- usage: policy:release.engine.compose-systemd.<environment>.service 2f443264 -->
The compose service whose image is this environment's deployment; empty, the project has one service. A systemd host does not read it.

```text
release.engine.compose-systemd.staging.service = "web"
```

## `release.engine.compose-systemd.<environment>.project-dir`
<!-- usage: policy:release.engine.compose-systemd.<environment>.project-dir 36592d4e -->
The directory on the host that holds the compose file, read only where the project has no container; empty, no first deployment starts there. A systemd host does not read it.

```text
release.engine.compose-systemd.staging.project-dir = "/srv/app"
```

## `integrations.tracker`
<!-- usage: policy:integrations.tracker 4bf007cf -->
Whether the asks are copied out of the repository for a tracker to read: not at all; or once a day, every ask of HEAD into one file of the clone that no commit holds. Nothing is read back, and no service is asked.

```text
integrations.tracker = "mirror-out"
```

## `budgets.enforce`
Documented on [help/size-caps.md](../size-caps.md).

## `budgets.pinned`
Documented on [help/size-caps.md](../size-caps.md).

## `tags.slice`
Documented on [help/tags.md](../tags.md).

## `tags.retired-cites`
Documented on [help/tags.md](../tags.md).

## `tags.positional`
<!-- usage: policy:tags.positional bc023779 -->
What `gov tag check` does with a positional reference, a file:line citation or a section number: red it unless the positional list holds it, red it listed or not, or only print it.

```text
tags.positional = "report"
```

## `tags.bare-refs`
Documented on [help/tags.md](../tags.md).

## `tags.bundle`
<!-- usage: policy:tags.bundle e4fb27ff -->
What `gov tag bundle` does with a range's content: print the manifest alone and refuse --inline, inline every call under its --bytes budget, or print the manifest and inline on --inline.

```text
tags.bundle = "manifest"
```

## `tags.bundle-rows`
<!-- usage: policy:tags.bundle-rows e1e46026 -->
How many rows `gov tag bundle` prints before it folds rows by their kit directory, the largest group first; --under opens a folded group.

```text
tags.bundle-rows = 80
```

## `annotations.lookup`
<!-- usage: policy:annotations.lookup 824cdb34 -->
Where a lookup of code notes by tag or path answers from: the fresh marker query over the working tree and the codebase map's annotation index together, each row marked by its source, the marker query alone, or the index alone; with no map installed the marker query answers.

```text
annotations.lookup = "query"
```

## `annotations.resolve-scope`
<!-- usage: policy:annotations.resolve-scope 86677287 -->
Which citations in code comments must resolve to a defined record id or a tracked path: only the refs= of gov:note lines, or every id and memory path any comment line cites.

```text
annotations.resolve-scope = "notes"
```

## `instructions.legacy`
<!-- usage: policy:instructions.legacy 9488cebe -->
What the render gate does with the list of instruction files not yet rendered from units: hold it to shrinking, a listed file rendered from units reading as stale, or refuse every listed file.

```text
instructions.legacy = "refuse"
```

## `roles.handoff-inputs`
<!-- usage: policy:roles.handoff-inputs 5327d65e -->
How a rendered handoff hands its spec and its brief, and the session card: by reference, each file as its pinned blob and one line telling the role to read it, the card neither copied nor pinned, so a card change re-renders nothing; or as content, each file and the card copied into the task, as before this key.

```text
roles.handoff-inputs = "content"
```

## `memory.code-languages`
<!-- usage: policy:memory.code-languages f7fa6adb -->
Which extractors the code record reads a tree with: builtin takes Python, shell and JavaScript definitions and calls and every other file at file level, builtin+ctags adds the definitions of every other language from the ctags on PATH, and ctags takes every language's definitions from it, the built-in extractors still giving calls; under either ctags value a missing ctags stops the run.

```text
memory.code-languages = "builtin+ctags"
```

## `memory.code-enrich`
<!-- usage: policy:memory.code-enrich 6ed0778b -->
Where a code definition's purpose comes from once its docstring or header comment gives none: symbol-hash-slots reads an agent-written slot keyed to the definition's body hash, stale once that hash moves; in-code-notes reads a gov:note spanning the definition; derived-only reads nothing more.

```text
memory.code-enrich = "in-code-notes"
```

## `memory.load-budget`
<!-- usage: policy:memory.load-budget 263be443 -->
The bytes the default load's memory share may take at session start, the card and the auto-memory index each measured against it as its own figure on the card's memory cell, a k being 1,000 bytes.

```text
memory.load-budget = "16k"
```

## `memory.item-budget`
<!-- usage: policy:memory.item-budget aecb5081 -->
The KB of memory slices one work order may hand a role, summed over its read keys: measured reads 96 for every role until 30 sliced work orders per role are measured, or 96 or 128 for every role.

```text
memory.item-budget = 128
```

## `memory.over-budget`
<!-- usage: policy:memory.over-budget 9ad9f9d3 -->
What a work order's memory slices over memory.item-budget do, outside budgets.enforce: refuse the render naming role, bytes and cap, report one line and render, or off, render with nothing said.

```text
memory.over-budget = "refuse"
```

## `memory.map-purpose`
<!-- usage: policy:memory.map-purpose be71b553 -->
How a record kind with no declared purpose is graded: review, each derived with its source or put to the owner in one ask per namespace; ledger, listed on the purpose-pending ledger; derive, derived with no ask; or refuse, record-kinds red while any lacks one.

```text
memory.map-purpose = "review"
```

## `memory.legacy-anchors`
<!-- usage: policy:memory.legacy-anchors 1d907930 -->
How a record written before every record named its cause is read: derived, its Serves lines as its cause and an anchor derived for each untagged heading, no file rewritten; none, no anchor and the record read as reached; or retag, its authored tags alone, once the retag step has rewritten it.

```text
memory.legacy-anchors = "none"
```

## `memory.superseded-slices`
<!-- usage: policy:memory.superseded-slices 063bfca6 -->
What a read key whose record another supersedes does: refuse the render naming its successor, or mark, the key handed with a superseded-by line naming it.

```text
memory.superseded-slices = "mark"
```

## `memory.library-views`
<!-- usage: policy:memory.library-views 00880f0d -->
Which library views the build index generator renders under the memory root's views folder, in order: research, holds-now and reuse; empty turns every view off.

```text
memory.library-views = ["research", "holds-now", "reuse"]
```

## `gotchas.fields`
<!-- usage: policy:gotchas.fields 322fc6e0 -->
Which fields every bug-class record under the memory root's gotchas folder must carry, such as cause, language, platform and from; empty requires none.

```text
gotchas.fields = ["cause", "language", "platform", "from"]
```

## `reuse.house-index-dirs`
<!-- usage: policy:reuse.house-index-dirs dd0f8966 -->
Which directories' files the house index lists, each beside its head comment; empty lists none.

```text
reuse.house-index-dirs = ["src/lib"]
```

## `reuse.house-index-kinds`
<!-- usage: policy:reuse.house-index-kinds 69bc5739 -->
Which kinds the house index lists, each a path and a regular expression joined by =, its captures over that file's text; empty lists none.

```text
reuse.house-index-kinds = ["Makefile=^([a-z-]+):"]
```

## `retrofit.reconstruct`
Documented on [help/adopt.md](../adopt.md).

## `retrofit.decisions`
Documented on [help/adopt.md](../adopt.md).

## `retrofit.practice-pending`
Documented on [help/adopt.md](../adopt.md).

## `commits.squash`
<!-- usage: policy:commits.squash 944d626f -->
What a squash commit does with the trailers of the commits it squashed: the commit hook writes them again and a landing records a squash that lost them, the lander refuses any squash, or every squash is recorded as a loss.

```text
commits.squash = "refuse"
```

## `trace.leg-output`
<!-- usage: policy:trace.leg-output b5f47620 -->
Where a failing leg's output tail lives: kept by its hash in the common dir and named in the verdict under either value, and under `tail-by-hash` also committed as a `leg-tail` record by the run-gates kit's `keep_tails.py`.

```text
trace.leg-output = "node-local"
```

## `platforms.supported`
<!-- usage: policy:platforms.supported f0a90942 -->
The platforms this repository supports: each gets a line at every release that says what is known of it, and a job of the emitted workflow where the kits know a runner for it.

```text
platforms.supported = ["windows-gitbash", "linux"]
```

## `platforms.verify`
<!-- usage: policy:platforms.verify ab25f547 -->
Who runs the bar on each supported platform, and whether a miss stops a release: a held run on a node that is one, reported and never refused; the leg `platform matrix` at each bar, or that platform's CI job, each refusing a release; or nobody.

```text
platforms.verify = "ci"
```

## `platforms.provision`
Documented on [help/python-floor.md](../python-floor.md).

## `install.deprecation-window`
Documented on [help/shims.md](../shims.md).

## `install.on-shim-call`
Documented on [help/shims.md](../shims.md).

## `install.retired-edits`
Documented on [help/update-edits.md](../update-edits.md).

## `install.steps`
<!-- usage: policy:install.steps 335cc29b -->
Whether an update that nobody attends may walk the pending upgrade steps, or they wait for a run you start yourself. A step that needs your own code waits for you under either value.

```text
install.steps = "attended"
```

## `install.baseline`
<!-- usage: policy:install.baseline aefb04bc -->
Whether govkit apply's two reads of your runner, before and after it writes, reuse each leg your runner's reuse cache holds green for unchanged inputs, or execute every leg as before; a runner with no observed_reused template reads as run.

```text
install.baseline = "run"
```

## `tests.history-verdicts`
<!-- usage: policy:tests.history-verdicts 67c74b61 -->
Whether a history leg keeps each item's verdict in a store under the git common dir, keyed by the commit and blob ids the item reads and by the grading code's bytes, so a run grades only what is new, or regrades all of history on every run.

```text
tests.history-verdicts = "regraded"
```

## `tests.fixture-templates`
<!-- usage: policy:tests.fixture-templates 5d36c962 -->
Whether a self-test that opts into the template cache builds each base repository once per run, keyed by its builder and its inputs, and gives each case a shared clone of it, or builds and copies a fixture per case as before the cache.

```text
tests.fixture-templates = "per-case"
```

## `improve.close`
Documented on [help/improve.md](../improve.md).

## `improve.gates`
Documented on [help/improve.md](../improve.md).

## Not yet summarised (162)
- `preset`
- `autonomy`
- `attendance.scope`
- `policy-file.guard`
- `policy-file.proof`
- `floor`
- `transitions.record`
- `leases`
- `leases.granularity`
- `leases.renewal`
- `leases.expiry-hours`
- `leases.overlap`
- `leases.offline`
- `leases.queued-claim-days`
- `leases.offer-seconds`
- `deps.coordination`
- `deps.early-build`
- `card.follows`
- `placement`
- `placement.check`
- `kickoff.runs`
- `card.store`
- `card.snapshot`
- `resume.partial`
- `resume.context`
- `orient.budget`
- `driver.reads`
- `prompts.author`
- `roles.retries`
- `roles.no-spawn`
- `roles.trust`
- `roles.answered-calls`
- `roles.verifier-context`
- `roles.on-contradiction`
- `roles.harness.<role>`
- `roles.auth.<role>`
- `builds.agent-root`
- `lexicon.pin`
- `lexicon.forced`
- `lexicon.at-commit`
- `lexicon.drift`
- `lexicon.packs`
- `review.opt-in`
- `runtime.spawn-backend`
- `runtime.relaunch`
- `runtime.act-ceiling`
- `runtime.hold-ceiling`
- `runtime.no-progress`
- `runtime.refusal-repeats`
- `runtime.restarts`
- `runtime.hook-failure`
- `runtime.admission-scope`
- `runtime.attended-judge`
- `runtime.attended-allowance`
- `runtime.harnesses`
- `runtime.journal`
- `runtime.secret-home`
- `runtime.secret-scan`
- `plan.ratification`
- `run.host`
- `notify.channel`
- `notify.owner-items`
- `run.owner-deadline`
- `run.on-owner-silence`
- `run.on-owner-question`
- `review.follow-up`
- `prompts.batch`
- `notices.record`
- `review.breakpoints`
- `probe.points`
- `probe.raise`
- `probe.observations`
- `probe.experiment.authority`
- `deps.on-parent-withdrawn`
- `review.design.rounds`
- `review.design.round-count`
- `review.max-rounds`
- `review.design-audit.runs`
- `review.design-audit.seed`
- `review.unverified`
- `review.unclassed`
- `flow.route-backs`
- `flow.rework-budget`
- `flow.on-exhausted`
- `flow.wait-ceiling`
- `flow.scenario-default`
- `flow.scenario-conflict`
- `flow.adapt`
- `flow.promote`
- `policy-file.on-missing-expansion`
- `plan.authority`
- `plan.unplaced`
- `plan.triage`
- `plan.kickoff`
- `deviation.gate`
- `deviation.approval`
- `help.explanation`
- `help.atlas`
- `build.scope`
- `build.reuse-check.second-pass`
- `build.worktree`
- `build.push`
- `build.unit-holders`
- `build.spend-cap`
- `maintain.host`
- `maintain.cadence`
- `maintain.fixes`
- `maintain.on-breach`
- `maintain.events`
- `maintain.reading-tree`
- `maintain.node-readings`
- `maintain.reading-admission`
- `maintain.dead-after`
- `maintain.record-when`
- `maintain.security-review`
- `maintain.tiers`
- `maintain.interpreter-eol`
- `observability.run-record`
- `patch.ratify`
- `review.<stage>`
- `review.<stage>.effort`
- `review.recommendation`
- `review.build.when`
- `review.findings`
- `review.blocks`
- `review.left-shift`
- `review.recommendation.source`
- `review.loop.cadence`
- `review.loop.retire`
- `review.loop.window-days`
- `review.loop.catch-source`
- `budgets.*`
- `annotations.delivery`
- `instructions.slices`
- `instructions.task-charter`
- `review.twin`
- `roles.shape-enforce`
- `roles.orientation.house-index`
- `memory.default-load`
- `memory.code-budget`
- `memory.code-roles`
- `memory.mirror`
- `memory.project-map`
- `memory.map-budget`
- `memory.map-overflow`
- `memory.map-unfold`
- `retrofit.drain`
- `retrofit.drain-cap`
- `retrofit.claim-on-touch`
- `retrofit.claim-cap`
- `retrofit.widen`
- `retrofit.unseeded`
- `retrofit.cadence`
- `retrofit.slot-bytes`
- `commits.edge-check`
- `trace.identity`
- `trace.cost`
- `trace.rows`
- `runtime.binary`
- `runtime.owner-harness`
- `runtime.act-harness`
- `runtime.act-auth`
