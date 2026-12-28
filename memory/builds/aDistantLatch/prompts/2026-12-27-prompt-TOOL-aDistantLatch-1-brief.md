# Brief — aDistantLatch: the role gate judges a script by the checkout that holds it

**Serves:** research TOOL-aDistantLatch-1
**Caused-by:** TOOL-aDistantLatch-1

## The prompt

> If it is a gap, make the arm resolve the manifest and the role index for a clone of the same repository too, with a case in
> the hook's own test seen red first.

> Close it

— the first from the session that started this one, the second from the owner, both 2026-12-27, the second in answer to
"Should the role gate also catch a leg run by absolute path into another checkout?"

## The brief

### Goal

Make `checkRoleGate` grade each launched script against the role index and the gate manifest of the checkout that holds the
script, so a leg run by absolute path into another checkout is refused as it is in its own.

### Items

1. **TOOL-aDistantLatch-1** — in `tools/hooks/scratch-guard.js`, row G1 of `checkRoleGate` reads the index and the manifest at
   the toplevel above the candidate's own script, resolved against the payload working directory, where that toplevel is not the
   root `resolveRoleRoot` gave. The header, the evaluation-order comment and `tools/hooks/README.md` say so.

What a probe of the hook showed for `gov-builder`, with the repository's own index and a clone of it (PINNED 2026-12-27):

- `python3 <clone>/tools/govkit/docs_leg.py` and `bash <clone>/tools/check-install-prefix.sh`, working directory the worktree:
  admitted. The same two by absolute path into the worktree, working directory the clone: admitted.
- The same two by relative path, in either checkout, and after `cd <clone> &&`: refused by row G1.
- A `*.test.sh` suite by absolute path into either: refused by row G3.

### Acceptance

- A leg the allowlist does not name, run by absolute path into a second checkout carrying an index and a manifest, is refused
  naming row G1, the leg and that checkout's index. The case is RED before the change.
- An allowlisted leg by the same route is admitted with nothing on stderr.
- A script in a second checkout that carries no role index gets the verdict it gets today.
- A relative path, and an absolute path into the payload working directory's own checkout, get the verdict they get today.

### Gates

The pass legs after the commit, run by the main loop. No suite runs without the owner's typed opt-in: the new cases are
observed RED and GREEN by a direct call of the hook.

### Non-goals

- A leg run with an argument its manifest row does not carry stays admitted: the exact match is the resolved fork F2 of
  TOOL-aOrientedCast-11.
- No change to rows G2 and G3 beyond what the shared root lookup carries, to the polling rows, to the order of
  `resolveRoleRoot`'s starts, or to any other arm.

### Limitations

- The arm fails closed for a role agent and never refuses the main loop.
- No command refused today by rows G2 or G3 becomes admitted because its script lies in another checkout.

### Reuse

`resolveToplevel`, `loadRoleIndex`, `readGateLegs`, `checkGateLeg` and the third start of `resolveRoleRoot`
(TOOL-dBoundRoles-8), all in `tools/hooks/scratch-guard.js`; the test rows extend `run_role_bash` in
`tools/hooks/scratch-guard.test.sh`. Recall terms: checkRoleGate resolveRoleRoot role index absolute path checkout clone G1 leg
allowlist gate-legs scratch-guard toplevel.

## Drawn from the session

> The clone was not the gap: the builder's command was admitted by its extra argument, in the worktree and in the clone alike.
— agent, 2026-12-27

## Owner confirmation

Asked: Should the role gate also catch a leg run by absolute path into another checkout?
Answer: Close it
