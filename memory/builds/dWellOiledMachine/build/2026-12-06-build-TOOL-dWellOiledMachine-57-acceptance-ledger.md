# TOOL-dWellOiledMachine-57 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-57
**Caused-by:** TOOL-dWellOiledMachine-57

The builder ran no merge bar, no self-test suite and no gate leg in this pass except the naming lexicon, whose run
printed `lexicon OK` and named none of the pass's new names. The criteria were observed on 2026-12-08 at the pass's
base `b69ed6e99`, over the pass's working tree, by `python tools/memory-tree/door_fixture.py --case <name>`, each
case driving the unattended kit's verbs over a fresh fixture world, and by the runtime kit's `secret_scan.py`.
Every planted value is a `github-token`-class string the fixture makes at run time, so no file carries one.

Folded by M3, none a design change:
- S2's door arm scans the messages of the write's judged first-parent span, `src` first, so a mail chain's lower
  commits are scanned beside its `src`; its refusal reads `token-shape <class id> … · population <population>`, the
  population named so AC2's "names another population" is observable.
- S4 and S6 need a redaction and two digests the shell cannot take, so `secret_scan.py` gains two kit-internal
  verbs beside `payload` and `proof`: `request-text`, which renders the `text ·` commit's message, and
  `request-check`, which judges a chain; `check_request_proof` stays the shell function, its reasons printed as
  `request — <key> · unproven: <reason>`.
- S6's "after its bounded fetch": `--lease acquire request` reads the record by `ls-remote` alone, so
  `check_request_proof` makes its own bounded fetch of the ref, as `run_request_draw` does.
- `--request` runs `--request-publish` last and keeps the record's exit, so a session that is not owner-bound
  still records and prints `not published: not the owner's session`.
- `--request-publish` refuses a record whose root names another session or fleet tag, or which already holds a
  text, since S6 would never prove such a text.
- `KIT_UNATTENDED_VERSION` is not moved: kit versions are minted at landing, as every unit of this build left it.
- `write_claim_beat` is at `tools/unattended/unattended.sh@9c2c73ac:3824` at this base, not the spec's `:2469`.

**Evidences:** TOOL-dWellOiledMachine-57
- AC1: `--case token-lease` renewed the clean record (`lease — fxFix/build · renew · epoch 1`, exit 0), then over a
  witness holding the token, pushed raw past the door, `--lease renew` printed `lease not written — door — refused ·
  refs/gov/leases/fxFix/build · token-shape github-token · population beat`, exit 2, and the remote lease was
  unchanged. `--case token-mail` printed `door — refused · refs/gov/mail/fxFix/a/s1 · token-shape github-token ·
  population mail`, exit 2, the remote holding no mail ref of `s1`; the clean body then posted, exit 0.
- AC2: `--case token-beat` printed `unattended: beat — fxFix · skipped: the write did not complete: door — refused ·
  refs/gov/leases/fxFix/build · token-shape github-token · population beat`, and the lease was unchanged.
- AC3: `--case token-mirror` and `--case token-adapter`: `payload mirror` and `payload adapter` over the planted
  file each exited 1 printing `scan — refused · <population> · github-token`, over the clean file 0.
- AC4: `--case token-request` printed `request — <key> · published · <redacted-sha>`; the text commit carried
  `<redacted:github-token>` and not the value, and `payload request` over it exited 0.
- AC5: `payload chat` exited 2 printing `scan — unread · unknown population chat: the populations are lease mail
  beat mirror request adapter`.
- AC6: `--case forged-request-act` printed `request — <key> · not published: not the owner's session`, exit 2, and
  the ref kept its root alone. `--case forged-request-raw`: over a text commit pushed raw with `proof:
  000000000000`, `--lease acquire request <key>` on clone `b` printed `request — <key> · unproven: proof`, exit 1;
  over the owner's published request it printed `lease — request/<key> · create · epoch 1`, exit 0.
- AC7: `grep -n token-shape` names the refusal in `help/runtime.md` and `tools/unattended/VERBS.template.md`, and
  the guide names `--request-publish` and each `unproven` reason; `memory/guides/UNATTENDED-VERBS.md` is its render.
- Specs 58's and 63's cases over the changed door each held: `own-mail`, `cross-session-mail`, `foreign-release`,
  `forged-tombstone`, `holder-tombstone`, `prune-no-lease`, `closing-build`, `other-mailbox`, `unwired`,
  `fenced-push-forged` and the seven `node-*` cases. `quiesce-ceiling` was not run: its ceiling sleep is past a
  probe's bound.

Owed to the main loop at the close:
- the two `New arm:` lines' RED-first observations: `door_fixture.py`'s token and forgery cases against a door with
  `check_payload_shape` removed and a claim with `check_request_proof` removed, and `secret_scan.py`'s cases
  against a `scan_payload` that returns no class.
- the legs §7 names, and the unattended kit's suites, waived for this build's landing (README rule 8), whose
  request-lease cases now meet `unproven: no text` for a record with no text commit (§8 F3).
