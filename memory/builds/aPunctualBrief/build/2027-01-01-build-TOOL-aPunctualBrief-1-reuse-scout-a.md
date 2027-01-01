# Reuse scout: the three units of aPunctualBrief

**Serves:** research TOOL-aPunctualBrief-1 TOOL-aPunctualBrief-2 TOOL-aPunctualBrief-3

**Caused-by:** TOOL-aPunctualBrief-1

**Index:** ca9d59cb

## The four questions

**1. Python readers of the run record.** Three partial seams exist, and two pieces have none.

- **Parked rows:** `tools/runlog/model.py :: read_run_state` returns each row's stamp (as an epoch), kind, item, step and reason.
  - `tools/loop/position.py :: read_refusals` already loads it across kits.
  - The unattended kit neither requires runlog nor declares it, so a hard call would make a required check depend on an optional kit.
- **The join itself exists in bash:** `tools/unattended/lib-unattended.sh :: read_brief_paths` matches the whole unit field, the 12-hex hash and the blob. With an empty commit argument it reads the index.
  - It accepts any joining row, not only the last.
  - It requires the path to be under the build's `prompts/`.
  - It gives no reason for a miss.
- **Phase:** `tools/policy/guard.py :: read_run_fact` uses the driver's own `fact` grammar, limited to `## Run facts`. The unattended kit requires policy.
  - `tools/branch-reconcile/branch_reconcile.py :: read_run_fact` and `tools/runlog/model.py :: derive_phase` ignore the section, so do not copy either.
- **`PHASES_TERMINAL`:** no seam fits. `tools/policy/guard.py :: check_run_mandate` parses it inline from HEAD. `tools/drift-audit/drift_report.py` and `tools/runlog/model.py` hold typed copies. Probe: grep of `PHASES_TERMINAL` over `tools` and `skills`, `*.py` and `*.js`.
- **A `.unattended.conf` key at a tree:** no Python seam fits.
  - `tools/loop/loop_lib.py :: read_driver_conf` reads the work tree only.
  - `tools/unattended/replay.py :: read_memory_root` reads one key, also from the work tree.
  - `tools/memory-tree/gen_build_index.py :: read_conf_at_rev` belongs to that kit's own conf.
  - In bash, `tools/unattended/lib-unattended.sh :: read_brief_cutoff` takes a commit and a key, but refuses an empty commit, so it cannot read the index.

**2. Batch `git cat-file` reader.** Use `tools/unattended/history_store.py :: BatchReader`, already beside the new module. It reads `:path`, but as shipped it does not honour `GIT_INDEX_FILE`.

- **Cause:** its environment comes from `derive_git_env`, which drops every name in `GIT_ENV_LEAKS`.
- **Probe:** I set `GIT_INDEX_FILE` to an absent file. As shipped, `:README.md` was still found. With the name removed from the module's `GIT_ENV_LEAKS`, it was not found, and `HEAD:README.md` still was.
- **Precedent:** `tools/memory-tree/tree_lib.py` rebuilds its own `GIT_ENV_LEAKS` the same way, when `GOV_HOOK_INDEX` names the same path. Only `.githooks/pre-commit` sets that variable; the `commit-msg` hook does not.
- **Constraint:** the class sits in a byte-identical block with copies in `tools/lib` and `tools/memory-tree`. Editing the class means editing all three; setting the tuple from `brief_row.py` edits none.
- **Two gaps for the caller:**
  - It does not set the graft and replace pins. It inherits them from the caller's environment.
  - It returns None both for an absent object and for a git that failed. Exit 2 therefore needs its own check that the repository and tree can be read.

**3. `--fixture` cases.** They ship inside the module. No leg registers `commit_trailers.py`, `fix_keeps.py` or `replay.py`; `tools/unattended/unattended.test.sh` runs each and asserts its output lines.

- `landing_run.py --fixture` runs alone through a row in `tools/run-gates/selftest-budgets.txt`.
- A fixture becomes a gov leg through an `[[exempt_leg]]` row in `tools/govkit/registry.toml`, as `loop review bounds fixtures` does. The roles kit uses a `[[gate_leg]]` in its `kit.toml` instead (`roles render selftest`).
- `handoff.py` has no fixture of its own. `tools/roles/adopt-roles.test.sh` drives it.

**4. What an adopter gets.** Nothing in the contract asks for an `[[upgrade]]` row, and I found no upgrade-note channel in the kit.

- `help/step-gate.md` requires a row only when a named member vanishes. A moved verdict removes none.
- **Nearest past case:** `TOOL-aRepatriatedFork-56` (commit 88a4ee0564) gave this same leg its "built before its run" outcome. It changed no `kit.toml`, registry or exception list. By its own message only one unit moved in gov's tree.
- **Nearest case with a step:** `memory-tree/routed-commit-waivers-retired` (`TOOL-aLapsedWaiver-3`). It has a step because a conf key was retired.
- **If a step is still wanted:** `tools/govkit/steps/retired_dispatch_args.py` is the shape. It writes nothing and exits 1 listing what the adopter must change.
- **When the red appears:** in RANGE mode, listed units outside the pushed range are counted as not judged. An adopter's old rows therefore red in WHOLE mode, which is what remote CI runs after a landing.

## Rows per unit

- TOOL-aPunctualBrief-1 · read the row, phase, conf and batch readers, and ran the index probe · seam · `BatchReader` and `read_run_fact` are callable; the terminal set and a conf key at a tree have no Python seam
- TOOL-aPunctualBrief-2 · read `handoff.py`'s sibling-kit calls and `roles_lib.py` · seam · `run_slot_reader` already raises on exit 1 and returns a reason on any other failure
- TOOL-aPunctualBrief-3 · read the leg, the trailer reader, the ledger reader and the step contract · seam · `add_violation` is the one point every violation passes, and `read_commits` finds the trailered commit

