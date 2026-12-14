# session kickoff — one engine, one manifest, and the list they both read

```toml
feature = "session-kickoff"
title = "the /session-kickoff engine, its project manifest, and the ratchet that keeps the manifest true"
status = "shipped"
streams = ["kickoff"]
decisions = []

stage = ["step.plan", "step.design", "step.build", "step.test", "step.deploy"]

[claims]
gate-legs = ["kickoff engine size <=18KiB"]
kits = []
git-hooks = []
harness-hooks = ["SessionStart skills/session-kickoff/manifest-check.sh"]
workflow-scripts = []
skill-engines = []
rendered-skills = []
gotcha-classes = ["shipped-checker-edit-is-an-adopter-contract-change.md", "msys-grep-counts-cr-on-every-line.md",
  "global-set-and-never-read.md", "remedy-probe-opens-an-unchecked-path.md",
  "remedy-offered-before-the-check-that-refuses-it.md"]
guides = ["SESSION-KICKOFF.md"]
backlog-shards = []
lexicon-verbs = []
[paths]
globs = [
  "memory/guides/SESSION-KICKOFF.md",
]
```

## Constraints & why

- The manifest's gate commands name `run-gates.sh --regen`, and an edit to the watched runner re-stamps `last-audit` in the same commit (TOOL-aPrimedIndex-2, -3, -7).
The engine is project-agnostic and the manifest is the project layer it reads. Everything specific to
a repo — branch conventions, the id protocol, the gate fence, the pointer map — lives in the manifest,
so the engine can ship unchanged to every adopter and the manifest can say something different in each
one.

The manifest lives at `memory/guides/SESSION-KICKOFF.md`, beside the other binding protocol documents
rather than in an assistant-specific directory. That home was chosen for tool-agnosticism and it is
not free: it puts the manifest onto the charter's read path, which hygiene check 16 bounds, so the
manifest's size is now a budget item rather than a matter of taste.

**The list of places a manifest may live is declared once**, in `manifest-check.sh`, and every other
reader asks for it rather than restating it. It was previously spelled in five files that did not
agree — two of them naming directories no live install had ever used, and one of them promising a
fallback the checker never implemented. The verb that prints it answers before the script's own repo
probe, because its whole purpose is to be readable from outside a repository.

## Shared seams

The checker is the single source for three different questions, and the engine invokes it for all
three rather than reimplementing any: where a manifest may live (`--locations`), whether this one is
still true (the default run), and what a pre-commit may cheaply verify (`--staged`). The engine's own
instructions say never to reimplement its checks inline, because the script IS the semantics.

Membership is decided by git identity — the file's toplevel compared against the script's, both
normalised through the same `cd … && pwd` chain — never by comparing path strings. Under MSYS one
directory has two spellings and mount points are not symlinks, so a string comparison answers
differently depending on which flavor the caller happened to use.

