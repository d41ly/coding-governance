# Slow suites and the owner's opt-in

**What it is.** A slow self-test suite runs for minutes. An agent may start one only when the owner
has typed a line in chat that allows it. Without that line the suite refuses to start, prints what
it covers and the line to type, and the agent moves on. The refusal sits inside each suite, so it
holds however the suite was launched: directly, through `bash -c`, or from a wrapper script.

There are two parts, both in the hooks kit:

- the `UserPromptSubmit` branch of `scratch-guard.js`, which reads the prompt the owner typed and
  records a grant;
- `check_suite_grant`, the shell block in `tools/lib/suite-grant.sh` that a slow suite runs first.
  Each suite carries a byte-identical copy of it.

## The phrase

Type it in chat, on a line of its own:

```text
slow suites: scratch-guard.test.sh, govkit.test.sh
slow suites: all
```

A name is a suite's file name, with no directory. The words `slow suites:` match in any case. Two
phrase lines in one prompt grant the names on both. A line that does not begin with the phrase grants
nothing, so a quoted line (`> slow suites: all`) or the phrase inside backticks grants nothing. A
name holding a `/` or starting with `.` breaks the line, and that line grants nothing.

The hook is wired by `scratch-guard-prompt.fragment.json`. <!-- usage: hook:scratch-guard-prompt 75cbfa14 -->
It never blocks a prompt and prints nothing.

## What a grant covers, and for how long

The hook appends one line to `<git common dir>/suite-grants/<session id>.tsv`:

```text
<epoch seconds> TAB <session id> TAB <names, or the word all>
```

A grant covers runs of the named suites, or every suite for `all`, that start in the same session
within 12 hours of the prompt. The lifetime is `_csg_life` in `check_suite_grant`, in seconds. A
session's subagents carry the session's id and share the git common dir, so a grant covers them
and every worktree of the repository. A later phrase adds a grant and never revokes an earlier one.

Only a hook writes a grant: this one, or the unattended kit's `gate-guard.js` for a touched kit's
suite at `VERIFYING` (below). `scratch-guard.js` refuses an agent's write to a `suite-grants/` path.
Reading a grant file is allowed, for example with `cat .git/suite-grants/*.tsv` in the main
checkout.

## A touched kit's suite at VERIFYING

An unattended run owes the suite of every kit its build touched, and runs them at its close. So
you need not type the phrase for those: once the run on the current branch is at `VERIFYING` or
`LANDING`, the unattended kit's `gate-guard.js` hook writes the grant itself, for one suite at a
time, when an agent starts it. It grants a suite only when all of these hold:

- the command runs one suite file, a `.test.sh` or `selftest.py` file, or a script the gate
  manifest declares, inside the repository;
- the file carries `check_suite_grant`;
- the file is tracked at `HEAD`, and no tracked file outside its kit has the same file name;
- a directory above the file, inside the repository, holds a `kit.toml`, and the run's diff from
  the base the driver's grant authority holds touched that directory;
- the driver's grant authority for the run agrees with its run-state record (below);
- the session id has the block's shape.

**The grant authority.** The run-state record, `RUN.md`, is a file any session can edit, so the hook
does not take the run's phase from it alone. Each time the unattended driver moves a run's phase
with `--phase`, `--close`, or a take-over that releases a hold, it writes
`<git common dir>/suite-grants/runs/<slug>` with three lines: `run-branch:`, `phase:` and `base:`.
The hook grants only when those three equal the record's own, the branch is the one checked out in
the worktree, and the phase is `VERIFYING` or `LANDING`. The diff it reads starts at that file's
`base:`. Agents cannot write under `suite-grants/`, so a record written by hand grants nothing. A
run preflighted before this file existed has none until its next `--phase` move. If the driver
cannot write it, the driver prints an `unattended: grant authority` line and goes on. A suite the run
owes then runs only on your own line, and without it the suite is named OWED at the close. A held leg
a red fix names, with no granted run since the fix, lands OWED and is recorded as the run's own pick:
[the red-fix lane](red-fix-lane.md) says how.

