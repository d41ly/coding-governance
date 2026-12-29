# DEPL-dShippedRelease-18 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-18
**Caused-by:** DEPL-dShippedRelease-18

The builder pass of 2026-12-29, node d. It ran no merge bar, no self-test and no gate leg but the naming lexicon. Every case ran alone, in a
scratch world under the host temp dir with a bare repository as its remote, and no tag and no ref of this repository was made.

**Evidences:** DEPL-dShippedRelease-18
- AC1 — `python upgrade_steps.py gov-first <sha>` — in the case `gov-first` of `kit_release.py`, a commit with no `install.json` prints `absent` at
  exit 1 while the work tree holds a green receipt. So does one whose receipt is no JSON, is a list, or holds rows its reader refuses.
- AC2 — `red` — a receipt with a `failed` row and its `failure` text prints `red` with that id at exit 1.
- AC3 — `[[retired]]` — a declared step the receipt lacks prints `red` with its id. A listed step that no row declares prints `red`, and with
  a `[[retired]]` row that names it, and nothing else moved, `green`.
- AC4 — `steps` — a receipt with no source mode and one whose `steps` is empty each print `absent` at exit 1.
- AC5 — `green` — each declared step listed applied prints `green` at exit 0, while the work tree holds no receipt at all.
- AC6 — `python tools/govkit/govkit.py cut --tip <sha>` — at the commit with no receipt it exits 1, prints `cut refused` with the reason and leaves
  no tag here nor on the remote, and one `kits-cut` item opens in the real mailbox. The tip of that world was green meanwhile. At the
  `failed` commit it refuses too. At the green tip, with the receipt gone from the work tree, it exits 0 and `read_release_tags(root)` lists the tag.
- AC7 — `grep -n 'gov-first' upgrade-steps.md` — it prints the lines of the new paragraph, and `tools/govkit/docs_leg.py#read_docs_state`, called as a
  function, answers no finding.

The verb was run as its own process too, from a copy of the kit in a scratch repository: `absent`, `green` and `red` with their exits,
and `green` for a commit read from a red work tree.

Each check was seen to miss on a break of its own: the receipt read from the work tree, a row's state ignored, the ids compared one way, the
retired ids left out, every commit refused, and the cut asked of the tip instead of its own commit. Asked after the notes, the cut stops the case.

The refusals DEPL-dShippedRelease-3 landed did not move. Each case of that fixture was run alone after the change and missed nothing: the dead
probes, the notes, the taken number, the refused push, the five cadences and the rows. `check_gov_first` answers the same lines as before
over four planted receipts, compared with the old file's own function.

What it says of this repository, read-only. The branch at `bf55dac5` reads `red`: `govkit/receipt-schema-5` and
`memory-tree/backlog-shards-to-builds` are declared there and gov's receipt does not list them, since the lander walks them at the landing.
`origin/main` at `c17b2389` reads `green`. So a cut today would not be refused on this ground, and this unit changed no receipt.

The rows of four descriptors and the two legs that read them. `tools/playbook/kit_factory.py#check_kits` and `tools/playbook/check_layers.py#check_layers`, called as functions,
were red at the base and are green. The row for `deploy_fixture.py` lets the factory pass over every probe of that file, so the loop kit's
`resolves` lost `review-harness`, which no other file of it probes for. The scan of `tools/govkit/govkit.py#cmd_selfcheck`, run from its own text over
`update_report.py`, read one claim with no `GOVKIT_RERENDER` and now reads that one with it, and no second. `tools/govkit/harness_census.py#check_harness_declarations`
answered that file and now answers nothing. The plants `unrelated-hole` and `lost-orphaned` hold as before.

What it cost: the new case takes about as long as the cheaper mailbox cases, and half of it is the one item it raises. `govkit selftest` pays it on
every bar, and no ceiling moved.

Owed at the close: `govkit selftest` with the case `gov-first` seen red there, `govkit refusal join`, `docs`, `playbook render selftest`, the other
legs the spec lists, and `python tools/roles/check_roles.py`.