The checker is also the writer of the session's orientation card (`--card --write`, `--card
--replay`, `--card --path`; `KICK-aReplayedCard-1`). The card lives under the git common dir, so
every worktree of one repository shares the directory and a card names the tree it was written in;
every startup cell is derived, the `node —` cell through the manifest's own `registry:` key, so the
kit spells no charter path. The verbs run no manifest check and move no branch: those stay in the
engine's Steps 1 and 2b, where each costs a kickoff rather than every session start. The one remote
contact is the `claims —` cell (`TOOL-aGraftedHelix-2`): in a tree with `.unattended.conf`, the
written card runs the unattended driver's `--claims` once under a kill bound, found through the same
sibling resolver as the id reader, and lists the remote's run claims by the driver's verdict, hiding
`stale` and `terminal` ones older than the checker's `CARD_CLAIMS_HIDE_S`; a replay reads no remote.
Where the conf's `RUN_CLAIMS` is not `on` the driver answers `claims: off` without a read and the
cell reads `skipped: RUN_CLAIMS is off`, so the shipped dark default pays no fetch per session start
and the card never reads the switch itself (`TOOL-aGraftedHelix-32`). The `drift —` cell
(`KICK-aMendedFleet-1`) summarises the last group of `drift-history.tsv` in the git common dir, the
file every bar's drift-audit records leg appends to, by reading that file and never running the report.
The `overlaps —` cell (`KICK-aMendedFleet-2`) prints the unattended driver's `--overlaps` answer, the
unmerged remote-tracking refs sharing a path with this tree's branch, read once under a bounded
`timeout` and found through `resolve_kit_file`, so the kit spells no path of the unattended kit.
The `cli —` cell (`KICK-aMendedFleet-4`), directly after `node —`, compares PATH's `claude --version`,
read once under a bounded `timeout`, with the running session's version from `AI_AGENT`, and prints a
NOTE when PATH is the older, since every session started from PATH runs that CLI.
The `keys —` cell (`TOOL-dDeclaredLoop-8`), directly after the header, carries the card's two claim
keys from the loop kit's `claims.py card-keys`, `keys — view <k> · remote <k> · at <iso>`, taken after
the `claims —` read has fetched: the `overlaps —` and `claims —` cells are the `remote` class's, every
other cell the `view` class's. No loop kit reads `keys — skipped:`. The replay recomputes the view key
in its own tree; a moved key re-renders the startup cells, carrying the stored header, remote cells,
remote key and TAIL, and the `now —` line names the tree and its `keys view` verdict. The `claims —`
rows end ` · key ` and eight characters of the driver's sixth `--claims` field.
The `health —` cell (`TOOL-aGraftedHelix-8`), after `claims —` and above `recent —`, counts the last
24 hours of `<git-common-dir>/health.log`, one TAB-separated line per automatic self-heal any kit
appended, by kind; the window is fixed, never "since the previous card", because cards are per
session. The log's reader and writer are the inlined `health_log_sh` block, byte-identical to the
gov lib copy and gated.

Every location probe the checker asks from another directory — the file's toplevel and its prefix —
runs with `GIT_DIR` and `GIT_WORK_TREE` unset, because a hook inherits them and they would answer for
the caller's tree instead of the probed one (`TOOL-aGraftedHelix-45`, gated by the shell-hygiene
location-probe leg).

The engine's Step 0 finds the remote through the same ladder every kit inlines — `GOV_REMOTE`, else the
current branch's configured remote unless it is `.`, else the repository's only remote; several and
none chosen asks, naming `GOV_REMOTE` — and the default branch through `GOV_DEFAULT_BRANCH`, else the
remote's `HEAD` symref, else `main` or `master`. No step spells a literal `origin`
(`TOOL-dLadderedRemote-5`).

The manifest audits its own freshness, not only its claims: check 7 caps its size (it must be trimmed,
never the cap raised), and check 9 reds once ten or more watched commits land while `last-body-change`
stays put, so a manifest nobody re-reads cannot pass by re-stamping `last-audit` alone. A stamp-only
re-audit is therefore not enough after a long gap: the body has to be re-read and genuinely revised.

The engine's kickoff lands on the card through `--card --append` (`KICK-aReplayedCard-2`), which
checks every cited path, line range and record id for EXISTENCE in two spawns — one
`git ls-files -- …` and one `corpus_ids.py --print-defined-ids`, the memory-tree reader that owns
the id grammar and prints it on its first line, so this kit spells none — annotates each miss
`UNVERIFIED — <token>` beneath its row, and refuses a body with nothing to check, one over the cap,
or a READY line whose BASE is not HEAD. A real READY line replaces the sentinel and the previous
body, and re-renders the `tree —` cell in the tree the append runs in. `--card --check` re-runs the
same check over the stored card. Neither judges relevance, scope, tier, or truth at the cited line.
The engine consumes the card at Step 1 — its node tag, tree kind, worktree count and recent subjects
replace `git worktree list` and the log in the batch, while the branch, `status --short`, the
fast-forward and `rev-parse HEAD` as the BASE still run — and appends at Step 5, piping its six
sections and the READY line through that verb before Step 2b's staged repair is committed
(`KICK-aReplayedCard-3`), so the deny reads a READY line when the engine's own commit reaches it.

A kickoff whose task writes product code also drafts a brief from `--brief-skeleton`
(`KICK-aRoutedQuill-1`), which prints the brief record's skeleton and the card's `## route` skeleton
and, like `--task-skeleton`, answers outside any repository. The owner's answer to the hand-back is
quoted under the brief's `## Owner confirmation`. The route — one `- build:` line, a `- unit: <id> ·
spec <path>` line per unit, one `- brief:` line — rides `--card --append`, which grades it by the
rules beside `check_card_route` with the two sets the citation check already holds: every id
defined, every spec tracked under the build's `spec/` with an H1 defining its id, the brief tracked
under the build's `prompts/` or its `README.md`. A miss is refused, never annotated, and a route
lands only on a card a kickoff has appended to; a later route takes the stored one's place. A tree
whose conf declares no `MEMORY_ROOT`, read through `read_memory_root`, or whose reader yields no id
set, refuses a route with exit 2. The append also refuses a real READY body with no `## task`, and
one whose `## task` leaves any field `--task-skeleton` prints absent, repeated, empty or a
placeholder (`check_card_task`, `KICK-aOrientedCast-1`): the labels are read out of the skeleton at
run time, the eight fields gained To-do and Reuse at manifest format 1.5, and check 10 still passes a
format-1.4 region under an older marker with a NOTE naming the re-paste. A stored card is not graded.

