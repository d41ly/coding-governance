# Help

One task-oriented page per user-facing feature: what it is, how to use it, a short example.

- [Role agents and `/build`](roles.md) — how a task reaches a role agent, and how to adjust a role.
- [The adopt program](adopt.md) — `core.py adopt`'s verbs in order: the census of a repository's own practices, the owner's rulings, the decisions two raters class, the reconstruction, `adopt instructions` keeping a repository's own `CLAUDE.md` and other harness files as legacy blocks ruled paragraph by paragraph, each `retrofit.*` value, and what `origin` means on a record.
- [The origin check](record-origin.md) — where `gov_record.py find` and `show` show a record's origin, how `record_origin.py --check` re-derives it from history, its two gate legs, the rank `--rank` and `--of` print, and what the check does not check.
- [Reuse: the house index, the scout and the reuse slot](reuse.md) — what `house_index.py` lists before a reuse scout searches, the scout's `## Matches` record, the `task:reuse` block's three states, the `reuse.delivery` key, and the benchmark bar.
- [Research and experiments](experiments.md) — the experiment harness's two modes: one researcher over a question, or variants run over blind cases with a scorer or a blind judge; the variants file fixed before the run, the commands that turn an entry into a run, and what is refused.
- [The loop definition](loop.md) — the five steps and each workflow's order, step and reach word in `loop.toml`, how to read it with `loop_lib.py --check`, and what stops a read.
- [Profiling the gate legs](measure-legs.md) — run every leg clean and see what each one costs.
- [The policy file](policy.md) — where a repository's policy lives, how to set a key, how to read one with `policy.py get`, and how it is checked.
- [The agent limit](agent-limit.md) — how many agents run at once, how to raise or lower it, what `policy.py settings --write` renders, and what the agent-cap hook refuses.
- [Upgrade steps and retired kits](upgrade-steps.md) — what an `[[upgrade]]` step and a `[[retired]]` kit are, what `update` does with a kit that has a successor, and where `.agent-cap.conf`'s value now lives.
- [The step gate](step-gate.md) — the `step-gate` leg: what it reds when a landing makes an adopter-visible member vanish, how a landing answers it with an `[[upgrade]]` or `[[retired]]` row, and how a later class joins.
- [The size caps](size-caps.md) — one switch, `budgets.enforce`, over every size cap a gate enforces; the pins that keep a cap refusing; which caps sit outside the switch; and where each cap's value is declared.
- [Forwarders for a moved path](shims.md) — what a call to a moved command, hook or module path does, the two `install.on-shim-call` modes, where the journal is, and how long `install.deprecation-window` holds a forwarder.
- [The Python floor](python-floor.md) — the interpreter floor every gate and hook runs at, what the resolver's refusal says, how to install the floor, and what `platforms.provision`'s three values do.
- [What `update` does with your edits](update-edits.md) — an edited file gov stopped shipping (`retired-edited`, ordered or kept as `install.retired-edits` says), an edited render (`render-edited`, its kit held back), and a withdrawn hook fragment unwired from your settings.
- [The docs leg](docs-leg.md) — the `docs` leg: how a page under `help/` is kept current with the usage it documents, what `docs_leg.py` reds, how to answer a stale page, what `help.enforce` does, and how a later class joins.
- [Spec-audit chains](spec-audit.md) — how a spec audit's round disposes its findings, how `--record-round` and `--chain-verdict` record a round and answer CONTINUE, STOP or HOLD, and what `review.spec-audit.disposal`, `.chain-stop` and `.chain-ceiling` do.
- [The idle-wake's `--wake` tick](idle-wake.md) — the one-line verb an unattended run's idle-wake runs first, what `HEALTHY` and each `FULL` reason mean, and the cadence it names.
- [Opening a build with `--open-build`](open-build.md) — the one command that opens a build whose folder is written, or reopens one whose run has finished: what it needs, what it commits, when it pushes, and what a stop leaves.
- [The orientation card](orientation-card.md) — what a session's card carries, its retrofit cell of each ledger population's seeded, current and drained counts, its `## pockets` section of the repository's orientation facts, the room the card's cap leaves it, and how a fact changes.
- [Parallel passes](parallel-passes.md) — what a unit pass may write beside the paths it declared, who holds a path, and what the commit, the merge and the close each say about it.
- [The pass legs](pass-legs.md) — the gate legs the main loop runs after each unit pass's commit: how to run them, how the list is declared and budgeted, and what `pass.fast-legs` does.
- [Landings take turns](landing.md) — the landing ticket: what each landing command does with it, what a waiting lander and exit 6 mean, how to release an abandoned landing with `--release`, and the two variables that set its life and the wait.
- [The landing record](deploy.md) — what each landing leaves on the remote for every machine to read, how to record one with `--deploy record`, how to read one with `read-landing`, what a refused record means, and how to run the deploy steps that close a build with `--deploy run`.
- [Releasing a landed commit](release.md) — how a landed commit reaches your environments: naming them, the two adapters a release needs, when a tick runs, what each line and each setting means, what a failed check does, and how to read what happened.
- [Releases of the kits](releases.md) — what the tag `gov/v<date>.<n>` is, how to read its notes, how one is cut, what `kits.cadence`'s four values do, and how to decline one.
- [Install the kits](install.md) — one command for a repository that has none: what it does with a kit that stops, the one file that says what is left for you, what the last line of an install or an update asks, and how `attend` runs the commands they leave you.
- [Currency](currency.md) — how many releases of the kits an install is behind: how to ask, what `unverified` means, what `currency.max-behind` and `currency.on-behind` do, how to measure before the leg in a CI job, and how gov reads its adopters.
- [Offers](offers.md) — an update of your kits that gov left on the branch `gov/update-<release>` of your own remote: what the branch holds, what is left for you to run, why its bar has not run, and the rule your remote needs before gov gets a grant.
- [Verdict backends](verdict-backends.md) — which backend's verdict a landing stands on under the policy key `verdict`: the local hook, a peer node's `verify-peer`, or a remote CI run under its witness rule and pin.
- [The commit render](commit-render.md) — how the pre-commit hook renders a stale codebase map or build index into the commit, given paths or not, what the policy key `memory.staged-render` does, when the render declines, and when it is taken back.
- [The commit checks](commit-checks.md) — the numbered list a refused commit ends with, and the cheap checks the pre-commit hook runs at the commit that would break them: a `date-cutoffs.txt` row whose value is not a `YYYYMMDD` calendar day and a lexicon offender a build instrument adds under `memory/builds/*/build/`, what each refuses and what it does not check; and the rule that a product commit names a specced unit, asked at the commit, at a merge and at the push, with what happens to one that landed anyway.
- [The red-fix lane](red-fix-lane.md) — how a leg recorded red is fixed with no spec: what opens the lane, the `Red-fix:` trailer, the four limits, the record, and what `bar.inline-red-fixes` does.
- [Attributing a red bar, and the attribution cache](bar-attribution.md) — how `GATE_ATTRIBUTE` says whose red each red leg is, how a red is classified, and what the cache of each clean bar's leg verdicts answers before any re-run at the base.
- [Replaying a branch to fix one commit's trailer](replay.md) — when a replay is owed, the `replay.py` command, what it moves (the branch, the commits from the target on, the records) and what it leaves (the frozen classes, the remote).
- [Deviation records at the close, and the spec fold](deviation-close.md) — the HIGH ask the unattended close files for each loosening or breaking deviation record, its `deviations:` lines and revert recipe, and the `fold` order a unit pass returns.
- [Slow suites and the owner's opt-in](slow-suites.md) — the `slow suites:` line the owner types to let an agent run a slow self-test suite, what a grant covers and for how long, why your own terminal is exempt, and how to read a refusal.
- [The charter's practices](charter.md) — what the practice catalogue is, how to read the active set, how `charter.practices` chooses it, and what stops a render.
- [The instruction overlay](overlay.md) — how a repository adds, amends, replaces and excludes an instruction unit in `.governance/instructions.toml`, which units are fixed, and how it declares a policy key of its own under `adopter.`.
- [Composition](composition.md) — where a repository's units render in the charter and the marked parts, how `budgets.enforce` and a harness's own limit act at render, how to read the delta report, and what the practice census moved.
- [Overlay rows](overlay-rows.md) — how a repository adds, amends, replaces and excludes one of gov's structured rows, what a pin is, and what each `instructions.stale` value does to a row at update.
- [Tags and the resolver](tags.md) — what a tag and a citation are, how to find, read and cite one with `gov_tag.py`, what `check` reds, and what `tags.slice`, `tags.retired-cites` and `tags.bare-refs` do.
- [Notes and feature anchors](annotations.md) — how to write a `gov:note`, `gov:feature` and `gov:end` head line in a code comment, what `annotations.grammar` and `annotations.resolve-scope` do, and what `annotations.py check` refuses.
- [Code languages and the ctags pack](code-languages.md) — the three values of `memory.code-languages`, what each extracts, the Universal Ctags a ctags value needs on every node, the stop on a missing or non-Universal ctags, and what a `none:<ext>` entry means.
- [Reading the code record](code.md) — `gov_code.py show`, `callers`, `tests` and `where` for one definition or word, `gov_code.py map` for the code by kit, their line grammar, and the `git grep` floor a degraded record or an unextracted language falls to.
- [Process cleanup](process-cleanup.md) — what a session leaves behind: which idioms are refused and what to write instead, what is ended and when, what is only reported, what a session line means, and how to switch it off.
- [Kits](kits.md) — what `new tool-kit` writes, how to read a `kit conformance` red, and the wiring, version and placeholder legs your next `update` replaces with `kit wiring (every descriptor's check)`.
- [The runtime kit](runtime.md) — how an act's role agent is launched, choosing `runtime.spawn-backend`, what a launch is granted, and the capability rows the platform spike recorded.
- [Proving an improvement](improve.md) — how `prove.py` grades one commit against its parent, what each verdict means and what to do about it, the planted red a gate file owes, what is still owed after a proof, what the command does not see, how `measure.py` picks the files of a range to look at first, and the improvement step a build can owe before its closing review, with who approves a gate change.
- [The memory re-measure](memory-measure.md) — how many memory bytes each agent reads over every read channel, how to run `runlog.py memory`, what each verdict word means, and how the thirty-day ask is answered.
- [The instruction layer](concepts/instruction-layer.md) — the ladder, units, the overlay and composition, and the reference pages rendered from each registry's rows.
- [Change one of gov's rules](tasks/change-a-gov-rule.md) — amend, replace, exclude and re-pin one of gov's instruction units from your overlay, with the commands.
- [Adopt gov in an empty repository](tutorial/adopt-gov.md) — install the charter kits, add a rule of your own, render the charter and read the delta report.

Reference pages, rendered from their registries by `python tools/playbook/render_playbook.py --reference`:

- [Policy keys](reference/policy.md) — each policy key's summary and usage, and the keys not yet summarised.
- [Drive](reference/drive.md) — each stage and role of the loop, when it runs and the command that starts it.
- [Kinds](reference/kinds.md) — each kind of extension and how a member of it is made.
- [Units](reference/units.md) — each of gov's instruction units carrying a usage, its rule and the command that acts on it.
