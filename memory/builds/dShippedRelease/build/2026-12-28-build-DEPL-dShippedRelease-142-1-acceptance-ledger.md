# DEPL-dShippedRelease-142 — acceptance ledger

**Serves:** log DEPL-dShippedRelease-142
**Caused-by:** DEPL-dShippedRelease-142

The builder pass of 2026-12-28, node d. It ran no merge bar, no self-test, no suite and no gate leg but the naming lexicon. The
criteria were seen by the case `core-routes`, whose other names are `record-clean-stale-key` and `record-clean-pin-refused`, by the
case `landing-written`, whose other name is `review-harness-return`, and by a scratch run of `check_clean_record` alone over two
planted landings.

**Evidences:** DEPL-dShippedRelease-142
- AC1 — `python deploy_items.py record-clean <sha> <return.json>` — the clean return of another landing exits 2 on
  `not a clean return · key`. So does one over this landing's commit from another tip, and one whose key and `round` name two
  rounds. `git status --porcelain` and the landing record are as they were.
- AC2 — `unresolved-` — a clean return with no `key`, and one with that word in it, each exit 2 on `key`.
- AC3 — `python deploy_fixture.py --case record-clean-pin-refused` — with the lander's record gone from the clone, the real pin
  refuses that landing and the verb exits 2 on `pin refused` and the pin's words: no merge the lander prepared is on its first-parent line. No record is written.
- AC4 — `python deploy_fixture.py --case review-harness-return` — the clean return of a landing that the walk made, and the two of
  DEPL-dShippedRelease-135 AC3, carry the `key` that the landing's own pin gives. Each writes `## Verdict: CLEAN` and is disposed.

**Which base the key is held to.** Two nodes can pin two tips for one landing. The key is held by the rule a report's range is held
to, `test_range_names_landing`. On the node that landed, both the recorded tip and the one the graph answers pass. On a node that
derives its tip, a return which starts later reads `unpinned`. Both were seen, the pin's answer planted.

**The harness's own key.** A scratch run put `deriveReviewKey` and `deriveSubjectPair`, cut out of `tools/workflows/tier2-review.js`,
through node. The key over two full shas is the one `render_review_key` plants, and the verb reads both ends out of it. The key over a branch
name and the key of a spec audit read as none.

**The failing side.** The scratch run was given wrong programs, one at a time. With the key cut from the admission, and with its form read and
its range not compared, a stale return wrote a record, so AC1, AC2 and AC3 missed. With the one base this node answers taken as
the only one, the two reads of another node missed. With the round not compared, AC1 missed. With a refused pin left to raise, AC3 missed. A copy of the harness's script
with the key respelled, or with an end of it cut shorter, is a miss of `clean-words-one-set` that names `CLEAN_WORDS`.

No case was added to the leg, no walk through the driver was added and no ceiling moved. Nothing was put into `engine-two-runs-queue`.
The new checks took 13 s to 29 s in the scratch runs (PINNED, node d, 2026-12-28), and no longer plant the pin's refusal, which is
real now. `core-routes` held in 494 s beside other runs of this pass (PINNED, node d, 2026-12-28).
`landing-written` held in 538 s and `engine-walk` in 192 s, each beside other runs (PINNED, node d, 2026-12-28).

**Owed.** The legs of section 7, the legs `deploy items`, `docs`, `help page commands`, `unattended kit`, `recall floor` and
`recall floor arms`, `check_roles.py`, and the RED and the green of the `New arm:` line, all at the close.