The grant is the same line the phrase writes, naming that one suite, and the hook prints a line
such as `gate-guard: granted ka.test.sh to session <id> — kit tools/ka touched since 0ce348c9 at
VERIFYING`. Every other suite still needs your line: a runner that starts many kits' suites, a suite
with no `kit.toml` above it, a suite whose kit the run did not touch, an untracked file, and a suite
whose file name another kit's tracked file shares, such as `selftest.py`. The grant names a file
name only, so granting a shared name would let the other kit's suite run too. Before `VERIFYING`
the hook refuses every suite, and grants nothing.

It does not check that the session it grants is the one that will run the suite, that the kit's
diff came from the run rather than a merge, or that the session holds the run's lease. It does not
see a suite launched through a path built at run time. A session that runs the driver itself can
still move its own run to `VERIFYING` with `--phase`.

## Your own terminal

The block lets a suite run whenever `CLAUDECODE` is unset. Claude Code sets it in every agent
shell and your own terminal does not, so a suite you start yourself runs with no grant. If agents
start reaching suite bodies with no grant, check that `CLAUDECODE` is still set in their shell.

## Reading a refusal

A refused suite prints two lines on stdout and exits 77:

```text
skipped — scratch-guard.test.sh · owner opt-in absent
  scratch-guard.test.sh covers <what it covers>. To let an agent run it in this session, the owner types this line in chat: slow suites: scratch-guard.test.sh
```

Exit 77 means the suite did not run. No runner reads it as a pass. To run the suite, type the last
part of the second line in chat and ask again. A refusal also follows when the session id is
missing, `$EPOCHSECONDS` is empty (bash before 5.0), or the suite is not inside a git repository.

## Which suites carry the block

Every slow self-test carries it: a suite the merge bar holds whose `ceiling` is above 300 seconds,
or a declared self-test that is no bar leg and whose budget is above 300 seconds. The 300 is
`DIRECT_CHECK_BOUND` in `tools/check-spec-tokens.py`. Nobody types the list. The bar leg
`slow suites carry the opt-in block` derives it from the self-test runner's `--list` and reds a
slow suite with no block, a suite that carries the block but is not slow, and a runner with no
block.

A Python suite carries the same block in Python: `check_suite_grant` in `tools/lib/suite_grant.py`,
called as `check_suite_grant(os.path.basename(sys.argv[0]), "...")`. Its two lines are the same
bytes and it exits 77 too. A tool whose suite is one mode of several, such as `--selftest`, calls it
only in that mode, so its other modes run as before.

## Reading a runner's skipped line

Under an agent, each runner asks the block of every suite it would start before it starts any, and
a refused suite is skipped, never green and never red. Each runner prints the block's two lines for
it, then:

- The self-test runner (`run-selftests.sh`) drops the refused rows, runs the rest, and ends its
  summary with `· <k> skipped for want of the owner's opt-in`. It exits 77 when a row was skipped
  and none was red. Under `--attribute` the last token is `verdict skipped`, never `verdict clean`.
- The merge-bar runner (`run-gates.sh`), asked for the held tier with `GATE_SELFTESTS`, prints a
  refused leg, or a leg that exited 77, as
  `GATE skip  <leg>  (skipped — owner opt-in absent: <script>)` with the phrase line under it. It
  writes no full-green stamp, records the run as REFUSED and exits 77, so the push hook and the
  driver never record a partial held tier as a whole one.
- The unattended kit's runner prints `skipped <check> ... (owner opt-in absent)` and ends
  `unattended gates SKIPPED — ...` with exit 77.
- The held-tier WSL runner (`run-held-wsl.sh`) asks before any mirror, clone or half, and on a
  refusal prints `run-held-wsl: <k> held leg(s) lack the owner's opt-in, so neither half runs` and
  exits 77.

Exit 77 from any of them means some suite did not run. Type the phrase for it and run again.

## Suites inside suites

A suite the owner granted runs `unset CLAUDECODE` right after the block admits it, and so does each
runner once its check is done. Everything it starts then runs as it would from your own terminal,
so a granted suite that runs other suites, in its own tree or in a fixture repository, needs no
grant for them. The owner's line for a suite covers what that suite runs.

## What it does not stop

The block and the write refusal stop an agent forgetting the rule. They do not stop an agent
working around it. These get past them: a launch with `CLAUDECODE` cleared, a grant written by
an interpreter or a heredoc, a program that starts a session whose prompt holds the phrase line, a
suite that does not carry the block, and a suite sourced with `.` rather than run.