## Needs

- read a unit's brief rows and join the last one at a commit or the index
- decide whether the row is owed at that tree
- refuse the pass commit under check 49 without raising the refusal ceiling
- hold a builder's work order until the row is at HEAD
- settle late rows and misread picks after a violation is found
- tell an adopter which exception rows to delete

## Sketch

- c1 — parser of parked brief rows
- c2 — hash-to-blob join at a tree
- c3 — batch object reader
- c4 — git environment that keeps the handed index
- c5 — run-record phase reader
- c6 — `PHASES_TERMINAL` parser
- c7 — conf key and `opened:` reader at a tree
- c8 — check 49 refusal site
- c9 — finder of a later commit by its `Pass:` trailer, with its paths and date
- c10 — subprocess call from `handoff.py` with an exit 1 refusal
- c11 — settle step and its counts in the leg
- c12 — scratch-repository fixture
- c13 — stale-row message or adopter step

## Anchors

- commit trailer reader — tools/unattended/commit_trailers.py :: run_git
- batch reader — tools/unattended/history_store.py :: BatchReader
- row writer — tools/unattended/unattended.sh :: park
- brief verb — tools/unattended/unattended.sh :: verb_brief
- commit check — tools/unattended/unattended.sh :: check_commit_message
- work order — tools/roles/handoff.py :: render_handoff
- facts verb — tools/roles/handoff.py :: print_input_facts
- the leg — tools/unattended/check-brief-recorded.sh :: add_violation
- build-commit pick — tools/unattended/lib-unattended.sh :: build_commit
- exception list — memory/project/brief-recorded-waiver.txt
- shrink-only check — tools/memory-tree/ratchet.py :: never-gains

## Census

- self-check flag: `--fixture` (4 of 5)
- self-check driven by `unattended.test.sh`: yes (3 of 5)
- self-check has its own leg in the kit descriptor: no (5 of 5)
- module drops `GIT_INDEX_FILE` from its git reads: yes (3 of 5)

## Matches

- MUST tools/unattended/history_store.py :: BatchReader — import it beside the module, keep `GIT_INDEX_FILE` and set the pins in the caller · duplicates c3; not tools/lib/history_store.py
- MUST tools/unattended/lib-unattended.sh :: read_brief_paths — same join, by unit, hash and blob, at a commit or the index; the new reader must agree with it or replace its parsing · duplicates c2
- MUST tools/policy/guard.py :: read_run_fact — section-scoped `phase` fact from a required kit · duplicates c5; not tools/branch-reconcile/branch_reconcile.py
- MUST tools/unattended/commit_trailers.py :: read_commits — one log call gives trailers, committer date and, with `files=True`, paths · duplicates c9; not tools/lib/commit_trailers.py
- MUST tools/roles/roles_lib.py :: run_slot_reader — pass `refusal=` so exit 1 raises and any other failure returns a reason for the note; it drops every `GIT_` name, which suits a HEAD read · duplicates c10
- SHOULD tools/runlog/model.py :: read_run_state — the row grammar to match; call it only where runlog's absence is handled
- SHOULD tools/unattended/unattended.sh :: check_fix_keeps — pattern for relaying a module's refusal through a shared `fail 49` site
- SHOULD tools/unattended/check-brief-recorded.sh :: add_violation — collect violations here, before the exception list is consulted
- SHOULD tools/unattended/lib-unattended.sh :: read_brief_cutoff — reads a conf key at a commit, not at the index
- SHOULD tools/unattended/replay.py :: run_fixture — scratch-repository fixture to follow, run from the kit's suite
- SHOULD tools/memory-tree/tree_lib.py :: GIT_ENV_LEAKS — precedent for keeping the handed index
- SHOULD tools/govkit/steps/retired_dispatch_args.py :: witness — step shape that writes nothing, if an adopter step is chosen

## Unmet

- parse the driver's `PHASES_TERMINAL` from Python — searched `PHASES_TERMINAL` in every `*.py` and `*.js` under `tools` and `skills`
- read a `.unattended.conf` key at a commit or the index from Python — searched `unattended.conf` in every `*.py` under `tools`, and every `def` naming `conf` in the kits question 1 lists
- a note telling adopters that a verdict moved — searched `WIRE-INTO-PROJECT.md`, `help` and the kit READMEs for upgrade notes, release notes and stale exception rows

## Bug classes

none

## Establishes

- seam-1 · seam · tools/unattended/history_store.py :: BatchReader
- seam-2 · seam · tools/unattended/lib-unattended.sh :: read_brief_paths
- seam-3 · seam · tools/policy/guard.py :: read_run_fact
- seam-4 · seam · tools/unattended/commit_trailers.py :: read_commits
- seam-5 · seam · tools/roles/roles_lib.py :: run_slot_reader
- seam-6 · seam · tools/runlog/model.py :: read_run_state
- seam-7 · seam · tools/unattended/unattended.sh :: check_fix_keeps
- seam-8 · seam · tools/unattended/check-brief-recorded.sh :: add_violation
- seam-9 · seam · tools/unattended/lib-unattended.sh :: read_brief_cutoff
- seam-10 · seam · tools/unattended/replay.py :: run_fixture
- seam-11 · seam · tools/memory-tree/tree_lib.py :: GIT_ENV_LEAKS
- seam-12 · seam · tools/govkit/steps/retired_dispatch_args.py :: witness
