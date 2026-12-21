# TOOL-dWellOiledMachine-33 — acceptance ledger

**Serves:** journal TOOL-dWellOiledMachine-33
**Caused-by:** TOOL-dWellOiledMachine-33

The builder ran no merge bar, no self-test suite and no gate leg in this pass, except the naming lexicon, which
printed `lexicon OK`. The criteria were observed on 2026-12-07 at the rev-10 re-dispatch's base `a5f7be39e`, over
the pass's working tree. The evidence is the unit's own fixture, `run_commit_keys_fixture` in `commit_keys.py`
called directly from the runtime kit's folder, whose seven plants each build a bare remote and its clones under
`%TEMP%` and held 7 of 7 in 86.4 s (PINNED 2026-12-07); `python act.py --fixture`, 18 cases, 0 failed; direct
probes of `derive_gov_trailers`, `derive_trailered_message`, `derive_session_rule` and `read_act_commits`; and
`leg_factory.py --check`.

Owed to the main loop at the close:
- the four `New arm:` lines' RED-first observations: the commit-key plants against a checker that reads no
  `Gov-*` key; `tools/push-main.test.sh`'s lander arm against the base lander that writes `Pass: none` alone;
  the hook plant with the hooks unset; and `act.py --fixture`'s salted row against a `write_act_record` that
  writes the raw session id
- the legs section 7 lists, and `commit-keys selftest`, which section 7 names under its leg line
- AC2, which only `tools/push-main.test.sh`, a suite, observes; this pass did not run it

**Evidences:** TOOL-dWellOiledMachine-33
- AC1: the `queue` plant committed a planted return through `commit_queue.py`'s `enqueue_commit` under
  `trace.identity: session`; `git log -1 --format=%B` read one trailer block `Pass: TOOL-tFix-33`,
  `Gov-Act: act-0a1b2c3d4e5f`, `Gov-Unit: TOOL-tFix-33`, `Gov-Item: item.fx.unit@TOOL-tFix-33#0a1b2c3d`,
  `Gov-Session: 6c1f0b8e-…`, then the attribution trailer; `--check` over it exited 0.
- AC2: NOT observed in this pass. `tools/push-main.test.sh`'s arm reads the prepared merge's trailer paragraph
  and the attended landing's reconcile merge and `mint:`, `steps:` and `regen:` commits through
  `git log --format=%(trailers)`; it is a suite, owed to the close. `bash -n tools/push-main.sh` parsed.
- AC3: the `hooks` plant ran `git commit -m x` in the owner's session with `.githooks/prepare-commit-msg`
  wired: the commit carries `Gov-Session: <sid>` and no `Gov-Act:`; a message already holding a
  `Gov-Session:` was left byte for byte.
- AC4: the `unmarked` plant's act commit under the act committer with no `Gov-Act:` made
  `python commit_keys.py --check` exit 1 naming its sha and `unmarked`; the `queue` plant's commit exited 0.
  `grep -n -A16 'commit keys name their act'` and the same for `commit-keys selftest` over the runtime
  kit's `kit.toml` each printed `enforces = ["principle.p35"]`; `leg_factory.py --check` printed
  `fresh · 243 legs` and exited 0. A committer-only act commit read act-made through `read_act_commits`
  after its `strip("\r\n")` fix, by a direct probe in a scratch repository.
- AC5: the `hooks` plant with `preset = "strict"` in the policy file: `.githooks/commit-msg` refused the
  unmarked act commit, exit 1, `git rev-parse HEAD` unmoved; under the default preset the same commit was made
  and the push leg exited 1 naming it `unmarked`.
- AC6: the `session` plant: `gov-session-under-act-only` under `act-only`, `no-gov-session` under `session`,
  `raw-or-foreign-digest` under `salted` for a raw id and for a digest the binding lacks, each exit 1; a fifth
  commit whose digest equals the binding's `digest:` exited 0.
- AC7: the `digest` plant: `python commit_keys.py digest <sid>` twice under the stub store printed the same 64
  lowercase hex, the HMAC of the salt; the salt appeared in no file under the fixture's tree; with no store
  reachable it exited 2 printing `salted needs a node salt`. The node home was not grepped.
- AC8: the `off` plant: under `commits.edge-check` `off`, `--check` and `--message` each printed
  `commit keys — off (commits.edge-check: off)` and exited 0.
- AC9: the `unregistered` plant: a copy of `edges.toml` with no `Gov-Item` row made `--check` exit 2 naming
  `'Gov-Item' is not registered`.
- AC10: `grep -n "Gov-Session"` over the runtime kit's page `help/runtime.md` found the section naming
  `Gov-Act`, `Gov-Unit`, `Gov-Item` and `Gov-Session`, `act-only`, `session` and `salted`, `push-leg`,
  `commit-msg` and `off`, and the salt's home `gov-node-salt`, `service gov key node-salt` and `GOV_NODE_SALT`.
- AC11: `python act.py --fixture`'s row `trace.identity salted (33 AC11: Session the digest)` held:
  `write_act_record` wrote `Session` as the stub store's digest of the session id and `Transcript` `withheld`.
