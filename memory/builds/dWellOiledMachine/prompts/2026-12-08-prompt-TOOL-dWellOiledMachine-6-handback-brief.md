**Serves:** journal TOOL-dWellOiledMachine-6
**Caused-by:** TOOL-dWellOiledMachine-6

# Brief: dWellOiledMachine's build run amends spec 6 after its builder's hand-back

## The prompt

> /unattended dWellOiledMachine

— the owner, 2026-12-04, starting the build run whose mandate is the build README at BASE `1f80ac236`.

## The brief

### Goal

Unit 6's builder handed rev-8 back before any write (run wf_66329044-1b4). The spec asks for an argv flag that the
CLOSED unit TOOL-dWellOiledMachine-1 forbids and its gate checks, and four smaller citations no longer match HEAD.
Amend spec 6 so it can be built at HEAD without reddening a leg its own section 7 lists.

### Items

1. S4, AC3, section 5's security line and Files touched ask that `tools/runtime/launch.py#launch_act` add
   `--permission-mode auto` to the act argv. Unit 1's spec, CLOSED, says in its S2 that the argv never carries
   `--dangerously-skip-permissions`, `--allow-dangerously-skip-permissions` or `--permission-mode`, and its
   acceptance criterion tests it. `tools/runtime/selftest.py#check_shape` enforces it through its `BAD` tuple, and the
   `runtime selftest` leg is in spec 6's section 7. The main loop decided this fork by BUILD-METHOD's fork rule (M3),
   under the charter's security practice: drop `--permission-mode auto` everywhere spec 6 names it. AC3 asserts
   instead that the stub's argv carries unit 1's one `--settings` grant and neither a skip flag nor
   `--permission-mode`. Record the decision as a new section 8 fork naming unit 1's S2 as the reason. Do not open a
   unit that reverses unit 1.
2. S4, S5 and S11 say `launch_act(item, work_order, harness, env)` mints the act and its pending record with the
   epoch. At HEAD `tools/runtime/launch.py#launch_act` returns (argv, env, backend) and mints nothing, and the minting
   wrapper is `tools/runtime/act.py#build_act_launch`, which returns (argv, env, backend, act). Re-point the spec at
   `build_act_launch`, and take `launch.py` out of Files touched if no item still writes it.
3. When the shipped harness table reads `preset-session-id` `yes`, `build_act_launch` appends
   `--session-id <new uuid4>`. S5's resume form adds `--resume <id>`, and S11's tick resume does the same. State how
   the two flags combine on one argv, decided by the fork rule and recorded in section 8.
4. S9 says the stall line names a session limit with a reset time. At HEAD the stall line is
   `<utc> <session> <error class> <payload JSON>` (`tools/unattended/stall-recorder.js`), so the reset sits inside the
   payload. Name the function that parses it and the file that holds it, and add that file to Files touched if it is
   new.
5. Line citations have moved in `tools/unattended/resume-tick.sh`, its test and `tools/unattended/unattended.sh`
   (the launch, `scan_worktrees`, `run_detached`, `run_kill_tree`, the `read_bound_key` read, the two flag
   assertions, `write_proc_record`, `resolve_procs_path`, `write_claim_beat`, and the `--dispatch` SHARED_RECORDS
   refusal). Re-cite each by `path#symbol` or a section heading, never a bare line number.
6. Keep everything rev-8 settled. Add a file to Files touched, and its leg to section 7, only where an item above
   needs it.
7. Bump the revision once, leave the status word as it stands, and add one revision-log line naming the sections
   moved and this brief by its file stem.
8. Cite a guide's section by its alias tag. Pin every figure with (PINNED 2026-12-08) or DERIVED.
9. Run `python tools/check-spec-tokens.py --spec <path>` and
   `bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`, and leave both printing no finding.

### Acceptance

Spec 6 reads one revision higher, and:
- No line asks for `--permission-mode`; AC3 asserts its absence beside unit 1's `--settings` grant, and a section 8
  fork records why.
- S4, S5 and S11 name `act.py#build_act_launch` as the minting seam.
- A section 8 fork states how `--session-id` and `--resume` combine.
- S9 names the reset-time parser and its file.
- No bare line number is cited, and both commands under Gates print no finding.

### Gates

`python tools/check-spec-tokens.py --spec <path>` and
`bash tools/memory-tree/check-memory-hygiene.sh --only 12 --spec <path>`. No merge bar or suite: the bar runs once,
at the close.

### Non-goals

No code. No spec but 6. No edit to unit 1's spec, which is CLOSED and frozen. No change to the supervisor's design
beyond the items named here.
