# TOOL-dWellOiledMachine-60 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-60
**Caused-by:** TOOL-dWellOiledMachine-60

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon, whose
run printed `lexicon OK` and whose `--suggest` printed `OK` for every name this pass minted (`build_mail_chain`,
`read_mail_order`, `build_landing_notice`, `read_notice_line`, `read_build_fence`). The criteria were observed on
2026-12-08 at the pass's base `eeea65e96`, over the pass's working tree, by a scratch fixture of its own under
`%TEMP%` (a bare remote, clones `a` and `b`, a kit tree holding copies of the unattended, playbook, policy, loop and
memory-tree kits with a two-row `fleet.toml`, `RUN_CLAIMS` on, clone `a`'s session `sA` holding the build lease of
`fxFix`, whose README names one dependent, `fyDep`), driving `push-main.sh`, `unattended.sh` and
`commit_queue.run_build_push` directly. That probe's copy of `loop_transition.py` was patched to pass
`render_edges` the `relations` and `relation_types` keys it now reads (below); nothing else was patched.

Owed to the main loop at the close:
- the three `New arm:` lines' RED-first observations: `tools/push-main.test.sh` 59 to 63,
  `tools/unattended/unattended.test.sh` WOM60 AC5, and `test_queue_fence` in `tools/runtime/selftest.py`
- the legs section 7 lists; `runtime selftest` now reads about 267 s (DERIVED: 227 + 40), its budget row raised to
  401 and its registry ceiling to 600 s, rendered into `tools/gate-legs.json`
- A DEFECT OUTSIDE THIS UNIT'S PATHS: `loop_transition.py dependents` reads `KeyError: 'relations'` at this base
  (`loop: unarmed · 'relations'`), since `read_dependents` calls `render_edges({"parents": [], "children": ["x"]})`
  and TOOL-dTotalRecall-6 made `render_edges` read `build["relations"]` and `build["relation_types"]`. Until it is
  repaired every dependents read fails, so `--mail landing` answers `notice — none · the dependents did not read`
  and the lander pushes two refspecs; push-main arms 59 and 60 and the WOM60 AC5 arm red, as does KDS7 AC8

**Evidences:** TOOL-dWellOiledMachine-60
- AC1: `push-main.sh --land --slug fxFix` from `a` exited 0, printing one `gating + pushing` line and
  `push-main: notice — refs/gov/mail/fxFix/a/sA 0 <chain tip>`; `git ls-remote` read `main` at the pushed sha, the
  lease at a beat whose first parent is the tip the fence read, and the mail ref at the chain tip, a commit whose
  subject is `gov-mail fxFix/<id>`, `to: build:fyDep`, `kind: landed`, `pass:` the sha's first eight hex digits and
  its body the sha; clone `a`'s cache ref `refs/gov/remote/mail/fxFix/a/sA` named it.
- AC2: with the remote's `pre-receive` refusing every `refs/gov/mail/*` ref, the landing exited 1 printing its
  `unfenced` line, `push-main: unfenced — the remote refused the atomic push of <three refspecs> while …`, the
  three being `HEAD:refs/heads/main`, `<beat>:refs/gov/leases/fxFix/build` and
  `<chain tip>:refs/gov/mail/fxFix/a/sA`; the branch, the lease and the mail ref read as before it.
- AC3: after AC1's landing the lease commit read `status: live`, `epoch: 1`, `renews: no`, its epoch and status as
  before the landing (`--lease read` is no verb; the lease commit on the remote was read instead, an M3 fold); a stub
  driver whose fence line names a beat reading `status: released` made the lander exit 1 printing
  `push-main: the landing beat must release nothing (status) — …`, nothing moved.
- AC4: the same `--land --slug fxFix` again exited 0 printing
  `push-main: origin/main already held <sha8> before this push, so nothing was pushed …`, no fence or notice line,
  every ref unmoved, and the mail ref's history holding one message for the sha; a following `--mail post` of
  the same landed notice, `verb_landed`'s post, printed `mail — duplicate <id>`, exit 1. The attended
  landing with nothing to push printed the same `already held` line.
- AC5: `--mail landing fxFix <sha>` printed one line, `notice — refs/gov/mail/fxFix/a/sA 0 <chain tip>`, exit 0,
  and `git for-each-ref` on the remote read the same before and after; `--mail post` of one message under pinned
  author and committer dates wrote `765593c39fab4e57766f4a51760a675026646e66` from the base driver and from this
  pass's driver alike (PINNED 2026-12-08), a seq-1 post whose `after` named another session's message.
- AC6: with clone `b` taking the lease over inside `a`'s pre-push hook, the lander exited 1 printing
  `push-main: fenced — the lease … was taken after the fence read …`, `main` unmoved, and a plain `git push` of
  the same prepared merge then landed it, the case live.
  `commit_queue.run_build_push(<a>, 'build/fxFix', 'pass-commit', 'fxFix')` printed
  `build push — not pushed: lease refused · lease refused — live-holder · fxFix/build · node b · …` and the
  remote gained no branch; for a lease `a` held, `fxQueue`, it printed
  `build push — build/fxQueue <sha8> · pass-commit`, the branch at HEAD and the lease at a beat parented on the
  tip read. With no `.unattended.conf`, `read_build_fence` returned `None` and the push is the unfenced one.
- AC7: `grep -n -- "--mail landing" tools/unattended/VERBS.template.md` finds the `--mail landing` sentence naming
  the notice and the lander's third refspec; `grep -n "fence" help/runtime.md` finds the build push's paragraph
  `The push goes through the build's fence`.