The engine also puts the spec-audit question to the owner, once, at Step 3 (`KICK-aBlindedTrial-1`):
only when the DoR is a design pass and the build method the manifest names makes `spec-audit:` opt-in,
recommending yes for two or more units or an open §8 fork and no otherwise, because the owner decides
and the engine may only recommend. A yes writes `spec-audit: <today>` into the build README front
matter before the spec pass; either answer lands on the card's `## open` section as one line. The
unattended hand-back never asks it — the README at BASE has already decided, and the unattended kit's
preflight line states the posture.

## Gaps

- **The third manifest location cannot be gated, by construction.** The engine honours a manifest at
  the skill's own base directory as a machine-global fallback for repos that have none. That
  directory is outside every repository, so the checker refuses it and no project gate can reach it.
  The engine skips the audit for it and labels it unaudited on the READY card, which makes a stale one
  visible every kickoff rather than silently authoritative — but visible is not checked.
- **The engine itself is installed per machine, not per repo**, so the tracked copy and the running
  copy can differ with nothing to notice. `check-wiring.sh` now compares them by content and reports
  at SessionStart; it is deliberately not a merge-bar leg, because machine state travels with no
  commit and would red the bar for a reason no diff can fix.
- **`manifest-check.sh` is wired at `SessionStart`** to write or replay the orientation card, two
  matchers on one event and so one `harness-hooks` claim; no path glob here covers it.
- **The provenance-lock fallback is engine-only.** Step 2's last location is the `path` of the
  `.governance/instructions.lock` row whose `template` is set. The checker does not implement it, so
  it is absent from `--locations` and is documented as engine behaviour instead. That is one fact in
  two documents, which is the shape this feature otherwise exists to remove; it survives because
  dropping it would silently change behaviour for adopters who have an instantiated playbook and no
  manifest.

## Reuse affordance

seam: manifest-check.sh `--locations` — reuse the shape whenever two or more readers need the same
list and one of them is a document. Declare the list once in the script that enforces it, expose a
read-only verb that prints it and exits 0 before any environment probe, and have every document
invoke the verb instead of restating the list. A print-only verb adds no failure branch, so it costs
nothing against a harness meta-gate that counts them, and the not-found message can be BUILT from the
same array the search walks — which is what makes it impossible for the error to describe a different
list than the one that was searched.
