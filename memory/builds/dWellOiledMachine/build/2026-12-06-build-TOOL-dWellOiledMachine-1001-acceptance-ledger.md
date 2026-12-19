# TOOL-dWellOiledMachine-1001 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-1001

No merge bar and no self-test suite ran in this pass, and no command carrying a `--selftest` flag. The rest was
observed on 2026-12-19 over base `5ad72fe52` with this pass's change applied. Each staged break was made in the
working tree, or for AC4 in a scratch clone, and undone; the diff after the restores was byte-equal to the diff before.

**Evidences:** TOOL-dWellOiledMachine-1001
**Caused-by:** TOOL-dWellOiledMachine-1001
- AC1 — the command printed `['a.js', ['Bash(git status:*)']] [None, None]`. Before the edit all four values read
  `absent`.
- AC2 — both plants exited 1, printing `loop: refused` lines holding `allow 'x'` and `script ''`. The schema command
  printed `[('script', 'scalar', None), ('allow', 'set', 'add')]`. With either check taken out of
  `check_item_declarations`, its plant exited 0.
- AC3 — the first line held `a.js` and the two `- ` entries under the two heads, the second `none` under each. Before
  the edit both lines printed `[]`.
- AC4 — over unit 1001 the headings from `### allowance` on read `### allowance`, `### script`, `### allow`,
  `### return`, `### witness`, the two new blocks `none`. In a clone whose committed `item.build.unit-pass` row carries
  both keys, the same command printed `tools/workflows/tier2-review.js` and `- Bash(git status:*)`. With the caller
  pairing the five heads of `WORK_ORDER_BLOCKS` again, both blocks were gone.
- AC5 — `handoff.py check` exited 0 over the aNamedWedge work order, which holds neither block.
- AC6 — `position.py --fixture --plant frontier-launch` exited 0, its last line ending `held`, under Python 3.12 and
  3.15 (PINNED 2026-12-19). It exited 1 with the keys dropped from the entry, and with null keys added.
- AC7 — `one-act` and `relaunch-fresh` each exited 0 with their `1001 AC7` line `ok`, in 42.8 s and 57.6 s
  (PINNED 2026-12-19), and so did `relaunch-resume`. With `allow` copied under `hosted` alone, `one-act` exited 1 on
  that line; with the relaunch dropping it, `relaunch-fresh` did.
- AC8 — `run.py --fixture --plant hosted-act` exited 0 with its `1001 AC8` line `ok`, in 10.9 s (PINNED 2026-12-19),
  after the first deviation below. With no `allow` on the work order it exited 1 on that line alone.
- AC9 — the `grep -c` printed 0 and the `grep -lE` printed all five paths.

The naming lexicon exited 0.

**Owed to the close (M6):** the legs of the spec's section 7, and the RED and GREEN of two arms only a suite shows. Arm
35 of `tools/roles/adopt-roles.test.sh`: its new shell function and its block reader were run here over a rendered
work order, and `check` exited 0 without the two launch blocks and 1 naming `### witness` without that one; the arm's
own fixture was not run. Arm 25 of `tools/roles/render_agents.py`: `check_frame_arm` called in process recorded no
failure, and recorded one with `### allow` given another slot and with it given none. `loop_lib.py --check` and
`loop_items.py check` are legs a hook refuses to this role, so neither was run over the clone's row.

## Deviation — the `hosted-act` plant was red before this pass

AC8 asks that the plant exit 0. At the base it exited 1 with four failed lines (PINNED 2026-12-19), the binding refused
`door — not wired`: since TOOL-dWellOiledMachine-992 a binding write needs the memory-tree kit's record door, and the
plant's scratch install holds no memory-tree kit. The plant now hands `run_host_act` this install's
`supervise.write_binding_sh`, the production writer, through the parameter it already took. No production line changed
for it.

## Deviation — arm 25's `FRAME_ORDER` lacked `### task:reuse`

The spec adds two heads to a list it takes as green. At the base the same in-process call recorded a failure: since
TOOL-dLinkedLibrary-2 every named unit's work order carries a `### task:reuse` block, which the list did not name. The
list now names it after `### input:spec`, where the render puts it, so the arm can be seen GREEN.
