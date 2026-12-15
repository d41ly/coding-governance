**Serves:** journal TOOL-dLinkedLibrary-23
**Caused-by:** TOOL-dLinkedLibrary-23

# Revision brief — TOOL-dLinkedLibrary-23, rev-6 against the renderer that retired its kit

## The prompt

> /unattended dLinkedLibrary

— the owner, 2026-12-04, starting this build run; the README at BASE is the mandate.

> Specs ahead of builds: run spec re-alignment for the next units in parallel, ahead of their builds, so specs are ready when a builder frees up.

— the owner, 2026-12-06, during the run.

## The brief

### Goal

Revise `memory/builds/dLinkedLibrary/spec/2026-10-26-spec-TOOL-dLinkedLibrary-23.md` (rev-5) to rev-6 at the run branch's head `ec2c4c4a4`, so its build pass can build it as written, or retire it if the gap is closed. Rev-5 states an installer that no longer exists: three of its Files touched are untracked at the head (`help/adopting-instructions.md`, `tools/agent-instructions/adopt-agent-instructions.sh`, `tools/playbook/adopt_instructions.py`; DERIVED by `git ls-files` at `ec2c4c4a4`). The status stays `DEFERRED`.

### Items

- **B1 — what replaced the kit.** PLAY-dOrderedCharter-31 (`5e98256fe`) retired the agent-instructions kit into the renderer: `tools/playbook/render_playbook.py` now wires every harness's file to `AGENTS.md`, and `tools/playbook/instruction_units.py` and the shrink-only ledger `memory/project/instructions-legacy.txt` carry a legacy-block reading. Read that commit and the code at the head, and restate every precondition, S-item, criterion and Files touched path against what exists, by full `path#symbol`. Unit 3 (`b4199ec1c`) also rewrote `WIRE-INTO-PROJECT.md` today: re-read it.
- **B2 — is the gap still open.** Section 1's gap is gap-deploy-26: an adopter's own `CLAUDE.md`, `GEMINI.md` and Copilot instructions stay unwired until a forced overwrite. Probe the renderer's adopt path over a fixture holding a pre-existing harness file (under `%TEMP%/<short-name>`), and record what it does as DERIVED: keeps the bytes as a legacy block, refuses, or overwrites. If the renderer already keeps and wires them, and the legacy list and the per-paragraph proposal already exist, settle retirement as a fork under the delegated mandate and say so in section 1 and section 9: the main loop runs `--rescope`. Otherwise restate the unit as the remaining gap against the renderer.
- Settle any other choice the re-reading opens as a new fork under the delegated mandate.
- Keep the spec under the hygiene size warning: tighten prose you touch rather than add beside it.
- Cite every `file#symbol` by its full tracked path, and write no numeric fact without an id, a path#symbol, PINNED or DERIVED on its line. A new fork's mark reads `RESOLVED (agent, YYYY-MM-DD, delegated):` followed by `options: <o1> > <o2> · pick: <o1> · admitted-by: principle.p18`.
- List B1, B2 and this brief in the section 9 rev-6 line, with any Edges mirror moved.

### Acceptance

- Unit 23 is at rev-6; its section 9 rev-6 line names this brief.
- `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <the spec>` exits 0.
- `python tools/check-spec-tokens.py --spec <the spec>` resolves its names.
- `bash tools/unattended/unattended.sh --check-specs dLinkedLibrary TOOL-dLinkedLibrary-23` admits it.

### Gates

Run no gate leg, no suite and no bar beyond the checks above.

### Non-goals

- Code. A builder runs after this, or the unit retires.
- Any spec but unit 23, save an Edges mirror the revision moves, named in the return.
