# Stale-spec triage: the route exists and no guide names it

**Serves:** research TOOL-aBusyIdler-1
**Caused-by:** TOOL-aBusyIdler-1

kind: research-return

Outcome: picked

## Pick

A. The route already exists in the code but no guide names it, so the change is text only. Proposed rule: "Before a spec is rewritten or a unit dispatched, one read-only agent compares the remaining specs with one sha. A unit whose every criterion is observed there, and whose consumes-from producers are CLOSED, is closed by the main loop in a records commit of its own: subject naming the unit, no Pass: trailer, no path outside the record surface. The ledger names the observer and the sha. A criterion that needs a gate or a leg's command is observed by the main loop at that sha. A criterion false as written is a spec edit first. Any product change is a dispatched build."

## Candidate: A. Set-wide comparison once, then close held units by a records commit (name the act in the method)

- **mechanism:** One read-only role agent (gov-researcher fits; no new role) reads all remaining specs against ONE pinned sha S. For each acceptance criterion it runs the criterion's observation, or a probe of the landed function that took its place, and tests the `Red when`. It sorts each unit: nothing left (no `Red when` holds, only names drifted), small edit (a criterion as written is false, or a scope item was settled another way, so a fork or criterion must change), real build (a promised behaviour is absent). For nothing left, the main loop writes the acceptance ledger (observer and S in its head), one deviation record per drifted name, and the CLOSED status flip, in one commit per unit. The commit's subject names that one unit and it carries NO `Pass:` trailer. No new verb, gate or record kind.
- **files it writes:** Rule change: one paragraph in memory/guides/UNATTENDED-VERBS.md and tools/unattended/VERBS.template.md, plus a short pointer in M2 of memory/guides/BUILD-METHOD.md and tools/memory-tree/BUILD-METHOD.template.md. BUILD-METHOD.md is 31649 bytes against its stated 31744 cap (line 9), so 95 bytes are free and the rule itself cannot live there. Per unit: the ledger, any deviation records, the spec header, generated indexes. (PINNED 2026-12-23)
- **losing test:** (1) Some check refuses a CLOSED unit that has no dispatch, brief or product commit. (2) The comparison sorts a real build as nothing left.
- **result:** Survived both. (1) By reading HEAD's code, no check refuses if the conditions in `reason` hold; I did not make such a commit. (2) Unit 52 was not sorted as nothing left. Two of five sorts differ from the report (54 and 56), both to the cautious side. The trial was not blind: I had read the corrected specs first.
- **before:** Unit 57: 31 min of its own (dispatch 475 s, brief 6 s, builder 23 min), plus a 74 min spec rewrite and a 2 min framing shared with unit 52. (PINNED 2026-12-23)
- **saving per unit:** On the run's older code: 57 = 7.9 + 0.1 + 23 = 31 min; 53 = 15.9 + 0.2 + 7 = 23 min; 54 = 10.6 + 0.2 + 8 = 19 min, once its spec is edited. At HEAD, unit 36 of aCountedHours already cuts a late dispatch from about 300 s to 45 s, so about 24, 8 and 9 min remain. Subtract the comparison: its agent time is unmeasured; an upper guide is 4 min a unit (the 20 min spec writer that compared AND rewrote five specs). Net at HEAD: roughly 4 to 20 min a unit, plus any rewrite avoided and the merge wait. (PINNED 2026-12-23)
- **must still hold:** Hygiene check 23 (every criterion OBSERVED or AMENDED, sharing a token); build-complete's THIN term; the pass-order and brief legs; the frozen-spec check; `--dispatch`'s refusals for every unit that is built.

## Candidate: B. New driver verb or dispatch mode that closes a held unit

- **mechanism:** unattended.sh gains an act that records the observation and flips the status.
- **files it writes:** tools/unattended/unattended.sh, its test suite, the verbs guide and template, check-unattended.sh
- **losing test:** It loses if no existing refusal needs lifting.
- **result:** LOST. None does (see the trace), so it adds code to unblock nothing. verb_dispatch and check_commit_message also differ between HEAD and branch/magical-burnell-7d2738, so it would invite a merge conflict.
- **saving per unit:** Same as A.

## Candidate: C. Mechanical sort by names

- **mechanism:** A script lists code names cited in Scope and Acceptance that the landed tree lacks. None absent means nothing left.
- **files it writes:** One script
- **losing test:** It sorts a held unit as a build, or a build as held.
- **result:** LOST, 3 of 5 wrong. Absent names: 52 four, 53 one, 54 one, 56 one, 57 none. Units 53, 54 and 56 fail only because `check_selftest_guard_coverage` landed as `check_selftest_guard_inputs` and `derive_guard_misses`. It took 8 s and may serve as a hint. (PINNED 2026-12-23)

## Candidate: D. Extend the spec-drift block of units 27 and 30 to the whole set

- **mechanism:** tools/roles/handoff.py#render_spec_drift lists commits on declared paths since the spec's revision.
- **files it writes:** tools/roles/handoff.py
- **losing test:** It flags the real build and the held units alike.
- **result:** LOST. Commits on one main declared path before each unit was corrected: 52 = 19, 53 = 197, 54 = 197, 56 = 197, 57 = 16. All five are flagged. It says what moved, not whether a criterion holds.

## Candidate: E. Leave it as is: the builder is the observer

- **mechanism:** Spec corrected, unit dispatched, builder writes only a ledger, pass tree merged.
- **files it writes:** None new
- **losing test:** A nothing-left unit costs more than observing its criteria.
- **result:** LOST on cost. Unit 57 spent 31 min of its own on a commit that touched only its build folder. The probe behind the criteria of 53, 54 and 56 took 7 s of machine time. (PINNED 2026-12-23)


**Reason**

