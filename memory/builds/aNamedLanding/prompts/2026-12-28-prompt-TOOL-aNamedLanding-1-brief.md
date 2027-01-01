# Brief — aNamedLanding: a declared landing branch

**Serves:** research TOOL-aNamedLanding-1 TOOL-aNamedLanding-2 TOOL-aNamedLanding-3
**Caused-by:** TOOL-aNamedLanding-1

## The prompt

> do not switch sdr-governance to default branch and stop offering that. We will build in parallel to main and land on
> sdr-governance

— the owner, 2026-12-27, and on the file this build reads: "yes, add the landing-branch file to main when it's ready", 2026-12-28

## The brief

### Goal

One small file on the remote's default branch names the branch builds land on, and every reader of the default branch follows it.

### Items

1. **TOOL-aNamedLanding-1** — the shared ladder and every other offline reader follow the declaration, and a gate stops a new direct
   read. Files: `tools/lib/resolve-remote.sh`, `tools/lib/resolve_remote.py` and each copy of their blocks, `tools/lib/gov-ref.sh`
   and its copies, `tools/lib/resolve-python.test.sh`, `.githooks/pre-push`, `.githooks/straggler-guard.sh`,
   `tools/check-wiring.sh`, `tools/runlog/model.py`, `tools/runtime/points.toml`, the offline sites of
   `tools/unattended/unattended.sh`, `tools/check-remote-literals.sh`, the help pages.
2. **TOOL-aNamedLanding-2** — the unattended kit's live reads follow it. Files: `tools/unattended/unattended.sh`,
   `lib-unattended.sh`, `check-unattended.sh`, the protocol template and its render.
3. **TOOL-aNamedLanding-3** — the pre-push hook refuses a push that changes the declaration. Files: `.githooks/pre-push` and its
   test.

**The declaration, for all three**

- The file is `.governance/landing-branch`, on the remote's default branch D. It holds one line, the short name of a branch.
- A trailing CR, and trailing newlines or none, are accepted, because a person writes it in a web editor. Anything else is a
  refusal naming the file and the ref: a second line, an empty file, or a name `git check-ref-format` refuses as a branch.
- No file means today's behaviour, byte for byte in what each tool prints.
- One hop: D's file is read and the named branch X is used. X's own copy of the file is not followed further. Where D is already X,
  because the clone's pointer names X and X carries the file merged from D, the hop answers X again.
- A name the remote does not hold is a refusal and never a fall back to D. Offline that is a missing tracking ref, and its remedy
  is a fetch.
- WHY ON D. A run can create any branch with one push, so a branch that names itself would let a run choose its own anchor. The
  limit, to state in the protocol and the help page: where D is not protected on the remote, a run holding the push credential can
  change the file there too, and only the local hook refuses it. That is the limit the anchor has today.

**Unit 1, what was found**

- The ladder has two canonical blocks and 25 files (PINNED, 2026-12-28) that carry a copy, held byte-identical by `resolve-python.test.sh`, whose truth
  table has 12 rows (PINNED, 2026-12-28). `RR_OBSERVED` and `observed` mean the branch the clone observes builds landing on, so the hop belongs there,
  and `RR_BRANCH` keeps `GOV_DEFAULT_BRANCH` first.
- The parse is one function of its own inside each block, given a revision, since units 2 and 3 read a commit and not a ref.
- `git show <rev>:.governance/...` can be mangled by a POSIX-emulation shell: `check-wiring.sh#write_trusted_hooks` says so and uses
  `ls-tree` and `cat-file`. The same holds here.
- Direct readers beside the ladder: `pre-push` where it sets `obs`; `straggler-guard.sh`, which reads a conf at `<remote>/HEAD`;
  `check-wiring.sh`, `resolve_default_ref` for the trusted hooks copy and the skill arm's `tip`; `gov-ref.sh`, whose message says
  the pointer is unset, with 4 copies; `model.py#read_refs`; the lander adapter's `probe` in `points.toml`, which also spells the
  remote by name; and in the driver `print_overlaps`, `check_cross_run_overlap`'s skip and the lease acquire that sets `ASHA`.
- A message that tells a person to run `git remote set-head` stays right where the pointer is unset.
- `check-remote-literals.sh` already bans a remote's name by shape. A read of `<remote>/HEAD` or an `ls-remote --symref` outside a
  ladder block is one more shape, with the files that may hold one named in the gate.
- Out of scope: `govkit.py#resolve_measurer_currency`, which asks about gov's own clone.

**Unit 2, what was found**

- Four live reads ask for the remote's HEAD: `observe_anchor`, `read_advertised_tip`, `lib-unattended.sh#read_advertised_head` and
  the observation in `check-unattended.sh`. Each parses the symref and the sha.
- The design: each reads HEAD as today, and where the advertised commit is in this clone, reads the declaration AT THAT SHA and
  never at a local ref. Declared, it asks once more, bounded the same way, for `refs/heads/<X>`, and that ref and sha are the answer.
  A tip this clone lacks is refused as today, since its file cannot be read.
- `GOV_DEFAULT_BRANCH` stays a cross-check that can only refuse, against the declared branch.
- The recorded anchor ref, `GATE_PUSH_BASE` and the landed observation then name X without a change of their own. Say in the spec
  where each was checked.
- With no declaration there is no second call.

**Unit 3, what was found**

- With X declared, the hook classifies a push to D as a push to any other branch, so no bar and no lander lock stands before it.
- The design: where a pushed ref is the remote's own default branch and the pushed commit's declaration differs from the one at the
  remote's tip git hands the hook, a file added, changed or removed, the push is refused, naming the file and saying that a person
  changes it on the remote. A push to D that leaves the file alone is not this guard's business.
- It says out loud what it is: a local hook, which `--no-verify` skips.

### Acceptance

- Unit 1: the truth table gains rows for a declared branch, a pointer on D and on X, a bad file and a missing tracking ref, each run
  by both canonicals. With the pointer put back to D, `policy.py`, `push-main.sh`, the pre-push classification and the trusted
  hooks copy name X. With no file every printed line is the base's.
- Unit 2: over a scratch adopter whose bare remote defaults to `main` and declares X, a run goes from `--preflight` through `--close`
  and `--land` to `--landed` on X, and `main` does not move. Without the file the same preflight refuses, as at the base. A run that
  pushes its own branch holding a file that names it is anchored on X all the same.
- Unit 3: a push to `main` that adds, changes or removes the file is refused, and one that leaves it alone passes.
- Each case is RED over 47e25dabd9.

### Non-goals

- No change to which branch the remote calls its default, and no remedy or message that proposes changing it.
- No key in `.unattended.conf`, `deploy.toml` or the policy file, all of which a run can write.
- No second hop, no list of branches, no per-build landing branch.
- No file in this repository: gov lands on its own default branch.

### Gates

`remote ladder` parity in the resolve-python suite, `remote literals`, the lexicon, govkit selfcheck, the unattended kit gate. The held
suites run only on the owner's typed opt-in, so each new arm is observed RED and GREEN by a direct run of the arm.
