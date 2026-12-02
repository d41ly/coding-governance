# Brief — aWarnedSuite: a slow self-test suite starts under an agent only on the owner's typed opt-in

**Serves:** research TOOL-aWarnedSuite-1 TOOL-aWarnedSuite-2 TOOL-aWarnedSuite-3
**Caused-by:** TOOL-aWarnedSuite-1

## The prompt

> make sure that the slow driver suite can be run _only_ by the owner explicit opt-in/instruction. No agent is allowed to automatically run any slow self-checks in any build, only to warn.

The owner's words, relayed whole by the session that started this one.

## The brief

### Goal
No agent starts a slow self-test suite unless the owner explicitly opted in for that run. This covers the main loop, role agents, workflow agents and unattended runs. Without the opt-in, the suite refuses to start, warns that it is owed and says what it would cover, and the agent moves on. The refusal lives inside the suite, so the way it was launched does not matter.

### Items
1. Define the slow set by derivation, never by a typed list. It holds every leg of `tools/gate-legs.json` in the population `run-gates.sh` holds by default (`subject = kit` or `chunk = selftests`) whose `ceiling` is above `DIRECT_CHECK_BOUND`, together with every suite that `tools/unattended/run-unattended-gates.sh` and `tools/run-gates/run-selftests.sh` launch. `tools/unattended/unattended.test.sh` comes first: it is not a manifest leg, so the derivation must reach it through `run-unattended-gates.sh`. The constant `DIRECT_CHECK_BOUND` has three copies today (`tools/unattended/gate-guard.js`, `tools/check-spec-tokens.py`, `tools/check-spec-tokens.test.sh`). Reuse one of them; never add a fourth.
2. Unit 1, TOOL-aWarnedSuite-1, the opt-in (owner ruling: the owner's chat words). A `UserPromptSubmit` hook reads only the prompt the owner typed. A fixed phrase such as `slow suites: <name>[, <name>…]` or `slow suites: all` mints a grant in the git common dir. The grant records the session id from the payload, the names, and the time. Wire the hook through the settings-merge seam that the kit's other hooks use.
3. Unit 1, the refusal block (owner ruling: enforced inside each suite). One canonical block lives in `tools/lib/`, and each copy-installed kit carries a byte-identical inline copy behind a marker line, the way `derive_self_rel` does from `kit-rel.sh`, with the parity gate extended to cover it. The block allows the run when `CLAUDECODE` is unset, because the owner's own terminal does not set it. When `CLAUDECODE` is set, it allows the run only on a live grant that names this suite (or `all`) for this session (`CLAUDE_CODE_SESSION_ID`). Otherwise it prints `skipped — <suite> · owner opt-in absent`, plus one line saying what the suite covers and the phrase the owner would type, and exits with a status that no runner or bar can read as green.
4. Unit 1, the grant's lifetime. The default, which the spec may raise as a fork: a grant covers runs started within 12 h of the owner's prompt, in that session, and it is never written by anything except the hook. Make `scratch-guard.js` refuse a direct write to the grant path. State plainly that this stops forgetting, not evasion, as `tools/policy/guard.py` states of its own TTY proof.
5. Unit 1, `help/`: a page documents the phrase, what a grant covers, how long it lives, the owner's-terminal exemption, and how to read a refusal.
6. Unit 2, TOOL-aWarnedSuite-2: every suite in the slow set carries the block, and so does each runner that launches one: `run-selftests.sh`, `run-unattended-gates.sh`, and `run-gates.sh` under `GATE_SELFTESTS`. A runner reports a refused suite as a `skipped` line, never as green and never as red. A static gate derives the slow set and reds any member that lacks the block. Run that gate's predicate over the real tree first.
7. Unit 2, the staged breaks. Use a FIXTURE suite that carries the block, never a real slow suite. Launch it under `CLAUDECODE=1` three ways: wrapped in a script run with `bash <script>`, run through `bash -c`, and run directly. Each launch is refused without a grant and allowed with one. Also show that a grant naming a different suite, a grant from another session, and an expired grant are each refused.
8. Unit 3, TOOL-aWarnedSuite-3: every instruction carrier that orders or permits a slow suite run, a slice, a shard, or a `GATE_SELFTESTS` bar now says to warn, and to run only on the owner's typed word. Edit each carrier at its source and re-render. The carriers known at kickoff are listed here, and the spec writer re-derives the full list by grep:
   - `tools/memory-tree/BUILD-METHOD.template.md`, M6 and M8 ("a new arm's RED-first observation is the main loop's, at the close"), rendered to `memory/guides/BUILD-METHOD.md`
   - `memory/TEMPLATE-SPEC.md` §7 ("The bar and the suites run once, after the build is complete") and the `New arm:` line
   - `tools/workflows/unattended-unit.js` and `unattended-build.js` together with their `.template.js` sources (the grounds that say "the main loop observes them at the close")
   - the `/build` and `/unattended` Skills and their roles-kit sources, and `tools/roles/agents/gov-builder.agent.md`
   - `memory/guides/SESSION-KICKOFF.md` gate fence and the `tools/unattended/` DoD line
   - `tools/run-gates/README.md` and `tools/unattended/README.md`
   - the kit `kit.toml` DoD lines
   - owner ruling TOOL-dDerivedDocket-70 in `memory/DECISIONS.md:129` (the main loop exports `GATE_SELFTESTS=1` into its `--close` when a landing touches a self-test surface), together with whatever in `tools/unattended/unattended.sh` acts on it. The new ruling supersedes it. Record the supersession as a decision; never edit the old row in place.
9. RED-first (owner ruling: a direct check, with the arm owed). A new arm's red is observed on a direct check: the checker run on a staged break, an extracted function, or a hand fixture. The arm itself is written, checked with `bash -n`, and listed as owed for the owner's opted-in run. Unit 3 writes this into M6, M8 and §7, replacing "the main loop observes at the close".
10. Name each new function, flag, variable, file and the phrase itself through `python tools/lexicon/lexicon.py --suggest`. State what the change owes beyond the code: the codebase map, `symbols.json`, kit versions bumped once after the last move, the playbook render, and the `help/` page.
11. Each spec states what its design does not check.

### Acceptance
- Under `CLAUDECODE=1` with no grant, a fixture suite carrying the block is refused when launched by wrapper script, by `bash -c`, and directly. Each refusal prints the `skipped` line and exits with the non-green status. With a grant minted by feeding the hook a payload holding the phrase, all three launches start.
- A grant naming another suite, a grant from another session, and an expired grant are each refused.
- The static gate reds when the block is deleted from one slow suite (a staged break), and is green on the tree.
- A runner launching a refused suite prints a `skipped` line for it and does not report green for that leg.
- `grep` over every carrier unit 3 names finds no instruction that orders an agent to run a slow suite, slice, shard or `GATE_SELFTESTS` bar without the owner's word.
- The `help/` page names the phrase, the grant's lifetime and the terminal exemption.

### Gates
The pass legs (`bash tools/run-gates/pass-legs.sh --base <rev>`) after each pass commit, and the plain bar with no `GATE_SELFTESTS` at the push boundary. The new static gate becomes a bar leg with its own wall-clock ceiling. No slow suite runs, at any stage, without the owner's word.

### Non-goals
- Making any suite faster. A sibling session is lifting derivable arms into a fast leg.
- Stopping an adversarial agent: the block stops forgetting, not evasion.
- Changing what the plain bar runs, or the 23 inherited FAIL lines (asks TOOL-aTrimmedWait-14 to -17).
- Running any real slow suite to verify this build.

### Limitations
- Node a pays 300 to 480 ms per process spawn. The refusal block must cost no process when `CLAUDECODE` is unset, and at most one read of the grant file when it is set.
- Copy-installed kits carry `tools/lib` content inline, never by a sourced path.
- Spec before code, each in its own commit. The `gov-spec-writer` and `gov-builder` roles do the writing.
- A gate is never seen as passing until it has first been seen red.

### Reuse
- `tools/unattended/gate-guard.js` row D6 and `tools/hooks/scratch-guard.js` row G3: the textual guards. They stay, and their headers name this block as the backstop.
- `tools/lib/kit-rel.sh` together with the resolve-python parity table: the canonical-and-inline-copy pattern.
- `tools/policy/guard.py`: the precedent for owner-proof wording.
- `tools/check-spec-tokens.py#derive_flag_suites`: an existing derivation of the over-bound suites.

## Drawn from the session

> Slow-suite opt-in: what form should your opt-in take? — Your chat words (Recommended)
— owner, kickoff forks

> Slow-suite opt-in: where should the refusal be enforced? — Inside each suite (Recommended)
— owner, kickoff forks

> Slow-suite opt-in: how should a unit observe a new arm RED-first when it cannot run the suite? — Direct check + owed (Recommended)
— owner, kickoff forks

> Slow-suite opt-in: declare `spec-audit:` for this build? — No audit
— owner, kickoff forks

## Owner confirmation

Asked: Start the aWarnedSuite build (spec writers, then builders)?
Answer: Go