Paths are relative to `C:\projects\coding-governance\.claude\worktrees\gallant-mccarthy-4a9d30`, at HEAD c98353bda3.

**What the guides and harnesses allow today**
- **Method:** M2 (`memory/guides/BUILD-METHOD.md:57`) says a READY unit is built as written. M6 (line 186) lists five pass kinds, and none is "observed as already held".
- **Protocol:** `memory/guides/UNATTENDED-PROTOCOL.md:699` asks a brief and a dispatch of a *build pass* only.
- **Harnesses:** I found no already-built branch in either. `tools/workflows/unattended-unit.js` builds one unit through a builder. `alreadyPresent` in `tools/workflows/unattended-build.js` means the spec exists, not the code.

**What is already owned**
- Units 27 and 30 send a drifted spec back one unit at a time, after framing has started, and only when a builder is being framed.
- Ask 16 limits how far ahead specs are written, so fewer go stale.
- Neither sorts specs that are already written, and neither gives a held unit a way to close.

**Checks that read a CLOSED unit**

| Check | Refuses this close? |
|---|---|
| Acceptance ledger, `tools/memory-tree/check-memory-hygiene.sh@5967ee02:3718` | No, if every criterion has an answer. It never checks a sha or that the observation happened, so the rule must ask for both. |
| Pass-order history, `tools/unattended/check-pass-order.sh@3f32ee14:975` | No. A unit with no product commit counts as `unbuilt`. |
| Brief record, `tools/unattended/check-brief-recorded.sh@61a1acf9:950` | No, same count. **Yes** if the commit touches a path outside the record surface, for example `memory/project/positional-refs.txt`: it then becomes the build commit and owes a brief. |
| Commit binding, `tools/unattended/unattended.sh@ea412806:20232` | No, with no trailer and no open dispatch. **Yes** with `Pass: <unit>` and no dispatch. **Yes** if the unit has an open dispatch and the trailer is missing. |
| Dispatch comparison, `tools/unattended/check-unattended.sh@96e03240:4685` | No. It walks dispatch rows only. |
| `build-complete`, `tools/unattended/unattended.sh@ea412806:17141` | No, unless the spec grades THIN. |
| `asks-disposed`, `tools/unattended/unattended.sh@ea412806:17656` | Only if a mandated ask is closed by this commit's sha. Close it through the spec's `closes` instead. |
| `specs-audited`, `tools/unattended/unattended.sh@ea412806:17400` | Only where an audit is owed and missing, as for any unit. |
| Frozen spec, `tools/memory-tree/deviation_join.py@61f3d9b8:109` | Not the flip itself. It refuses a later unrecorded material edit. |
| Next-step engine, `tools/loop/position.py@b2a0028f:665` | Not a refusal, but a trap. With `Pass: none` the closing commit does not count, so the unit can read `designed` and be offered again. A `loop_witness.py acceptance` record made at S does the same, because its sha is not the closing commit's. |

One protection is lost: without `--dispatch`, nothing checks that the unit's producers are closed. That is why the rule states it.

**The five units**, each spec as it stood before the run corrected it
- unit `TOOL-dFurnishedOrders-52` · AC3 and AC12 need `read_emit_problems` and `check_receipt_reached`, both absent at 6fa1afaf85 · none · Real build, as reported.
- unit `TOOL-dFurnishedOrders-53` · probe at 27ef06cc6e: home row removed and child row kept names `tools/process-monitor/`; a file under a directory row is covered; a symmetric match makes the miss vanish · picked · Nothing left, as reported; one function name drifted.
- unit `TOOL-dFurnishedOrders-54` · AC1 and AC2 behaviour holds; AC3's `DEAD PROBE` line does not exist, and a `LookupError` is raised instead · none · Small edit. **Differs from the report:** AC3 is false as written.
- unit `TOOL-dFurnishedOrders-56` · the staged break reds through the cut copy, but no map of covering rows is returned, which S1 and AC1 require · none · Small edit. **Differs from the report:** the run settled it with a new fork that drops the map.
- unit `TOOL-dFurnishedOrders-57` · four waiver rows from unit 50 and asks 68 and 69 were already present at 6fa1afaf85; I took the checker runs of AC1 and AC2 from the unit's own ledger, not from a run of mine · picked · Nothing left, as reported.

**Cost of one nothing-left unit (57)**
- **Its own work:** 31 min.
- **With half the shared framing and rewrite:** 31 + 38 = about 69 min.
- **Elapsed:** 16:28 to 21:13, or 4 h 45 min, shared with unit 52.
- **Basis:** dispatch and brief times come from `driver.log`. Agent times are first-to-last transcript timestamps on a loaded node, so they include waiting.
- **Still open:** units 53 and 54 had no commit at 23:50, so their builder times of 7 and 8 min are minimums.

**Overlap with the run's branch**
- `branch/magical-burnell-7d2738` edits both `BUILD-METHOD.md` (M5, M6, M8, not M2) and `UNATTENDED-VERBS.md`. It cuts the method file to 30713 bytes, so landing this text after that branch gives it room. (PINNED 2026-12-23)
- The two history checks are unchanged there since the fork.

**What the build must still test**
- In a fixture run, close one unit by this route. Expect the commit check, check 23, both history legs and `--plan`'s `next:` line to accept it.
- Repeat with `Pass: none`, with a product path in the commit, and with an open producer. The first should show the `next:` trap and the second the brief refusal. The third passes every check today, so only the rule's text stops it.

**Limits of this research**
- A survey for earlier undispatched closes was too slow and I stopped it, so I cite no precedent. Unit 57 was dispatched, so it proves only that a records-only pass commit is accepted.
- The guard blocked one probe command because its output path fell inside the repository's worktrees folder. I reran it from the session scratchpad.
- The scratch clone is removed and the repository is unchanged.
