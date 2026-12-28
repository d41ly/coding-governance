# Brief — aHonedEdge: one improvement unit per build, proved by a command

**Serves:** research TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4
**Caused-by:** TOOL-aHonedEdge-1

## The prompt

> open the build, run it unattended. batch gate changes but my approval is only required when explicitly opted-in 0 - gov builds are _always_ unattended.

## Placement

request: 3d4233ca82ac
placed-utc: 2026-12-27T00:43:25Z
disposition: new
build: aHonedEdge
playbook: none
reason: The owner orders a new build that ships product code, a kit at tools/improve/. aKeenWhetstone, which planned it, is CLOSED and research only; dClosedLoop is live but writes no product code. No live build found holds this work.
evidence: memory/builds/aHonedEdge/prompts/2026-12-27-prompt-TOOL-aHonedEdge-1-brief.md:8-8; memory/builds/aHonedEdge/README.md:32-33; memory/builds/aKeenWhetstone/README.md:56-56; memory/builds/dClosedLoop/README.md:38-39
observations: 0
placer: agent
scenarios: scenario.feature
facts: design-only=false; entry=feature
check: pass

## The brief

### Goal
One optional mechanism that looks once, at the end of a build, at the code the build touched, aims that look with measurements, and lands only the improvements a command has proved. It merges plan B (when) and plan D (where) of aKeenWhetstone.

### Items
1. The proof command first: one commit in, one verdict out, with the two gaps of the trial's judge closed [planned TOOL-aHonedEdge-1]
2. The measurements: growth, new process launches, repeated reads and unused definitions of the touched files, held to limits, and one ranked pick in which files over a limit come first and the most-changed others fill the budget [planned TOOL-aHonedEdge-2]
3. The improvement unit: at the end of a build that asks for it, one agent, a scratch copy, at most 45 minutes and eight changes, only proven changes on the branch, the dropped ones recorded, landing with the build under its one review and one bar [planned TOOL-aHonedEdge-3]
4. Gate changes in one batch of their own, with owner approval owed only where a project opts in to it [planned TOOL-aHonedEdge-1 TOOL-aHonedEdge-3]
5. A trial of the aimed look against the plain closing look on the same builds, its losing condition fixed first [planned TOOL-aHonedEdge-4]
6. The connections to the Build, Maintain and Review builds of dClosedLoop as each one lands [parked those builds are specced and not built, so there is nothing to connect to; the build files one ask that names each connection]

### Acceptance
- The proof command gives a known improvement a proven verdict, a changed output `behaviour-changed`, a replaced line whose new branch no command runs `unproven`, and a gate change with no planted red `unproven`, each seen on a planted commit.
- Over a real build's range the measurements print one ranked pick, the same bytes twice, and name the limit each file passed.
- A build that does not ask for the unit closes exactly as before; one that asks for it cannot reach its closing review until the unit's record exists.
- With approval at its default, a proven gate change lands in its own commit batch with no owner turn; with approval opted in, the same change is kept off the branch and named for the owner.
- One results record scores both looks on the same builds, from instruments kept in this build's folder.

### Gates
The merge bar `bash tools/run-gates/run-gates.sh` at the push boundary; the new kit's own self-test leg; govkit's descriptor and docs legs; memory hygiene over this build's records.

### Non-goals
- A look at each pass, a daily sweep, or a landing of its own for an improvement.
- Any edit to a chain build's spec, to `tools/loop/loop.toml`, or to a reading registry that Maintain will own.
- Landing one of aKeenWhetstone's ten proven commits.
- Commands for the nine busy files that have none, which stay with ask PLAY-aKeenWhetstone-6.
- A value in `.governance/policy.toml`, which is the owner's to write.

### Limitations
- The combined mechanism has never been trialled; aKeenWhetstone measured its halves apart.
- Under the strict reading of a gate, a file any leg runs, all ten commits proven in that trial edit one.
- No held self-test suite runs without the owner's typed opt-in, so a proof names the suites it owes.
- Timings are node a's, and the node is busy.

### Reuse
The trial's judge `memory/builds/aKeenWhetstone/build/2026-12-26-build-PLAY-aKeenWhetstone-2-4-judge.py` is the start of the proof command. The act that adds a unit is the driver's `--rescope --act add`; the limits extend the ledger factory `tools/memory-tree/legacy_ledger.py`; the leg comes from `tools/run-gates/leg_factory.py`; the opt-in shape is `review.design`'s. Recall terms: improvement touched code closing unit rescope add acceptance witness judge proof process spawns ratchet pin expansion policy key.

## Drawn from the session

> Combine them as one improvement unit at the end of each build: B decides when it runs, D decides where it looks. Build it as its own optional kit now, then connect it to dClosedLoop as those parts land.
— agent, 2026-12-27, the design the owner answered

> Pick files. Files over their limit go first. Any budget left goes to the most-changed other files, which keeps B's ability to find what no measurement flags.
— agent, 2026-12-27, the same message

> If any files are picked, one agent reads them whole, with their measurements. It works in a scratch copy, for at most 45 minutes and eight changes.
— agent, 2026-12-27, the same message

> Prove. A command compares old and new code. Only proven changes reach the branch; the rest are recorded as dropped.
— agent, 2026-12-27, the same message

> A small trial: compare it with plain B on the same builds. Drop the measurements if they don't lower the cost per kept change.
— agent, 2026-12-27, the same message

> batch gate changes but my approval is only required when explicitly opted-in 0 - gov builds are _always_ unattended.
— owner, 2026-12-27

## Owner confirmation

Asked: 1. How should improvements to gate files be handled? I recommend one batch per build, with proof attached, for you to approve in one go. Letting them land automatically is faster, but then the process can change the checks that judge it. 2. Should I open this as a build, starting with the proof command? I recommend yes; that step holds up even if the trial goes against the combined version.
Answer: open the build, run it unattended. batch gate changes but my approval is only required when explicitly opted-in 0 - gov builds are _always_ unattended.
