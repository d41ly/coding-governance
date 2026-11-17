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

Only the hook writes a grant. `scratch-guard.js` refuses an agent's write to a `suite-grants/` path.
Reading a grant file is allowed, for example with `cat .git/suite-grants/*.tsv` in the main
checkout.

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

## What it does not stop

The block and the write refusal stop an agent forgetting the rule. They do not stop an agent
working around it. These get past them: a launch with `CLAUDECODE` cleared, a grant written by
an interpreter or a heredoc, a program that starts a session whose prompt holds the phrase line, a
suite that does not carry the block, and a suite sourced with `.` rather than run.
