# DEPL-dShippedRelease-89 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-89
**Caused-by:** DEPL-dShippedRelease-89

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Each case was
run alone by `--case`, which stands in for the leg `emitted ci self-test` and does not replace it.

**Evidences:** DEPL-dShippedRelease-89
- AC1 — `python ci_emit.py --fixture --case apply-render-lost` — over a project that declares the table, an emitter emptied to no
  bytes exits 0 and writes nothing. `apply` exits 1 and names `.github/workflows/gov-bar.yml` as absent, and no line holds
  `not rendered` or `ci-rendered`. The refusal DEPL-dShippedRelease-74 planted there still fails beside it.
- AC2 — `python ci_emit.py --fixture --case apply-stale-file` — the table is taken out and the file stays. `update`, `apply` and
  `install` each exit 1, and the words `Its stderr ended:` are followed at once by `gov-bar.yml stale` and what to do about it.
  The file keeps its bytes.

**What stood already.** `apply` refused an emptied render before this pass, by its look at the absent file, as
DEPL-dShippedRelease-88 read by a probe. What was missing is the case. The stale file was accepted at exit 0, and is not any more.

**Whose file it is.** The case `apply-unmarked-file` keeps a workflow of the project's own under that name, with no table. `apply` and
`install` print `adopter exit 4 — ci-file-not-ours [accepted stop]`, `update` prints `exit 4 (ci-file-not-ours)`, each exits 0 and the
bytes stay. A folder of that name and a file behind a link read the same from `render`. This is what DEPL-dShippedRelease-125 S24 and
S25, DEPL-dShippedRelease-138 S14 and DEPL-dShippedRelease-120 S1 state of the emitter and its rows, so those have that much less to build.

**The receipt's row.** A stale render whose row the receipt holds and one that no receipt knows fail alike. Once the file is deleted,
`update` prints `KEPT [rendered]`, says that the render stopped without rendering, leaves the row as it stood and exits 0. `check`
then reads no problem. An update that moves no file of the kit runs no render, so it exits 0 over a stale file and says nothing.

**Found and not repaired: a workflow of the project's own that is edited later.** `apply` writes the hash of whatever stands at a
rendered destination into the row, `tools/govkit/govkit.py#_cmd_apply`, though the adopter stopped and rendered nothing. The next
`update` that moves the kit finds another hash, prints `render-edited`, holds the kit back and exits 1. It does the same to a file of
the project's own put where a deleted render was. The file is never written. The fault is older than this pass and lies in the engine:
dropping the hash there would also drop what guards an edited render of a kit that stops, so it wants a unit of its own. The help page
tells the reader to use another name.

**The setting of the installer's source.** Every case runs with `GOVKIT_INSTALL_FROM` at `any-commit`, set for the case and put back
after it, and a child inherits it. `check_declared` was called by `python -c` over the file and answers true. OWED: the leg
`install-from census` at exit 0, which the hook refuses to a role agent. In a clone whose HEAD is past a release tag each `apply` case holds,
and each held there before this change too: the cases install from a scratch tree, which holds no tag. With a tag put into that tree
as well each still holds, and with the setting cut `apply-not-declared` ends on `install.from is release-tag for this target`.

**Seen to miss.** In a scratch clone each break was planted alone. The absence cut from the row of exit 3: `apply-stale-file` missed. The
line sent to standard output: the same. A row that accepts exit 0 with no file: `apply-render-lost` missed. The own exit made 3:
`apply-unmarked-file` and `render` missed. The row of exit 4 cut: `apply-unmarked-file` missed. The unbroken copy held each. OWED: the
arms `apply-render-lost`, `apply-stale-file` and `apply-unmarked-file` seen red by the main loop.

**The matrix's rule.** Read by `python -c` over the two accepted stops: each names a file that must exist, and neither forbids what the
other requires. OWED: the leg `govkit acceptance matrix`.

**What each case took**, by itself on node d and beside other work: `apply-stale-file` 15.3 s, `apply-render-lost` 9.2 s and
`apply-unmarked-file` 4.0 s, and about half of the first two when the machine was idle. No ceiling moved.

**Not driven.** The whole set of `--fixture`. An update that gains this kit, over either file. The minter, which still stops at exit 3
in gov's own tree until DEPL-dShippedRelease-122.
