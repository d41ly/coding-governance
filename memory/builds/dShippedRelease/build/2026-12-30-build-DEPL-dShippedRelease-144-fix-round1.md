# DEPL-dShippedRelease-144 — the fix pass of the closing review's round 1, the landing program's half

**Serves:** log DEPL-dShippedRelease-144
**Caused-by:** DEPL-dShippedRelease-144

The builder pass of 2026-12-30, node d, from `7817589d06`, over the brief `2026-12-30-prompt-DEPL-dShippedRelease-144-fix-brief.md` and the
review `2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-a-round1.md`. It ran no merge bar, no self-test suite and no gate
leg but the naming lexicon. Each arm ran alone. Its red was seen in a scratch clone under the temp folder that held this pass's files with
the one repair taken out, and its green in this pass's own tree. Every world is a bare folder and its clones, so nothing reached this
repository's remote.

One line per break: the finding, the arm, the break it was seen RED on, and that it is GREEN with the repair in.

- H3 — `deploy_fixture.py --case answer-unproven` — RED with `derive_item_answer` taking any line that opens `owner` or `decided`: a reply with no proof admitted the landing, and so did a wrong sender, an option not offered, a later line and an early silence — GREEN.
- H3 — `owner_fixture.py --case answer-unproven`, the twin for `print_item_rows` — RED on the same break, and RED again with the refusal of the driver's `--mail answer` taken out, which posted the decision — GREEN.
- M1 — `deploy_items.py --fixture --plant record-path` — RED with the two words of `check_landing_body` unchecked; RED with the path unjudged ahead of the write, which left a file outside the repository's clone; RED with a refused disposal leaving its file; RED with that file taken away though the landing's `review` names it — GREEN.
- M3 — `deploy_fixture.py --case land-unrecorded` — RED with `derive_landing_class` comparing the tip with HEAD: a landing covered since and a remote that did not answer both read `refused` — GREEN.
- M4 — `deploy_items.py --fixture --plant git-unanswered`, one row per site — RED on each of its rows with `read_git_answer` letting a failed exit by — GREEN.
- M4 — `deploy_items.py --fixture --plant git-reads-answered`, the static check — RED with the log of `read_queue_entries` read without its exit; the plant `git-read-dropped` holds a break of its own and exits 1 on it — GREEN.
- M5 — `deploy_fixture.py --case queue-unreadable` — RED with a commit that is no row raising; RED with a fault of the head raised to every build; RED with it said to nobody, the build it is about among them; RED with a git that failed read as the head's fault — GREEN.
- M6 — `deploy_fixture.py --case core-died-walk` — RED with exit 4 out of the exits that write the record: the walk left none — GREEN. The rows of `engine-walk` hold exit 4 with the record written and with it failing.
- M8 — `deploy_fixture.py --case review-wait-left`, one check per way in — RED on `dispose-landing`, on `dispose-with-reason` and on `review`, each with its own close taken out — GREEN.
- Item 8 — `deploy_items.py --fixture --plant admission-refused` — RED with the build queued under the refused policy, as the plant stood: it raised on `deps.landing` ahead of its first check — GREEN, each of its three checks reached. No product line moved for it.
- Item 9, S29 — `release_fixture.py --case pick-stop` — RED with the walk of the line unbounded, over an exit, a timeout and no commit; RED again with the empty answer let by — GREEN.

**What the repairs are, where the brief left a choice.** The one reader of an owner's answer is the runtime kit's `owner_items.py read`,
which the loop kit asks as a program, so `read_build_items` holds no rule of its own. A reply it does not take reads as open there and says
why on standard error. `read_line_release` and the rest of the release program read answers through it as before. The ask
DEPL-dShippedRelease-149 is answered whole: the class goes by containment, and its plant buries the landing ahead of the read.

**Where a repair departs from a spec:** the deviation records 1364, 1365 and 1366 of this unit.

**What is not done here.** `tools/loop/README.md` still says that no other exit of the core item writes the record, that a disposal which
answers 2 leaves its record, that `derive_landing_queue` judges an entry nobody can read as any other, and that a decision typed into
`--mail answer` is read by its two words. `tools/runtime/README.md` and `help/runtime.md` do not say that an answer carries its proof, nor
that a reply without one reads `-`. None of the three is a path this pass declares.
