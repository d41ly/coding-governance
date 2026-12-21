# TOOL-dWellOiledMachine-12 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-12
**Caused-by:** TOOL-dWellOiledMachine-12

No merge bar and no self-test suite ran in this pass, and no gate leg but the naming lexicon. The criteria
were observed on 2026-12-07 at base `1c6ca8329` with this pass's change applied, from the worktree root.
Each plant of `python tools/runtime/session_binding.py --fixture --plant <case>` builds its own scratch
repository, or a local clone for the three card plants, under the temp dir and removes it after. The
section 7 `New arm:` lines were written, not run: each arm's RED-first observation, and the legs section 7
lists, are owed to the main loop at the close.

**Evidences:** TOOL-dWellOiledMachine-12
- AC1 — `--plant sources` exit 0: `sources startup resume clear compact fork · started-utc kept True ·
  after s-before · GOV_ACT owner act-0123456789ab · '..' exit 2, files 1->1 · held`.
- AC2 — `grep -c fork skills/session-kickoff/orientation-replay.fragment.json` printed 1; the binding
  fragment's matcher reads `startup|resume|clear|compact|fork`; `settings-merge.py .claude/settings.json
  --check` with each of the two new fragments and the replay fragment printed `already wired`, exit 0.
- AC3 — `--plant silent-replay` exit 0: the hook run exit 0 printing `card — not delivered · the startup
  card is 1465 bytes, 1365 over the 100-byte cap (CARD_CAP_BYTES, PINNED 2026-12-07); …` and a `now —` line, the binding's
  `## delivery` holding that `not delivered — …` line, and the same replay by hand with `--session`
  exit 2 (figures PINNED 2026-12-07).
- AC4 — `--plant miss` exit 0: `card miss — s-missed · resume · <bound-utc> · hook never ran |
  card misses — 1`; the compaction delivered 5 s (PINNED 2026-12-07) after its binding is not listed.
- AC5 — `--plant compact-card` exit 0: `binding build fx · the route's replay prints step two and its
  card — line · the binding's build replays it for a card holding no route`.
- AC6 — `--plant precompact` exit 0: `1 compaction line(s) · ref <sha12> · tree unmoved True ·
  checkpoint — <sha12> · 2 path(s) · … · compaction — journaled · build fx · item item.fx.unit-pass ·
  trigger auto`; the ref's tree holds both edits and `status --porcelain`, `HEAD` and `ls-files -s` are
  unchanged.
- AC7 — a scratch clone `git clone -q --local . "$TEMP/u12ac7/fx"` with the proposed row staged in
  `tools/runtime/instructions.toml`: `render_playbook.py --render-scope entry-files --target <clone>
  --aliases claude` printed `+ CLAUDE.md (@AGENTS.md import and the compact instructions)`, exit 0;
  `grep -A4 "# Compact instructions"` printed the keep-list line naming the handles, each decision's
  condition, the options it rejected and every open fork; `--check-render --scope entry-files` over the
  clone exit 0; a second render printed `= CLAUDE.md (pointer, current)`; a `--card` render rewrote the
  pointer with its section without `--force`. On the live tree the render printed
  `= CLAUDE.md (pointer, current)` with `CLAUDE.md` unchanged, `--check-render --scope entry-files`
  exit 0, and `grep -F "item TOOL-dWellOiledMachine-12 · step S9" memory/builds/dWellOiledMachine/RUN.md`
  printed the proposal whose `apply with:` command adds `unit.runtime.compact-keep-list`, filed by
  `unattended.sh --propose`. The slot's `reader.every` units are left out of the section (M3 fold below).
- AC8 — `--plant card-cap` exit 0: `append exit 2: … over the 4096-byte cap (reattach-cap-bytes), with a
  5000-byte body …`; unmeasured, `cap — 8192 bytes · CARD_CAP_BYTES alone: reattach-cap-bytes is (PINNED 2026-12-07)
  unmeasured`; `harness.py --check` exit 0 over the shipped table.
- AC9 — `--plant race` exit 0: `locked: 20 of 20 kept both writes · unlocked control: 6 of 20 lost one`
  (PINNED 2026-12-07; the control is said, never graded).
- AC10 — `grep -n -A16 "runtime session-binding fixtures" tools/runtime/kit.toml` printed the
  `[[gate_leg]]` row with `enforces = ["principle.p22"]`; `leg_factory.py --check` printed
  `fresh · 239 legs`, exit 0 (DERIVED).

**M3 fold (S9).** At this base the repository overlay's nine level-0 adopter rules are scoped
`reader.every`, so a `<!-- units: unit.compact-instructions -->` slot selects them with no runtime row,
which would change the live pointer (S9's "with no row the live pointer renders unchanged", AC7's red
case) and put them ahead of the keep-list in the clone's section. The section takes the units the slot
selects less those it reaches only through `reader.every`, which `AGENTS.md` already loads.
