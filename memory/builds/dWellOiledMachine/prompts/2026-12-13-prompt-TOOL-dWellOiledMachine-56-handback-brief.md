**Serves:** journal TOOL-dWellOiledMachine-56
**Caused-by:** TOOL-dWellOiledMachine-56

# Brief: dWellOiledMachine's build run amends spec 56 after its builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 56's builder handed rev-5 back before any write (run wf_c649ae64-68a, base `35c6a4fdd`). Unit 37 landed the
launch preflight under it (`tools/runtime/preflight.py`, and `launch_act` gaining its workspace and hook admission),
and spec 56 leaves out callers, legs and a hand-over that the change needs. Amend spec 56 so it can be built at HEAD
without reddening a leg its own section 7 lists.

### Items

1. Section 7 and its guards. Files touched names `tools/runtime/launch.py` and `tools/runtime/harness.py`, which trip
   the guards of the legs `runtime points registry` and `runtime session-binding fixtures`. The full spec-token
   checker refuses every dispatch while either is missing from the leg line. Add both legs.
2. Files touched and the fixtures. Add `tools/runtime/act.py`: its `--fixture` plants harness tables under
   `GOV_HARNESS_TABLES` that carry no `bare-default` row, so once S6 lands every `build_act_launch` there refuses on an
   unmeasured row. Add `tools/runtime/selftest.py`: its `test_launch` copies only `launch.py`, `preflight.py` and
   `baseline.settings.json` into a scratch kit, so S4's roles resolver and S6's `harness.py#read_capability` find no
   roles kit, no `harness.py` and no tables, and `runtime selftest` reds. State in S4 or S6, or in section 6, that
   both fixtures carry the new rows and kits.
3. S4 and the hand-over to `run_with_credentials`. `tools/runtime/launch.py#launch_act` starts nothing: it returns
   `(argv, env, backend)`. `tools/runtime/preflight.py#run_with_credentials` needs a `start` callable. Say how the
   role's credential classes and references reach it, for example an optional `start` argument to `launch_act`, or
   the caller calling `run_with_credentials` itself with the classes `launch_act` resolved. Say too how `launch_act`'s
   existing `harness` argument relates to the role's resolved first harness: every one of its callers passes
   `claude-code` today. Where the spec does not already decide these, record each as a section 8 fork with its options,
   resolved by BUILD-METHOD's fork rule; its resolution mark reads `RESOLVED (agent, 2026-12-13, delegated): (<x>).`
   exactly, since the dispatch grader reads no other spelling.
4. S3 and the renamed reference. Today `run_with_credentials` reads `refs.get(cls, cls)`, so the shared reference is
   the secret named `setup-token`, which `help/runtime.md` documents and `preflight.py --live` reads by class name.
   S3 renames it `act_setup_token`. Section 5's "migration — none" lists `preflight.py --live` moving with it, and
   `tools/runtime/preflight.py` joins Files touched.
5. S5's live arm. S5 says the credential-read row is "written by this unit's live arm", but S7, section 6 and Files
   touched name no live arm. Name its verb and its file. The builder measured the rows on claude 2.1.332 (PINNED
   2026-12-13), with an empty planted home and fake credential values: with no variable the harness reads its own
   store (`oauth-shared` = harness-store); a fake `CLAUDE_CODE_OAUTH_TOKEN` is read (`setup-token` =
   `env:CLAUDE_CODE_OAUTH_TOKEN`); a fake `ANTHROPIC_API_KEY` is read (`api-key` = `env:ANTHROPIC_API_KEY`); and a plain
   `-p` is not bare, since the same token under `--bare` reads "Not logged in" (`bare-default` = `no`). The spec may
   cite these as the live arm's expected first values.
6. Smaller folds. Re-cite the catalogue rows by table name (`roles.*` and `runtime.act-*` in
   `tools/policy/catalogue.toml`), never by line number. The CLI on PATH is claude 2.1.332, not 2.1.292.
7. Keep everything rev-5 settled. Add a file to Files touched, and its leg to section 7, only where an item above
   needs it.
8. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
9. Cite a guide's section by its alias tag. Pin every figure with (PINNED 2026-12-13) or DERIVED.
10. Run `python tools/check-spec-tokens.py --spec <path>` and
    `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 56 reads one revision higher, and:
- Section 7's leg line names `runtime points registry` and `runtime session-binding fixtures`.
- Files touched lists `act.py`, `selftest.py` and `preflight.py`, and the spec says what their fixtures carry.
- S4 says how the credential classes reach `run_with_credentials`, and how the `harness` argument relates to the
  role's resolved harness, each decided or recorded as a resolved fork.
- S5's live arm names its verb and file.
- No bare line number is cited, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 56. No edit to a CLOSED spec, unit 37's included. No change to S1 to S7's intent beyond the items
named here.
