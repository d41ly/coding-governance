#!/usr/bin/env node
/**
 * scratch-guard — a PreToolUse guard that keeps agent scratch out of the home directory.
 *
 * WHY THIS IS A HOOK AND NOT A RULE. The defect it exists for was eighteen files in the operator's
 * home, written by tool calls shaped like `bash <prefix>/run-gates/run-gates.sh > ~/.merge-bar.log`.
 * No script was involved, so no script could have caught it, and the charter rule against it was
 * loaded in every session that broke it. The tool call is the only surface that sees the act.
 *
 * WHAT IT DENIES. A command whose text names a write target under the operator's home directory
 * that is not under one of the sanctioned scratch roots (`home`); one that creates a NEW top-level
 * entry at a drive root (`drive-root`); one rooted in a temp variable that is EMPTY in this session,
 * so the bytes land at the filesystem root (`empty-var`); one under `/tmp` (`tmp`, an owner ruling —
 * the habit is what is being ended, even on a Git-Bash host where `/tmp` is a mount onto TEMP); and
 * one that creates a new top-level entry at the POSIX root, `/mir/x` (`posix-root`). The CLI's own
 * scratch base, `<os.tmpdir()>/claude`, stays allowed INSIDE the denied `/tmp` prefix, because that
 * is the one destination every agent is told to use and a rule that denies it is the class
 * memory/gotchas/allowlist-narrower-than-the-root-it-guards.md names.
 *
 * THE ALLOWLIST IS DERIVED, NEVER AUTHORED, and that is the whole subtlety of this file. On Windows
 * the scratch roots are INSIDE the home directory: TEMP is C:\Users\<user>\AppData\Local\Temp and
 * the session scratchpad is a subtree of it. A hardcoded `<home>/.claude` allowlist therefore denies
 * every legitimate temp write. Measured during the design pass over 23,966 real Bash tool calls, that
 * spelling produced 123 denials of which 73 were legitimate — including the `export TMPDIR=...`
 * workaround the kickoff manifest itself prescribes. So the roots come from TMPDIR/TEMP/TMP at run
 * time, plus `<home>/.claude`, and the guard self-corrects if any of them ever move.
 *
 * TWO VIEWS OF ONE COMMAND, which is how it avoids denying the prose that describes it. Operators are
 * located in a STRING-BLANKED view, so a `>` inside a quoted argument is invisible; the target is then
 * read from the ORIGINAL text at that offset, so a legitimately quoted redirect target still resolves.
 * Without the first half, `git commit -m "fixes the > ~/.merge-bar.log litter"` is denied. Without the
 * second, `> "$HOME/.x"` is missed. The review kit's script views draw the same distinction (script-views.js
 * `stripStrings`), for the same reason.
 *
 * ponytail: the predicate is TEXTUAL. It resolves no variable beyond `~`, `$HOME` and the three temp
 * spellings, follows no `cd`, and reads a heredoc body only where a `python -`, `python3 -` or `node`
 * with no script, or a `git apply`, reads it (TOOL-dBoundRoles-7) — `cd ~ && echo x > y` walks
 * straight past it. It catches the literal shapes that produced every one of the observed files,
 * which is the job. The upgrade path, if that stops being enough, is a real tokenizer rather than
 * more regexes.
 *
 * FAILS OPEN. Unparseable stdin, an unknown tool, or a missing command all exit 0. This is a hygiene
 * rule, not a containment boundary; a security control would have to fail the other way. The THIRD
 * check below, the write gate, is one exception: it fails closed. The role-gate arm and the
 * shell-write arm are the others, for a payload carrying an `agent_type` only, and the SEVENTH check,
 * the actions.free arm, is a fourth once it is armed.
 *
 * Protocol: deny = stderr text + exit 2. Allow = print nothing, exit 0. Matches the roles kit's spawn-guard.js, which
 * records the choice as version-robust and free of any JSON-schema dependency — with ONE departure,
 * stated next: the orientation check below writes a WITNESS line on some exit-0 paths.
 *
 * THE SECOND CHECK: ORIENTATION (TOOL-aReplayedCard-1). After the scratch verdict, a `git commit`
 * issued by the main loop is refused while this session's orientation card — written by the kickoff
 * kit's `manifest-check.sh --card --write` at session start into the session binding
 * `<git-common-dir>/gov/session-bindings/<sid>.md`, after its `<!-- card -->` line — still holds the writer's sentinel `READY — none yet`, or names a different tree than the one
 * the commit targets. The remedy is in the reason: `/session-kickoff`, from the target tree when the
 * trees differ. `checkOriented` is the predicate and its comment is the ONE evaluation order.
 *
 * WHAT ESCAPES IT, so nobody reads this as containment: a commit made by a script, a heredoc, a
 * non-git tool, a `$(git commit)` (the token must be followed by whitespace or the end); a deleted
 * card, a hand-written card, a card the writer refused to write, a `cd`/`-C` target that is not a
 * literal path or does not exist (the last `cd <dir>` before the git token IS read, F3), and a
 * session that started before the wiring and never restarted — an ABSENT card and a card the replay
 * wrote fresh (`--card --replay` in its header) both ALLOW, because a session the writer never ran
 * for cannot run the remedy. The guard stops forgetting, not evasion. A READY line's PRESENCE is
 * asserted, never its correctness. `--git-dir` or `--work-tree` pointing outside the resolved tree
 * is compared as the resolved tree. The drive fold lowercases, so on a case-SENSITIVE filesystem the
 * walk finds no `.git` and allows with the witness line — every registered node is Windows.
 *
 * THE WITNESS LINES depart from "Allow = print nothing" above: an absent card, a replay-written
 * card, an unwalkable target and the README exemption each write one line to stderr and exit 0.
 * The harness discards stderr on exit 0, so those lines reach the debug log and the self-test and
 * NOBODY ELSE; a present `--write` card that passes prints nothing. Nothing here claims more.
 *
 * THE THIRD CHECK: THE WRITE GATE (TOOL-aRoutedQuill-2). An Edit, Write, MultiEdit or NotebookEdit
 * whose target lies under the repository's declared product paths — `ROUTED_PATHS` in the target
 * toplevel's `.memory-tree.conf` — is refused unless this session's orientation card carries a
 * `## route` naming a unit whose spec is BUILDABLE: Tier-2 at INPROGRESS, Tier-1 at INPROGRESS, or
 * Tier-1 at SPECCED once `SPEC_TIER1_CUTOFF` graded it, or a unit that route's build's run-state
 * file records as dispatched and whose spec is buildable. `checkRouted` is the predicate and its
 * comment is the ONE evaluation order. It binds a subagent exactly as the main loop: a subagent's
 * payload carries the parent's `session_id` (measured, the aRoutedQuill probe record), so it reads
 * the parent's card. A conf that declares MEMORY_ROOT or ROUTED_PATHS blank, or an entry that is
 * absolute, climbs through `..` or covers MEMORY_ROOT, is UNARMED: every write in that repository
 * refuses except one to the conf. A target in no repository, or in one that is not the session's,
 * is not gated; neither is a repository with no conf (one witness line).
 *
 * WHAT ESCAPES THE WRITE GATE — it stops forgetting, not evasion: the main loop's Bash or PowerShell
 * write (`sed -i`, an interpreter, a redirect) is never seen, and the push-time leg owns that
 * guarantee; a role agent's is held by the shell-write arm below to the same verdict, for the shapes
 * scanWriteTargets reads (a redirect, `tee`, `touch`, `mkdir`, the PowerShell write cmdlets, the
 * last operand of `cp`, `mv`, `install` and `rsync` or the first three's target directory, `sed -i`,
 * `perl -i`, an interpreter's literal write call and `git apply`), and a role agent's other shell writes still escape; a
 * hook-less or `--bare` run fires no hook; a narrowed ROUTED_PATHS is a conf diff, not a refusal; a
 * hand-written card with a `## route` is read like the writer's; and a spec status flipped to
 * INPROGRESS without the owner's approval admits, because the gate reads a status the agent writes.
 *
 * THE ROLE ARM (TOOL-aOrientedCast-6). The same gate reads WHO writes, from the payload's
 * `agent_type`, against the role index `.claude/roles.json` at the target toplevel (`loadRoleIndex`,
 * exported so the roles kit's spawn-guard.js reads the index through this one reader). A write under
 * `<MEMORY_ROOT>/builds/<build>/spec/` is admitted only from a role declaring `writes = spec`; a
 * product write admitted by the route arm above is then admitted only from a role declaring
 * `writes = product`. The main loop, which carries no `agent_type`, and an untyped harness agent
 * (`workflow-subagent`) are refused both — except a spec edit that moves only the status and date
 * cells of its `**Status:**` line, admitted from the main loop and from a `product` role on a spec
 * its card routes. An ABSENT index adds no arm in a tree that never adopted the roles kit, and
 * refuses both classes in a GOVERNED one, a tree whose `.claude/agents/` holds a rendered gov agent
 * file (`checkRoleGoverned`, TOOL-dBoundRoles-6 S3); a broken one refuses both classes; an index
 * naming no writer for a class refuses that class as UNARMED. The renders themselves, the index and
 * the agent file of every role it names, are refused to every writer at step 5a, naming
 * `render_agents.py --write` (TOOL-dBoundRoles-6 S1); an adopter's own agent file is not. What
 * escapes it, besides everything that escapes the gate: the main loop's shell write to the renders,
 * which the policy kit's commit guard holds, a tree whose index and every rendered agent file were both
 * deleted, and a session launched AS a role, whose payload carries that role's type. It grades four
 * write classes (TOOL-dBoundRoles-9): `spec` and `product` above, and, on a target in neither, step
 * 6b's two: a role declaring `writes = none` writes nothing in the repository, and one declaring
 * `writes = review` writes only under the review class's folder, which the index's `classes` map
 * spells from the roles kit's one table (`checkWriteClass`, `checkRoleClass`); with no map, that
 * role's write refuses naming the re-render. The main loop and an agent type the index does not
 * name are not read there; a role agent's write there meets the absent and broken verdicts above.
 * `records` alone is declared in the index and read by nothing here.
 *
 * THE RED-FIX LANE (TOOL-aNimbleMend-8, bounded by TOOL-aNimbleMend-14). A product write the route
 * arm or the role arm is about to refuse is admitted, with one witness line, while the gate ledger
 * under the worktree's own git dir (`gate-ledger.tsv`, written by the bar runner and by a pass-leg
 * run) holds an OPEN red and the policy key `bar.inline-red-fixes` reads `on`, or no policy kit
 * resolves. A row is an open red when it has the nine-field form with status `fail` or `timeout`,
 * names a leg of the manifest the conf key `LEG_MANIFEST` names, and its head field is `HEAD` or an
 * ancestor of `HEAD` the landed revision does not reach: the runner carries old rows forward, so a
 * row is bounded by its own head. A blank `LEG_MANIFEST` reads as `gate-legs.json` beside the
 * run-gates kit this install holds, and closes the lane where none resolves. The writer is the main
 * loop or a role declaring `writes = product`; any other writer, a broken role index, an absent one
 * in a governed tree (TOOL-dBoundRoles-6 S3), the key
 * `off`, a refused key read and any other value each leave the refusal standing. `readOpenReds`
 * reads the ledger, `checkRedLane` is the decision, and the commit owes a `Red-fix: <leg>` trailer
 * beside `Pass: none`, which the commit grader reads. A spec write never reaches it. WHAT THE LANE
 * DOES NOT CHECK: whether the write fixes the red, since any product path is admitted while any row
 * is open; whether the tree the run graded was clean, since a run over a dirty tree stamps `HEAD`;
 * whether a later commit of the branch already fixed the red, since a row at an unlanded ancestor
 * stays open until a run measures its leg again or the branch lands; and a ledger edited by hand
 * or a manifest edited in the working tree, each read like the runner's.
 *
 * THE FOURTH CHECK: THE ROLE-GATE ARM (TOOL-aOrientedCast-11). Gates are the main session's, at the
 * merge or push threshold. On a Bash or PowerShell payload carrying an `agent_type`, AFTER the
 * scratch verdict and the orientation check, `checkRoleGate` refuses a simple command that runs a
 * gate the role's allowlist does not name: G1, the argv of a leg of the gate manifest the role
 * index names (`gates.manifest`), compared word for word from its script on; G2, the bar runner,
 * the self-test runner, the unattended gates runner or the pass-leg runner `pass-legs.sh`
 * (TOOL-aNimbleMend-6), by basename, in any form; G3, a `*.test.sh`
 * or `*selftest.py` script, or a script carrying `--selftest`, unless it carries `--render`,
 * `--list` or `--help`. The backstop for a suite launch G3 cannot see is `check_suite_grant`, the
 * refusal block in `suite-grant.sh` in gov's lib dir that a slow suite runs first. The allowlist is
 * the index's `gates` list for that type, rendered from the roles kit's policy; a type the index does not name, `workflow-subagent` among them, may run
 * nothing. `checkRoleGate` is the predicate and its comment is the ONE evaluation order. A
 * launcher's options and a prefix word's options are stepped past by `GATE_OPTION_RULES`
 * (TOOL-aOrientedCast-14): an option that takes an argument takes it, a shell's `-n`, a Python `-c`
 * or `-m`, a Node `-e` or `-p` and `command -v` end the command, and a shell's `-c` and `env -S`
 * scan their body once. A shell option cluster takes one word for each `o` or `O` it carries
 * (TOOL-aTrimmedWait-6), so `-eo pipefail` steps past `pipefail`. The same arm refuses a role
 * agent's polling wait, read by `checkPollWait` with the shell's reserved words stepped, `coproc` and
 * `function` with the name each takes among them (TOOL-dBoundRoles-87): P1 tail
 * follow, a `tail` carrying a follow option; P2 sleep in a loop, a `sleep` in a command holding a
 * `while` or `until` loop, or a PowerShell `for` or `foreach` one (TOOL-dBoundRoles-93); P3 sleep at or
 * over 5 s, a `sleep` of `POLL_SLEEP_FLOOR_S` or more, or of a duration that does not read. A shell
 * comment is read by no row, but for a PowerShell loop keyword in one. A gate row refusing the same command wins, and the background
 * command's exit notification is the wait. The index is read at the checkout root of the payload `cwd`, else of
 * `CLAUDE_PROJECT_DIR`, else of the directory of a candidate's launched script, resolved against the
 * payload `cwd` (TOOL-dBoundRoles-8 S1), so a gate run by absolute path from outside every checkout
 * reads the index of the checkout holding the script. None resolving, G2 and G3 still refuse with an
 * empty allowlist, saying no checkout root was found, and G1 and the polling rows are unarmed with one
 * witness line naming the three starts. A candidate no row refuses there, and that is no allowlisted leg
 * there, is graded by G1 once more, by the index and the manifest of the checkout holding its own script,
 * where that is another checkout (TOOL-aDistantLatch-1, `checkHeldLeg`): that index absent, the verdict
 * stands; broken, it refuses; its manifest not reading, it admits with one witness line. That checkout's
 * allowlist admits nothing G2 or G3 refuses. NOT CHECKED THERE: whether that checkout is of the same
 * repository; one whose index was deleted, its rendered agents left or not; a script reached through a
 * variable; a leg with an argument its row does not carry; and a Git Bash spelling, `/c/<path>`, of a leg
 * of the root's own checkout. THE FIELD MEASUREMENT (TOOL-dBoundRoles-8, gap-orient-09):
 * the typed gate runs a field count found admitted were commands naming a gate script as an
 * argument, a `sed` read, a `grep` alternation inside quotes, a path assigned to a variable, which
 * this arm correctly admits; a census of role gate runs replays the recorded commands through the
 * exported `checkRoleGate` and `scanCommandHeads`, never a regex of its own. An absent
 * index adds no row of its own checkout, except in a governed tree, where it refuses a candidate naming the re-render
 * (TOOL-dBoundRoles-6 S3); a broken one refuses a candidate; a manifest that does not read leaves G1
 * unarmed with one witness line while G2 and G3 bind; a throw refuses a role agent. THE CEILING:
 * the match is textual, so a gate reached through an interpreter, an alias, a function, an
 * assembled path, a `$(…)` inside quotes, a scoped variant of a leg with an extra argument, or an
 * option missing from the table that takes an argument passes it. The polling rows do not see a
 * poll through a script, an interpreter, a function or an alias, a short `sleep` in a Bash `for` loop, a
 * `sleep` under a shorter `timeout`, a file named like a follow option without `--`, or PowerShell's
 * own wait cmdlets, and they refuse a backgrounded poll too, and a short `sleep` beside a PowerShell loop
 * keyword spelled in a comment. Of PowerShell's blocks (TOOL-dBoundRoles-93) no arm reads as a block a brace
 * with no partner, a block inside quotes, or one a here-string holds. In PowerShell every row reads the command a
 * leading assignment runs, `$o = <command>`, stepped under `opts.assigned` (TOOL-aSharpLatch-1), and not where the
 * value opens as an expression, which runs nothing: with a quote, `$`, `,`, `!`, `+`, `-`, `@{` or a number and a comma.
 * Not stepped, so admitted: a left side holding a parenthesis, `$h[(Get-X)] = ...`, or opening with no `$`,
 * `[Console]::Title = ...` and the key of `@{ k = ... }`; an index over three brackets deep or holding an escaped quote
 * or bracket; a property that is a block, `$h.{k}`, a braced variable, `$h.${k}`, or stands after a space or a `?`; a
 * `::` after a property, an index or `${x}`; and a name with a letter outside ASCII. Refused in error: `$p="<gate path>"`
 * with no space around the `=`, as before, `@("<gate path>")`, as before, and a gate path glued by an operator to a
 * number, `1+"<gate path>"`, or to a type's member, `[T]::P+"<gate path>"`. It stops forgetting, not evasion, and
 * the push-boundary bar is still the guarantee. Directly after this arm, on a Bash payload of any
 * caller, `leak-rows.js` beside this file refuses the two idioms that must leave a process behind
 * them, and a fault in that check admits (TOOL-aTetheredBrood-4).
 *
 * THE FRAME CALLER (TOOL-aCountedHours-26, TOOL-aCountedHours-29). Between the role-gate arm and the fifth check,
 * on a Bash or PowerShell payload of ANY caller, `checkFrameCaller` refuses a command that runs the roles kit's
 * `handoff.py frame` unless its `agent_type` is `gov-prompt-writer`: the script cannot see who runs it, and a
 * framing is the prompt writer's own. The main session's payload carries no type, so it is refused too. A prompt
 * writer is admitted only on the work order its own transcript opens with, path and marker line both
 * (`checkFrameOrder`), and is refused where that transcript or file cannot be read; `handoff.py render` is refused
 * to it alone, since `render --framed-by` would mint a work order its driver never recorded. `scanHandoffCalls`
 * finds each call behind a prefix, a launcher held in a variable, `uv run`, `xargs`, `python -m handoff`, a
 * PowerShell assignment, a shell `-c` body at any depth, and in a quoted word only after a program that runs its
 * argument, a name of `COMMAND_RUNNERS` such as `eval`, `env` or `bash` (TOOL-aCountedHours-31). Such a name counts
 * where it heads the command, or where a `COMMAND_OPTION`, `-c`, `-Command` or `/c`, follows it, and a PowerShell
 * runner's argument in parentheses is read too (TOOL-aCountedHours-33). It reads no call in
 * any other quoted word, nor in the arguments of a launched script. `buildLexedView` settles comments, escapes,
 * here-strings, heredocs and quotes in one pass, for this check alone. Where a `#` may open a comment or be text the
 * command is read both ways, and a call in either reading is refused. A throw refuses every caller. WHAT ESCAPES
 * IT: the module imported by a script; a renamed copy; a verb or a script name assembled at run time or split by
 * quotes; a call inside a quoted `$( )` or backticks; a quoted command given to a script as its argument, or built
 * inside a `-c` or `-e` program; a command piped to a shell, or handed to one as a heredoc, and a substitution
 * inside a heredoc's body; a program off `COMMAND_RUNNERS` that runs its argument, such as
 * `git -c alias.x='!...'` or `parallel`, and a shell held in a variable, `"$SH" -c "..."`; a runner behind another
 * program with no command option after it, `sudo ssh host "..."` or `xargs env -S "..."`; a runner's quoted text
 * holding a quote of the other shell's kind, since it is read by the rules of the tool that holds it; a command
 * holding two unclear `#`, one a comment and one text, where neither reading alone shows the call,
 * `echo ${x}#y; <call>; $z = "a"#don't`; in PowerShell, a call between typographic quotes that each hold an ASCII
 * quote, `echo ‘a"b’; <call>; echo ‘c"d’`; in PowerShell, a runner's second parenthesis, `iex ($a) ("...")`, and a
 * script block inside its parenthesis; `-mhandoff`
 * with no space, and a PowerShell argument array joined by commas; and a `cd` into another checkout in the same
 * command, since the work order is read under the payload's `cwd`. WHAT IS REFUSED IN ERROR: an unquoted
 * `handoff.py frame` among the words of any command, `echo` and `grep` included, quoting it being the remedy; the
 * quoted words after a runner that only prints or searches them; the quoted words after a word that spells a runner
 * and a command option, `rg -t sh -c "..."`; in PowerShell, the quoted words of another command in the parentheses
 * after a runner, or in those of an `if` or an assignment whose first command is one, `iex ((gc x) + (rg "..."))`; a
 * call named in a comment that opens straight after a parenthesis, `(# handoff.py frame x`, a space being the remedy;
 * a command naming the script and either verb that ends inside a quote or a heredoc; and, in PowerShell, one naming
 * both whose typographic quotes hold an odd ASCII quote, `“it's”`.
 *
 * THE FIFTH CHECK: THE SHELL-WRITE ARM (TOOL-dBoundRoles-7). On a Bash or PowerShell payload
 * carrying an `agent_type`, AFTER the role-gate arm, `checkShellWrites` takes each target the one
 * scanner, scanWriteTargets, finds — `sed -i` and `sed --in-place`, `perl -i`, an interpreter's
 * write call on a string literal (`open(<lit>, "w")`, `Path(<lit>).write_text(`, `writeFileSync(`,
 * `appendFileSync(`, PowerShell's `[IO.File]::WriteAllText(`) in a `python -c`, `node -e` or
 * `python -` / `node` heredoc, each `+++ b/` and `rename to` path of a `git apply` patch, and the
 * shapes checkCommand reads, a redirect through scanRedirects and the operands of a write word through
 * scanWriteOperands, each from its own simple command (TOOL-dBoundRoles-86), its leading reserved words
 * stepped as the polling rows step them (TOOL-dBoundRoles-87), a PowerShell block a command of its own
 * (TOOL-dBoundRoles-93) — places it against the
 * payload `cwd`, and judges one in the session's repository with checkRouted on a synthetic `Write` of it, so the route arm, the role arm
 * and step 6b class it exactly as they class an `Edit`. Where the agent's work order, the first
 * `user` record of its transcript or the prompt file a pointer prompt there names, hands an
 * `### allowance` block in its `## Task` section (readWorkOrderAllowance), a target the class admits must also lie under one of its entries
 * (checkRoutedEntry, the matcher the product class reads); a `none` allowance admits no repository
 * write. No transcript, no readable first record or no block holds the write to its class alone,
 * with one witness line. `checkShellWrites` is the predicate and its comment is the ONE evaluation
 * order; a throw refuses a role agent, and the main loop is never judged by it. The scan reads the
 * view of readCommandWalk, the one left-to-right reading in the tool's own order (TOOL-dMendedShelf-1):
 * a comment, an escape and a here-string are read where they stand, before quotes pair, so a comment's
 * apostrophe, `\'`, a PowerShell backtick, `<# #>` or `@' '@`, and an arithmetic `1<<k` hide no later
 * write; a Bash `$( )` or backtick pair inside a `"` run is read by the same walk to its closer, so a
 * heredoc there hides none either, and one left open fails closed for a role agent. WHAT STILL ESCAPES:
 * a write from inside a script file the command runs; a target computed at run time (a variable,
 * `os.path.join`, a template literal); a heredoc fed to an interpreter the list does not name; a
 * `sed`, `perl`, `git` or interpreter that does not head its simple command (`xargs sed -i`,
 * `sudo python -c`); `rm`, `mv` of a
 * file out of a folder, `git checkout`, `git restore`, `git stash`, `git merge` and `git am`; a patch
 * read from a pipe, or one whose paths `-p` or `--directory` move, its paths placed against the
 * payload `cwd`; and a transcript an agent rewrites, since it lives outside the repository. Of the
 * redirects and operands (TOOL-dBoundRoles-86): one inside a quoted `$( )` or backticks; an operand
 * after an escaped separator (`a\&b`), or after an unquoted substitution whose parentheses do not
 * balance; a PowerShell operand built in parentheses, a PowerShell block the role-gate arm's ceiling leaves
 * unread, and a PowerShell alias or cmdlet the list does not name; a target directory glued to a longer cluster (`-vtDIR`) or an abbreviated `--target-directory`;
 * and the `-d` form of `install`, of which the last operand is read. Three spellings refuse rather than
 * escape, quoting being the remedy: a comparison in more than one nested parenthesis level, one across
 * lines, and an unquoted arrow inside `${ }`. A word like `install` or `touch` heading no command but unquoted in one (`grep -n install x`) still reads
 * as a write, as checkCommand reads it; quoting it is the agent's remedy.
 *
 * THE SEVENTH CHECK: `actions.free` (KICK-dKeptSession-8). Every write, commit, push or spawn belongs to
 * the item in flight. On an Edit, Write, MultiEdit or NotebookEdit the write gate admitted, and on a
 * Bash or PowerShell call the role-gate arm admitted, `checkFreeAction` reads the `item —` line of the
 * card file `.claude/orientation-card.md` at the payload's checkout root (`readItemPointer`, one file
 * read, no spawn). It is armed when that file carries `## pointers`, its `card-owner —` line names the
 * payload's session and its route names a build; a role agent's payload carries the parent's session
 * id, so its acts read the parent's pointer. An instance key admits every act. At `item — none` the
 * policy key `actions.free` decides, read in process by `readPolicyValue`: `read-only-probes`, the
 * default and what an absent or refused read takes, with a NOTE, admits a `read`, and a `write` or `commit`
 * of a red fix or of the routed build's records (`checkFreeRoutes`); `item-reads-only` admits only a `read`
 * made of the two boundary commands (`BOUNDARY_HEADS`); `recorded-anything` admits every act and appends
 * each one that is no `read` to `gov-free-actions.log` under the git common dir. The class is
 * `deriveActClass`'s, strongest first: push, commit, write, spawn, read. No card file, or one with no
 * `## pointers`, adds no arm and prints nothing; a card with pointers owned by another session or
 * routing no build admits with one `actions.free unarmed` line, and so does an armed card whose
 * `item —` line reads `skipped: <why>`, the engine's line when its position read does not answer, the
 * line `item pointer skipped: <why>` (KICK-dKeptSession-43); armed, a missing `item —` line, any other
 * line that is neither an instance key nor `none`, which refuses as `item pointer malformed: <line>`,
 * an unreadable card file and every throw refuse. Rule 9 of spawn-guard.js runs the same check on
 * every `Agent` and `Workflow` call. THE CEILING: the class reads the command line as text, so a write
 * the shell-write arm's scan does not see, and a commit or push made through an interpreter, a script, an
 * alias or the lander, passes as a read, and
 * the push-time leg keeps that guarantee; a hand-edited card file is read like the engine's; between
 * a commit and the boundary verb's rewrite the pointer still names the item just finished; and a
 * skipped line disarms the check for as long as the engine prints it, saying so on every call.
 *
 * THE THIRD EVENT: SUBAGENTSTART (TOOL-aRoutedQuill-4). A subagent inherits the hooks but not the
 * parent's card, so it would meet the write gate blind. Wired by `scratch-guard-subagent.fragment.json`
 * (matcher `*`), a payload whose `hook_event_name` is `SubagentStart` is answered on stdout with
 * `hookSpecificOutput.additionalContext`: the card's `## route` lines byte for byte, each routed unit's
 * `checkBuildable` verdict, and what the gate refuses under `ROUTED_PATHS`. `renderRouteContext` is
 * the predicate and its comment is the ONE evaluation order. Its silence rules: nothing when the
 * session directory is in no repository or its toplevel holds no conf (the gate admits every write
 * there); ONE line when the conf is unreadable or UNARMED, or the session routes no unit. Every
 * sentence states what holds and none directs, because injected imperatives can trip a model's
 * prompt-injection defences. Capped at ROUTE_CONTEXT_CAP characters, the harness's own cap: route
 * lines are cut at a line boundary and a closing line counts what was left out. It never blocks and
 * never surfaces an error: a throw prints nothing and exits 0.
 *
 * THE FOURTH EVENT: USERPROMPTSUBMIT (TOOL-aWarnedSuite-1). Wired by
 * `scratch-guard-prompt.fragment.json`, `writeSuiteGrant` reads the prompt the owner typed and, on a
 * line `slow suites: <name>[, <name>…]` or `slow suites: all` (`SUITE_PHRASE`), appends one grant
 * line to `<common dir>/suite-grants/<session id>.tsv`, which `check_suite_grant` reads. It never
 * blocks a prompt, prints nothing and exits 0 on a throw. A typed refusal of slow suites, `no slow
 * suites` and the wordings `SUITE_REFUSALS` lists, on a line that is no `>` quotation, is recorded by
 * `writeSuiteRefusal` in `<common dir>/suite-grants/refusals.log` for the session and its branch, and the
 * session's grant file is emptied; a later phrase line lifts it, the prompt's last line deciding
 * (TOOL-dSettledFork-5). gate-guard.js grants nothing while it stands. `checkGrantWrite` refuses a Bash,
 * PowerShell or write-tool write to a `suite-grants/` path, FIRST on each path, because a fixture
 * under the temp root is a sanctioned scratch root. It stops forgetting, not evasion: a grant
 * written by an interpreter, a heredoc or a path assembled at run time, a launch with `CLAUDECODE`
 * cleared, and a session whose own prompt quotes the phrase on a line of its own all pass it.
 */
'use strict'

// The one module-wide `path`: loadMessages, a byte copy of run-lease.js's, reads it at the top level.
const path = require('path')

const KIT_SCRATCH_GUARD_VERSION = '1.2' // gov:kit agent-cap@1.67 — ships inside the hooks kit entry
// TOOL-dBoundRoles-25 S8: the hooks kit's version, which the retired hook file carried until TOOL-dBoundRoles-25; the kit keeps its
// registry id `agent-cap` (§8 F5), and its `version_from` reads this constant.
const KIT_AGENT_CAP_VERSION = '1.67' // gov:kit agent-cap@1.67 — engine identity (this file is deployed verbatim; the constant is the deployer's version marker)

const TOOLS = ['Bash', 'PowerShell']
const MAX_FINDINGS = 6

function readStdin() {
  try {
    return require('fs').readFileSync(0, 'utf8')
  } catch {
    return ''
  }
}

/**
 * Lower-case, forward-slashed, drive-folded, trailing-slash-free — the one comparable form.
 *
 * The drive fold is load-bearing and was found by the smoke test, not by reasoning. Git-Bash hands a
 * native Windows binary `HOME=C:\Users\<user>` even when the shell itself holds `/c/Users/<user>`,
 * while the commands this hook reads use the MSYS spelling. Without folding `/c/...` onto `c:/...`
 * the roots and the targets are written in two different alphabets, every absolute MSYS home path
 * misses every root, and the guard reports a clean ALLOW — passing for the reason it exists to catch.
 */
function buildComparablePath(p) {
  return String(p || '')
    .replace(/\\/g, '/')
    .replace(/^\/([A-Za-z])\//, '$1:/')
    .replace(/\/+$/, '')
    .toLowerCase()
}

/**
 * Every spelling of the operator's home this machine might use.
 *
 * The 8.3 contraction is not hypothetical: node `a` reports USERPROFILE=C:\Users\daily-agent beside
 * TEMP=C:\Users\DAILY-~1\AppData\Local\Temp, and the real corpus carries both inside one session. So
 * rather than enumerate contractions, every home-ish variable is mined for its `.../users/<name>`
 * prefix — whatever that machine happens to call it.
 */
function resolveHomeRoots(env) {
  const roots = new Set()
  const addRoot = (v) => {
    const c = buildComparablePath(v)
    if (c) roots.add(c)
  }
  addRoot(env.HOME)
  addRoot(env.USERPROFILE)
  for (const v of [env.HOME, env.USERPROFILE, env.TEMP, env.TMP, env.TMPDIR]) {
    const m = buildComparablePath(v).match(/^(.*?\/users\/[^/]+)(?:\/|$)/)
    if (m) roots.add(m[1])
  }
  return [...roots]
}

/** Expand 8.3 to the long form where the path exists. Cheap, and the only fully general answer. */
function resolveRealPath(p) {
  try {
    return require('fs').realpathSync.native(p)
  } catch {
    return ''
  }
}

/**
 * Every spelling of one root, given every spelling of the home it may sit under.
 *
 * MEASURED, not anticipated: the corpus probe over 93,185 real Bash calls produced 259 false
 * positives before this existed. The machine hands `%TEMP%` as C:\Users\DAILY-~1\AppData\Local\Temp
 * while commands write C:/Users/daily-agent/AppData/Local/Temp — one directory, two alphabets, and a
 * prefix test sees two unrelated paths. So each root is also re-spelled under every OTHER known home
 * form, which covers roots that do not exist yet and cannot be realpath'd.
 */
function buildRootVariants(root, homes) {
  const out = new Set([root])
  const real = buildComparablePath(resolveRealPath(root))
  if (real) out.add(real)
  for (const h of homes) {
    if (!checkUnderRoot(root, h)) continue
    const tail = root.slice(h.length)
    for (const other of homes) out.add(other + tail)
  }
  return [...out]
}

/**
 * The sanctioned scratch roots. "scratchpad/temp and nowhere else", derived rather than authored.
 *
 * A temp variable whose value is exactly `/tmp` contributes NO root: the `tmp` rule denies the
 * spelling, and a variable is one more way to spell it. Without this, `TEMP=/tmp` would re-open every
 * `/tmp` write the rule closes — and the rule would have no observable failing case on a Windows
 * node. `/tmp/sub` as a value still joins, because a configured subdirectory is a destination, not
 * the habit. The CLI's scratch base `<os.tmpdir()>/claude` is added whole so a POSIX host whose
 * scratchpad sits under `/tmp` keeps the one destination the owner wants; `os.tmpdir()` ITSELF is
 * not, because that would allow every `/tmp` write on a host with no TMPDIR.
 */
function resolveAllowedRoots(env) {
  const homes = resolveHomeRoots(env)
  const roots = new Set()
  const addRoot = (v) => {
    const c = buildComparablePath(v)
    if (c && c !== '/tmp') for (const variant of buildRootVariants(c, homes)) roots.add(variant)
  }
  for (const v of [env.TMPDIR, env.TEMP, env.TMP]) addRoot(v)
  for (const h of homes) addRoot(h + '/.claude')
  addRoot(require('os').tmpdir() + '/claude')
  return [...roots]
}

/** Boundary-aware, so `~/.claudex` does not pass as `~/.claude`. */
function checkUnderRoot(pathC, rootC) {
  return pathC === rootC || pathC.startsWith(rootC + '/')
}

/** A Bash heredoc opener at the walk's index: its `-`, its delimiter's quote and its tag. */
const HEREDOC_OPENER = /<<(-?)[ \t]*(['"]?)([A-Za-z_][A-Za-z0-9_]*)\2/y

/**
 * THE ONE LEFT-TO-RIGHT READING of <cmd> (TOOL-dMendedShelf-1): `{ view, bodies }`. One index moves
 * over the text, and at each place outside a quote the first rule of the tool's table that matches
 * is applied, so a comment, an escape and a here-string are read where they stand, before quotes pair.
 * Every consumed run is blanked to spaces of its own length, so offsets line up with the original.
 * Bash, and every tool but PowerShell: a `\` escapes the next character; a `'` run ends at the next
 * `'`, and a `$'` run at the next `'` no `\` escapes; a `"` run at the next `"` no `\` escapes; a `#` at a word start (the start, or after
 * whitespace or one of `;&|()<>`) is a comment to the end of the line; a `<<<` is a here-string; a
 * `<<` or `<<-` then a tag opens a heredoc whose body starts at the next unquoted newline, several
 * openers on one line taking their bodies in turn; and a `((` or `$((` is an arithmetic span to its
 * balancing `))`, where `<<` is a shift and `#` no comment. PowerShell: a backtick escapes the next
 * character and one before a newline is blanked with it; a `'` run ends at a `'` not doubled; a `"`
 * run at a `"` not doubled and not after a backtick; a `#` at a word start is a comment to the end of
 * the line, a `<#` one to the next `#>`; and a `@'` or `@"` ending its line opens a here-string whose
 * body runs to a line opening `'@` or `"@`. A quote, a block comment or a here-string left open takes
 * the rest. An escaped quote reads as `_` in the view, so no later reader pairs it either.
 * A Bash `$(` or backtick inside a `"` run is read by the same walk to its own closer, so a heredoc,
 * a comment, a here-string and an escape inside it are read as bash reads them, and a `"` they hold
 * closes nothing outside (TOOL-dMendedShelf-1, the closing review's B1). The whole run is still
 * blanked, and a heredoc opened inside one is no entry of `bodies`. `unread` is true when such a
 * substitution, or the `"` run holding one, is left open at the end of the text: the walk could not
 * read where it ends, and checkShellWrites fails closed on it for a role agent.
 */
function readCommandWalk(cmd, tool) {
  const ps = tool === 'PowerShell'
  const v = cmd.split('')
  const bodies = []
  let unread = false
  const buildBlankedRun = (from, to) => { for (let k = from; k < to; k++) v[k] = ' ' }
  const readLineEnd = (k) => { const e = cmd.indexOf('\n', k); return e === -1 ? cmd.length : e }
  const checkWordStart = (k) => k === 0 || /[\s;&|()<>]/.test(cmd[k - 1])
  // readSpan <from> <stop> — walks from <from>; <stop> '' to the end, `)` or a backtick to the closer of
  // a substitution inside a `"` run, whose index it returns, cmd.length when there is none
  const readSpan = (from, stop) => {
    const pending = []
    let arith = -1
    let escapedTo = -1
    let depth = 0
    let i = from
    while (i < cmd.length) {
      const ch = cmd[i]
      if (ch === '\n' && pending.length) {
        let start = i
        let resume = i + 1
        for (const h of pending) {
          if (start === -1) break
          const end = cmd.slice(start).search(new RegExp('\\n[ \\t]*' + h.tag + '[ \\t]*(?:\\n|$)'))
          const to = end === -1 ? cmd.length : start + end
          if (!stop) bodies.push({ open: h.open, from: start + 1, to, quoted: h.quoted })
          buildBlankedRun(start + 1, to)
          resume = to
          start = to >= cmd.length ? -1 : cmd.indexOf('\n', to + 1)
        }
        pending.length = 0
        i = Math.max(resume, i + 1)
        continue
      }
      if (ch === (ps ? '`' : '\\')) {
        const nl = ps && /^`\r?\n/.exec(cmd.slice(i, i + 3))
        if (nl) buildBlankedRun(i, i + nl[0].length)
        else if (cmd[i + 1] === "'" || cmd[i + 1] === '"') v[i + 1] = '_'
        i += nl ? nl[0].length : 2
        escapedTo = i
        continue
      }
      if (stop === '`' && ch === '`') return i
      if (ch === "'" || ch === '"') {
        // a Bash `$'` run is ANSI-C quoting, where a `\` escapes inside, a `\'` among them
        const ansi = !ps && ch === "'" && cmd[i - 1] === '$' && escapedTo !== i
        let held = false
        let j = i + 1
        while (j < cmd.length) {
          if (ps && ch === '"' && cmd[j] === '`') j += 2
          else if (!ps && (ch === '"' || ansi) && cmd[j] === '\\') j += 2
          else if (!ps && ch === '"' && cmd.startsWith('$(', j) && cmd[j + 2] !== '(') { held = true; j = readSpan(j + 2, ')') + 1 }
          else if (!ps && ch === '"' && cmd[j] === '`') { held = true; j = readSpan(j + 1, '`') + 1 }
          else if (cmd[j] !== ch) j++
          else if (ps && cmd[j + 1] === ch) j += 2
          else break
        }
        if (held && j >= cmd.length) unread = true
        const close = Math.min(j, cmd.length)
        buildBlankedRun(i + 1, close)
        i = close + 1
        continue
      }
      if (ps) {
        if (ch === '<' && cmd[i + 1] === '#') {
          const e = cmd.indexOf('#>', i + 2)
          const to = e === -1 ? cmd.length : e + 2
          buildBlankedRun(i, to)
          i = to
          continue
        }
        if (ch === '@' && (cmd[i + 1] === "'" || cmd[i + 1] === '"') && /^[ \t\r]*$/.test(cmd.slice(i + 2, readLineEnd(i + 2))) && readLineEnd(i + 2) < cmd.length) {
          const e = cmd.indexOf('\n' + cmd[i + 1] + '@', readLineEnd(i + 2))
          buildBlankedRun(i + 2, e === -1 ? cmd.length : e + 1)
          i = e === -1 ? cmd.length : e + 3
          continue
        }
      } else if (arith >= 0) {
        if (ch === '(') arith++
        else if (ch === ')' && arith > 0) arith--
        else if (ch === ')') {
          arith = -1
          if (cmd[i + 1] === ')') i++
        }
        i++
        continue
      } else if (ch === '$' && cmd.startsWith('$((', i)) {
        arith = 0
        i += 3
        continue
      } else if (ch === '(' && cmd[i + 1] === '(' && !(i > 0 && '<>'.includes(cmd[i - 1]))) {
        arith = 0
        i += 2
        continue
      } else if (cmd.startsWith('<<<', i)) {
        i += 3
        continue
      } else if (cmd.startsWith('<<', i)) {
        HEREDOC_OPENER.lastIndex = i
        const m = HEREDOC_OPENER.exec(cmd)
        if (m) pending.push({ open: i, tag: m[3], quoted: m[2] !== '' })
        // the tag is walked as a word, so a quoted one is blanked as any quoted run is
        i += 2 + (m ? m[1].length : 0)
        continue
      }
      if (ch === '#' && checkWordStart(i)) {
        const e = readLineEnd(i)
        buildBlankedRun(i, e)
        i = e
        continue
      }
      if (stop === ')' && ch === '(') depth++
      else if (stop === ')' && ch === ')' && depth-- === 0) return i
      i++
    }
    if (stop) unread = true
    return cmd.length
  }
  readSpan(0, '')
  return { view: v.join(''), bodies, unread }
}

/**
 * Every heredoc of <cmd>, left to right: `[{ open, from, to, quoted }]`, `open` the offset of its `<<`
 * opener, and `cmd.slice(from, to)` its body, the lines between the opener's line and the line
 * holding its tag alone. `to <= from` is reachable: an EMPTY body puts the terminator on the line
 * immediately after the opener, so the computed span is -1. Found by the corpus probe, not by
 * reasoning — the smoke fixtures all had non-empty bodies. A body is skipped whole, so an opener
 * spelled inside one is not read as another. buildCommandView blanks these bodies, and the
 * shell-write scan reads the one a simple command opens (TOOL-dBoundRoles-7 S1). `quoted` is whether
 * the delimiter is, and `leak-rows.js` reads it. A here-string `<<<` opens no body
 * (TOOL-aTetheredBrood-4), so the text after one is never blanked as if it were. An opener counts only
 * where readCommandWalk stands outside a quote, a comment and an arithmetic span (TOOL-dMendedShelf-1),
 * and PowerShell, <tool> `PowerShell`, has none.
 */
function readHeredocBodies(cmd, tool) {
  return readCommandWalk(cmd, tool).bodies
}

/**
 * Blank the CONTENTS of quoted strings, heredoc and here-string bodies and comments, preserving length
 * so offsets still line up with the original. Operators are then located in this view and targets read
 * from the original. The reading is readCommandWalk's, its rules <tool>'s: PowerShell's, or Bash's for
 * every other tool, so a comment, an escape and a here-string are read before quotes pair.
 */
function buildCommandView(cmd, tool) {
  return readCommandWalk(cmd, tool).view
}

/**
 * What buildLexedView reads by, one row for the shell and one for PowerShell: the escape sign, the characters after
 * which a `#` may open a comment or be text, and the forms one of the two alone holds: `$'...'`, a heredoc opener with
 * its tag, and the two words that open and end a `case`; a block comment and a here-string's opening line.
 */
const LEX_RULES = {
  shell: { escape: '\\', unclear: /[()]/, ansi: true, cases: /(?:case|esac)(?![^\s;|&()<>])/y, heredoc: /<<(-?)[ \t]*((?:'[^'\n]*'|"[^"\n]*"|\\.|[^\s;|&()<>'"\\])+)/y },
  PowerShell: { escape: '`', unclear: /[^]/, block: /<#[\s\S]*?#>/y, here: /@(['"])[ \t]*\r?\n/y },
}

/**
 * The view buildCommandView gives, read in ONE left-to-right pass as the tool itself reads quotes (TOOL-aCountedHours-31
 * S2): `{ view, open }`, <view> as long as <cmd>. A comment, a line continuation, the text of a quoted run and of a
 * here-string, and a heredoc's body with its last line are blank; an escape sign outside quotes stays and the character
 * after it reads `_`. A `$(` in double quotes is command text again up to its own `)`, so a heredoc or a quote inside
 * it is paired there. `open` is true where the text ends inside a quote, inside such a `$(`, or before a heredoc's last
 * line. The frame caller alone reads it, through `opts.words`: every other arm keeps buildCommandView's answers.
 * A `#` outside quotes is a comment at the start or after whitespace, `;`, `|` or `&`. After a character of the row's
 * `unclear`, or inside an unquoted `${ }`, the tool alone knows, so it is a comment without <hashText> and text with
 * it, and the caller reads both (TOOL-aCountedHours-33 S1). After any other it is text. In the shell a `)` that ends a
 * `case` pattern closes nothing (S2).
 * What it does not see: a quote inside `${ }` in double quotes is paired as any other; a heredoc whose tag is
 * followed by its `)` on the last line reads as open; and PowerShell's typographic quotes are plain characters.
 */
function buildLexedView(cmd, tool, hashText) {
  const rule = LEX_RULES[tool === 'PowerShell' ? 'PowerShell' : 'shell']
  const out = cmd.split('')
  const end = cmd.length
  let open = false
  // blanks <from> up to <to>, and answers <to>
  const setBlank = (from, to) => { out.fill(' ', from, to); return to }
  // the match of the sticky <rx> at <i>, or null, a tool without that form included
  const readAt = (rx, i) => { if (!rx) return null; rx.lastIndex = i; return rx.exec(cmd) }
  // where <sign> next stands from <i>, or the end
  const scanSign = (sign, i) => { const at = cmd.indexOf(sign, i); return at === -1 ? end : at }
  // the same for a quote's closing <sign>, each <escape> taking the character after it
  const scanClose = (sign, i, escape) => { while (i < end && cmd[i] !== sign) i += cmd[i] === escape ? 2 : 1; return Math.min(i, end) }
  // past the bodies of <tags>, the first opening at <i>: the end of the last one's last line
  const scanBodies = (tags, i) => {
    let at = i
    for (const { tag, tabs } of tags) {
      for (let line = null; line !== tag;) {
        if (at >= end) { open = true; return end }
        const to = scanSign('\n', at)
        line = cmd.slice(at, to).replace(/\r$/, '')
        if (tabs) line = line.replace(/^\t+/, '')
        at = to + 1
      }
    }
    return setBlank(i, at - 1)
  }
  // past the double-quoted run whose text starts at <i>
  const scanDouble = (i) => {
    for (let at = i; at < end;) {
      const c = cmd[at]
      if (c === '"') { setBlank(i, at); return at + 1 }
      if (c === rule.escape) at += 2
      else if (c === '$' && cmd[at + 1] === '(') at = scanCode(at + 2, true)
      else at = c === '`' ? scanClose('`', at + 1, '\\') + 1 : at + 1
    }
    open = true
    return end
  }
  // whether a command may start at <i>: only reserved words stand since the last separator, of 200 characters read
  const checkHeadAt = (i) => out.slice(Math.max(0, i - 200), i).join('').split(/[;|&()\n]/).pop().split(/\s+/).every((w) => !w || SHELL_RESERVED_WORDS.includes(w))
  // past the command text from <i>: to the end, or where <nested> to the `)` that closes it
  const scanCode = (i, nested) => {
    let prev = '\n'   // the last character that counts; a continuation and a comment do not
    let depth = 0
    let params = 0   // the unquoted `${` still open
    let arith = null   // the depth of a `((`, inside which `<<` is a shift
    const cases = []   // the depth each open `case` stands at
    let tags = []
    while (i < end) {
      const c = cmd[i]
      let m
      if (c === rule.escape) {
        if ((m = readAt(/\r?\n/y, i + 1))) { i = setBlank(i, i + 1 + m[0].length); continue }
        if (i + 1 < end) out[i + 1] = '_'
        i += 2
        prev = '_'
        continue
      }
      if ((m = readAt(rule.block, i))) { i = setBlank(i, i + m[0].length); continue }
      const clear = /[\s;|&]/.test(prev)
      if (c === '#' && ((clear && !params) || (!hashText && (clear || rule.unclear.test(prev))))) { i = setBlank(i, scanSign('\n', i)); continue }
      if ((m = readAt(rule.here, i))) {
        const to = scanSign(`\n${m[1]}@`, i + m[0].length - 1)
        if (to === end) { open = true; return end }
        i = setBlank(i + 2, to + 1) + 2
      } else if (c === "'") {
        const to = scanClose("'", i + 1, rule.ansi && prev === '$' ? '\\' : null)
        if (to === end) { open = true; return end }
        i = setBlank(i + 1, to) + 1
      } else if (c === '"') i = scanDouble(i + 1)
      else if (c === '\n' && tags.length) {
        i = scanBodies(tags, i + 1)
        tags = []
      } else if (rule.heredoc && arith === null && cmd.startsWith('<<', i)) {
        m = readAt(rule.heredoc, i)
        if (m) tags.push({ tag: m[2].replace(/['"\\]/g, ''), tabs: m[1] })
        i += m ? 2 + m[1].length : 2
      } else {
        if (c === '(') {
          depth++
          if (cmd[i - 1] === '(' && arith === null) arith = depth
        } else if (c === ')' && cases[cases.length - 1] !== depth) {
          if (nested && depth === 0) return i + 1
          if (depth === arith) arith = null
          depth--
        } else if (c === '{' && prev === '$') params++
        else if (c === '}' && params) params--
        else if ((m = readAt(rule.cases, i)) && checkHeadAt(i)) {
          if (m[0] === 'case') cases.push(depth)
          else cases.pop()
        }
        i++
      }
      prev = c
    }
    return end
  }
  scanCode(0, false)
  return { view: out.join(''), open }
}

/** Read the whitespace-delimited token starting at `from` in the ORIGINAL text, unquoted. */
function readTokenAt(cmd, from) {
  let i = from
  while (i < cmd.length && /\s/.test(cmd[i])) i++
  let out = ''
  let quote = ''
  while (i < cmd.length) {
    const ch = cmd[i]
    if (quote) {
      if (ch === quote) quote = ''
      else out += ch
    } else if (ch === "'" || ch === '"') {
      quote = ch
    } else if (/[\s;|&)]/.test(ch)) {
      break
    } else {
      out += ch
    }
    i++
  }
  return out
}

/** The write words: every operand after one of the first list is a target, the last operand of one of the second. */
const WRITE_ANY_ARG = ['tee', 'touch', 'mkdir', 'Out-File', 'Set-Content', 'Add-Content', 'New-Item']
const WRITE_LAST_ARG = ['cp', 'mv', 'install', 'rsync']
/** Every redirect operator, its descriptor only where one opens a word (TOOL-dBoundRoles-86 S3). */
const REDIRECT = /(?:(?<![^\s;|&()<>])(?:\{[A-Za-z_]\w*\}|\d+))?(?:&>>?|<>|[<>]&|>>?\|?|<{1,3}-?)/g
/** A redirect's word in the view, where a quoted run is blank and a substitution may be a filler. */
const REDIRECT_WORD = /(?:"[^"]*"|'[^']*'|[^\s;|&()<>"'])+/y
/**
 * The spans whose arrows compare (S4): a `(( ))` whose parentheses balance up to the closing pair, which
 * the fallback `((echo x) > f; (true))` does not; and a `[[ ... ]]` on one line that opens at command
 * position, which `echo [[ a > f ]]` does not.
 */
const COMPARISON = /\(\((?:[^()]|\([^()]*\))*\)\)|(?:^|(?<![\\>])[;&|\n]|(?<!\\)\(|\(\))[ \t]*(?:(?:if|elif|while|until|then|else|do|!|\{)[ \t]+)*\[\[[ \t][^\n]*?[ \t]\]\]/g
const TMP_ASSIGN = /(?:^|[\s;&|(])(TMPDIR|TMP|TEMP)=/g

/**
 * The text of one shell word without its quotes. In a double-quoted run an escaped quote is part of the
 * run and loses its backslash, so a `bash -c` body is read as the shell reads it (TOOL-dBoundRoles-86
 * S6); no other backslash goes, so a Windows path keeps its own.
 */
function readWordText(raw) {
  return raw.replace(/"((?:\\[\s\S]|[^"\\])*)"|'([^']*)'|"([^"]*)"/g, (_, d, s, e) =>
    d !== undefined ? d.replace(/\\([\s\S])/g, (w, c) => (c === '"' ? c : w)) : s !== undefined ? s : e)
}

/**
 * The redirects of a command (TOOL-dBoundRoles-86 S3, S4): `{ targets, view }`, the word of each output
 * redirect in order, read from <cmd>, and <view> with every operator and its word blanked to the same
 * length, so offsets hold. <view> is string- and comment-blanked; an operator is matched after any
 * character and its word starts past blanks, so a glued `a>f`, `>|`, `&>>`, `<>`, `>&f` and, in
 * PowerShell, `*>` each read `f`. The word ends at unquoted whitespace, `;`, `|`, `&`, `(`, `)`, `<` or
 * `>`. No target comes from an input redirect, a duplication or a close (`n>&m`, `n>&-`), a process
 * substitution, or, outside PowerShell, an arrow of a COMPARISON span or one behind a backslash. An arrow
 * after `=` or `-` is a redirect like any other. What it does not see: an operator inside quotes, a
 * quoted `$( )` included. A word before a closing backtick keeps it, and a comparison in more nested
 * parentheses than COMPARISON holds, or one across lines, reads as a redirect, as does an unquoted arrow
 * inside `${ }`.
 */
function scanRedirects(cmd, view, tool) {
  const ps = tool === 'PowerShell'
  const seen = ps ? view : view
    .replace(COMPARISON, (w) => w.replace(/[<>]/g, ' '))
    .replace(/\\[\s\S]/g, (w) => (/[<>]/.test(w) ? '  ' : w))
  const targets = []
  let out = ''
  let from = 0
  let m
  REDIRECT.lastIndex = 0
  while ((m = REDIRECT.exec(seen)) !== null) {
    const op = m[0]
    const star = ps && seen[m.index - 1] === '*' && (m.index === 1 || /[\s;|&({]/.test(seen[m.index - 2]))
    const at = star ? m.index - 1 : m.index
    let end = m.index + op.length
    if (seen[end] !== '(') {
      const copy = /[<>]&$/.test(op) ? (ps ? /[ \t]*\d+/y : /[ \t]*(?:\d+-?|-)(?![^\s;&|()<>`])/y) : null
      if (copy) copy.lastIndex = end
      const dup = copy && copy.exec(view)
      if (dup) end += dup[0].length
      else {
        while (view[end] === ' ' || view[end] === '\t') end++
        REDIRECT_WORD.lastIndex = end
        const w = REDIRECT_WORD.exec(view)
        if (w) {
          if (op.includes('>')) targets.push(readWordText(cmd.slice(end, end + w[0].length)))
          end += w[0].length
        }
      }
    }
    out += view.slice(from, at) + ' '.repeat(end - at)
    from = end
    REDIRECT.lastIndex = end
  }
  return { targets, view: out + view.slice(from) }
}

/**
 * The outermost unquoted substitutions of <view>, `$( )`, `<( )` and `>( )`, left to right, each
 * `{ from, to, body }`, `body` the bounds of the text it runs. One whose parentheses do not balance is
 * left out. The body of a `$((` keeps the outer parentheses, so an arithmetic one reads as one.
 */
function scanSubstitutions(view, tool) {
  const open = []
  const spans = []
  for (let i = 0; i < view.length; i++) {
    const ch = view[i]
    if (ch === '\\' && tool !== 'PowerShell') i++
    else if (ch === '(') open.push(i)
    else if (ch === ')' && open.length) {
      const at = open.pop()
      if (at === 0 || !'$<>'.includes(view[at - 1])) continue
      while (spans.length && spans[spans.length - 1].from > at) spans.pop()
      spans.push({ from: at - 1, to: i + 1, body: view[at - 1] === '$' && view[at + 1] === '(' ? [at, i + 1] : [at + 1, i] })
    }
  }
  return spans
}

/**
 * The outermost PowerShell blocks of <view>, left to right, each `{ from, to }` with its braces
 * (TOOL-dBoundRoles-93 S1). A pair opened by `${` or `@{` is a word's own and is left out, a block nested in
 * one is not; a brace behind a backtick, or with no partner, opens and closes nothing.
 */
function scanScriptBlocks(view) {
  const open = []
  const spans = []
  for (let i = 0; i < view.length; i++) {
    const ch = view[i]
    if (ch === '`') i++
    else if (ch === '{') open.push(i)
    else if (ch === '}' && open.length) {
      const at = open.pop()
      if (at > 0 && '$@'.includes(view[at - 1])) continue
      while (spans.length && spans[spans.length - 1].from > at) spans.pop()
      spans.push({ from: at, to: i + 1 })
    }
  }
  return spans
}

/**
 * The write targets of one inline entry <c> of scanCommandHeads, as `[value, why]` pairs
 * (TOOL-dBoundRoles-86 S1, S2). A write word counts as the head, by basename, or as an unquoted word at
 * any later place of the same simple command, so `sudo cp`, `xargs touch` and a `cp` behind a reserved
 * word are read. A WRITE_ANY_ARG word takes every operand after it, a WRITE_LAST_ARG word the last one,
 * and `cp`, `mv` and `install` the directory of `-t <dir>`, a short cluster ending in `t`, `-t<dir>` or
 * `--target-directory`, their operands then being sources. An option word is no operand, nor is the
 * backslash `find`'s escaped `;` leaves.
 */
function scanWriteOperands(c) {
  const out = []
  c.raw.forEach((raw, i) => {
    const base = i === 0 ? buildBaseName(c.head) : ''
    const name = [...WRITE_ANY_ARG, ...WRITE_LAST_ARG].find((w) => (i === 0 ? w.toLowerCase() === base : w === raw))
    if (!name) return
    const rest = c.argv.slice(i + 1)
    const ops = rest.filter((w) => w !== '' && w !== '\\' && !w.startsWith('-'))
    if (WRITE_ANY_ARG.includes(name)) {
      for (const v of ops) out.push([v, name])
      return
    }
    let dest = ops[ops.length - 1]
    for (let k = 0; name !== 'rsync' && k < rest.length && rest[k] !== '--'; k++) {
      const glued = /^(?:-t|--target-directory=)([\s\S]+)$/.exec(rest[k])
      if (glued) dest = glued[1]
      else if (/^(?:-[A-Za-z]*t|--target-directory)$/.test(rest[k]) && rest[k + 1] !== undefined) dest = rest[k + 1]
      else continue
      break
    }
    if (dest !== undefined) out.push([dest, `${name} destination`])
  })
  return out
}

/**
 * TOOL-dBoundRoles-7 S1: an interpreter's write call whose first argument is a string literal, the
 * literal being group 2. Python's `open(<lit>, <mode>)` is a write only where the mode literal holds
 * `w`, `a`, `x` or `+`, which the caller tests on group 4; a computed path or mode matches nothing.
 */
const INTERPRETER_WRITES = [
  /\bopen\(\s*[rR]?(['"])([^'"\n]+)\1\s*,\s*(?:mode\s*=\s*)?[rRbB]?(['"])([^'"\n]*)\3/g,
  /\bPath\(\s*[rR]?(['"])([^'"\n]+)\1\s*\)\s*\.\s*write_(?:text|bytes)\(/g,
  /\b(?:writeFileSync|appendFileSync)\(\s*(['"`])([^'"`\n]+)\1/g,
  /\[(?:System\.)?IO\.File\]::(?:WriteAllText|WriteAllBytes|AppendAllText)\(\s*(['"])([^'"\n]+)\1/gi,
]
/** The bound on a patch file the `git apply` shape reads, in bytes. */
const PATCH_READ_BOUND = 256 * 1024

/** The string-literal path of every INTERPRETER_WRITES call in <body>; a template literal holding `${` is computed. */
function scanInterpreterWrites(body) {
  const out = []
  for (const rx of INTERPRETER_WRITES) {
    rx.lastIndex = 0
    let m
    while ((m = rx.exec(String(body))) !== null) {
      if (m[4] !== undefined && !/[wax+]/.test(m[4])) continue
      if (!m[2].includes('${')) out.push(m[2])
    }
  }
  return out
}

/** The perl short switches whose value is the rest of their word, per perlrun. */
const PERL_VALUE_SWITCHES = 'MmIFCDxV'
/**
 * The file operands of a `sed` or `perl` simple command's <argv> that edits in place, or [] when it
 * carries no in-place option. In a short cluster `i` takes the rest as its backup suffix, so `-Ei`
 * is in place and `-ie` is in place with suffix `e`, as GNU sed reads them; `--in-place[=<suffix>]`
 * is sed's long form. The script is the first operand unless an `-e` or `-f` (perl `-e` or `-E`)
 * named it; an empty word, BSD sed's `-i ''` suffix, is no operand. A switch of PERL_VALUE_SWITCHES ends
 * a perl cluster, and a bare `-I` takes the next word, so `-MList::Util` is not in place. A `--` ends
 * the options and no more: the first word after it is still the script while none was named.
 */
function scanInPlaceOperands(argv) {
  const perl = buildBaseName(argv[0]) === 'perl'
  let inPlace = false
  let script = false
  let ended = false
  const files = []
  for (let k = 1; k < argv.length; k++) {
    const w = argv[k]
    if (w === '') continue
    if (!ended && w === '--') { ended = true; continue }
    if (!ended && !perl && /^--in-place(?:=|$)/.test(w)) { inPlace = true; continue }
    if (!ended && !perl && /^--(?:expression|file)$/.test(w)) { script = true; k++; continue }
    if (!ended && /^--/.test(w)) { if (/^--(?:expression|file)=/.test(w)) script = true; else if (w === '--line-length') k++; continue }
    if (!ended && /^-[A-Za-z0-9]/.test(w)) {
      for (let i = 1; i < w.length; i++) {
        const ch = w[i]
        if (perl && PERL_VALUE_SWITCHES.includes(ch)) {
          if (ch === 'I' && i === w.length - 1) k++
          break
        }
        if (ch === 'i') { inPlace = true; break }
        if ((perl ? 'eE' : 'ef').includes(ch) || (!perl && ch === 'l')) {
          if (ch !== 'l') script = true
          if (i === w.length - 1) k++
          break
        }
      }
      continue
    }
    if (!script) { script = true; continue }
    files.push(w)
  }
  return inPlace ? files : []
}

/**
 * The paths a `git` simple command's patch writes, or [] when it is no `git apply`, or one of
 * `--check`, `--stat`, `--numstat` and `--summary` makes it write nothing. Each patch operand is
 * read, resolved against <cwd> when relative (a relative one with no <cwd> is not read), up to
 * PATCH_READ_BOUND bytes; with no operand, or `-`, the heredoc the command opens, <here>, is the
 * patch. A path is each `+++ b/<path>` line's, tab and its tail dropped, and each `rename to <path>`
 * line's. A patch read from a pipe is not seen.
 */
function scanPatchTargets(argv, here, cwd) {
  const fs = require('fs')
  const path = require('path')
  let k = 1
  for (; k < argv.length && argv[k].startsWith('-'); k++) if (GIT_VALUE_FLAGS.includes(argv[k])) k++
  if (argv[k] !== 'apply') return []
  const ops = argv.slice(k + 1)
  if (ops.some((w) => /^--(?:check|stat|numstat|summary)$/.test(w)) && !ops.includes('--apply')) return []
  const files = []
  for (let i = 0; i < ops.length; i++) {
    if (['--directory', '--exclude', '--include', '--whitespace'].includes(ops[i])) i++
    else if (ops[i] === '-' || !ops[i].startsWith('-')) files.push(ops[i])
  }
  const texts = []
  if (files.length === 0 || files.includes('-')) texts.push(here || '')
  for (const f of files.filter((x) => x !== '-')) {
    const native = buildNativePath(f)
    if (!path.isAbsolute(native) && !cwd) continue
    let fd = null
    try {
      fd = fs.openSync(cwd ? path.resolve(buildNativePath(cwd), native) : native, 'r')
      const buf = Buffer.alloc(PATCH_READ_BOUND)
      texts.push(buf.toString('utf8', 0, fs.readSync(fd, buf, 0, PATCH_READ_BOUND, 0)))
    } catch { /* an unreadable patch writes nothing this scan can name */ } finally { if (fd !== null) fs.closeSync(fd) }
  }
  const out = []
  for (const t of texts) {
    for (const l of t.split('\n')) {
      const m = /^\+\+\+ "?b\/(.+?)"?(?:\t.*)?\r?$/.exec(l) || /^rename to (.+?)\r?$/.exec(l)
      if (m) out.push(m[1])
    }
  }
  return out
}

/**
 * Locate write targets, each `value` and `why` pair once. Redirects and operands come from the entries
 * scanCommandHeads yields in its inline mode, so neither is read past its own simple command
 * (TOOL-dBoundRoles-86): scanRedirects reads the redirects, one of a `-c` body included, and
 * scanWriteOperands the operands of `tee`, `touch`, `mkdir`, the PowerShell write cmdlets, `cp`, `mv`,
 * `install` and `rsync`. The last four take their LAST operand only, or a target-directory option's
 * directory: they read a source first, and a home-rooted SOURCE is a read. A word opening with `<(` or
 * `>(` is no target. A temp-root assignment is located in the blanked VIEW and read from the ORIGINAL,
 * so a quoted target still resolves while a quoted operator stays invisible. <tool>, the tool's name,
 * tells scanRedirects which syntax the command is in; without it the command reads as Bash.
 *
 * TOOL-dBoundRoles-7 S1 adds four shapes, read per simple command through scanCommandHeads' inline
 * mode: the file operands of `sed -i` (and `perl -i`, its own `why`); the string-literal first
 * argument of an INTERPRETER_WRITES call inside a `python`, `python3` or `py` `-c` body, a `node -e`
 * body, or the heredoc a `python -`, `python3 -` or `node` with no script reads; PowerShell's
 * `[IO.File]::` write calls in the command itself; and each path a `git apply` patch names. <cwd>,
 * the payload's, places a relative patch file; without it only an absolute one is read.
 */
function scanWriteTargets(cmd, cwd, tool) {
  const view = buildCommandView(cmd, tool)
  const found = []
  const pairs = new Set()
  const addTarget = (value, why) => {
    if (!value || /^(?:-|[<>]\()/.test(value) || pairs.has(`${why}\0${value}`)) return
    pairs.add(`${why}\0${value}`)
    found.push({ value, why })
  }
  for (const c of scanCommandHeads(cmd, 0, { inline: true, reserved: true, tool })) {
    if (c.redirect !== undefined) {
      addTarget(c.redirect, 'redirect')
      continue
    }
    if (c.inline !== undefined) {
      for (const v of scanInterpreterWrites(c.inline)) addTarget(v, 'interpreter write')
      continue
    }
    for (const [v, why] of scanWriteOperands(c)) addTarget(v, why)
    const base = buildBaseName(c.head)
    if (base === 'sed' || base === 'perl') for (const v of scanInPlaceOperands(c.argv)) addTarget(v, `${base} -i`)
    else if (base === 'git') for (const v of scanPatchTargets(c.argv, c.here, cwd)) addTarget(v, 'git apply')
  }
  // PowerShell's write calls, located in the VIEW so a quoted mention is invisible, the literal read
  // from the ORIGINAL at the same offset.
  const call = new RegExp(INTERPRETER_WRITES[3].source, 'gi')
  const opener = /\[(?:System\.)?IO\.File\]::(?:WriteAllText|WriteAllBytes|AppendAllText)\(/gi
  let pm
  while ((pm = opener.exec(view)) !== null) {
    call.lastIndex = pm.index
    const lit = call.exec(cmd)
    if (lit && lit.index === pm.index) addTarget(lit[2], 'interpreter write')
  }

  TMP_ASSIGN.lastIndex = 0
  let m
  while ((m = TMP_ASSIGN.exec(view)) !== null) addTarget(readTokenAt(cmd, m.index + m[0].length), 'temp-root assignment')
  return found
}

/**
 * A target that OPENS with one of the temp variables: `$TMPDIR/x`, `${TMP}/x`, `${TEMP:-/tmp}/x`.
 * Longest name first so `$TMP` cannot claim `$TMPDIR`; the lookahead keeps `$TMPX/x` out.
 */
const TEMP_VAR = /^\$\{?(TMPDIR|TMP|TEMP)(?::-([^}]*))?\}?(?=\/|$)/

/**
 * Expand the symbolic home spellings, and a leading temp variable, so a target can be compared
 * against the resolved roots. A non-empty variable becomes its value; an empty one with a spelled
 * `:-default` becomes the default (the shell would write there); an empty one with no default is
 * left as written, which is the `empty-var` rule's case and never reaches here.
 */
function buildResolvedTarget(value, env) {
  const home = (resolveHomeRoots(env)[0] || '')
  let v = String(value)
  if (v.startsWith('~/') || v === '~') v = home + v.slice(1)
  v = v.replace(/^\$\{HOME\}/, home).replace(/^\$HOME/, home)
  const t = TEMP_VAR.exec(v)
  if (t && (env[t[1]] || t[2] !== undefined)) v = (env[t[1]] || t[2]) + v.slice(t[0].length)
  return buildComparablePath(v)
}

/**
 * Does this target open with a temp variable that is EMPTY or UNSET in this hook's environment? The
 * variable NAME when it does, '' otherwise. `cp x $TMPDIR/y` with TMPDIR empty lands at `/y` — the
 * incident that motivated the rule was a backup written to the filesystem root on a Windows node.
 *
 * A variable the SAME command assigns (`TMP=$(mktemp -d); echo x > $TMP/f`) is not graded: its
 * value is unknowable textually, and the hook is fail-open on what it cannot read. A `:-default`
 * form is not this rule's either — the expansion above resolves it and the later rules grade it.
 */
function checkEmptyTempVar(value, env, view) {
  const m = TEMP_VAR.exec(String(value))
  if (!m || m[2] !== undefined || env[m[1]]) return ''
  return new RegExp('(?:^|[\\s;&|(])' + m[1] + '=').test(view) ? '' : m[1]
}

/** Under `/tmp`, boundary-aware, on the comparable form — `/tmpx` is not `/tmp`. */
function checkTmpRoot(resolved) {
  return checkUnderRoot(resolved, '/tmp')
}

/**
 * The conventional top-level names at a drive root. A write that creates a NEW sibling of these is
 * the litter class; a write UNDER one of them is somebody's ordinary working path and is none of
 * this guard's business.
 *
 * Hand-listed on purpose, unlike the scratch roots above: this is a fact about how a filesystem is
 * conventionally laid out, not about how THIS machine is configured, so there is nothing to derive
 * it from at run time. A name missing from the list costs one denial with a message naming the fix.
 */
const DRIVE_ROOT_CONVENTIONAL = new Set([
  'users', 'projects', 'windows', 'programdata', 'tmp', 'temp', 'perflogs', 'msys64', 'git',
  'program files', 'program files (x86)', '$recycle.bin', 'system volume information', 'recovery',
  'dev', 'proc', 'sys', 'etc', 'usr', 'var', 'opt', 'home', 'mnt', 'bin', 'sbin', 'lib', 'run',
])

/**
 * Does this target CREATE A NEW TOP-LEVEL ENTRY AT A DRIVE ROOT? `c:/gvi`, not `c:/projects/x`.
 *
 * WHY THIS IS A SECOND RULE AND NOT A WIDER FIRST ONE. The rule above is scoped to the home
 * directory because that is where the observed defect was. Everything outside home was therefore
 * unguarded, and an agent building a throwaway adopter fixture wrote 7.2 MB to `C:\gvi` — outside
 * the repo, outside the scratchpad, and outside this guard. It blocked a build for two hours.
 *
 * THE OBVIOUS WIDENING IS WRONG AND WAS MEASURED WRONG. "Deny any absolute write outside the repo,
 * the scratch roots and home" hits 2,449 distinct targets across 128,568 real tool calls in this
 * operator's history, almost all of them `/tmp/...` — a legitimate scratch root on every POSIX
 * machine. That predicate would red constantly and be turned off within a day.
 *
 * The NARROW one hits 16 calls across 10 targets in that same corpus — `/c/t2`, `/c/gvi`, `/c/gvt`,
 * `/c/gkt`, `/c/gk2`, `/c/gfclone`, `/c/temp-hyg.txt` — and every single one is agent throwaway.
 * ZERO legitimate uses. That is the whole justification for the shape of this predicate: it was
 * chosen by measuring two candidates against the real corpus, not by reasoning about which felt
 * safer. `memory/gotchas/` has the class; the numbers are in this build's records.
 */
function checkDriveRootLitter(resolved) {
  const m = /^([a-z]:)\/([^/]+)(\/.*)?$/.exec(resolved)
  if (!m) return false
  return !DRIVE_ROOT_CONVENTIONAL.has(m[2])
}

/**
 * The drive set's POSIX sibling, hand-listed for the same reason. `tmp` and `temp` are ABSENT on
 * purpose: a `/tmp` target that somehow escaped the `tmp` rule is still litter here, so the two
 * rules cannot disagree. Measured 2026-09-14 over 55,231 real Bash calls on node `a`: four targets,
 * `/mir` and `/xj` among them, every one agent throwaway.
 *
 * The set must be as wide as the roots it guards, and `private` and `volumes` put macOS in scope
 * while `users`, `applications`, `library` and `system` — the other four names every macOS root
 * carries — were missing, so `echo x > /Users/Shared/f` was denied as NEW top-level litter on a
 * host where `/Users` is where every home lives (the drive set already lists `users`, and
 * `resolveHomeRoots` mines `/users/<name>` homes). `nix` and `snap` are the same class on Linux:
 * a package-manager root that is conventional on every host that has it. No registered node is
 * macOS; the kit is copy-installed and project-agnostic, which is why the list is wider than the
 * corpus that measured it. Closing diff review round 1, cluster J.
 */
const POSIX_ROOT_CONVENTIONAL = new Set([
  'dev', 'proc', 'sys', 'usr', 'etc', 'var', 'opt', 'home', 'root', 'mnt', 'media', 'srv', 'bin',
  'sbin', 'lib', 'lib64', 'run', 'boot', 'private', 'volumes', 'cygdrive', 'workspace', 'workspaces',
  'users', 'applications', 'library', 'system', 'nix', 'snap',
])

/**
 * Does this target CREATE A NEW TOP-LEVEL ENTRY AT THE POSIX ROOT? `/mir/x`, not `/usr/local/x`.
 * A one-character top is a drive spelled without its slash (`/c`) and is the drive rule's business;
 * a UNC path (`//server/share`) has an empty first segment and never matches.
 */
function checkPosixRootLitter(resolved) {
  const m = /^\/([^/]+)(\/.*)?$/.exec(resolved)
  if (!m || m[1].length === 1) return false
  return !POSIX_ROOT_CONVENTIONAL.has(m[1])
}

function checkCommand(cmd, env) {
  const homes = resolveHomeRoots(env)
  const allowed = resolveAllowedRoots(env)
  const view = buildCommandView(cmd)
  const symbolic = /^(~(\/|$)|\$HOME(\/|$)|\$\{HOME\}(\/|$))/
  const bad = []
  for (const t of scanWriteTargets(cmd)) {
    // FIRST RULE THAT CLAIMS A TARGET WINS, so the kinds are disjoint by construction and the
    // per-kind sentence in the message is unambiguous. `empty-var` is decided on the RAW value,
    // before resolution, because an empty variable leaves nothing to resolve.
    const emptyVar = checkEmptyTempVar(t.value, env, view)
    let kind = emptyVar ? 'empty-var' : ''
    if (!kind) {
      const resolved = buildResolvedTarget(t.value, env)
      if (allowed.some((a) => checkUnderRoot(resolved, a))) continue
      const isHome = symbolic.test(t.value) || homes.some((h) => checkUnderRoot(resolved, h))
      // A drive-root target has a drive letter and a POSIX-root target has none, so neither is
      // ever under home and no two of these can fire on one target.
      kind = checkTmpRoot(resolved) ? 'tmp'
        : isHome ? 'home'
          : checkDriveRootLitter(resolved) ? 'drive-root'
            : checkPosixRootLitter(resolved) ? 'posix-root' : ''
      if (!kind) continue
    }
    bad.push(Object.assign({}, t, { kind, name: emptyVar }))
    if (bad.length >= MAX_FINDINGS) break
  }
  return { bad, allowed }
}

// FIVE RULES, FIVE SENTENCES. One message covering them all would have to say "home directory or
// drive root or ...", which names none accurately and leaves the reader working out which they hit, so
// each kind found renders its own section, its remedy with it, in the order the kinds were met.
function renderDeny(bad, allowed) {
  const { renderRefusal, renderMessage } = loadMessages()
  const names = [...new Set(bad.filter((b) => b.kind === 'empty-var').map((b) => '$' + b.name))].join(', ')
  const said = {
    home: () => renderMessage('hooks.scratch-guard.scratch-root.home', {}, __dirname),
    'drive-root': () => renderMessage('hooks.scratch-guard.scratch-root.drive-root', {}, __dirname),
    'empty-var': () => renderMessage('hooks.scratch-guard.scratch-root.empty-var', { names }, __dirname),
    tmp: () => renderMessage('hooks.scratch-guard.scratch-root.tmp', {}, __dirname),
    'posix-root': () => renderMessage('hooks.scratch-guard.scratch-root.posix-root', {}, __dirname),
  }
  return renderRefusal('hooks.scratch-guard.scratch-root.deny', {
    kinds: [...new Set(bad.map((b) => b.kind))].map((k) => said[k]()).join('\n'),
    targets: bad.map((b) => `  ${b.why}: ${b.value}`).join('\n'),
    roots: allowed.map((a) => `  ${a}`).join('\n'),
  }, __dirname)
}

/**
 * A deny text -> [the text before its closing rule line, that line or '']. Every refusal of this pack closes
 * with the line naming the rule it refused under, which the dispatcher swaps for the declared refusal line
 * (TOOL-dWellOiledMachine-31 S3); text composed after a deny goes before it, so the line stays last.
 */
function extractRuleLine(deny) {
  const at = deny.lastIndexOf('\nrule — ')
  return at < 0 ? [deny, ''] : [deny.slice(0, at + 1), deny.slice(at + 1)]
}

// ---- the orientation check ---------------------------------------------------------------------

/** The seven git global options that take the NEXT token as their value unless written `--x=v`. */
const GIT_VALUE_FLAGS = ['-C', '-c', '--git-dir', '--work-tree', '--namespace', '--exec-path', '--config-env']
/**
 * A token of the string-blanked VIEW: a quoted run whose bytes were blanked (so a space inside it is
 * not a boundary) or a run of bare characters, in any mix. `git -C "C:/p q" commit` is four tokens.
 */
const VIEW_TOKEN = `(?:"[^"]*"|'[^']*'|[^\\s"'])+`
const VALUE_FLAG = `(?:${GIT_VALUE_FLAGS.join('|')})`
/**
 * The argv token `git`, then any number of dash-prefixed tokens — each value flag taking its one
 * value token, and REFUSED as a bare dash token so `git -C commit -m y` is a directory named
 * `commit` and not a commit — then the whole token `commit` followed by whitespace or the end.
 * `merge-base`, `commit-tree`, `log --grep commit` and a quoted `commit` never match; `merge` and
 * `push` are deliberately outside the set (the engine's own fast-forward is a `merge --ff-only`).
 * It is `buildGitShaped('commit')`, the one grammar the actions.free arm's PUSH_SHAPED is built from
 * too (KICK-dKeptSession-8 S2), so the two cannot drift.
 */
function buildGitShaped(verb) {
  return new RegExp(
    `(?:^|[\\s;&|(])git(?:\\s+(?:${VALUE_FLAG}\\s+${VIEW_TOKEN}|(?!${VALUE_FLAG}(?:\\s|$))-${VIEW_TOKEN}))*\\s+${verb}(?=\\s|$)`
  )
}
const COMMIT_SHAPED = buildGitShaped('commit')
/** The same grammar with the whole token `push`: a commit message reading `push` is a commit. */
const PUSH_SHAPED = buildGitShaped('push')
/** The `authorized-by:` values that exempt a NEW build README — the unattended driver's own set. */
const ANCHOR_MODES = ['prompt', 'recipe']
const SENTINEL = 'READY — none yet'

/**
 * The directories the commit's tree resolves through, in order: the LAST `cd <dir>` before the git
 * token (`cd <tree> && git commit` is the compound shape a session that opens at the worktrees'
 * parent writes — it was judged against the payload cwd, a wrong deny in one direction and a silent
 * cross-tree allow in the other; the aReplayedCard closing review, F3), then every `-C` value inside
 * the matched span. Each is read from the ORIGINAL at the offset the view located.
 */
function extractCommitTarget(cmd, view, from, to) {
  const out = []
  const cdRx = /(?:^|[\s;&|(])cd\s+/g
  const before = view.slice(0, from)
  let m
  let cd = null
  while ((m = cdRx.exec(before)) !== null) cd = readTokenAt(cmd, m.index + m[0].length)
  if (cd !== null) out.push(cd)
  const rx = /(?:^|\s)-C\s+/g
  const span = view.slice(from, to)
  while ((m = rx.exec(span)) !== null) out.push(readTokenAt(cmd, from + m.index + m[0].length))
  return out
}

/**
 * A target the walk must not resolve: empty (`cd &&`), `-` (OLDPWD), or one the shell would expand
 * (`$ROOT`, `~/x`, `${X}`, a backtick) — `path.resolve` then names a directory that does not exist
 * and the walk lands on the nearest ancestor's `.git`, which in a `.claude/worktrees/` layout is the
 * PRIMARY tree (F4). Such a target, like one absent from disk, is a witness, never a verdict.
 */
function checkUnwalkableTarget(tok) {
  return tok === '' || tok === '-' || /^[$~]|\$\{|`/.test(tok)
}

/** Walk up from a drive-folded start to the directory holding `.git` — the toplevel — or null. */
function resolveToplevel(start) {
  const fs = require('fs')
  const path = require('path')
  let dir = path.resolve(start)
  for (let i = 0; i < 64; i++) {
    const g = path.join(dir, '.git')
    let st = null
    try { st = fs.statSync(g) } catch { st = null }
    if (st) return { toplevel: dir, gitPath: g, isFile: st.isFile() }
    const up = path.dirname(dir)
    if (up === dir) return null
    dir = up
  }
  return null
}

/**
 * The common dir: the `.git` directory itself, or — in a linked worktree, where `.git` is a FILE —
 * its `gitdir:` target's `commondir`, relative paths resolved against each. The same walk as
 * the retired agent limit hook made for its slot ledger, and the branch every real session in this repo takes.
 */
function resolveCommonDir(hit) {
  const fs = require('fs')
  const path = require('path')
  if (!hit.isFile) return hit.gitPath
  const m = /gitdir:\s*(.+)/.exec(fs.readFileSync(hit.gitPath, 'utf8'))
  if (!m) return null
  const gd = path.resolve(hit.toplevel, m[1].trim())
  try {
    return path.resolve(gd, fs.readFileSync(path.join(gd, 'commondir'), 'utf8').trim())
  } catch {
    return gd
  }
}

/** The one shape a session id must have before it is joined into a path: the card's and the grant file's. */
const SESSION_ID_SHAPE = /^[A-Za-z0-9][A-Za-z0-9._-]*$/

/** `shown`'s suffix where readCard read the retired per-session card (TOOL-dWellOiledMachine-38 S5). */
const LEGACY_CARD = '(legacy card)'
/** The session binding's line after which its card view stands, and an act id, its `owner` for an act session. */
const CARD_MARK = '<!-- card -->'
const ACT_ID_SHAPE = /^act-[0-9a-f]{12}$/

/**
 * A session binding's text as `{ owner, card }` (TOOL-dWellOiledMachine-38 S1, S3): `owner` the header's
 * `owner:` value, '' where it has none, and `card` every byte after the `<!-- card -->` line, the split
 * session_binding.py makes, or null where the record holds no such line. null where the text does not open
 * with the binding's `session:` header line, so a card file read at the same path is never taken for one.
 */
function extractBindingCard(text) {
  if (!/^session: /.test(text)) return null
  const at = text.indexOf(`\n${CARD_MARK}\n`)
  const head = at < 0 ? text : text.slice(0, at)
  const owner = /^owner: (\S+)\s*$/m.exec(head.split(/\r?\n(?:\r?\n|## )/)[0])
  return { owner: owner ? owner[1] : '', card: at < 0 ? null : text.slice(at + CARD_MARK.length + 2) }
}

/** The bound on the kickoff checker's `--card --path` answer, in milliseconds: on node a under bar load the answer measured 7.4 to 14.1 s (2026-11-28), and the hook's harness timeout is unset, so 60 s, and stays above it (TOOL-aIndexedAnchor-4, the owner's ask). */
const CARD_PATH_BOUND_MS = 30000

/**
 * The kickoff checker `manifest-check.sh`, the one reader of where a card lives (TOOL-dPlacedRequest-2
 * S10), resolved from this hook's OWN install and nowhere else: the kit resolver from this hook's own
 * directory, else the ONE file of that name the hook's own repository tracks — gov homes that kit
 * under `skills/`, where no probe walks, as the roles kit's `resolve_card_path` finds it. The commit
 * or edit target's tree is never a rung (TOOL-dPlacedRequest-95): its tracked checker is code that
 * repository authored, and it would run inside PreToolUse on this node. null when neither answers.
 */
function resolveKickoffChecker() {
  const fs = require('fs')
  const path = require('path')
  const { spawnSync } = require('child_process')
  try {
    return path.join(resolveKitDir('session-kickoff', 'manifest-check.sh', __dirname), 'manifest-check.sh')
  } catch { /* the next rung */ }
  const hit = resolveToplevel(__dirname)
  if (!hit) return null
  let r
  try {
    r = spawnSync('git', ['ls-files', '--', 'manifest-check.sh', '*/manifest-check.sh'], { cwd: hit.toplevel, encoding: 'utf8', timeout: 20000, windowsHide: true })
  } catch { return null }
  const hits = r && r.status === 0 ? String(r.stdout || '').split(/\r?\n/).filter(Boolean) : []
  if (hits.length === 1 && fs.existsSync(path.join(hit.toplevel, hits[0]))) return path.join(hit.toplevel, hits[0])
  return null
}

/**
 * The bash that can SEE `checker`, by RUNNING each candidate (TOOL-dPlacedRequest-34 S28), in
 * the order of `resolve_bash` in the lib kit's resolve_bash.py, as the policy kit's policy-mirror.js
 * `resolveBash` ports it: GOV_BASH, then each `bash` PATH names in order, then Git for Windows' two, then the bare name,
 * each kept only when `test -f "$1"` on the checker exits 0 under it, so a WSL launcher or a stub on
 * PATH is skipped rather than trusted. null with none, `why` naming the last miss.
 */
function resolveCardBash(checker) {
  const fs = require('fs')
  const path = require('path')
  const { spawnSync } = require('child_process')
  const onPath = (process.env.PATH || process.env.Path || '').split(path.delimiter).filter(Boolean)
    .flatMap((d) => [path.join(d, 'bash.exe'), path.join(d, 'bash')]).filter((p) => { try { return fs.statSync(p).isFile() } catch { return false } })
  const cands = [process.env.GOV_BASH || '', ...onPath, 'C:/Program Files/Git/bin/bash.exe', 'C:/Program Files/Git/usr/bin/bash.exe', 'bash']
  let why = 'no candidate ran'
  for (const c of cands.filter((b, i, all) => b && all.indexOf(b) === i)) {
    let r
    try {
      r = spawnSync(c, ['-c', 'test -f "$1"', '_', checker], { encoding: 'utf8', input: '', timeout: CARD_PATH_BOUND_MS, windowsHide: true })
    } catch (e) { why = `${c}: ${String((e && e.message) || e)}`; continue }
    if (r && !r.error && r.status === 0) return { bash: c, why: '' }
    why = `${c}: ${r && r.error ? String(r.error.message || r.error) : `test -f exited ${r ? r.status : '?'}`}`
  }
  return { bash: null, why }
}

/**
 * The card's bytes, or `text: null` when none exists, with `shown` its one comparable spelling. The
 * path is the kickoff checker's `--card --path --session <sid>` answer, run from the common dir's
 * work tree with stdin closed and a bound, so this hook never derives it beside the checker, by the
 * bash `resolveCardBash` finds; an MSYS `/c/…` answer is folded by `buildNativePath`. A checker that
 * resolves nowhere, no bash that can see it, or a checker that runs silent reads as no card, `shown`
 * naming why. `checker` overrides the resolved one, for the self-test's stub. A non-id-shaped
 * session id is never passed on.
 * THE CARD'S HOME IS THE SESSION BINDING (TOOL-dWellOiledMachine-38 S3): where the file that path names
 * opens with a binding header, `text` is its card view (extractBindingCard), `path` and `shown` the
 * binding's, and `owner` the header's. Where it holds no card view, or does not exist, the retired
 * `<common dir>/orientation/<sid>.md` is read as an upgrade step (S5), `shown` ending `(legacy card)`.
 * That label is on both routes to the retired file: where the checker printed it, and where this
 * fallback read it. With neither, a binding reads as an empty card (S4) and no binding as `text: null`, `shown` the path.
 */
function readCard(commonDir, sessionId, checker) {
  const fs = require('fs')
  const path = require('path')
  const { spawnSync } = require('child_process')
  const sid = String(sessionId)
  const card = { path: null, text: null, shown: '' }
  if (!SESSION_ID_SHAPE.test(sid)) {
    card.shown = `(no card: the session id ${JSON.stringify(sid)} is not id-shaped)`
    return card
  }
  const cwd = path.basename(commonDir) === '.git' ? path.dirname(commonDir) : commonDir
  const engine = checker === undefined ? resolveKickoffChecker() : checker
  if (!engine) {
    card.shown = '(no card: no kickoff checker manifest-check.sh resolves to answer --card --path)'
    return card
  }
  const found = resolveCardBash(engine)
  if (!found.bash) {
    card.shown = `(no card: no bash can see the kickoff checker ${engine}: ${found.why})`
    return card
  }
  const bash = found.bash
  let why = ''
  let r
  try {
    // RUN AS runLiveness RUNS THE DRIVER (TOOL-dPlacedRequest-43 S18): the bound kills with SIGKILL, and
    // stdin is closed rather than piped, so a checker that never answers, or a grandchild holding its
    // stdout, reads as no card within the bound.
    r = spawnSync(bash, [engine, '--card', '--path', '--session', sid], { cwd, encoding: 'utf8', timeout: CARD_PATH_BOUND_MS, killSignal: 'SIGKILL', stdio: ['ignore', 'pipe', 'pipe'], windowsHide: true })
  } catch (e) { why = String((e && e.message) || e) }
  const out = r && !r.error && r.status === 0 ? String(r.stdout || '').trim().split(/\r?\n/)[0] : ''
  if (out) {
    // An MSYS bash prints /c/…, folded by buildNativePath; any other POSIX spelling on Windows, a
    // /tmp/… mount say, is asked of the same bash's cygpath, and kept as printed where that does not answer.
    let native = buildNativePath(out)
    if (native === out && process.platform === 'win32' && out.startsWith('/')) {
      try {
        const c = spawnSync(bash, ['-c', 'cygpath -m -- "$1"', '_', out], { encoding: 'utf8', timeout: CARD_PATH_BOUND_MS, killSignal: 'SIGKILL', stdio: ['ignore', 'pipe', 'pipe'], windowsHide: true })
        const w = c && c.status === 0 ? String(c.stdout || '').trim() : ''
        if (/^[A-Za-z]:\//.test(w)) native = w
      } catch { /* kept as printed */ }
    }
    card.path = native
    card.shown = buildComparablePath(card.path)
    // The checker prints the retired file itself wherever no binding exists (TOOL-dWellOiledMachine-73 F2 (b)),
    // so that route carries the label the fallback below gives the same file.
    if (card.shown === buildComparablePath(path.join(commonDir, 'orientation', `${sid}.md`))) card.shown = `${card.shown} ${LEGACY_CARD}`
    let text = null
    try { text = fs.readFileSync(card.path, 'utf8') } catch (e) {
      if (e && e.code !== 'ENOENT') card.shown = `${card.shown} (unreadable: ${e.code || e}, read as absent)`
    }
    const binding = text === null ? null : extractBindingCard(text)
    if (text !== null && !binding) { card.text = text; return card }
    if (binding) {
      card.owner = binding.owner
      if (binding.card !== null) { card.text = binding.card; return card }
    }
    // S5, the upgrade step: the retired per-session card, read where no card view is stored, written by nothing.
    const legacy = path.join(commonDir, 'orientation', `${sid}.md`)
    try {
      card.text = fs.readFileSync(legacy, 'utf8')
      card.path = legacy
      card.shown = `${buildComparablePath(legacy)} ${LEGACY_CARD}`
      return card
    } catch { /* none */ }
    // S4: a binding is a card's presence, so one holding no card view reads as an empty card.
    if (binding) card.text = ''
    return card
  }
  if (!why) why = r && r.error ? String(r.error.message || r.error) : `exit ${r ? r.status : '?'}: ${String((r && (r.stdout || r.stderr)) || '').trim().split(/\r?\n/)[0] || 'nothing printed'}`
  card.shown = `(no card: the kickoff checker's --card --path did not answer: ${why})`
  return card
}

/**
 * The ONE front-matter reader both hooks in this home use: the single-token value of `<key>:` on
 * its own line inside a build README's front matter, or null. FRONT MATTER ONLY — the slice between
 * the opening `---` on line 1 and the next `---` line, the scope the unattended driver reads its
 * keys in. Matching the whole file exempted a README whose BODY carried `authorized-by:` in a fenced
 * example while the driver authorized nothing (F10); the review kit's spec-audit-optin.js reads
 * `spec-audit:` through the same slice for the same reason (TOOL-aBlindedTrial-4). Takes BYTES, not
 * a path, because the staged-blob caller below has no file on disk to name. The key is compared as
 * a string, never interpolated into a regex (the `conf-value-interpolated-into-a-regex` class).
 */
function readFrontMatterKey(bytes, key) {
  const fm = /^---[ \t]*\r?\n([\s\S]*?)\r?\n---[ \t]*(?:\r?\n|$)/.exec(bytes || '')
  if (!fm) return null
  for (const line of fm[1].split(/\r?\n/)) {
    const m = /^([^:\s]+):[ \t]*(\S+)[ \t]*$/.exec(line)
    if (m && m[1] === key) return m[2]
  }
  return null
}

/**
 * S4's exemption: the commit that CREATES the authorization. A `README.md` directly under a
 * `builds/<one>/` segment, NEW — staged as added, or untracked (the single-call `git add … &&
 * git commit` form has an empty index at PreToolUse) — whose bytes carry `authorized-by:` with a
 * value in ANCHOR_MODES. Git runs at the resolved toplevel; the pathspec is a coarse filter and the
 * regex is the rule, so `rebuilds/z/`, `builds/a/b/` and `docs/` never exempt. The staged BLOB is
 * read for a staged file, never the worktree copy. A folder already in HEAD exempts nothing.
 */
function checkAuthorizedReadme(toplevel) {
  const fs = require('fs')
  const path = require('path')
  const { spawnSync } = require('child_process')
  const runGit = (args) => spawnSync('git', args, { cwd: toplevel, encoding: 'utf8' })
  const readPaths = (args) => {
    const r = runGit(args)
    return r.status === 0 ? r.stdout.split(/\r?\n/).filter((p) => /(^|\/)builds\/[^/]+\/README\.md$/.test(p)) : []
  }
  const readMode = (bytes) => {
    const v = readFrontMatterKey(bytes, 'authorized-by')
    return v && ANCHOR_MODES.includes(v) ? v : null
  }
  for (const p of readPaths(['diff', '--cached', '--name-only', '--diff-filter=A', '--', '*builds/*/README.md'])) {
    const r = runGit(['show', ':' + p])
    const mode = r.status === 0 ? readMode(r.stdout) : null
    if (mode) return { path: p, mode }
  }
  for (const p of readPaths(['ls-files', '--others', '--exclude-standard', '--', '*builds/*/README.md'])) {
    let bytes = ''
    try { bytes = fs.readFileSync(path.join(toplevel, p), 'utf8') } catch { continue }
    const mode = readMode(bytes)
    if (mode) return { path: p, mode }
  }
  return null
}

function renderOrientationDeny(card, condition, cardTree, here) {
  const { renderRefusal } = loadMessages()
  const command = buildComparablePath(cardTree) === here ? '/session-kickoff' : `cd ${here} && /session-kickoff`
  const modes = ANCHOR_MODES.join(', ')
  if (condition === 'sentinel') {
    return renderRefusal('hooks.scratch-guard.orientation-card.sentinel', { card: card.shown, sentinel: SENTINEL, command, modes }, __dirname)
  }
  return renderRefusal('hooks.scratch-guard.orientation-card.tree', { card: card.shown, tree: cardTree || '', here, command, modes }, __dirname)
}

/** The four card preconditions of a commit, in the order a refusal lists them. */
const CARD_PRECONDITION_KEYS = ['ready', 'tree', 'route', 'item']

/**
 * THE ONE READER OF A SESSION'S CARD PRECONDITIONS (KICK-aKeptRoute-2 S1): one row per key of `keys`,
 * all of CARD_PRECONDITION_KEYS by default and always in that order, each `{ key, state, what, command }`
 * with `state` one of `met`, `unmet` and `unjudged`, `what` what the read found and `command` what meets
 * an `unmet` row, '' otherwise. The `tree` row carries `found` too, the card's tree cell as written.
 *  ready  the stored card holds a READY line that is not the sentinel → met
 *  tree   the card's tree cell is `toplevel`, both through buildComparablePath → met
 *  route  the stored card's `## route` holds one `- unit:` line or more (extractRouteUnits) → met
 *  item   the card file's `item —` line holds an instance key (readItemPointer) → met
 * `ready` and `tree` are unjudged where no card reads or its header names `--card --replay`, `route`
 * where no card reads, and `item` wherever the actions.free arm would not refuse for the item: no card
 * file, no `## pointers`, another owner, no routed build, a missing, skipped or malformed line,
 * `actions.free` reading `recorded-anything`, or, under `read-only-probes`, a commit checkFreeRoutes
 * covers (TOOL-dSettledFork-7 S3), its `what` that check's witness. That key is read only at
 * `item — none` and only where `itemRefused` is not set, an absent or refused read being
 * `read-only-probes` as the arm reads it. checkFreeRoutes is asked only where `payload` is given,
 * deriveActClass reads it `commit`, and resolveRoleRoot over its `cwd` (then `env`'s
 * `CLAUDE_PROJECT_DIR`) is `toplevel`, the root the arm itself reads; a refusal or a throw there leaves
 * the row `unmet`, as the arm refuses on both. So a refused commit of the routed build's records lists
 * no `item` row. checkOriented passes `payload` and `env` on its list read after a refusal alone.
 * `card` is readCard's answer where the caller holds one; without it the first row that needs the
 * stored card spawns that read. IT NEVER THROWS: each row's read sits in its own try, and a throw is
 * `unjudged` with the error's first line as `what`. WHAT IT DOES NOT CHECK: that the route's unit is
 * buildable, which is the write gate's question; that a listed command succeeds; a card file and a
 * stored card that disagree.
 */
function readCardPreconditions({ sessionId, toplevel, common, card, keys, itemRefused, payload, env }) {
  const path = require('path')
  const want = keys || CARD_PRECONDITION_KEYS
  const sid = String(sessionId || '')
  const here = buildComparablePath(toplevel)
  const buildUnjudgedRow = (what) => ({ state: 'unjudged', what, command: '' })
  let held = card
  const readStored = () => held || (held = readCard(common, sid))
  let engine
  const readChecker = () => {
    if (engine === undefined) { const c = resolveKickoffChecker(); engine = c ? buildComparablePath(c) : 'manifest-check.sh' }
    return engine
  }
  // The stored card's lines, or the reason neither READY nor the tree cell is judged over it.
  const readOriented = () => {
    const c = readStored()
    if (c.text === null) return { c, why: `no card reads — ${c.shown}` }
    const lines = c.text.split(/\r?\n/)
    if (/--card --replay(\s|$)/.test(lines[0])) return { c, why: `the card ${c.shown} is replay-written` }
    return { c, lines, why: '' }
  }
  // The optional leading `- ` is the charter's [r1] rule: an emitted micro-format is a markdown list
  // item, while the writer's sentinel and every card already on disk are bare. Both forms are read
  // here for the same reason the writer reads both — a card that OBEYS the charter must not look
  // like one that never kicked off (TOOL-cMendedVintage-16).
  const readReady = () => {
    const o = readOriented()
    if (o.why) return buildUnjudgedRow(o.why)
    return o.lines.some((l) => { const s = l.replace(/^- /, ''); return s.startsWith('READY — ') && s.trim() !== SENTINEL })
      ? { state: 'met', what: `the card ${o.c.shown} holds a real READY line`, command: '' }
      : { state: 'unmet', what: `the card ${o.c.shown} holds no real READY line`, command: '/session-kickoff' }
  }
  const reads = {
    ready: readReady,
    tree: () => {
      const o = readOriented()
      if (o.why) return buildUnjudgedRow(o.why)
      const treeLine = o.lines.find((l) => l.startsWith('tree — '))
      const found = treeLine ? treeLine.slice('tree — '.length).split(' · ')[0] : ''
      return buildComparablePath(found) === here
        ? { state: 'met', what: `the card names this commit's tree ${here}`, command: '', found }
        : { state: 'unmet', what: `the card names tree ${found || '(none)'} and this commit targets ${here}`, command: `cd ${here} && /session-kickoff`, found }
    },
    route: () => {
      const c = readStored()
      if (c.text === null) return buildUnjudgedRow(`no card reads — ${c.shown}`)
      const n = extractRouteUnits(c.text).units.length
      if (n > 0) return { state: 'met', what: `the card ${c.shown} routes ${n} unit(s)`, command: '' }
      const command = readReady().state === 'unmet' ? '/session-kickoff'
        : `bash ${readChecker()} --card --append --session ${sid} < <body>, the body's shape what bash ${readChecker()} --brief-skeleton prints`
      return { state: 'unmet', what: `the card ${c.shown} holds no - unit: line under ## route`, command }
    },
    item: () => {
      const shown = buildComparablePath(path.join(toplevel, CARD_FILE_REL))
      const ptr = readItemPointer(toplevel)
      if (!ptr) return buildUnjudgedRow(`no card file at ${shown}`)
      if (!ptr.pointers) return buildUnjudgedRow(`the card file ${shown} holds no ## pointers`)
      if (!ptr.owner || ptr.owner !== sid) return buildUnjudgedRow(`the card file ${shown} names card-owner ${ptr.owner || '(none)'}`)
      if (!/^[A-Za-z0-9]+$/.test(ptr.build)) return buildUnjudgedRow(`the card file ${shown} routes no build`)
      if (!ptr.item) return buildUnjudgedRow(`the ## pointers of ${shown} carry no item — line`)
      if (ptr.item.skipped !== undefined) return buildUnjudgedRow(`item pointer skipped: ${ptr.item.skipped}`)
      if (ptr.item.malformed !== undefined) return buildUnjudgedRow(`item pointer malformed: ${ptr.item.malformed}`)
      if (ptr.item.key) return { state: 'met', what: `the card file ${shown} holds the item ${ptr.item.key}`, command: '' }
      if (!itemRefused) {
        const read = readPolicyValue('actions.free', toplevel)
        const value = read.absent || read.refused !== undefined ? 'read-only-probes' : read.value
        if (value === 'recorded-anything') return buildUnjudgedRow('actions.free reads recorded-anything, which admits a commit at item — none')
        if (value === 'read-only-probes' && payload && deriveActClass(payload) === 'commit') {
          let covered = null
          try {
            const root = resolveRoleRoot(typeof payload.cwd === 'string' ? payload.cwd : '', env || {})
            if (root && buildComparablePath(root) === here) covered = checkFreeRoutes(payload, 'commit', toplevel, ptr.build, env || {}).witness || null
          } catch { covered = null }
          if (covered) return buildUnjudgedRow(covered)
        }
      }
      return { state: 'unmet', what: `the card file ${shown} holds no item in flight`, command: `bash ${readChecker()} --card --boundary --build ${ptr.build} --session ${sid}, or run the act inside the item that owns it` }
    },
  }
  const rows = []
  for (const key of CARD_PRECONDITION_KEYS) {
    if (!want.includes(key)) continue
    let row
    try { row = reads[key]() } catch (e) { row = buildUnjudgedRow(String((e && e.message) || e).split(/\r?\n/)[0]) }
    rows.push({ key, ...row })
  }
  return rows
}

/**
 * The list a refused commit ends with (KICK-aKeptRoute-2 S2): one heading line and one line per
 * `unmet` row of readCardPreconditions, in row order, or '' where no row is unmet. `met` and
 * `unjudged` rows print nothing.
 */
function renderCardPreconditions(rows) {
  const unmet = (rows || []).filter((r) => r.state === 'unmet')
  if (unmet.length === 0) return ''
  return 'Card preconditions this commit does not meet, each with the command that meets it:\n' +
    unmet.map((r) => `  ${r.key} — ${r.what}: ${r.command}\n`).join('')
}

/**
 * THE ONE EVALUATION ORDER, each step allowing on its own condition. Returns null to print nothing,
 * `{ witness }` to allow with one stderr line, `{ deny }` to refuse.
 *  1. not a `git commit` by COMMIT_SHAPED → null
 *  2. `agent_id` present → null (a subagent's shell calls are never gated)
 *  3. `session_id` or `cwd` missing → null, silently; `tool_use_id` is not read
 *  4. a `cd`/`-C` target that is not a literal path, does not exist, or — drive-folded — walks to
 *     no `.git` → witness (a walk from a missing start would land on an ancestor's `.git`)
 *  5. a binding whose `owner` is an act id → the act-session witness; no binding and no card for this
 *     session, or a replay-written card → witness. A binding holding no card view reads as an empty card
 *     and goes on to step 6, so it is denied (TOOL-dWellOiledMachine-38 S4)
 *  6. a real READY line AND the card's tree equals the resolved toplevel → null, both read as the
 *     `ready` and `tree` rows of readCardPreconditions and no other row
 *  7. a NEW authorized README (checkAuthorizedReadme — the only step that spawns on an admit) → witness;
 *     else deny, the refusal ending with renderCardPreconditions over all four rows, so the route and
 *     the item are read only once the commit is refused (KICK-aKeptRoute-2 S3, S5). That second read
 *     carries the payload and process.env, so the item row reads the commit as the actions.free arm
 *     would (TOOL-dSettledFork-7 S3), and sits in a try of its own: a throw leaves the refusal standing
 *     with one line saying so
 */
function checkOriented(cmd, data) {
  const path = require('path')
  const view = buildCommandView(cmd, data.tool_name)
  const m = COMMIT_SHAPED.exec(view)
  if (!m) return null
  if (data.agent_id) return null
  if (!data.session_id || !data.cwd) return null
  const targets = extractCommitTarget(cmd, view, m.index, m.index + m[0].length)
  const unwalkable = targets.find(checkUnwalkableTarget)
  if (unwalkable !== undefined) return { witness: `orientation not checked — target ${unwalkable || '(empty)'} is not a literal path; git will refuse the commit itself, or resolve it where this hook cannot` }
  const start = path.resolve(buildComparablePath(data.cwd), ...targets.map(buildComparablePath))
  if (!require('fs').existsSync(start)) return { witness: `orientation not checked — target ${buildComparablePath(start)} does not exist; git will refuse the commit itself` }
  const hit = resolveToplevel(start)
  if (!hit) return { witness: `orientation not checked — no .git above ${buildComparablePath(start)}, git will refuse the commit itself` }
  const common = resolveCommonDir(hit)
  if (!common) return { witness: `orientation not checked — ${hit.gitPath} names no gitdir` }
  const card = readCard(common, data.session_id)
  // An act's work order carries its facts, so its session keeps no kickoff card (TOOL-dWellOiledMachine-38 S4).
  if (ACT_ID_SHAPE.test(card.owner || '')) return { witness: `orientation exempt — act session ${card.owner}` }
  if (card.text === null) return { witness: `orientation card absent — ${card.shown}; the session started before the writer was wired, or is not a kickoff-kit session` }
  const lines = card.text.split(/\r?\n/)
  if (/--card --replay(\s|$)/.test(lines[0])) return { witness: `orientation card replay-written — ${card.shown}; the session started before the writer was wired` }
  const here = buildComparablePath(hit.toplevel)
  const asked = { sessionId: data.session_id, toplevel: hit.toplevel, common, card }
  const pre = readCardPreconditions({ ...asked, keys: ['ready', 'tree'] })
  // A row a throw left unjudged admits, as the throw itself did under main's fail-open wrap.
  if (!pre.some((r) => r.state === 'unmet')) return null
  const auth = checkAuthorizedReadme(hit.toplevel)
  if (auth) return { witness: `orientation exempt — ${auth.path} creates a build authorized-by: ${auth.mode}` }
  let list = ''
  try {
    list = renderCardPreconditions(readCardPreconditions({ ...asked, payload: data, env: process.env }))
  } catch (e) {
    list = `Card preconditions not listed: ${String((e && e.message) || e).split(/\r?\n/)[0]}\n`
  }
  const [body, rule] = extractRuleLine(renderOrientationDeny(card, pre[0].state === 'unmet' ? 'sentinel' : 'tree', pre[1].found || '', here))
  return { deny: body + list + rule }
}

// ---- the write gate (TOOL-aRoutedQuill-2) -------------------------------------------------------

const WRITE_TOOLS = ['Edit', 'Write', 'MultiEdit', 'NotebookEdit']
/** The statuses that admit a write, per tier. A Tier-1 SPECCED admits only when graded (F4). */
const BUILDABLE_STATUS = { 'Tier-1': ['INPROGRESS', 'SPECCED'], 'Tier-2': ['INPROGRESS'] }
/** The memory-tree conf at the target's toplevel; precedent for a root-level conf literal: the retired agent limit hook's conf. */
const ROUTE_CONF = '.memory-tree.conf'

/**
 * The LAST `<key>=` assignment's value in a shell-style conf, as the shell reads it: double- or
 * single-quoted or bare, an optional `export`, a trailing `# comment` only behind whitespace — a `#`
 * glued to a bare word is part of the word. null when no assignment exists; the value is RAW. The
 * key is compared as a string and never put into a regex (`conf-value-interpolated-into-a-regex`).
 * Lifted from the agent limit hook's `readSpecAuditDefault`, which delegated here: one conf grammar
 * in this home. Ceiling: a multi-line quoted value elsewhere in the conf can hold a line that
 * reads as an assignment; the shell would not read it so.
 */
function readConfKey(bytes, key) {
  let v = null
  for (const line of String(bytes || '').split(/\r?\n/)) {
    const m = /^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(?:"([^"]*)"|'([^']*)'|(\S*))(?:\s+#.*)?\s*$/.exec(line)
    if (m && m[1] === key) v = m[2] !== undefined ? m[2] : m[3] !== undefined ? m[3] : m[4]
  }
  return v
}

/**
 * An MSYS drive spelling (`/c/x`) folded to the native one on Windows, case kept, for the walk. On
 * win32 a string opening with one `/`, not two, that holds a `.` or `..` segment is first resolved
 * through path.posix.normalize, as Git Bash resolves it, so `/dev/../c/x` folds to `c:/x` where the
 * shell writes it and not to `<drive>:/c/x` (TOOL-dSettledFork-7 S2). A UNC spelling keeps its two
 * slashes, which the normalize would fold to one. Off win32 it is the identity, path.resolve already
 * reading the dot segments where the shell does. The fold is lexical: a symlink among the segments
 * is not followed, as path.resolve follows none.
 */
function buildNativePath(p) {
  if (process.platform !== 'win32') return String(p)
  let s = String(p)
  if (/^\/(?!\/)/.test(s) && /(?:^|\/)\.\.?(?:\/|$)/.test(s)) s = require('path').posix.normalize(s)
  return s.replace(/^\/([A-Za-z])(\/|$)/, '$1:/')
}

/** The common dir in comparable form, 8.3 names expanded, or '' when `start` walks to no `.git`. */
function resolveComparableCommon(start) {
  const hit = resolveToplevel(start)
  if (!hit) return { hit: null, common: '', key: '' }
  const common = resolveCommonDir(hit)
  if (!common) return { hit, common: '', key: '' }
  return { hit, common, key: buildComparablePath(resolveRealPath(common) || common) }
}

/**
 * Every `- unit:` line of every `## route` section, a section running from its heading to the next
 * `## ` heading or READY line, backticks stripped. `{ build, units: [{ unit, spec }] }`, `spec` ''
 * when the line names none. The `- brief:` line is not read here. `lines` is every non-blank line of
 * those sections, the heading included, as the card holds it, each with the unit it names or null —
 * what the subagent context copies. The unattended kit's mail-notice.js carries the function inline
 * between the markers (KICK-dKeptSession-62 S21).
 */
// >>> extract_route_units_js -- canonical copy: the hooks kit's scratch-guard.js (byte-identical; gated)
function extractRouteUnits(text) {
  let inRoute = false
  let build = ''
  let seen = false
  const units = []
  const lines = []
  for (const raw of String(text || '').split(/\r?\n/)) {
    const line = raw.replace(/`/g, '').trim()
    if (line === '## route') { inRoute = true; seen = true; lines.push({ text: raw, unit: null }); continue }
    if (line.startsWith('## ') || line.replace(/^- /, '').startsWith('READY — ')) { inRoute = false; continue }
    if (!inRoute || line === '') continue
    let unit = null
    const b = /^- build:\s*(\S+)\s*$/.exec(line)
    const u = /^- unit:\s*(\S+)(?:\s*·\s*spec\s+(\S+))?\s*$/.exec(line)
    if (b) build = b[1]
    else if (u) units.push(unit = { unit: u[1], spec: u[2] || '' })
    lines.push({ text: raw, unit })
  }
  return { seen, build, units, lines }
}
// <<< extract_route_units_js

/** The status header's first cell and its `Tier-<n>` cell: `{ status, tier }`, '(none)' and '' when absent. */
function readStatusCells(text) {
  const st = String(text || '').split(/\r?\n/).find((l) => l.startsWith('**Status:**')) || ''
  const cells = st.slice('**Status:**'.length).split('·').map((c) => c.trim())
  return { status: cells[0] || '(none)', tier: cells.find((c) => /^Tier-\d$/.test(c)) || '' }
}

/**
 * TOOL-dBoundRoles-38 S3 - the hooks' one fence walker, the roles kit's `read_unfenced_lines` spelled again,
 * as a kit imports no sibling kit: `[line number, line]` for every line of `text` outside a fence, split on
 * LF with any CR kept, then `[opened at, null]` when the text ends inside one. A fence opens on a line of at
 * most three spaces of indent and then three or more backticks or three or more tildes, and closes only on a
 * line of the same character whose run is at least as long, with nothing after it but whitespace; a fence
 * line is yielded by neither end. So a shorter run inside a longer fence is content, and a fact or marker
 * line quoted inside handed content is read as neither. CommonMark's info-string rule holds too
 * (TOOL-dBoundRoles-50 S9): a backtick run whose line holds a backtick after the run opens no fence, so an
 * inline span of three backticks is a line of text. The hooks kit holds no other walker: the H1 scan
 * `readSpecH1Id` and format-guard's `scanMessageLines` both read their lines here.
 */
function * readUnfencedLines(text) {
  let fence = ''
  let openedAt = 0
  const lines = String(text).split('\n')
  for (let i = 0; i < lines.length; i++) {
    const m = /^ {0,3}(`{3,}|~{3,})([\s\S]*)$/.exec(lines[i])
    if (!fence) {
      if (m && !(m[1][0] === '`' && m[2].includes('`'))) { fence = m[1]; openedAt = i + 1; continue }
      yield [i + 1, lines[i]]
    } else if (m && m[1][0] === fence[0] && m[1].length >= fence.length && /^[ \t\r]*$/.test(m[2])) {
      fence = ''
    }
  }
  if (fence) yield [openedAt, null]
}

/**
 * A spec's H1 id, '' when it has none (S8): the first UNFENCED `#` line, its first token with backticks and
 * asterisks stripped and trailing `:.,;` dropped. checkBuildable and readDispatchedUnits both read it here
 * (TOOL-aSmoothedDispatch-6 S4), its lines those `readUnfencedLines` yields. Its two twins are KICK R4, which is
 * manifest-check.sh's `check_card_route`, and tree_lib's `parse_spec_h1`, which walks `unfenced_lines` with
 * `by_length`. All three share one fence rule, the length rule (TOOL-dBoundRoles-50 S9, TOOL-dBoundRoles-56): a
 * fence opens on at most three spaces and a run of three or more, a backtick run whose line holds a backtick
 * after it opens nothing, and the fence closes only on a run of its character at least as long with nothing but
 * whitespace after it. Beyond fences they differ: R4 takes any unfenced H1 naming the unit, the other two the first.
 */
function readSpecH1Id(text) {
  for (const [, raw] of readUnfencedLines(String(text || ''))) {
    const l = raw === null ? '' : raw.replace(/\r$/, '')
    if (!/^#[ \t]/.test(l)) continue
    return (l.split(/[ \t]+/)[1] || '').replace(/[`*]/g, '').replace(/[:.,;]+$/, '')
  }
  return ''
}

/** The unattended driver's run-state file in a build folder; the suite holds it equal to the driver's `runmd_of`. */
const RUN_STATE_FILE = 'RUN.md'

/**
 * TOOL-aSmoothedDispatch-6 S1: the units the build's run-state file records as dispatched.
 * `{ file, units: [{ unit, spec }] }`, `file` the comparable path of `<MEMORY_ROOT>/builds/<build>/RUN.md`,
 * units in first-appearance order, each once. A row is the driver's `--dispatch` row, matched as its
 * order gate matches it. `spec` is the repo-relative path of the first `.md` under the build's `spec/`,
 * at any depth, whose H1 names the unit, spelled with the prefix checkBuildable accepts, or '' when
 * none does. An empty build, or a file that is absent or unreadable, is an empty list: the fallback
 * only ever adds an admission, so a failed read leaves the card's verdict standing.
 */
function readDispatchedUnits(top, memRoot, build) {
  const fs = require('fs')
  const path = require('path')
  const folder = path.join(top, buildNativePath(memRoot), 'builds', buildNativePath(build))
  const file = buildComparablePath(path.join(folder, RUN_STATE_FILE))
  if (!build) return { file, units: [] }
  let text
  try { text = fs.readFileSync(path.join(folder, RUN_STATE_FILE), 'utf8') } catch { return { file, units: [] } }
  const ids = []
  for (const l of text.split('\n')) {
    const m = /^\d{4}-\d{2}-\d{2}T[0-9:]+Z dispatch · item [0-9a-f]+ (\S+) · reason /.exec(l.replace(/\r/g, ''))
    if (m && !ids.includes(m[1])) ids.push(m[1])
  }
  if (ids.length === 0) return { file, units: [] }
  const found = new Map()
  const scanSpecs = (dir, rel) => {
    let ents
    try { ents = fs.readdirSync(dir, { withFileTypes: true }) } catch { return }
    for (const e of ents.sort((a, b) => (a.name < b.name ? -1 : a.name > b.name ? 1 : 0))) {
      const r = `${rel}/${e.name}`
      if (e.isDirectory()) { scanSpecs(path.join(dir, e.name), r); continue }
      if (!e.isFile() || !e.name.endsWith('.md')) continue
      let t
      try { t = fs.readFileSync(path.join(dir, e.name), 'utf8') } catch { continue }
      const id = readSpecH1Id(t)
      if (ids.includes(id) && !found.has(id)) found.set(id, r)
    }
  }
  scanSpecs(path.join(folder, 'spec'), `${memRoot}/builds/${build}/spec`)
  return { file, units: ids.map((unit) => ({ unit, spec: found.get(unit) || '' })) }
}

/**
 * S3: is this routed unit BUILDABLE? '' when it is, else the reason. The spec path is repo-relative
 * under `<MEMORY_ROOT>/builds/<build>/spec/`, the file exists, its H1 names the unit, and its status
 * header's tier and status admit by BUILDABLE_STATUS — a Tier-1 SPECCED only when the conf's
 * `SPEC_TIER1_CUTOFF` is set and the spec's filename date is on or after it.
 */
function checkBuildable(u, build, top, memRoot, confBytes) {
  const fs = require('fs')
  const path = require('path')
  if (!u.spec) return 'the route line names no spec'
  if (!build) return 'the route names no - build: line, so the spec\'s build folder cannot be checked'
  const rel = buildComparablePath(u.spec)
  if (/^([a-z]:|\/|~)/.test(rel) || rel.split('/').includes('..')) return `spec ${u.spec} is not a repo-relative path`
  const want = buildComparablePath(memRoot) + '/builds/' + buildComparablePath(build) + '/spec/'
  // Any depth under the spec folder, as KICK R4 and parse_spec_h1 admit (TOOL-aRoutedQuill-12 S10).
  if (!rel.startsWith(want)) return `spec ${u.spec} is outside ${want}`
  let text
  try { text = fs.readFileSync(path.join(top, buildNativePath(u.spec)), 'utf8') } catch { return `spec ${u.spec} does not exist` }
  const h1Id = readSpecH1Id(text)
  if (h1Id !== u.unit) return `spec ${u.spec} has H1 naming ${h1Id || '(nothing)'}, not ${u.unit}`
  const { status, tier } = readStatusCells(text)
  const admits = BUILDABLE_STATUS[tier]
  if (!admits) return `spec ${u.spec} names no Tier-1 or Tier-2 on its status header`
  if (!admits.includes(status)) {
    return tier === 'Tier-2'
      ? `${tier} at ${status}: a Tier-2 unit admits writes at INPROGRESS, which follows the owner's scope approval`
      : `${tier} at ${status}: a Tier-1 unit admits writes at INPROGRESS, or at SPECCED once graded`
  }
  if (tier === 'Tier-1' && status === 'SPECCED') {
    const cutoff = readConfKey(confBytes, 'SPEC_TIER1_CUTOFF') || ''
    const dated = /^(\d{4}-\d{2}-\d{2})-/.exec(path.basename(u.spec))
    // Facts, not a remedy: the subagent context quotes these reasons, and the deny carries its own.
    if (!/^\d{4}-\d{2}-\d{2}$/.test(cutoff)) return `Tier-1 at SPECCED, and SPEC_TIER1_CUTOFF is blank, so no check graded its micro-spec; a Tier-1 unit at INPROGRESS admits`
    if (!dated || dated[1] < cutoff) return `Tier-1 at SPECCED, dated before SPEC_TIER1_CUTOFF ${cutoff}, so no check graded its micro-spec; a Tier-1 unit at INPROGRESS admits`
  }
  return ''
}

/** S6: why the conf leaves the gate UNARMED, or '' when it is armed. */
function checkUnarmed(memRoot, routed) {
  if (!memRoot || !memRoot.trim()) return 'MEMORY_ROOT is blank or absent'
  if (!routed || !routed.trim()) return 'ROUTED_PATHS is blank or absent'
  const mem = buildComparablePath(memRoot.trim()).replace(/^\.\//, '')
  for (const e of routed.trim().split(/\s+/)) {
    const c = buildComparablePath(e).replace(/^\.\//, '')
    if (/^([a-z]:|\/|~)/.test(c)) return `ROUTED_PATHS entry ${e} is absolute`
    if (c.split('/').includes('..')) return `ROUTED_PATHS entry ${e} climbs through ..`
    // Two-way (TOOL-aRoutedQuill-12 S6): an entry under MEMORY_ROOT covers it as surely as one above it.
    if (c === '' || c === '.' || checkUnderRoot(mem, c) || checkUnderRoot(c, mem)) return `ROUTED_PATHS entry ${e} covers MEMORY_ROOT (${memRoot}), so writing a spec would need a spec first`
  }
  return ''
}

// ---- the role arm (TOOL-aOrientedCast-6) --------------------------------------------------------

/** The role index at the target toplevel, generated by the roles kit; precedent for a root-level literal: ROUTE_CONF. */
const ROLE_INDEX = '.claude/roles.json'

/**
 * S1: the role index, in one of three states. `{ state: 'absent', shown }` when the file does not
 * exist; `{ state: 'broken', shown, why }` when it cannot be read, is not JSON, or is not the shape
 * `{ roles: { <name>: { writes: <string>, agent: <boolean>, … } }, harnesses: [<string>] }`;
 * `{ state: 'ok', shown, roles, harnesses, gates, effort }` otherwise. Only the shape is checked: the value set of
 * `writes` belongs to the index's generator, and a value outside it simply admits no class here.
 * TOOL-aOrientedCast-11 adds two OPTIONAL keys, graded only when present: a role's `gates`, a list of
 * strings, as a role's `subject-reads` is (TOOL-dFurnishedOrders-37 S35), and the top-level `gates`, `{ manifest: <string|null> }`; `gates` is null when absent.
 * TOOL-aGuardedEffort-1 adds a third: the top-level `effort`, a plain object whose `default`,
 * `profiles`, `harnesses` and `unset` are plain objects; `effort` is null when absent.
 * TOOL-dBoundRoles-6 S5 adds a fourth: a role's `role-sha`, 12 lowercase hex digits, the hash of the
 * `## Role` section a handoff of it carries, which the spawn guard's rule 6 (spawn-guard.js) compares at spawn.
 * TOOL-dBoundRoles-9 S3 adds a fifth: the top-level `classes`, a plain object whose every value is a
 * string, each write class's folder as the roles kit's `WRITE_FOLDERS` spells it; null when absent.
 */
function loadRoleIndex(top) {
  const fs = require('fs')
  const path = require('path')
  const p = path.join(top, ROLE_INDEX)
  const shown = buildComparablePath(p)
  let bytes
  try {
    bytes = fs.readFileSync(p, 'utf8')
  } catch (e) {
    if (e && e.code === 'ENOENT') return { state: 'absent', shown }
    return { state: 'broken', shown, why: `cannot be read (${(e && e.code) || e})` }
  }
  let d
  try {
    d = JSON.parse(bytes)
  } catch (e) {
    return { state: 'broken', shown, why: `is not JSON (${(e && e.message) || e})` }
  }
  const shape = 'is not the shape { roles: { <name>: { writes: <string>, agent: <boolean> } }, harnesses: [<string>] }'
  if (!d || typeof d !== 'object' || Array.isArray(d) || !d.roles || typeof d.roles !== 'object' || Array.isArray(d.roles)
    || !Array.isArray(d.harnesses) || !d.harnesses.every((h) => typeof h === 'string')) return { state: 'broken', shown, why: shape }
  for (const [n, r] of Object.entries(d.roles)) {
    if (!r || typeof r !== 'object' || Array.isArray(r) || typeof r.writes !== 'string' || typeof r.agent !== 'boolean') {
      return { state: 'broken', shown, why: `${shape}: role ${n} is not` }
    }
    // TOOL-aOrientedCast-11 S3: a role's `gates`, when present, is a list of leg names; so is its `subject-reads`,
    // the `input:` slots its subject arrives in (TOOL-dFurnishedOrders-37 S35). Absent reads as no subject slot.
    for (const key of ['gates', 'subject-reads']) {
      if (r[key] !== undefined && (!Array.isArray(r[key]) || !r[key].every((g) => typeof g === 'string'))) {
        return { state: 'broken', shown, why: `${shape}: role ${n}'s ${key} is not a list of strings` }
      }
    }
    // TOOL-dBoundRoles-6 S5: a role's `role-sha`, when present, is 12 lowercase hex digits.
    if (r['role-sha'] !== undefined && !(typeof r['role-sha'] === 'string' && /^[0-9a-f]{12}$/.test(r['role-sha']))) {
      return { state: 'broken', shown, why: `${shape}: role ${n}'s role-sha is not 12 lowercase hex digits` }
    }
  }
  // ...and the top-level `gates`, when present, is `{ manifest: <string|null> }`. Absent reads as no manifest.
  const gates = d.gates
  if (gates !== undefined && (!gates || typeof gates !== 'object' || Array.isArray(gates)
    || !(gates.manifest === null || typeof gates.manifest === 'string'))) {
    return { state: 'broken', shown, why: `${shape}: gates is not { manifest: <string|null> }` }
  }
  // TOOL-aGuardedEffort-1 S2: the top-level `effort`, when present, is a plain object whose four keys
  // are plain objects; spawn-guard.js's rule 8 reads it. Absent reads as null, which adds no rule there.
  const effort = d.effort
  const checkPlain = (v) => !!v && typeof v === 'object' && !Array.isArray(v)
  if (effort !== undefined && !(checkPlain(effort) && ['default', 'profiles', 'harnesses', 'unset'].every((k) => checkPlain(effort[k])))) {
    return { state: 'broken', shown, why: `${shape}: effort is not { default: {…}, profiles: {…}, harnesses: {…}, unset: {…} }` }
  }
  // TOOL-dBoundRoles-9 S3: the top-level `classes`, when present, maps each write class to its folder.
  const classes = d.classes
  if (classes !== undefined && !(checkPlain(classes) && Object.values(classes).every((v) => typeof v === 'string'))) {
    return { state: 'broken', shown, why: `${shape}: classes is not { <class>: <string> }` }
  }
  return { state: 'ok', shown, roles: d.roles, harnesses: d.harnesses, gates: gates || null, effort: effort || null, classes: classes || null }
}

/** The folder the roles kit renders agent types into, beside the index: `.claude/agents/`. */
const ROLE_AGENTS_DIR = ROLE_INDEX.replace(/[^/]+$/, 'agents/')

/**
 * TOOL-dBoundRoles-6 §4 "A governed tree": true when `.claude/agents/` at `top` holds a `.md` file whose
 * front matter, read by readFrontMatterKey, carries both `workflow` and `writes`, the two gov keys the
 * roles kit's renderer writes and Claude Code's own agent files never carry. Exported beside
 * loadRoleIndex, so spawn-guard.js reads it through this one reader. Asked only where the index is absent,
 * so a tree whose index was deleted while its renders remain is governed and refused, and a tree that
 * never adopted the roles kit keeps its no-arm verdict. A folder or file that does not read is not
 * governed. WHAT IT DOES NOT SEE: a tree whose index and every rendered agent file were both deleted.
 */
function checkRoleGoverned(top) {
  const fs = require('fs')
  const path = require('path')
  let names
  try { names = fs.readdirSync(path.join(top, ROLE_AGENTS_DIR)) } catch { return false }
  for (const n of names.filter((x) => x.toLowerCase().endsWith('.md')).sort()) {
    let text = null
    try { text = fs.readFileSync(path.join(top, ROLE_AGENTS_DIR, n), 'utf8') } catch { text = null }
    if (text !== null && readFrontMatterKey(text, 'workflow') !== null && readFrontMatterKey(text, 'writes') !== null) return true
  }
  return false
}

/**
 * Step 5a of the write gate (TOOL-dBoundRoles-6 S1): `{ deny }` when `rel`, the target's comparable
 * repo-relative path at `top`, is the role index, or the agent file `.claude/agents/<name>.md` of a
 * role the index at `top` names; null otherwise. Every writer is refused, a role agent and the main
 * loop alike: the renderer writes both, and its `--write` is the one door. An adopter's own file under
 * `.claude/agents/`, named by no index row, and any agent file while the index does not read as ok,
 * fall through to the steps after it.
 */
function checkRenderedRole(tool, targetC, rel, top) {
  const dir = ROLE_AGENTS_DIR.toLowerCase()
  let owned = rel === ROLE_INDEX.toLowerCase()
  if (!owned && rel.startsWith(dir) && rel.endsWith('.md') && !rel.slice(dir.length).includes('/')) {
    const index = loadRoleIndex(top)
    const name = rel.slice(dir.length, -'.md'.length)
    owned = index.state === 'ok' && Object.keys(index.roles).some((n) => n.toLowerCase() === name)
  }
  if (!owned) return null
  return { deny: loadMessages().renderRefusal('hooks.scratch-guard.role-writer.rendered', { tool, target: targetC }, __dirname) }
}

/**
 * The file as the tool would leave it, or null when that cannot be known. An `Edit` replaces its
 * `old_string` once, or everywhere under `replace_all`; an `old_string` the text does not hold, or
 * holds twice without `replace_all`, yields null. A `MultiEdit` applies its `edits` in order under
 * the same rule. A `Write` yields its `content`. A `NotebookEdit` yields null.
 */
function buildEditResult(text, tool, ti) {
  let edits
  if (tool === 'Write') return typeof ti.content === 'string' ? ti.content : null
  if (tool === 'Edit') edits = [ti]
  else if (tool === 'MultiEdit') edits = Array.isArray(ti.edits) ? ti.edits : []
  else return null
  if (edits.length === 0) return null
  let out = text
  for (const e of edits) {
    if (!e || typeof e.old_string !== 'string' || e.old_string === '' || typeof e.new_string !== 'string') return null
    const n = out.split(e.old_string).length - 1
    if (n === 0 || (n > 1 && e.replace_all !== true)) return null
    if (e.replace_all === true) { out = out.split(e.old_string).join(e.new_string); continue }
    const i = out.indexOf(e.old_string)
    out = out.slice(0, i) + e.new_string + out.slice(i + e.old_string.length)
  }
  return out
}

/**
 * S4's predicate: `after` differs from `before` in exactly one line, that line is the first one
 * opening `**Status:**` in both (the line readStatusCells reads), and of its `·`-split trimmed cells
 * only the first (the status) and the third (the date) moved. The first cell still reads
 * `**Status:**` and one word. Neither the word nor the date is graded: check 12 owns both.
 */
function checkStatusOnlyEdit(before, after) {
  const a = String(before).split(/\r?\n/)
  const b = String(after).split(/\r?\n/)
  if (a.length !== b.length) return false
  const moved = []
  for (let i = 0; i < a.length; i++) if (a[i] !== b[i]) moved.push(i)
  if (moved.length !== 1) return false
  const i = moved[0]
  if (a.findIndex((l) => l.startsWith('**Status:**')) !== i || b.findIndex((l) => l.startsWith('**Status:**')) !== i) return false
  const ca = a[i].split('·').map((c) => c.trim())
  const cb = b[i].split('·').map((c) => c.trim())
  if (ca.length !== cb.length || cb.length < 3) return false
  for (let k = 1; k < cb.length; k++) if (k !== 2 && ca[k] !== cb[k]) return false
  return /^\*\*Status:\*\*\s*\S+$/.test(cb[0])
}

/** The memory-root token a class folder of the index's `classes` map carries, as the roles kit spells it. */
const MEMORY_ROOT_TOKEN = '{{MEMORY_ROOT}}'
/** The placeholder a class folder carries for one build's segment. */
const SLUG_PLACEHOLDER = '<slug>'

/**
 * TOOL-dBoundRoles-9 S4: whether `rel`, a target's comparable repo-relative path, lies in class `cls`'s
 * folder as the index's `classes` map spells it. `{{MEMORY_ROOT}}` reads as the conf's `memRoot`,
 * normalised as checkUnarmed normalises it; `<slug>` matches exactly one non-empty segment; a trailing
 * `/` means the folder and everything under it, and a folder without one matches that path alone. A
 * class the map does not spell, or no map, matches nothing. Never asked about `product`, whose value
 * names the conf key holding its paths: step 6 places a product target through `ROUTED_PATHS`.
 */
function checkWriteClass(rel, cls, index, memRoot) {
  const folder = index && index.classes && typeof index.classes[cls] === 'string' ? index.classes[cls] : ''
  if (!folder) return false
  const mem = buildComparablePath(String(memRoot || '').trim()).replace(/^\.\//, '')
  const under = folder.endsWith('/')
  const spelled = buildComparablePath(folder.split(MEMORY_ROOT_TOKEN + '/').join(mem === '.' ? '' : mem + '/').split(MEMORY_ROOT_TOKEN).join(mem))
  const want = spelled.split('/')
  const got = String(rel).split('/')
  if (under ? got.length < want.length : got.length !== want.length) return false
  return want.every((s, i) => (s === SLUG_PLACEHOLDER ? got[i] !== '' : s === got[i]))
}

/**
 * TOOL-dBoundRoles-9 S6: whether a role declaring `writes` may write a target of class `cls` — `spec`,
 * `product`, `review` or `other`, a path in none of the three. Pure: it reads no file. A spec or
 * product target admits only its own class; a review target admits every class but `none`; any other
 * target admits every class but `none` and `review`. Steps 6a, 6b and 9a ask it, and the shell arm
 * asks the same question through it.
 */
function checkRoleClass(writes, cls) {
  if (cls === 'spec' || cls === 'product') return writes === cls
  if (cls === 'review') return writes !== 'none'
  return writes !== 'none' && writes !== 'review'
}

/** S6: the role refusal — target, class, writer, the roles the index admits, the index, the route to a role. */
function renderRoleDeny(cls, index, writers, w) {
  const { renderRefusal, renderMessage } = loadMessages()
  const r = w.agentType && Object.prototype.hasOwnProperty.call(index.roles, w.agentType) ? index.roles[w.agentType] : null
  const writer = !w.agentType ? renderMessage('hooks.scratch-guard.role-writer.main-loop', {}, __dirname)
    : !r ? renderMessage('hooks.scratch-guard.role-writer.unnamed', { type: w.agentType }, __dirname)
      : r.agent !== true ? renderMessage('hooks.scratch-guard.role-writer.not-agent', { role: w.agentType }, __dirname)
        : renderMessage('hooks.scratch-guard.role-writer.role', { role: w.agentType, writes: r.writes }, __dirname)
  return renderRefusal('hooks.scratch-guard.role-writer.writer', {
    tool: w.tool, target: w.target, class: cls, writer, index: index.shown,
    routes: writers.map((n) => `${n}: handoff.py render --role ${n} --build ${w.slug || '<slug>'} --part pointer`).join('\n'),
    flip: cls === 'spec' ? renderMessage('hooks.scratch-guard.role-writer.spec-flip', {}, __dirname) : '',
  }, __dirname)
}

/** Step 6b's refusal (TOOL-dBoundRoles-9 S7): target, class, role and its `writes`, and each remedy's actor. */
function renderClassDeny(cls, index, r, w, memRoot) {
  const { renderRefusal, renderMessage } = loadMessages()
  const mem = buildComparablePath(String(memRoot || '').trim()).replace(/^\.\//, '')
  const folder = String(index.classes && index.classes.review || '').split(MEMORY_ROOT_TOKEN + '/').join(mem === '.' ? '' : mem + '/')
  const rule = r.writes === 'none' ? renderMessage('hooks.scratch-guard.role-writer.writes-none', { role: w.agentType }, __dirname)
    : renderMessage('hooks.scratch-guard.role-writer.writes-review', { role: w.agentType, folder, index: index.shown }, __dirname)
  const covers = Object.keys(index.roles).filter((n) => index.roles[n].agent === true && checkRoleClass(index.roles[n].writes, cls)).sort()
  return renderRefusal('hooks.scratch-guard.role-writer.class', {
    tool: w.tool, target: w.target, class: cls, rule, covers: covers.join(', '),
    caller: r.writes === 'review' ? renderMessage('hooks.scratch-guard.role-writer.review-dir', {}, __dirname) : '',
  }, __dirname)
}

/**
 * Steps 6a, 6b and 9a: the role verdict on a write of class `cls` ('spec', 'product', or step 6b's
 * 'review' or 'other'). null admits, `{ deny }` refuses. `w` carries `tool`, `ti` (the tool_input),
 * `native` (the target on disk), `target` (its comparable form), `agentType`, `slug`, `routed` (the
 * comparable spec paths the session card's `## route` names), `top` (the target's toplevel) and, for
 * step 6b, `memRoot`. An absent index admits, unless the tree is governed (checkRoleGoverned,
 * TOOL-dBoundRoles-6 S3), which refuses; a broken one refuses. Step 6b then reads the payload's role:
 * one the index does not name, or names `agent: false`, admits; a `review` role refuses, naming the
 * re-render, where the index's `classes` spells no review folder; else checkRoleClass decides. For a
 * spec or product write, no `agent`-true role with `writes = cls` refuses as UNARMED; a role in the
 * class admits. Last, and for a spec only, S4's status flip admits from the main loop on any spec and
 * from a `product` role on a routed one.
 */
function checkRoleWrite(cls, index, w) {
  const { renderRefusal } = loadMessages()
  const at = { tool: w.tool, target: w.target, class: cls }
  if (index.state === 'absent') {
    if (!checkRoleGoverned(w.top)) return null
    return { deny: renderRefusal('hooks.scratch-guard.role-writer.index-absent', { ...at, index: index.shown }, __dirname) }
  }
  if (index.state === 'broken') {
    return { deny: renderRefusal('hooks.scratch-guard.role-writer.index-broken', { ...at, index: index.shown, why: index.why }, __dirname) }
  }
  if (cls === 'review' || cls === 'other') {
    // Step 6b (TOOL-dBoundRoles-9 S5): the `none` and `review` classes; every other role reads as at base.
    const r = Object.prototype.hasOwnProperty.call(index.roles, w.agentType) ? index.roles[w.agentType] : null
    if (!r || r.agent !== true) return null
    if (r.writes === 'review' && !(index.classes && typeof index.classes.review === 'string')) {
      return { deny: renderRefusal('hooks.scratch-guard.role-writer.review-unplaced', { ...at, role: w.agentType, index: index.shown }, __dirname) }
    }
    return checkRoleClass(r.writes, cls) ? null : { deny: renderClassDeny(cls, index, r, w, w.memRoot) }
  }
  const writers = Object.keys(index.roles).filter((n) => index.roles[n].agent === true && checkRoleClass(index.roles[n].writes, cls)).sort()
  if (writers.length === 0) {
    return { deny: renderRefusal('hooks.scratch-guard.role-writer.unarmed', { ...at, index: index.shown }, __dirname) }
  }
  if (w.agentType && writers.includes(w.agentType)) return null
  if (cls === 'spec') {
    const r = w.agentType && Object.prototype.hasOwnProperty.call(index.roles, w.agentType) ? index.roles[w.agentType] : null
    const builder = r && r.agent === true && r.writes === 'product' && w.routed.includes(w.target)
    if (!w.agentType || builder) {
      let before = null
      try { before = require('fs').readFileSync(w.native, 'utf8') } catch { before = null }
      const after = before === null ? null : buildEditResult(before, w.tool, w.ti)
      if (after !== null && checkStatusOnlyEdit(before, after)) return null
    }
  }
  return { deny: renderRoleDeny(cls, index, writers, w) }
}

// ---- the red-fix lane (TOOL-aNimbleMend-8) ------------------------------------------------------

/** The bar runner's ledger under a worktree's own git dir; the runner's `RG_GIT_DIR` holds it. */
const GATE_LEDGER_FILE = 'gate-ledger.tsv'

/**
 * The names of the legs the gate ledger under `gitDir` records red ON THIS BRANCH'S PRESENT STATE,
 * in ledger order (TOOL-aNimbleMend-14). The runner carries forward every row a run did not
 * measure, so a row is bounded by its own head field, never by its status alone. A row is open
 * when all four hold, tested in this order:
 *  - form: nine or more tab-separated fields, the third `fail` or `timeout`. A legacy five-field
 *    row, a short row and an `ok` or `retried` row are not open.
 *  - head shape: the ninth field is a full hex sha.
 *  - manifest: the first field is the `name` of a row of the JSON list the conf key `LEG_MANIFEST`
 *    of `<top>/.memory-tree.conf` names, read from the working tree. A blank or absent key reads
 *    as the commit grader reads it (TOOL-aNimbleMend-15 S7): `gate-legs.json` beside the run-gates
 *    kit `resolveKitDir` finds from this hook's own directory, and only where that file sits
 *    inside `top`. No `chunk`, `subject` or `pass_leg` is tested, so a held leg stays eligible.
 *  - head place: the ninth field is `HEAD` of `top`, or a commit `git rev-list HEAD --not <landed>`
 *    prints there, `<landed>` being the policy helper's `readLandedRevision(top)`. The landed read
 *    and the `rev-list` run only where a candidate's head differs from `HEAD`.
 * Every failure closes the lane and none throws: an empty `gitDir` or `top`, an absent or unreadable
 * ledger, a blank or absent key with no run-gates kit resolved or its manifest outside `top`, a
 * manifest that is unreadable, unparsable or no list, and an
 * unreadable `HEAD` each answer the empty list; no policy helper, a refused landed read and a failed
 * `rev-list` leave only the rows at `HEAD` open.
 */
function readOpenReds(gitDir, top) {
  if (!gitDir || !top) return []
  const fs = require('fs')
  const path = require('path')
  let text
  try { text = fs.readFileSync(path.join(gitDir, GATE_LEDGER_FILE), 'utf8') } catch { return [] }
  let rows = []
  for (const l of text.split('\n')) {
    // Split on the tab and count: the row's empty fields are kept, so the head stays the ninth.
    const f = l.replace(/\r$/, '').split('\t')
    if (f.length >= 9 && (f[2] === 'fail' || f[2] === 'timeout') && /^[0-9a-f]{40,64}$/.test(f[8])) rows.push({ name: f[0], head: f[8] })
  }
  if (rows.length === 0) return []
  let legs
  try {
    const rel = (readConfKey(fs.readFileSync(path.join(top, ROUTE_CONF), 'utf8'), 'LEG_MANIFEST') || '').trim()
    let file = rel ? path.join(top, buildNativePath(rel)) : ''
    if (!rel) {
      // A BLANK KEY (TOOL-aNimbleMend-15 S7), read as the commit grader's `resolve_leg_manifest` reads
      // it: `gate-legs.json` beside the run-gates kit this install holds, and only inside `top`. The
      // resolver throws where no such kit resolves, which the catch below answers.
      file = path.join(path.dirname(resolveKitDir('run-gates', 'run-gates.sh', __dirname)), 'gate-legs.json')
      const real = buildComparablePath(resolveRealPath(file))
      const root = buildComparablePath(resolveRealPath(top))
      if (!real || !root || real === root || !checkUnderRoot(real, root)) return []
    }
    const doc = JSON.parse(fs.readFileSync(file, 'utf8'))
    if (!Array.isArray(doc)) return []
    legs = new Set(doc.map((r) => (r && typeof r === 'object' ? r.name : null)).filter((n) => typeof n === 'string'))
  } catch { return [] }
  rows = rows.filter((r) => legs.has(r.name))
  if (rows.length === 0) return []
  const { spawnSync } = require('child_process')
  const runGit = (args) => {
    try { return spawnSync('git', args, { cwd: top, encoding: 'utf8', timeout: 20000, windowsHide: true }) } catch { return { status: 1, stdout: '' } }
  }
  const h = runGit(['rev-parse', '--verify', '-q', 'HEAD'])
  const head = h.status === 0 ? String(h.stdout || '').trim() : ''
  if (!head) return []
  const unlanded = new Set()
  if (rows.some((r) => r.head !== head)) {
    try {
      const helper = resolvePolicyHelper()
      const landed = helper && fs.existsSync(helper) ? require(helper).readLandedRevision(top) : ''
      if (/^[0-9a-f]{40,64}$/.test(landed)) {
        const r = runGit(['rev-list', 'HEAD', '--not', landed])
        if (r.status === 0) for (const sha of String(r.stdout || '').split(/\r?\n/)) if (sha) unlanded.add(sha)
      }
    } catch { unlanded.clear() }
  }
  return rows.filter((r) => r.head === head || unlanded.has(r.head)).map((r) => r.name)
}

/**
 * S2: the lane's one decision, first match wins. `w` carries `agentType`, `index` as loadRoleIndex
 * returns it, `governed` as checkRoleGoverned answers for an absent index, `lane` as `{ on, why }`
 * and `reds` as readOpenReds returns them. `{ witness }` admits, null leaves the refusal standing.
 *  1. `lane.on` is not true → null
 *  2. `reds` is empty → null
 *  3. the index is broken, or absent in a governed tree (TOOL-dBoundRoles-6 S3) → null
 *  4. `agentType` is empty, the main loop → witness
 *  5. the index is absent, in a tree that is not governed → witness
 *  6. `agentType` names an `agent`-true role declaring `writes = product` → witness
 *  7. anything else, the untyped harness agent included → null
 * It does not ask whether the write fixes the red: any product path is admitted while a leg is open.
 * The caller asks it TWICE (TOOL-aNimbleMend-15): first with `lane.on` taken as true, over the reds
 * and the index alone, so steps 2 to 7 decide before the key is read; then, only where that
 * admitted, with the lane as the key answered it, where step 1 decides.
 */
function checkRedLane(w) {
  if (!w.lane || w.lane.on !== true) return null
  if (!Array.isArray(w.reds) || w.reds.length === 0) return null
  if (!w.index || w.index.state === 'broken' || (w.index.state === 'absent' && w.governed === true)) return null
  const r = w.index.state === 'ok' && w.agentType && Object.prototype.hasOwnProperty.call(w.index.roles, w.agentType) ? w.index.roles[w.agentType] : null
  if (w.agentType && w.index.state !== 'absent' && !(r && r.agent === true && r.writes === 'product')) return null
  return { witness: `red-fix lane admits this write — open red leg(s): ${w.reds.join(', ')}; its commit owes a \`Red-fix: <leg>\` trailer beside \`Pass: none\`${w.lane.why ? ` · ${w.lane.why}` : ''}` }
}

/**
 * The lane's ONE READING (TOOL-dSettledFork-3 S1), which checkRouted asks on a product refusal and
 * checkFreeRoutes on a path at `item — none`, so the two cannot answer differently. `hit` is
 * resolveToplevel's answer for the tree. Returns `{ admit, why }`: checkRedLane's `{ witness }` or
 * null, and the one line a refused or unknown key owes, '' otherwise.
 */
function readRedLane(hit, agentType) {
  const path = require('path')
  const top = hit.toplevel
  // The worktree's OWN git dir, where the runner wrote, never the common dir.
  let gitDir = hit.gitPath
  if (hit.isFile) {
    let m = null
    try { m = /gitdir:\s*(.+)/.exec(require('fs').readFileSync(hit.gitPath, 'utf8')) } catch { m = null }
    gitDir = m ? path.resolve(top, m[1].trim()) : ''
  }
  // THE CHEAP TESTS FIRST (TOOL-aNimbleMend-15 S14). The ledger and the role index are files; the key is
  // a policy read that spawns git. So checkRedLane is asked once with the lane taken as on: with no red
  // open, a broken index or a writer its steps 4 to 6 would not admit, the key is never read, which is
  // every refusal of a tree with no open red.
  const reds = readOpenReds(gitDir, top)
  const index = loadRoleIndex(top)
  const governed = index.state === 'absent' && checkRoleGoverned(top)
  if (!checkRedLane({ agentType, index, governed, lane: { on: true, why: '' }, reds })) return { admit: null, why: '' }
  const read = readPolicyValue('bar.inline-red-fixes', top)
  const v = read.value
  const lane = read.absent ? { on: true, why: 'NOTE — no policy kit resolves beside this hook, so bar.inline-red-fixes reads on' }
    : read.refused !== undefined ? { on: false, why: read.refused }
      : v === 'on' ? { on: true, why: '' } : v === 'off' ? { on: false, why: '' }
        : { on: false, why: `bar.inline-red-fixes reads ${JSON.stringify(v)}, neither on nor off, so the red-fix lane is closed` }
  return { admit: checkRedLane({ agentType, index, governed, lane, reds }), why: lane.on ? '' : lane.why }
}

/**
 * One policy key of the repository at `top`, read in process (KICK-dKeptSession-8 S5): `{ value }`
 * from the policy kit's `readPolicy`, the helper this file's resolvePolicyHelper names;
 * `{ absent: true }` where that names no file; `{ refused: <the throw's first line> }` on any throw.
 * The ONE inline read of a key in this file: the red-fix lane and the actions.free arm each map the
 * three answers to their own fallback. It never throws.
 */
function readPolicyValue(key, top) {
  const fs = require('fs')
  try {
    const helper = resolvePolicyHelper()
    if (!helper || !fs.existsSync(helper)) return { absent: true }
    return { value: require(helper).readPolicy(key, { repo: top }).value }
  } catch (e) {
    return { refused: String((e && e.message) || e).split(/\r?\n/)[0] }
  }
}

/**
 * The policy file's arm (TOOL-dDeclaredLoop-2 S10): a deny when `target` is the policy file of the
 * repository at `top`, the path the policy kit's policy-mirror.js exports as POLICY_REL, found through
 * this file's resolvePolicyHelper; null otherwise, and null with no policy kit beside the hook. A
 * target that is no `.toml` file reads nothing. The policy file has one door, the loop kit's
 * policy_edit.py, which checks the value, writes the change record and stages both; the pre-commit
 * guard judges the commit.
 */
function checkPolicyFile(tool, target, top) {
  const fs = require('fs')
  const path = require('path')
  if (path.extname(target).toLowerCase() !== '.toml') return null
  const helper = resolvePolicyHelper()
  if (!helper || !fs.existsSync(helper)) return null
  const rel = require(helper).POLICY_REL
  if (typeof rel !== 'string' || buildComparablePath(target) !== buildComparablePath(path.join(top, buildNativePath(rel)))) return null
  return { deny: loadMessages().renderRefusal('hooks.scratch-guard.policy-file', { tool, file: rel }, __dirname) }
}

/**
 * The target's REAL place (TOOL-aRoutedQuill-12 S4): <native> resolved against <cwd> where it is
 * relative, then the realpath of its deepest existing ancestor with the not-yet-existing tail
 * appended, so a product file reached through a junction or a symlink is placed, and gated, like its
 * repository spelling. checkRouted and checkShellWrites place a target through it alike.
 */
function resolveTargetPlace(native, cwd) {
  const fs = require('fs')
  const path = require('path')
  let target = cwd ? path.resolve(buildNativePath(cwd), native) : path.resolve(native)
  for (let head = target, tail = ''; ;) {
    if (fs.existsSync(head)) { target = path.join(resolveRealPath(head) || head, tail); break }
    const up = path.dirname(head)
    if (up === head) break
    tail = tail ? path.join(path.basename(head), tail) : path.basename(head)
    head = up
  }
  return target
}

/**
 * TOOL-dBoundRoles-7 S5: the first of <entries>, a list in the `ROUTED_PATHS` grammar, that covers
 * <rel>, a comparable repo-relative path, or undefined. An entry ending in a slash covers the folder
 * and everything under it, by whole segment; any other entry covers that exact path; a leading `./`
 * is dropped. checkRouted's product class and the work order's allowance read this one matcher.
 */
function checkRoutedEntry(rel, entries) {
  return entries.find((e) => {
    const c = buildComparablePath(e).replace(/^\.\//, '')
    return /[\\/]$/.test(e) ? checkUnderRoot(rel, c) : rel === c
  })
}

/**
 * THE ONE EVALUATION ORDER of the write gate. Returns null to print nothing, `{ witness }` to allow
 * with one stderr line, `{ deny }` to refuse.
 *  1. `tool_name` outside WRITE_TOOLS → null
 *  2. no non-empty `file_path` / `notebook_path`, or a relative one with no payload `cwd` → deny
 *  3. session repository = common dir of `CLAUDE_PROJECT_DIR`, else of `cwd`; no `.git` above the
 *     target, no session repository, or a target common dir that differs → null
 * 3a. the policy file of that repository, with a policy kit beside the hook (checkPolicyFile) → deny
 *     naming policy_edit.py, before the conf is read, so an unarmed or absent conf does not open it
 *  4. `<target toplevel>/.memory-tree.conf` absent → witness; present and unreadable → deny
 *  5. UNARMED (checkUnarmed) → null when the target is the conf, else deny
 * 5a. the role index `.claude/roles.json`, or the agent file `.claude/agents/<name>.md` of a role that
 *     index names (checkRenderedRole, TOOL-dBoundRoles-6 S1) → deny naming render_agents.py --write,
 *     for every writer; an adopter's own agent file, named by no index row, goes on to step 6
 *  6. the target's CLASS: product when it falls under a ROUTED_PATHS entry; spec when its path
 *     opens `<MEMORY_ROOT>/builds/<one segment>/spec/`; else neither → step 6b.
 * 6b. neither (TOOL-dBoundRoles-9 S5): no `agent_type` → null, the main loop reading no index; else
 *     checkRoleWrite over loadRoleIndex(top), the class `review` where checkWriteClass places the
 *     target in the index's `classes.review` folder, else `other`: absent → null, or deny where the
 *     tree is governed; broken → deny; a type the index does not name, or names `agent: false` →
 *     null; a `review` role and no `classes.review` → deny naming the re-render; else
 *     checkRoleClass(role.writes, class): `none` refuses everywhere, `review` admits its folder
 *     alone, `spec`, `product` and `records` admit as at base
 * 6a. spec → checkRoleWrite('spec') over loadRoleIndex(top): absent → null, or deny where the tree
 *     is governed (checkRoleGoverned, TOOL-dBoundRoles-6 S3); broken → deny; no
 *     `agent`-true role with `writes = spec` → deny, UNARMED; the payload's `agent_type` names such a
 *     role → null; a status-and-date-only flip (checkStatusOnlyEdit) from the main loop, or from a
 *     `product` role on a spec its card's `## route` names → null; else deny
 *  7. product, and `session_id` missing or no card for it under the common dir → deny, absent
 *  8. no `## route`, or no `- unit:` line in it → deny, unrouted
 *  9. a routed unit BUILDABLE (checkBuildable) → step 9a; else step 9b
 * 9b. the dispatch fallback (TOOL-aSmoothedDispatch-6): readDispatchedUnits reads the dispatch rows of
 *     RUN_STATE_FILE in the folder of the build the route's `- build:` line names; each unit those
 *     rows name that the card does not route is judged by checkBuildable against the spec under that
 *     build's `spec/` whose H1 names it, and the first buildable one → step 9a. None → deny listing
 *     each card unit's reason, plus one line naming the run-state file and its dispatched-unit count
 *     when it records any. It does not ask whether the pass committed: a pass's spec goes terminal in
 *     its own pass commit, so a pass committed with its spec left INPROGRESS keeps admitting; and a
 *     hand-appended row is read like the driver's.
 * 9a. checkRoleWrite('product'): absent → null, or deny in a governed tree; broken → deny; no `agent`-true role with
 *     `writes = product` → deny, UNARMED; the payload's `agent_type` names such a role → null; else
 *     deny. The route arm runs first and never instead: a builder with no buildable route meets
 *     step 7, 8 or 9b's refusal word for word.
 * 10. the red-fix lane (TOOL-aNimbleMend-8), on a product-class refusal from step 7, 8, 9b or 9a
 *     and on nothing else: read the gate ledger's open reds (readOpenReds over the worktree's git
 *     dir and toplevel: a row counts only at `HEAD` or at an unlanded ancestor of it, for a leg of
 *     `LEG_MANIFEST`, TOOL-aNimbleMend-14) and the role index FIRST. With no red open, a broken
 *     index or an absent one in a governed tree (TOOL-dBoundRoles-6 S3), or a writer checkRedLane's
 *     steps 4 to 6 would not admit, the refusal stands as
 *     composed and the lane key is not read (TOOL-aNimbleMend-15). Only then read the lane key
 *     `bar.inline-red-fixes`, and return checkRedLane's witness, or the refusal as composed. A key
 *     read that refused or answered another value appends its one line to the refusal, and only
 *     where a red is open and the writer is admissible; under `off` the refusal is byte for byte
 *     the one composed. An admitted write and every non-product write read neither.
 * No `agent_id` exemption: a subagent's write is judged by the same order (S7).
 */
function checkRouted(data, env) {
  const fs = require('fs')
  const path = require('path')
  if (!WRITE_TOOLS.includes(data.tool_name)) return null
  const tool = data.tool_name
  const ti = data.tool_input && typeof data.tool_input === 'object' ? data.tool_input : {}
  const raw = [ti.file_path, ti.notebook_path].find((v) => typeof v === 'string' && v !== '')
  const cwd = typeof data.cwd === 'string' && data.cwd !== '' ? data.cwd : ''
  const { renderRefusal, renderMessage } = loadMessages()
  if (raw === undefined) {
    return { deny: renderRefusal('hooks.scratch-guard.payload-target.no-target', { tool }, __dirname) }
  }
  const native = buildNativePath(raw)
  if (!path.isAbsolute(native) && !cwd) {
    return { deny: renderRefusal('hooks.scratch-guard.payload-target.relative', { tool, target: raw }, __dirname) }
  }
  const target = resolveTargetPlace(native, cwd)
  const sessionStart = env.CLAUDE_PROJECT_DIR || cwd
  if (!sessionStart) return null
  const session = resolveComparableCommon(path.resolve(buildNativePath(sessionStart)))
  const mine = resolveComparableCommon(target)
  if (!session.key || !mine.key || session.key !== mine.key) return null
  const top = mine.hit.toplevel
  const policyFile = checkPolicyFile(tool, target, top)
  if (policyFile) return policyFile
  const confPath = path.join(top, ROUTE_CONF)
  const confShown = buildComparablePath(confPath)
  let confBytes
  try {
    confBytes = fs.readFileSync(confPath, 'utf8')
  } catch (e) {
    if (e && e.code === 'ENOENT') return { witness: `write gate not armed — no ${ROUTE_CONF} at ${buildComparablePath(top)}` }
    return { deny: renderRefusal('hooks.scratch-guard.write-gate-conf.unreadable', { conf: confShown, why: (e && e.code) || e, tool }, __dirname) }
  }
  const targetC = buildComparablePath(target)
  const memRoot = readConfKey(confBytes, 'MEMORY_ROOT')
  const routed = readConfKey(confBytes, 'ROUTED_PATHS')
  const unarmed = checkUnarmed(memRoot, routed)
  if (unarmed) {
    if (targetC === confShown) return null
    return { deny: renderRefusal('hooks.scratch-guard.write-gate-conf.unarmed', { conf: confShown, why: unarmed }, __dirname) }
  }
  const rel = targetC.slice(buildComparablePath(top).length + 1)
  const rendered = checkRenderedRole(tool, targetC, rel, top)
  if (rendered) return rendered
  const entry = checkRoutedEntry(rel, routed.trim().split(/\s+/))
  const sid = data.session_id ? String(data.session_id) : ''
  const agentType = typeof data.agent_type === 'string' ? data.agent_type : ''
  if (entry === undefined) {
    // Step 6: the spec class, on the comparable form, MEMORY_ROOT normalized as checkUnarmed does it.
    const mem = buildComparablePath(memRoot.trim()).replace(/^\.\//, '')
    const pre = (mem === '.' ? '' : mem + '/') + 'builds/'
    if (!rel.startsWith(pre) || !/^[^/]+\/spec\/./.test(rel.slice(pre.length))) {
      // Step 6b (TOOL-dBoundRoles-9 S5): neither product nor spec. The main loop reads no index.
      if (!agentType) return null
      const index = loadRoleIndex(top)
      const cls = index.state === 'ok' && checkWriteClass(rel, 'review', index, memRoot) ? 'review' : 'other'
      return checkRoleWrite(cls, index, { tool, ti, native: target, target: targetC, agentType, slug: '', routed: [], top, memRoot })
    }
    // The slug keeps its case: the same segment of the target's own spelling.
    const slug = path.relative(top, target).replace(/\\/g, '/').split('/')[pre.split('/').length - 1] || ''
    const cardText = sid ? readCard(mine.common, sid).text : null
    const routed = extractRouteUnits(cardText).units.filter((u) => u.spec).map((u) => buildComparablePath(path.join(top, buildNativePath(u.spec))))
    return checkRoleWrite('spec', loadRoleIndex(top), { tool, ti, native: target, target: targetC, agentType, slug, routed, top })
  }
  // Step 10: the red-fix lane, asked with a product-class verdict already composed. An admit passes
  // through untouched, so the key and the ledger are read on a refusal only.
  const checkLane = (verdict) => {
    if (!verdict || !verdict.deny) return verdict
    const lane = readRedLane(mine.hit, agentType)
    if (lane.admit) return lane.admit
    const [body, rule] = extractRuleLine(verdict.deny)
    return lane.why ? { deny: `${body}${lane.why}\n${rule}` } : verdict
  }
  const at = { tool, target: targetC, entry, conf: confShown }
  const card = sid ? readCard(mine.common, sid) : null
  if (!card || card.text === null) {
    const command = `manifest-check.sh --card --write --session ${sid || '<session id>'}`
    return checkLane({ deny: card ? renderRefusal('hooks.scratch-guard.routed-path.no-card', { ...at, card: card.shown, session: sid, command }, __dirname)
      : renderRefusal('hooks.scratch-guard.routed-path.no-session', { ...at, command }, __dirname) })
  }
  const route = extractRouteUnits(card.text)
  if (!route.seen || route.units.length === 0) {
    const command = `manifest-check.sh --card --append --session ${sid}`
    return checkLane({ deny: route.seen ? renderRefusal('hooks.scratch-guard.routed-path.no-unit', { ...at, card: card.shown, command }, __dirname)
      : renderRefusal('hooks.scratch-guard.routed-path.no-route', { ...at, card: card.shown, command }, __dirname) })
  }
  // Step 9a: the route admits; the writer's role decides. The slug is the unit id's middle.
  const checkUnitWrite = (u) => {
    const slug = (/^[A-Za-z]+-(.+)-\d+$/.exec(u.unit) || [])[1] || route.build
    return checkRoleWrite('product', loadRoleIndex(top), { tool, ti, native: target, target: targetC, agentType, slug, routed: [], top })
  }
  const reasons = []
  for (const u of route.units) {
    const why = checkBuildable(u, route.build, top, memRoot.trim(), confBytes)
    if (!why) return checkLane(checkUnitWrite(u))
    reasons.push(`  ${u.unit}: ${why}`)
  }
  // Step 9b: the units the build's run-state file records as dispatched, minus the card's own.
  const dispatched = readDispatchedUnits(top, memRoot.trim(), route.build)
  const onCard = new Set(route.units.map((u) => u.unit))
  for (const u of dispatched.units) {
    if (!onCard.has(u.unit) && !checkBuildable(u, route.build, top, memRoot.trim(), confBytes)) return checkLane(checkUnitWrite(u))
  }
  if (dispatched.units.length > 0) {
    reasons.push(renderMessage('hooks.scratch-guard.routed-path.dispatched', { file: dispatched.file, count: dispatched.units.length, build: route.build }, __dirname))
  }
  return checkLane({ deny: renderRefusal('hooks.scratch-guard.routed-path.unbuildable', { ...at, card: card.shown, reasons: reasons.join('\n') }, __dirname) })
}

// ---- the shell-write arm (TOOL-dBoundRoles-7) ---------------------------------------------------

/**
 * The shape an agent id and a Workflow run id must hold to reach a path, the Claude Code session directory's
 * folder of Workflow runs, and that directory's derivation (TOOL-dBoundRoles-43 S57): ONE home each, which
 * format-guard.js imports and readWorkOrderAllowance reads, so the layout is typed once.
 */
const RUN_ID_RE = /^[A-Za-z0-9_-]{1,64}$/
const WORKFLOW_RUNS_DIR = 'workflows'
/** The session directory beside a session transcript: its path, native form, without the `.jsonl` suffix. */
function resolveSessionDir(transcriptPath) {
  return buildNativePath(String(transcriptPath).replace(/\.jsonl$/i, ''))
}
/**
 * A write target that names a real device and no file (TOOL-dSettledFork-7 S1): exactly `/dev/null`,
 * `/dev/stdout`, `/dev/stderr`, `/dev/tty` and `/dev/fd/<digits>`, lower case since `/DEV/NULL` is a
 * file on Linux, and `nul` or `con` in any case with no separator, as Windows reads them. Its two
 * readers, checkFreeRoutes and checkShellWrites, set a match aside before placing it. Every other
 * target, `/dev/zero`, `/dev/tcp/<host>/<port>` and one holding a `..` segment such as `/dev/../<path>`
 * among them, is placed and judged, so a spelling the set misses errs toward a refusal.
 */
const DEVICE_NAME = /^(?:[Nn][Uu][Ll]|[Cc][Oo][Nn]|\/dev\/(?:null|stdout|stderr|tty|fd\/[0-9]+))$/
/** The bound on the agent transcript's first record the allowance read takes, in bytes (TOOL-dBoundRoles-43 S39). */
const TRANSCRIPT_READ_BOUND = 8 * 1024 * 1024

/**
 * The `## Task` section: from the first line that is exactly `## Task` to the end of the text, CRLF
 * folded to LF, or null. The renderer's span (`handoff.py`'s `check` hashes the same bytes). Walked
 * by line, not by a multiline `$`, which in JS also matches before a lone CR and in Python does not.
 */
function extractTaskSection(text) {
  const t = String(text).replace(/\r\n/g, '\n')
  let at = 0
  for (const line of t.split('\n')) {
    if (line === '## Task') return t.slice(at)
    at += line.length + 1
  }
  return null
}

/** The first twelve lowercase hex digits of the SHA-256 of a section's UTF-8 bytes. */
function buildTaskDigest(section) {
  return require('crypto').createHash('sha256').update(String(section), 'utf8').digest('hex').slice(0, 12)
}

/**
 * TOOL-aCountedHours-25 S3: the `## Task` section a pointer prompt's marker names, `{ section, from }`, `from` the
 * prompt file, read under the checkout above each of <starts> in turn; the first whose digest is the marker's
 * `task-sha`, so a file edited after the spawn answers nothing. null where none does. Never throws.
 */
function readPointedTask(marker, starts) {
  const path = require('path')
  for (const start of starts) {
    const hit = typeof start === 'string' && start ? resolveToplevel(path.resolve(buildNativePath(start))) : null
    if (!hit) continue
    const file = path.join(hit.toplevel, marker.path)
    let section = null
    try { section = extractTaskSection(require('fs').readFileSync(file, 'utf8')) } catch { section = null }
    if (section !== null && buildTaskDigest(section) === marker.taskSha) return { section, from: buildComparablePath(file) }
  }
  return null
}

/**
 * The prompt an agent was started with, read from its transcript, where spawn-guard.js's rule 6 verified it
 * against its prompt file byte for byte (TOOL-aCountedHours-29, one reader for readWorkOrderAllowance,
 * checkFrameOrder and readWorkOrderText). The transcript is
 * `<session dir>/subagents/agent-<agent_id>.jsonl`, else `<session dir>/subagents/workflows/<run id>/
 * agent-<agent_id>.jsonl` for the first run id in name order holding one, the session dir being
 * resolveSessionDir's; `agent_id` and each run id reach a path only in RUN_ID_RE's shape. Its first JSONL
 * line is read whole, up to TRANSCRIPT_READ_BOUND bytes, and must parse as a `user` record, whose content is
 * the prompt (TOOL-dBoundRoles-43 S39). `{ prompt, first, from }`, `first` its first line by the expression of
 * spawn-guard.js's checkHandoffSpawn, CRLF folded, the ends trimmed and the line's trailing whitespace dropped, and
 * `from` the transcript; `{ deny }` for a first record past the bound or one that does not parse (S39); `{ why }` for
 * no transcript or no user first record. Never throws on a missing file.
 */
function readAgentPrompt(data) {
  const fs = require('fs')
  const path = require('path')
  const tp = typeof data.transcript_path === 'string' ? data.transcript_path : ''
  if (!tp.endsWith('.jsonl')) return { why: 'the payload carries no transcript_path naming a .jsonl file' }
  const aid = typeof data.agent_id === 'string' ? data.agent_id : ''
  if (!RUN_ID_RE.test(aid)) return { why: `the payload's agent_id ${JSON.stringify(aid.slice(0, 80))} is not in the shape ${RUN_ID_RE}` }
  const sub = path.join(resolveSessionDir(tp), 'subagents')
  const name = `agent-${aid}.jsonl`
  let runs = []
  try { runs = fs.readdirSync(path.join(sub, WORKFLOW_RUNS_DIR)).filter((r) => RUN_ID_RE.test(r)).sort() } catch { runs = [] }
  const file = [path.join(sub, name), ...runs.map((r) => path.join(sub, WORKFLOW_RUNS_DIR, r, name))].find((f) => fs.existsSync(f))
  if (!file) return { why: `no agent transcript ${name} under ${buildComparablePath(sub)}` }
  const from = buildComparablePath(file)
  const parts = []
  let fd = null
  let read = 0
  let whole = false
  try {
    fd = fs.openSync(file, 'r')
    const chunk = Buffer.alloc(1024 * 1024)
    while (read <= TRANSCRIPT_READ_BOUND) {
      const n = fs.readSync(fd, chunk, 0, chunk.length, read)
      if (n === 0) { whole = true; break }
      const nl = chunk.subarray(0, n).indexOf(0x0a)
      parts.push(Buffer.from(chunk.subarray(0, nl === -1 ? n : nl)))
      read += nl === -1 ? n : nl
      if (nl !== -1) { whole = true; break }
    }
  } catch (e) {
    return { why: `the agent transcript ${from} cannot be read (${(e && e.code) || e})` }
  } finally {
    if (fd !== null) fs.closeSync(fd)
  }
  if (!whole || read > TRANSCRIPT_READ_BOUND) return { deny: `the first record of the agent transcript ${from} runs past ${TRANSCRIPT_READ_BOUND} bytes, so the work order's allowance is not read and no write of this typed agent is admitted on its class verdict alone` }
  let d
  try { d = JSON.parse(Buffer.concat(parts).toString('utf8')) } catch { d = undefined }
  if (d === undefined) return { deny: `the first record of the agent transcript ${from} does not parse, so the work order's allowance is not read and no write of this typed agent is admitted on its class verdict alone` }
  if (!d || d.type !== 'user') return { why: `the first record of the agent transcript ${from} is no user record` }
  const c = d.message && d.message.content
  const prompt = typeof c === 'string' ? c
    : Array.isArray(c) ? c.filter((b) => b && b.type === 'text' && typeof b.text === 'string').map((b) => b.text).join('\n') : ''
  return { prompt, first: prompt.replace(/\r\n/g, '\n').trim().split('\n')[0].trimEnd(), from }
}

/**
 * The text of the work order a role agent was spawned with, for the roles kit's answered-call hook
 * (TOOL-dFurnishedOrders-6 S2): `{ text, from }`, the prompt itself, or, for a pointer prompt, its marker line and the
 * `## Task` section of the file it names, since the two lines alone hand no block. `{ why }` when there is no prompt or
 * the file no longer holds the section the marker hashes; `{ broken }` for a prompt that cannot be trusted. Never throws.
 */
function readWorkOrderText(data, env = process.env) {
  const read = readAgentPrompt(data)
  if (read.why) return { why: read.why }
  if (read.deny) return { broken: read.deny }
  const mark = extractPointerMarker(read.prompt)
  if (!mark) return { text: read.prompt, from: read.from }
  const pointed = readPointedTask(mark, [env.CLAUDE_PROJECT_DIR, data.cwd])
  return pointed ? { text: `${mark.line}\n\n${pointed.section}`, from: pointed.from }
    : { why: `the prompt in ${read.from} points at ${mark.path}, and no file there holds a ## Task section hashing to ${mark.taskSha}` }
}

/**
 * The marker of a pointer prompt (TOOL-aCountedHours-25 S3), one marker outside every fence with no `## Task` line and
 * no open fence; null for any other prompt.
 */
function extractPointerMarker(prompt) {
  const marks = extractHandoffMarker(prompt)
  const whole = [...readUnfencedLines(prompt)].every(([, l]) => l !== null && l.replace(/\r$/, '') !== '## Task')
  return marks.length === 1 && whole ? marks[0] : null
}

/**
 * S4: the allowance of the work order a role agent was spawned with, read from the prompt readAgentPrompt finds.
 * The allowance is the one `### allowance` heading of the prompt's
 * `## Task` section, both read outside every fence by readUnfencedLines, so a heading quoted in a handed
 * block's fence is content (S35): its block runs up to the next heading, each `- <prefix>` bullet one entry,
 * a backtick pair around it stripped, and a body reading `none` the empty list.
 * A pointer prompt (TOOL-aCountedHours-25 S3), one marker outside every fence, wherever it stands, with no `## Task`
 * line and no open fence (TOOL-aCountedHours-29 S5), hands no section itself: readPointedTask reads the section of the
 * marker's file, under the checkout of `CLAUDE_PROJECT_DIR` and then of the payload `cwd`, and the walk above runs over it.
 * `{ entries, from, marker }` when found, `from` the transcript, or a pointer prompt's prompt file, and `marker`
 * the prompt's first line where it is the `gov:handoff` marker; `{ deny }` for a typed agent's work order that cannot be trusted to
 * narrow, rather than fall back to the class verdict: readAgentPrompt's own, two or more `### allowance` headings outside
 * every fence, naming the count (S35), and a pointer
 * prompt no file of whose path holds a section of the marker's `task-sha`, naming both;
 * `{ why }` when readAgentPrompt finds no prompt, or no `## Task` section or no block is found. Reads no
 * other file and never throws on a missing one.
 */
function readWorkOrderAllowance(data, env = process.env) {
  const read = readAgentPrompt(data)
  if (read.why || read.deny) return read
  const { prompt, first } = read
  let from = read.from
  let walked = [...readUnfencedLines(prompt)]
  const mark = extractPointerMarker(prompt)
  if (mark) {
    const pointed = readPointedTask(mark, [env.CLAUDE_PROJECT_DIR, data.cwd])
    if (!pointed) return { deny: `the prompt in ${from} points at ${mark.path}, and no file there holds a ## Task section hashing to ${mark.taskSha}, the marker's task-sha, so the work order's allowance is not read and no write of this typed agent is admitted on its class verdict alone` }
    from = pointed.from
    walked = [...readUnfencedLines(pointed.section)]
  }
  // TOOL-dBoundRoles-50 S17: a prompt the walk ends inside a fence holds no allowance anyone can read
  const open = walked.find(([, l]) => l === null)
  if (open) return { deny: `a fence opened at line ${open[0]} of the prompt in ${from} is never closed, so its allowance block cannot be read outside a fence and no write of this typed agent is admitted` }
  const lines = walked.map(([n, l]) => [n, l.replace(/\r$/, '')])
  const task = lines.findIndex(([, l]) => l === '## Task')
  if (task === -1) return { why: `the prompt in ${from} holds no ## Task section outside a fence` }
  const end = lines.findIndex(([, l], i) => i > task && /^## /.test(l))
  const heads = lines.map(([, l], i) => i).filter((i) => i > task && (end === -1 || i < end) && lines[i][1].trim() === '### allowance')
  if (heads.length === 0) return { why: `the ## Task section of the prompt in ${from} carries no ### allowance block` }
  if (heads.length > 1) return { deny: `the ## Task section of the prompt in ${from} carries ${heads.length} ### allowance headings outside every fence, and a work order holds one, so no write of this typed agent is admitted` }
  const entries = []
  for (const [, raw] of lines.slice(heads[0] + 1)) {
    const l = raw.trim()
    if (/^#{1,6}\s/.test(l)) break
    const b = /^- (.+)$/.exec(l)
    if (b) entries.push(b[1].trim().replace(/^`(.*)`$/, '$1'))
  }
  return { entries, from, marker: first.startsWith('<!-- gov:handoff') ? first.trim() : '' }
}

/**
 * THE ONE EVALUATION ORDER of the shell-write arm (TOOL-dBoundRoles-7). Returns null to admit,
 * `{ witness }` to admit with one stderr line, `{ deny }` to refuse.
 *  1. `agent_type` absent or empty → null (the main loop meets checkCommand and checkOriented alone)
 *  1a. readCommandWalk reads a substitution inside a quoted run left open (`unread`) → a throw, which
 *     main refuses for a role agent: the walk cannot read where that run ends (TOOL-dMendedShelf-1)
 *  2. scanWriteTargets(cmd, cwd, tool_name) finds no target but a temp-root assignment → null, with no
 *     file read
 *  3. each target, with `~` and `$HOME` expanded; one still holding `$` or a backtick (a computed
 *     path, §8 F4), a relative one with no payload `cwd`, and a real device (DEVICE_NAME: `nul`, `con`,
 *     `/dev/null`, `/dev/stdout`, `/dev/stderr`, `/dev/tty`, `/dev/fd/<n>`) are not placed; the rest,
 *     `/dev/../<path>` and `/dev/zero` among them, placed by buildNativePath, which resolves an MSYS
 *     spelling's dot segments on win32, and resolveTargetPlace against the payload `cwd`:
 *     a. in no repository, or one whose common dir is not the session's (`CLAUDE_PROJECT_DIR`, else
 *        `cwd`) → skipped: checkCommand's rules own it
 *     b. checkRouted on a synthetic `Write` payload carrying the target as `tool_input.file_path` and
 *        the payload's `cwd`, `session_id` and `agent_type`: a deny → deny, the
 *        `shell-write.write-gate` refusal around it; a witness is kept
 *     c. readWorkOrderAllowance(data, env), read once per call: its `deny` (a first record past the bound or
 *        not parsing, two allowance headings outside every fence, a pointer prompt whose file is gone or
 *        edited) → deny naming it (TOOL-dBoundRoles-43 S35, S39, TOOL-aCountedHours-25 S3); found, and checkRoutedEntry places the target's repo-relative path under none of
 *        its entries → deny naming the allowance and the work order; an empty list admits no target
 *  4. the witnesses step 3b kept, and, where step 3c read no allowance, one naming why, joined on one
 *     line → witness; else null
 * The synthetic payload carries no `content`, so no status-only flip is proven and a shell edit of a
 * spec by a role outside the spec class refuses; the admitted flip stays the `Edit` route.
 */
function checkShellWrites(cmd, data, env) {
  const path = require('path')
  const type = typeof data.agent_type === 'string' ? data.agent_type : ''
  if (!type) return null
  const cwd = typeof data.cwd === 'string' ? data.cwd : ''
  const tool = typeof data.tool_name === 'string' ? data.tool_name : 'Bash'
  if (readCommandWalk(cmd, tool).unread) throw new Error('a substitution inside a quoted run is left open, so the walk cannot read where it ends')
  const targets = scanWriteTargets(cmd, cwd, tool).filter((t) => t.why !== 'temp-root assignment')
  if (targets.length === 0) return null
  const sessionStart = env.CLAUDE_PROJECT_DIR || cwd
  if (!sessionStart) return null
  const session = resolveComparableCommon(path.resolve(buildNativePath(sessionStart)))
  if (!session.key) return null
  const home = env.HOME || env.USERPROFILE || ''
  const witnesses = []
  let allowance = null
  for (const t of targets) {
    let v = String(t.value)
    if (home) v = v.replace(/^(?:~|\$\{HOME\}|\$HOME)(?=\/|\\|$)/, () => home)
    if (/[$`]/.test(v) || v.startsWith('~') || DEVICE_NAME.test(v)) continue
    const native = buildNativePath(v)
    if (!path.isAbsolute(native) && !cwd) continue
    const target = resolveTargetPlace(native, cwd)
    const mine = resolveComparableCommon(target)
    if (!mine.key || mine.key !== session.key) continue
    const shown = buildComparablePath(target)
    const { renderRefusal, renderMessage } = loadMessages()
    const at = { tool, target: shown, shape: t.why, value: `\`${t.value}\`` }
    const verdict = checkRouted({ tool_name: 'Write', tool_input: { file_path: target }, cwd, session_id: data.session_id, agent_type: type }, env)
    if (verdict && verdict.deny) {
      return { deny: renderRefusal('hooks.scratch-guard.shell-write.write-gate', { ...at, refusal: extractRuleLine(verdict.deny)[0].trimEnd() }, __dirname) }
    }
    if (verdict && verdict.witness && !witnesses.includes(verdict.witness)) witnesses.push(verdict.witness)
    if (allowance === null) allowance = readWorkOrderAllowance(data, env)
    if (allowance.deny) return { deny: renderRefusal('hooks.scratch-guard.shell-write.allowance-unread', { ...at, reason: allowance.deny }, __dirname) }
    if (!allowance.entries) continue
    const rel = shown.slice(buildComparablePath(mine.hit.toplevel).length + 1)
    if (checkRoutedEntry(rel, allowance.entries) === undefined) {
      return { deny: renderRefusal('hooks.scratch-guard.shell-write.outside-allowance', {
        ...at, path: rel, role: type, record: allowance.from, marker: allowance.marker,
        allowance: allowance.entries.length ? allowance.entries.join(', ') : renderMessage('hooks.scratch-guard.shell-write.empty-allowance', {}, __dirname),
      }, __dirname) }
    }
  }
  if (allowance && !allowance.entries) witnesses.push(`allowance not located — ${allowance.why}, so a role agent's shell write is held to its class verdict alone`)
  return witnesses.length ? { witness: witnesses.join(' · ') } : null
}

// ---- the role-gate arm (TOOL-aOrientedCast-11) --------------------------------------------------

/** The launchers whose script is the head; `python3.<n>` is matched by shape. */
const GATE_LAUNCHERS = ['bash', 'sh', 'python', 'python3', 'py', 'node']
/** Leading words that change nothing about what runs; `timeout` is read apart for its duration. */
const GATE_PREFIX_WORDS = ['env', 'export', 'nohup', 'time', 'exec', 'command', 'nice']
/**
 * The options of a launcher family or a prefix word (TOOL-aOrientedCast-14): `takes` consume the
 * next word as their argument; an `ends` option ends the simple command, which runs no script; a
 * `body` option's next word is a command of its own. Any other option is stepped past alone. A
 * prefix word with no row (`export`, `nohup`, `time`) takes the empty rule. A shell's `n` cluster is
 * tested before its `c` cluster, because `bash -nc '<x>'` only checks the syntax of `<x>`. A
 * `clusterTakes` letter (TOOL-aTrimmedWait-6) takes one following word for each time it appears in a
 * single-dash or plus cluster, so `-eo pipefail` and `-euxo pipefail` step past `pipefail`, and a
 * `body` cluster scans the word after those arguments.
 */
const GATE_OPTION_RULES = {
  shell: { plus: true, takes: ['--rcfile', '--init-file'], clusterTakes: /[oO]/g, ends: /^-[A-Za-z]*n[A-Za-z]*$/, body: /^-[A-Za-z]*c[A-Za-z]*$/ },
  python: { takes: ['-W', '-X', '-Q'], ends: /^-[A-Za-z]*[cm]$/ },
  node: { takes: ['-r', '--require', '--import'], ends: /^(?:-e|--eval|-p|--print)$/ },
  env: { takes: ['-u', '--unset', '-C', '--chdir'], body: /^(?:-S|--split-string)$/ },
  nice: { takes: ['-n', '--adjustment'] },
  exec: { takes: ['-a'] },
  command: { takes: [], ends: /^-[vV]$/ },
}
/**
 * G2, by basename and in any form: the bar runner, the self-test runner, the unattended gates
 * runner, and the pass-leg runner `pass-legs.sh` (TOOL-aNimbleMend-6), which is the main loop's.
 */
const GATE_RUNNERS = ['run-gates.sh', 'run-selftests.sh', 'run-unattended-gates.sh', 'pass-legs.sh']
/** G3's admitting words: a render, a listing or a usage text runs no arm. */
const GATE_SUITE_ADMITS = ['--render', '--list', '--help']
/**
 * The words the polling rows' scan (TOOL-aTrimmedWait-6) and the shell-write scan (TOOL-dBoundRoles-87)
 * step before a head; the gate rows step none. A new word here owes its spelling in the suite.
 */
const SHELL_RESERVED_WORDS = ['!', '{', 'do', 'then', 'else', 'elif', 'if', 'while', 'until', 'coproc', 'function']
/** The compound openers before which Bash reads the word after `coproc` as its name (TOOL-dBoundRoles-87). */
const NAMED_COPROC = ['{', 'if', 'while', 'until']
/** P3's floor in seconds: a flat `sleep` this long or longer is a poll. */
const POLL_SLEEP_FLOOR_S = 5
/**
 * The leading assignments scanCommandHeads steps under `opts.assigned` (TOOL-aSharpLatch-1): one or a chain, each a
 * list of targets, a target being a run of casts, the variable, then any index, three brackets deep at most, and any
 * property, a word, a `$name` or a quoted text. Not stepped where the last value opens, past a run of casts, with a
 * quote, `$`, `,`, `!`, `+`, `-`, `@{` or a number and a comma: that is an expression, and PowerShell runs no command
 * there. A number alone is no such opener, since `3rd/<script>` runs. A run of casts is one character class and a name
 * holds no dot, so a text matches one way and a long one does not backtrack. The header names the forms this misses.
 */
const ASSIGN_CASTS = String.raw`(?:\[[\w.,+\x60[\]\s]*\]\s*)?`
const ASSIGN_QUOTED = String.raw`'[^']*'|"[^"]*"`
const ASSIGN_INNER = String.raw`${ASSIGN_QUOTED}|[^\[\]'"]`
const ASSIGN_INDEX = String.raw`\[(?:${ASSIGN_INNER}|\[(?:${ASSIGN_INNER}|\[(?:${ASSIGN_INNER})*\])*\])*\]`
const ASSIGN_TARGET = String.raw`${ASSIGN_CASTS}\$(?:\{[^}]*\}|[\w:]+)(?:${ASSIGN_INDEX}|\.(?:\$?\w+|${ASSIGN_QUOTED}))*`
const ASSIGN_LEAD = new RegExp(String.raw`^(?:\s*${ASSIGN_TARGET}(?:\s*,\s*${ASSIGN_TARGET})*\s*[-+*/%?]*=(?!=))+(?!\s*${ASSIGN_CASTS}(?:[-+!,"'$]|@\{|\.?\d[\w.]*\s*,))`)

/** The last segment of a word, either slash, lower-cased, `.exe` dropped. */
function buildBaseName(w) {
  return String(w || '').replace(/\\/g, '/').split('/').pop().toLowerCase().replace(/\.exe$/, '')
}

/**
 * A word as G1 compares it: a path-bearing word (a slash of either kind) resolved against <base>
 * in buildComparablePath's form, made relative to the toplevel when it sits under it; any other
 * word unchanged. One function for the command's words and the manifest's, so the two cannot fold
 * a path two ways.
 */
function buildGateWord(w, base, topC) {
  if (!/[\\/]/.test(w)) return w
  const c = buildComparablePath(require('path').resolve(base, w))
  return c.startsWith(topC + '/') ? c.slice(topC.length + 1) : c
}

/**
 * From word <k> of <a>, past every option of <rule>: a word opening `-`, or `+` for a shell. Returns
 * the index of the next non-option word, or a negative number when the simple command ends: -2 - <j>
 * where the `ends` option at index <j> ended it (TOOL-dBoundRoles-7 S1), else -1. A cluster takes one
 * word per `clusterTakes` letter it carries. A body option scans the word after those ONCE through
 * scanCommandHeads into <out>, with <opts> but their `tool`, a shell's body being shell text whatever
 * tool ran it, at depth 0 only, then ends it; deeper, `opts.words` pushes the launcher and its words as an
 * entry (TOOL-aCountedHours-29), so its reader still meets the body. A `--` is stepped past and ends the options.
 */
function scanLauncherOptions(a, k, rule, depth, out, opts) {
  const r = rule || {}
  const at = k - 1
  for (; k < a.length; k++) {
    const w = a[k]
    if (w === '--') return k + 1
    if (!w.startsWith('-') && !(r.plus && w.startsWith('+'))) return k
    if (r.takes && r.takes.includes(w)) { k++; continue }
    if (r.ends && r.ends.test(w)) return -2 - k
    const j = r.clusterTakes && /^[-+][A-Za-z]+$/.test(w) ? (w.match(r.clusterTakes) || []).length : 0
    if (r.body && r.body.test(w)) {
      if (depth === 0 && a[k + 1 + j] !== undefined) out.push(...scanCommandHeads(a[k + 1 + j], depth + 1, { ...opts, tool: undefined }))
      else if (opts.words) out.push({ text: a.slice(at).join(' '), head: a[at], argv: a.slice(at), launched: false, reserved: [] })
      return -1
    }
    k += j
  }
  return k
}

/**
 * The simple commands of <cmd> and their heads. A simple command is a segment of the blanked view
 * between `;`, `|`, `&`, `(`, `)` and a newline, its words read from the original text by readWordText,
 * their quotes dropped. scanRedirects first takes every redirect operator and its word out of the view,
 * wherever they stand, so none splits a command or is a word (TOOL-dBoundRoles-86), and a line
 * continuation is blanked: a backslash before a newline, or a backtick in PowerShell, `opts.tool` naming
 * the tool and Bash being read without one; a PowerShell `<# #>` comment is blanked too. The HEAD is the
 * first word after any `NAME=value`, any prefix word with its options, and `timeout` with its options and duration, then past a
 * launcher and its options, each stepped by GATE_OPTION_RULES through scanLauncherOptions: a shell's
 * `-c` scans its body ONCE as a command of its own, a shell's `-n` executes nothing, and a Python
 * `-c` or `-m` names no script — each ends the segment. With `opts.reserved` (the polling rows,
 * TOOL-aTrimmedWait-6, and the shell-write scan, TOOL-dBoundRoles-87) the prefix loop also steps a word
 * of SHELL_RESERVED_WORDS; `function` takes the word after it, its name, and so does `coproc` where the
 * word after that is in NAMED_COPROC and the first is no word of the list.
 * Returns `[{ text, head, argv, launched, reserved }]`, argv being the head and every word after it,
 * reserved the reserved words stepped. A `#` beginning a word, outside quotes and heredoc bodies,
 * blanks the rest of its line first, as the shell drops a comment (TOOL-aTrimmedWait-9).
 * With `opts.inline` (TOOL-dBoundRoles-7 S1, the shell-write scan alone) every entry also carries
 * `here`, the body of the heredoc its segment opens, or undefined; and a Python launcher ended by a
 * `-c` cluster, or a Node one by `-e`, `--eval`, `-p` or `--print`, yields an entry whose `inline` is
 * the word after it, as does a Python or Node launcher left with no script word, or a Python one
 * whose script is `-`, its `inline` being `here`, the program it reads from standard input. In that mode
 * too (TOOL-dBoundRoles-86) each output redirect is an entry of its own, `{ redirect }`, the word as
 * scanRedirects read it; each unquoted `$( )`, `<( )` and `>( )` of scanSubstitutions is scanned as a
 * command of its own at the same depth and stands in the outer command as one word; and an ordinary
 * entry carries `raw`, its argv words with their quotes kept. In every mode, where the tool is PowerShell
 * (TOOL-dBoundRoles-93), the inside of each block of scanScriptBlocks is scanned as a command of its own at
 * the same depth and the block is blanked out of the command that holds it, so a redirect word, an operand
 * and a head each stop at a block; a substitution inside one is read by the block's scan alone.
 * With `opts.words` too (TOOL-aCountedHours-29, scanHandoffCalls alone) a PowerShell segment's leading assignment,
 * `$name =` or `$name=` with any type cast before it, is stepped before its head; a Python launcher ended by
 * an option other than a `-c` cluster yields an entry whose head is the launcher, `launched` true, its later words
 * being the module's own; and so does, `launched` false, a body option below the first level, whose body no scan reads.
 * There too the view is buildLexedView's (TOOL-aCountedHours-31), and a text it answers `open` for yields the one entry
 * `{ text, open: true }`, `text` being <cmd> whole. `opts.hashText` is the reading buildLexedView takes, at every depth
 * the same (TOOL-aCountedHours-33 S1). There too, in PowerShell, the words from a `(` that ends a segment to its
 * matching `)`, or to the end, join the segment's own (S4), the inside still being scanned as commands of its own.
 * With `opts.assigned` (TOOL-aSharpLatch-1, checkRoleGate and its checkPollWait call alone) a PowerShell segment's
 * leading assignments are stepped by ASSIGN_LEAD, and nothing else changes.
 */
function scanCommandHeads(cmd, depth = 0, opts = {}) {
  const ps = opts.tool === 'PowerShell'
  const buildBlank = (w) => ' '.repeat(w.length)
  const lexed = opts.words ? buildLexedView(cmd, opts.tool, opts.hashText) : null
  if (lexed && lexed.open) return [{ text: cmd, open: true }]
  // the view blanks a comment already (TOOL-dMendedShelf-1), read where it stands before quotes pair
  let view = lexed ? lexed.view : buildCommandView(cmd, opts.tool)
  if (!ps && !lexed) view = view.replace(/\\(?:\r?\n|[\s\S])/g, (w) => (w.endsWith('\n') ? buildBlank(w) : w))
  const out = []
  const subs = opts.inline ? scanSubstitutions(view, opts.tool) : []
  let masked = ''
  let from = 0
  for (const u of subs) {
    masked += view.slice(from, u.from) + '_'.repeat(u.to - u.from)
    from = u.to
  }
  view = masked + view.slice(from)
  const blocks = ps ? scanScriptBlocks(view) : []
  // a substitution inside a block is read by the block's own scan, so a text is scanned once per level
  for (const u of subs) if (!blocks.some((b) => b.from < u.from && u.to < b.to)) out.push(...scanCommandHeads(cmd.slice(...u.body), depth, opts))
  for (const b of blocks) {
    out.push(...scanCommandHeads(cmd.slice(b.from + 1, b.to - 1), depth, opts))
    view = view.slice(0, b.from) + ' '.repeat(b.to - b.from) + view.slice(b.to)
  }
  const red = scanRedirects(cmd, view, opts.tool)
  view = red.view
  if (opts.inline) for (const v of red.targets) out.push({ redirect: v })
  const seg = /[^;|&()\n]+/g
  const bodies = opts.inline ? readHeredocBodies(cmd, opts.tool) : []
  let m
  while ((m = seg.exec(view)) !== null) {
    const opened = bodies.find((h) => h.open >= m.index && h.open < m.index + m[0].length)
    const here = opened ? cmd.slice(opened.from, Math.max(opened.from, opened.to)) : undefined
    // a quote left open takes the rest: `cp a "C:\x\"` from PowerShell, read as Bash, leaves one
    const tok = new RegExp(opts.inline ? `${VIEW_TOKEN}|["'][\\s\\S]*` : VIEW_TOKEN, 'g')
    const step = opts.assigned ? ASSIGN_LEAD : opts.words ? /^\s*(?:\[[\w.[\]]+\]\s*)*\$(?:\{[^}]*\}|[\w:.]+)\s*[-+]?=(?!=)/ : null
    const lead = ps && step ? step.exec(m[0]) : null
    if (lead) tok.lastIndex = lead[0].length
    const raw = []
    let t
    while ((t = tok.exec(m[0])) !== null) raw.push(cmd.slice(m.index + t.index, m.index + t.index + t[0].length))
    const paren = m.index + m[0].length
    if (opts.words && ps && view[paren] === '(') {
      let to = paren
      for (let depth = 0; to < view.length; to++) if (view[to] === '(') depth++; else if (view[to] === ')' && --depth === 0) break
      const inside = view.slice(paren, to).replace(/[()]/g, ' ')
      tok.lastIndex = 0
      while ((t = tok.exec(inside)) !== null) raw.push(cmd.slice(paren + t.index, paren + t.index + t[0].length))
    }
    const a = raw.map(readWordText)
    let k = 0
    const reserved = []
    for (;;) {
      while (k < a.length && /^[A-Za-z_][A-Za-z0-9_]*=/.test(a[k])) k++
      if (opts.reserved && SHELL_RESERVED_WORDS.includes(a[k])) {
        const w = a[k++]
        reserved.push(w)
        if (w === 'function' || (w === 'coproc' && NAMED_COPROC.includes(a[k + 1]) && !SHELL_RESERVED_WORDS.includes(a[k]))) k++
        continue
      }
      if (GATE_PREFIX_WORDS.includes(a[k])) {
        k = scanLauncherOptions(a, k + 1, GATE_OPTION_RULES[a[k]], depth, out, opts)
        if (k < 0) break
        continue
      }
      if (a[k] === 'timeout') {
        k++
        while (k < a.length && a[k].startsWith('-')) k += /^(?:-[sk]|--signal|--kill-after)$/.test(a[k]) ? 2 : 1
        if (k < a.length && /^\d/.test(a[k])) k++
        continue
      }
      break
    }
    if (k < 0 || k >= a.length) continue
    const lb = buildBaseName(a[k])
    const text = cmd.slice(m.index, m.index + m[0].length).trim()
    let launched = false
    if (GATE_LAUNCHERS.includes(lb) || /^python3\.\d+$/.test(lb)) {
      const family = lb === 'bash' || lb === 'sh' ? 'shell' : lb === 'node' ? 'node' : 'python'
      const at = k
      k = scanLauncherOptions(a, k + 1, GATE_OPTION_RULES[family], depth, out, opts)
      if (opts.inline && family !== 'shell') {
        const e = k <= -2 ? a[-2 - k] : ''
        const inline = (family === 'python' ? /c$/.test(e) : /^(?:-e|--eval|-p|--print)$/.test(e)) ? a[-1 - k]
          : k >= a.length || (family === 'python' && a[k] === '-') ? here : undefined
        if (inline !== undefined) out.push({ text, head: a[at], argv: a.slice(at), launched: false, reserved, here, inline })
        else if (opts.words && family === 'python' && k <= -2) out.push({ text, head: a[at], argv: a.slice(at), launched: true, reserved })
      }
      if (k < 0 || k >= a.length) continue
      launched = true
    }
    out.push(Object.assign({ text, head: a[k], argv: a.slice(k), launched, reserved }, opts.inline ? { here, raw: raw.slice(k) } : {}))
  }
  return out
}

// ---- the shell-read scan (TOOL-dFurnishedOrders-14) ----------------------------------------------

/** `[count, file]` of `head`'s or `tail`'s <words>: one file after at most one `-n <k>` or `-<k>`, 10 when absent; else null. */
function parseCountedRead(words) {
  const w = words[0] === '-n' ? words.slice(1) : /^-\d+$/.test(words[0]) ? [words[0].slice(1), ...words.slice(1)] : ['10', ...words]
  return w.length === 2 ? w : null
}

/**
 * The shell programs whose read of one file has a derivable line range (TOOL-dFurnishedOrders-14 S3), each a function
 * of the words after its name: `{ file, span }`, `span(n)` the `[lo, hi]` it prints of a file of <n> lines, 1-based and
 * inclusive, or null for any other shape. `grep` prints lines from anywhere, so its span is the whole file. No entry
 * writes: a `sed` carrying `-i` is scanWriteTargets' shape and null here, so no command is both a read and a write.
 */
const SHELL_READERS = {
  cat: (w) => (w.length === 1 ? { file: w[0], span: (n) => [1, n] } : null),
  head: (w) => {
    const c = parseCountedRead(w)
    return c && /^\d+$/.test(c[0]) ? { file: c[1], span: (n) => [1, Math.min(Number(c[0]), n)] } : null
  },
  tail: (w) => {
    const c = parseCountedRead(w)
    const m = c && /^(\+?)(\d+)$/.exec(c[0])
    return m ? { file: c[1], span: (n) => [Math.max(1, m[1] ? Number(m[2]) : n - Number(m[2]) + 1), n] } : null
  },
  sed: (w) => {
    const m = w.length === 3 && w[0] === '-n' ? /^(\d+)(?:,(\d+))?p$/.exec(w[1]) : null
    return m ? { file: w[2], span: (n) => [Number(m[1]), Math.min(Number(m[2] || m[1]), n)] } : null
  },
  grep: (w) => (w.length === 2 && !w[0].startsWith('-') ? { file: w[1], span: (n) => [1, n] } : null),
}

/**
 * The one file read of the Bash command <cmd>, a SHELL_READERS answer, or null. It walks scanCommandHeads' inline,
 * reserved answer, the walk scanWriteTargets makes, so a pipe, a list, an output redirect and an unquoted
 * substitution are each more than one entry and no read. A script a launcher runs, a command behind a reserved
 * word, one that changes its directory (`env -C`) and an operand opening `-` are no read either. The operand is the
 * word as typed: a glob, a variable or a `~` is not expanded, and names no file.
 */
function scanShellReads(cmd) {
  const cs = scanCommandHeads(cmd, 0, { inline: true, reserved: true })
  if (cs.length !== 1 || !cs[0].head || cs[0].launched || cs[0].reserved.length || cs[0].inline !== undefined) return null
  if (/(?:^|\s)(?:-C|--chdir)/.test(cmd)) return null
  const name = buildBaseName(cs[0].head)
  const read = Object.prototype.hasOwnProperty.call(SHELL_READERS, name) ? SHELL_READERS[name](cs[0].argv.slice(1)) : null
  return read && !read.file.startsWith('-') ? read : null
}

/** G2: the head's basename is a runner. */
function checkGateRunner(c) {
  return GATE_RUNNERS.includes(buildBaseName(c.head))
}

/** G3: the head is a suite or a self-test script, or a script carrying `--selftest`, and no admitting word. */
function checkGateSuite(c) {
  const b = buildBaseName(c.head)
  const script = c.launched || /[\\/]/.test(c.head)
  const hit = b.endsWith('.test.sh') || b.endsWith('selftest.py') || (script && c.argv.includes('--selftest'))
  return hit && !c.argv.some((w) => GATE_SUITE_ADMITS.includes(w))
}

/**
 * The seconds GNU `sleep` waits for <words>, summed: a decimal number with an optional `s`, `m`,
 * `h` or `d` suffix, or `infinity`. Any other word makes the sum null.
 */
function deriveSleepSeconds(words) {
  const unit = { '': 1, s: 1, m: 60, h: 3600, d: 86400 }
  let sum = 0
  for (const w of words) {
    if (w === 'infinity') { sum = Infinity; continue }
    const r = /^(\d+(?:\.\d*)?|\.\d+)([smhd]?)$/.exec(w)
    if (!r) return null
    sum += parseFloat(r[1]) * unit[r[2]]
  }
  return sum
}

/**
 * The polling rows (TOOL-aTrimmedWait-6): `{ row, c }` for the first simple command of <cmd>, its
 * reserved words stepped, that is P1 a `tail` with a follow option, P2 a `sleep` in a command holding
 * a `while` or `until` loop, or P3 a `sleep` of POLL_SLEEP_FLOOR_S or more, or of a duration that
 * does not read; else null. <tool>, the tool's name, is scanCommandHeads' `opts.tool`. A PowerShell block
 * is scanned apart from its loop, so there a `while`, `until`, `for` or `foreach` before a parenthesis, in
 * any case, is a loop too, read from the view (TOOL-dBoundRoles-93). <assigned> is scanCommandHeads'
 * `opts.assigned`, which checkRoleGate alone passes.
 */
function checkPollWait(cmd, tool, assigned) {
  const cs = scanCommandHeads(cmd, 0, { reserved: true, tool, assigned })
  const loop = cs.some((c) => c.reserved.includes('while') || c.reserved.includes('until')) ||
    (tool === 'PowerShell' && /(?:^|[\s;&|(){}])(?:while|until|for|foreach)\s*\(/i.test(buildCommandView(cmd, tool)))
  for (const c of cs) {
    const b = buildBaseName(c.head)
    const rest = c.argv.slice(1)
    if (b === 'tail' && rest.some((w) => w === '--follow' || w.startsWith('--follow=') || /^-[A-Za-z0-9]*[fF][A-Za-z0-9]*$/.test(w))) return { row: 'P1 tail follow', c }
    if (b !== 'sleep') continue
    if (loop) return { row: 'P2 sleep in a loop', c }
    const s = deriveSleepSeconds(rest)
    if (s === null || s >= POLL_SLEEP_FLOOR_S) return { row: `P3 sleep at or over ${POLL_SLEEP_FLOOR_S} s`, c }
  }
  return null
}

function renderPollDeny(type, c, row) {
  return loadMessages().renderRefusal('hooks.scratch-guard.role-poll', { type, command: `\`${c.text}\``, row, floor: POLL_SLEEP_FLOOR_S }, __dirname)
}

/**
 * The manifest's legs, each `{ name, words }` from its first path-bearing word on with `{prefix}`
 * resolved to the manifest's own directory, or `{ legs: null, why }` when the index names no
 * manifest or it does not read as a list. A row with no path-bearing word cannot be a script's
 * argv and is left out.
 */
function readGateLegs(top, index) {
  const fs = require('fs')
  const path = require('path')
  const rel = index.gates && index.gates.manifest
  if (typeof rel !== 'string' || !rel) return { legs: null, why: `the role index ${index.shown} names no gate manifest` }
  const p = path.resolve(top, rel)
  const shown = buildComparablePath(p)
  let rows
  try {
    rows = JSON.parse(fs.readFileSync(p, 'utf8'))
  } catch (e) {
    return { legs: null, why: `the gate manifest ${shown} does not read (${(e && (e.code || e.message)) || e})` }
  }
  if (!Array.isArray(rows)) return { legs: null, why: `the gate manifest ${shown} is not a list` }
  const dir = path.dirname(p)
  const topC = buildComparablePath(top)
  const legs = []
  for (const g of rows) {
    if (!g || typeof g.name !== 'string' || !Array.isArray(g.argv) || !g.argv.every((w) => typeof w === 'string')) continue
    const words = g.argv.map((w) => w.split('{prefix}').join(dir))
    const at = words.findIndex((w) => /[\\/]/.test(w))
    if (at >= 0) legs.push({ name: g.name, words: words.slice(at).map((w) => buildGateWord(w, top, topC)) })
  }
  return { legs }
}

/** G1: the leg whose words equal the command's argv, paths resolved against the payload cwd, or null. */
function checkGateLeg(c, legs, cwd, top) {
  if (!legs || !/[\\/]/.test(c.head)) return null
  const topC = buildComparablePath(top)
  const argv = c.argv.map((w) => buildGateWord(w, cwd, topC))
  return legs.find((g) => g.words.length === argv.length && g.words.every((w, i) => w === argv[i])) || null
}

function renderGateDeny(type, c, row, leg, allow, shown) {
  const { renderRefusal } = loadMessages()
  const at = { type, command: `\`${c.text}\``, row }
  if (shown === null) return renderRefusal('hooks.scratch-guard.role-gate.no-root', at, __dirname)
  return renderRefusal('hooks.scratch-guard.role-gate.allowlist', {
    ...at, leg: leg ? `"${leg.name}"` : '', index: shown, allow: allow.map((n) => `"${n}"`).join(', '),
  }, __dirname)
}

/**
 * The checkout root a role arm reads its index at (TOOL-aOrientedCast-14): the toplevel above the
 * payload <cwd>, else above `env.CLAUDE_PROJECT_DIR`, else above the directory of each of <cands>'
 * launched script, its head resolved against the payload <cwd> (TOOL-dBoundRoles-8 S1), each start
 * resolved as checkRouted resolves its session start, else null. The cwd comes first because the
 * command or spawn runs there; a relative head with no payload cwd is no start. Agent-cap's rule 6
 * passes no <cands>, so only the first two starts apply there.
 */
function resolveRoleRoot(cwd, env, cands) {
  const path = require('path')
  const starts = [cwd, env && env.CLAUDE_PROJECT_DIR]
  for (const c of cands || []) {
    const head = buildNativePath(c.head)
    if (typeof cwd === 'string' && cwd !== '') starts.push(path.dirname(path.resolve(buildNativePath(cwd), head)))
    else if (path.isAbsolute(head)) starts.push(path.dirname(path.resolve(head)))
  }
  for (const start of starts) {
    if (typeof start !== 'string' || start === '') continue
    const hit = resolveToplevel(path.resolve(buildNativePath(start)))
    if (hit) return hit.toplevel
  }
  return null
}

/** The refusal of a candidate over a role index that does not read, naming that index. */
function renderBrokenIndex(type, index) {
  return loadMessages().renderRefusal('hooks.scratch-guard.role-gate.index-broken', { type, index: index.shown, why: index.why }, __dirname)
}

/** The leg names <index> lets <type> run: its `gates` list, else none. */
function readGateAllowance(index, type) {
  const role = index.roles[type]
  return role && Array.isArray(role.gates) ? role.gates : []
}

/**
 * Row G1 at the checkout holding the script of <c> (TOOL-aDistantLatch-1), where that is not <top>: `{ deny }`,
 * `{ why }` where its manifest does not read, or null. The script resolves against <from>, and the words after it
 * against the holding checkout, as that manifest's own rows do. <reads> keeps each checkout's index and legs for
 * the one call of checkRoleGate. An absent index is null, checkRoleGoverned not asked.
 */
function checkHeldLeg(c, type, from, top, reads) {
  const path = require('path')
  const script = path.resolve(buildNativePath(from), buildNativePath(c.head))
  const root = resolveRoleRoot('', {}, [{ head: script }])
  const key = buildComparablePath(root)
  if (!root || key === buildComparablePath(top)) return null
  if (!reads.has(key)) {
    const index = loadRoleIndex(root)
    reads.set(key, { index, g: index.state === 'ok' ? readGateLegs(root, index) : null })
  }
  const { index, g } = reads.get(key)
  if (index.state === 'absent') return null
  if (index.state === 'broken') return { deny: renderBrokenIndex(type, index) }
  if (!g.legs) return { why: g.why }
  const leg = checkGateLeg({ head: script, argv: [script, ...c.argv.slice(1)] }, g.legs, root, root)
  const allow = readGateAllowance(index, type)
  return leg && !allow.includes(leg.name) ? { deny: renderGateDeny(type, c, 'G1 leg', leg, allow, index.shown) } : null
}

/**
 * THE ONE EVALUATION ORDER of the role-gate arm. Returns null to admit, `{ witness }` to admit with
 * one stderr line, `{ deny }` to refuse.
 *  1. `agent_type` absent or empty → null (the main loop runs every gate)
 *  2. no simple command whose head is a launched script, a path-bearing word, or a G2 or G3 shape,
 *     and no polling hit by checkPollWait → null, with no file read
 *  3. no root by resolveRoleRoot (the payload `cwd`, then `CLAUDE_PROJECT_DIR`, then each candidate's
 *     launched script's directory, TOOL-dBoundRoles-8 S1) → each candidate tried against G2 and G3
 *     with an empty allowlist, a match refusing and saying no checkout root was found; otherwise one
 *     witness naming the three starts and that G1 and the polling rows are unarmed (§8 F4)
 *  4. loadRoleIndex at the root: absent → deny naming the index and its re-render where the tree is
 *     governed (checkRoleGoverned, TOOL-dBoundRoles-6 S3), else steps 5, 6, 7 and 9 are skipped and
 *     each candidate meets step 8 alone; broken → deny naming the index
 *  5. the allowlist: the index's `gates` list for the type, else empty — `workflow-subagent` and
 *     every type the index does not name may run nothing
 *  6. readGateLegs: no manifest, an absent one or one that does not parse leaves G1 unarmed and
 *     returns a witness naming it; G2 and G3 still bind
 *  7. each simple command: an allowlisted G1 leg is admitted whole; else G2, G3, then G1 refuses
 *  8. ...and one still standing meets G1 at the checkout holding its script, where that is not the root
 *     (checkHeldLeg, TOOL-aDistantLatch-1), by that checkout's index, allowlist and manifest: index
 *     absent → no verdict; broken → deny naming it; manifest not read → its reason joins the witness.
 *     It runs after G2 and G3, so that allowlist admits nothing they refuse
 *  9. a polling hit refuses with renderPollDeny, so a gate row refusing the same command wins
 * 10. G1 unarmed at the root or at a holding checkout → one witness naming each reason, and G2 and G3
 *     as binding only where the root has an index; else null
 */
function checkRoleGate(cmd, data, env) {
  const path = require('path')
  const type = typeof data.agent_type === 'string' ? data.agent_type : ''
  if (!type) return null
  const cands = scanCommandHeads(cmd, 0, { tool: data.tool_name, assigned: true }).filter((c) => c.launched || /[\\/]/.test(c.head) || checkGateRunner(c) || checkGateSuite(c))
  const poll = checkPollWait(cmd, data.tool_name, true)
  if (cands.length === 0 && !poll) return null
  const raw = typeof data.cwd === 'string' ? data.cwd : ''
  const project = env && env.CLAUDE_PROJECT_DIR
  const top = resolveRoleRoot(raw, env, cands)
  if (!top) {
    for (const c of cands) {
      const row = checkGateRunner(c) ? 'G2 runner' : checkGateSuite(c) ? 'G3 suite' : null
      if (row) return { deny: renderGateDeny(type, c, row, null, [], null) }
    }
    return { witness: `role-gate rows G1 leg and P1 to P3 unarmed — neither the payload cwd ${raw || '(none)'}, CLAUDE_PROJECT_DIR ${project || '(unset)'} nor a launched script's directory lies in a checkout, so no role index was read; rows G2 runner and G3 suite still bind` }
  }
  // G1 resolves the command's paths against the payload cwd, and against the root when it has none.
  const cwd = raw ? path.resolve(raw) : top
  const index = loadRoleIndex(top)
  if (index.state === 'absent' && checkRoleGoverned(top)) {
    return { deny: loadMessages().renderRefusal('hooks.scratch-guard.role-gate.index-absent', { type, index: index.shown }, __dirname) }
  }
  if (index.state === 'broken') return { deny: renderBrokenIndex(type, index) }
  const armed = index.state === 'ok'
  const allow = armed ? readGateAllowance(index, type) : []
  const g = armed ? readGateLegs(top, index) : {}
  const unarmed = new Set(g.why ? [g.why] : [])
  const reads = new Map()
  for (const c of cands) {
    if (armed) {
      const leg = checkGateLeg(c, g.legs, cwd, top)
      if (leg && allow.includes(leg.name)) continue
      const row = checkGateRunner(c) ? 'G2 runner' : checkGateSuite(c) ? 'G3 suite' : leg ? 'G1 leg' : null
      if (row) return { deny: renderGateDeny(type, c, row, leg, allow, index.shown) }
    }
    const held = checkHeldLeg(c, type, raw || top, top, reads)
    if (held && held.deny) return held
    if (held) unarmed.add(held.why)
  }
  if (armed && poll) return { deny: renderPollDeny(type, poll.c, poll.row) }
  if (unarmed.size === 0) return null
  return { witness: `role-gate row G1 leg unarmed — ${[...unarmed].join('; ')}${armed ? '; rows G2 runner and G3 suite still bind' : ''}` }
}

// ---- the frame caller (TOOL-aCountedHours-26) ----------------------------------------------------

/** The one agent type that may run the roles kit's `handoff.py frame`. */
const FRAME_CALLER = 'gov-prompt-writer'

/** The refusal of a `frame` call: who ran it, the command, and the route the message states. */
function renderFrameDeny(data, command) {
  return loadMessages().renderRefusal('hooks.scratch-guard.frame-caller', { caller: data.agent_type || 'the main session', command: `\`${command}\`` }, __dirname)
}

/**
 * The programs that run a word of theirs as a command, by basename: scanHandoffReading walks a quoted word only after
 * one. `xargs` stays off it, since `xargs grep '...'` only searches and `xargs bash -c '...'` holds `bash`.
 */
const COMMAND_RUNNERS = ['eval', 'iex', 'invoke-expression', 'start-process', 'trap', 'env', 'watch', 'ssh', 'su', 'sg', 'bash', 'sh', 'dash', 'zsh', 'ksh', 'pwsh', 'powershell', 'cmd']
/**
 * The option by which a runner that does not head its command shows that it runs its argument (TOOL-aCountedHours-33
 * S3): a `-c` cluster, `-Command`, or `cmd`'s `/c`, which Git Bash spells `//c`.
 */
const COMMAND_OPTION = /^(?:-[a-z]*c|-command|\/\/?c)$/i

/** Whether <text> names the roles kit's `handoff` script and one of the two verbs the frame caller judges. */
function checkHandoffText(text) {
  return /\bhandoff\b/i.test(text) && /\b(?:frame|render)\b/.test(text)
}

/**
 * Every call of the roles kit's `handoff.py` in <cmd>, by scanHandoffReading. A command holding a `#` is read twice,
 * every unclear one a comment and every unclear one text, so a call either reading finds is answered; one `open` entry
 * follows them only where each reading holds one, since a reading that ends closed shows the text can be told
 * (TOOL-aCountedHours-33 S1). What neither reading sees is the list of escapes in this file's header.
 */
function scanHandoffCalls(cmd, tool) {
  const readings = (cmd.includes('#') ? [false, true] : [false]).map((hashText) => scanHandoffReading(cmd, tool, hashText))
  const opens = readings.map((r) => r.find((c) => c.open))
  return [...readings.flat().filter((c) => !c.open), ...(opens.every(Boolean) ? [opens[0]] : [])]
}

/**
 * The calls of `handoff.py` in one reading of <cmd>, each `{ text, verb, file }` (TOOL-aCountedHours-29 S3), read
 * from scanCommandHeads' entries under `opts.words`, so a prefix, a launcher held in a variable, `uv run`, `xargs`
 * and a PowerShell assignment are each read:
 *  1. an `open` entry, a text ending inside a quote or a heredoc, is answered as it stands where checkHandoffText
 *     admits its own text (TOOL-aCountedHours-31 S3), and dropped elsewhere
 *  2. the script is any word whose basename is `handoff.py`, or the module `handoff`, dotted or not, after a
 *     `-m` cluster; the first word after it opening with no `-` is `verb`, the next one `file`
 *  3. a launched script's arguments and the words of an interpreter's `-c` or `-e` program are walked no further
 *  4. where a word of COMMAND_RUNNERS, compared by basename, heads the entry, each later word holding whitespace is
 *     walked as a command of its own (`eval "<command>"`); where one stands later, those after the first
 *     COMMAND_OPTION that follows it (`xargs bash -c "<command>"`); with neither none is (TOOL-aCountedHours-33 S3)
 * A walked word stands after another, so it is shorter than <cmd> and the walk ends. An unquoted substitution after a
 * runner is read once by scanCommandHeads and once here, so each level of `eval $(eval $(...))` doubles the walk.
 */
function scanHandoffReading(cmd, tool, hashText) {
  const out = []
  for (const c of scanCommandHeads(cmd, 0, { inline: true, reserved: true, words: true, tool, hashText })) {
    if (c.open && checkHandoffText(c.text)) out.push(c)
    if (!c.argv) continue
    const a = c.argv
    a.forEach((w, i) => {
      if (buildBaseName(w) !== 'handoff.py' && !(i > 0 && /^-[A-Za-z]*m$/.test(a[i - 1]) && /(?:^|\.)handoff$/.test(w))) return
      const [verb, file] = a.slice(i + 1).filter((v) => !v.startsWith('-'))
      out.push({ text: c.text, verb, file })
    })
    if (c.launched || c.inline !== undefined) continue
    const runner = a.findIndex((w) => COMMAND_RUNNERS.includes(buildBaseName(w)))
    const from = runner > 0 ? a.findIndex((w, i) => i > runner && COMMAND_OPTION.test(w)) : runner
    if (from === -1) continue
    for (const w of a.slice(from + 1)) if (/\s/.test(w)) out.push(...scanHandoffReading(w, tool, hashText))
  }
  return out
}

/**
 * Whether a prompt writer's `frame` call is on its own work order (TOOL-aCountedHours-29 S1): null to admit, else the
 * reason to refuse. THE ONE EVALUATION ORDER:
 *  1. readAgentPrompt finds no prompt, or none it can trust → its reason
 *  2. the prompt holds other than one `gov:handoff` marker, that marker is not its first line, or its role is not
 *     FRAME_CALLER → refused
 *  3. the command names no file → refused
 *  4. no checkout root by resolveRoleRoot, or the file, placed under that root as `handoff.py frame` places it, is
 *     not the marker's `path` there → refused, naming the path
 *  5. the file there does not read, or does not hold exactly one marker equal to the prompt's → refused: a file
 *     rendered again after the spawn carries another task-sha
 * It hashes nothing: `check_handoff` re-derives the file's two hashes inside `frame`.
 */
function checkFrameOrder(call, data, env) {
  const path = require('path')
  const read = readAgentPrompt(data)
  if (read.why || read.deny) return `its own work order is not known: ${read.why || read.deny}`
  const marks = extractHandoffMarker(read.prompt)
  if (marks.length !== 1 || marks[0].line !== read.first || marks[0].role !== FRAME_CALLER) return `the prompt in ${read.from} does not open with the one marker of a ${FRAME_CALLER} work order`
  const own = marks[0]
  if (!call.file) return `the command names no work order, and its own is ${own.path}`
  const root = resolveRoleRoot(data.cwd, env)
  if (!root) return `no checkout root was found, so ${call.file} cannot be compared with its own work order ${own.path}`
  const file = path.resolve(root, buildNativePath(own.path))
  if (buildComparablePath(path.resolve(root, buildNativePath(call.file))) !== buildComparablePath(file)) return `its own work order is ${own.path}`
  let text
  try { text = require('fs').readFileSync(file, 'utf8') } catch (e) { return `${own.path} cannot be read under ${buildComparablePath(root)} (${(e && e.code) || e})` }
  const held = extractHandoffMarker(text)
  return held.length === 1 && held[0].line === own.line ? null : `${own.path} no longer holds the marker its prompt opens with, so it was rendered again after the spawn`
}

/**
 * `{ deny }` where <cmd> runs `handoff.py frame` and the payload's `agent_type` is not FRAME_CALLER, the main
 * session's absent one included; where a FRAME_CALLER runs `frame` on a file checkFrameOrder refuses, or runs
 * `render`, whose `--framed-by` would mint a work order its driver never recorded; and, for every caller, where
 * scanHandoffCalls answers an `open` entry, since a call after an open quote cannot be told from text; else null.
 * Every call scanHandoffCalls finds is judged, and the first refused one is shown. A command checkHandoffText does
 * not admit is never walked, so a fault in the walk cannot hold other work.
 */
function checkFrameCaller(cmd, data, env = process.env) {
  if (!checkHandoffText(cmd)) return null
  const writer = data.agent_type === FRAME_CALLER
  for (const c of scanHandoffCalls(cmd, data.tool_name)) {
    if (c.open) return { deny: renderFrameDeny(data, `${c.text} (a quote or a heredoc in it is left open, so its calls cannot be told from its text)`) }
    if (c.verb !== 'frame' && !(writer && c.verb === 'render')) continue
    const why = !writer ? '' : c.verb === 'render' ? `a ${FRAME_CALLER} never runs render` : checkFrameOrder(c, data, env)
    if (why !== null) return { deny: renderFrameDeny(data, why ? `${c.text} (${why})` : c.text) }
  }
  return null
}

// ---- the subagent context (TOOL-aRoutedQuill-4) ------------------------------------------------

/** The harness's cap on a hook's additionalContext, in characters (Claude Code's documentation). */
const ROUTE_CONTEXT_CAP = 10000
/** The card file the card engine renders into each session tree, ignored by every clone (PLAY-dOrderedCharter-8). */
// >>> card_file_rel_js -- canonical copy: the hooks kit's scratch-guard.js (byte-identical; gated)
const CARD_FILE_REL = '.claude/orientation-card.md'
// <<< card_file_rel_js

/**
 * What a subagent is told at SubagentStart, or '' to print nothing. THE ONE EVALUATION ORDER:
 *  1. session directory = `CLAUDE_PROJECT_DIR`, else the payload `cwd`; under no `.git` → ''
 *  2. no `.memory-tree.conf` at its toplevel → '' (the gate admits every write there)
 *  3. the conf unreadable, or UNARMED (checkUnarmed) → its one line
 *  4. `session_id` missing, no card under the common dir, no `## route`, no `- unit:` → one line
 *  5. otherwise the card path, its route lines byte for byte, one checkBuildable verdict per unit
 *     line, the ROUTED_PATHS value and what the gate refuses — route lines cut at a line boundary
 *     to ROUTE_CONTEXT_CAP, a cut unit line taking its verdict with it, and a closing count line
 *  6. one line per unit the build's RUN_STATE_FILE records as dispatched, the card does not route,
 *     and checkBuildable admits — the gate's step 9b through the same readDispatchedUnits, budgeted
 *     after the route lines. A dispatched unit that is not buildable is not listed, as step 9b lists
 *     none; nor is whether its pass committed checked (TOOL-aSmoothedDispatch-6)
 * The card is located as checkRouted locates it, so the context and the gate read one card.
 * When the session tree holds the card file, every text from step 3 on is wrapped in that file's first
 * and last lines, its level-1 envelope (PLAY-dOrderedCharter-8 S6), counted inside ROUTE_CONTEXT_CAP.
 */
function renderRouteContext(data, env) {
  const at = resolveSessionCommon(data, env)
  if (!at) return ''
  const { top, common } = at
  const envelope = readCardEnvelope(top)
  const text = renderRouteText(data, top, common, envelope ? envelope.length + 2 : 0)
  if (!envelope || !text) return text
  const wrapped = `${envelope.open}\n${text}\n${envelope.close}`
  // ponytail: a pair too long for the cap leaves the text bare rather than cut; the file is the engine's render
  return wrapped.length <= ROUTE_CONTEXT_CAP ? wrapped : text
}

/** The card file's envelope, `{ open, close, length }`, its first and last non-empty lines copied and never
 *  typed here; null when `<top>/.claude/orientation-card.md` is absent, unreadable or holds one line. */
function readCardEnvelope(top) {
  const fs = require('fs')
  const path = require('path')
  let lines
  try {
    lines = fs.readFileSync(path.join(top, CARD_FILE_REL), 'utf8').split(/\r?\n/).filter((l) => l !== '')
  } catch {
    return null
  }
  if (lines.length < 2) return null
  const open = lines[0]
  const close = lines[lines.length - 1]
  return { open, close, length: open.length + close.length }
}

/** renderRouteContext's text before its envelope, `reserve` characters of the cap held back for it. */
function renderRouteText(data, top, common, reserve) {
  const fs = require('fs')
  const { renderMessage } = loadMessages()
  const confShown = buildComparablePath(path.join(top, ROUTE_CONF))
  let confBytes
  try {
    confBytes = fs.readFileSync(path.join(top, ROUTE_CONF), 'utf8')
  } catch (e) {
    if (e && e.code === 'ENOENT') return ''
    return renderMessage('hooks.scratch-guard-subagent.conf-unreadable', { conf: confShown, why: (e && e.code) || e }, __dirname)
  }
  const memRoot = readConfKey(confBytes, 'MEMORY_ROOT')
  const routed = readConfKey(confBytes, 'ROUTED_PATHS')
  const unarmed = checkUnarmed(memRoot, routed)
  if (unarmed) return renderMessage('hooks.scratch-guard-subagent.unarmed', { conf: confShown, why: unarmed }, __dirname)
  const value = routed.trim()
  const sid = data.session_id ? String(data.session_id) : ''
  if (!sid) return renderMessage('hooks.scratch-guard-subagent.no-session', { routed: value }, __dirname)
  const card = readCard(common, sid)
  if (card.text === null) return renderMessage('hooks.scratch-guard-subagent.no-card', { card: card.shown, routed: value }, __dirname)
  const route = extractRouteUnits(card.text)
  if (!route.seen) return renderMessage('hooks.scratch-guard-subagent.no-route', { card: card.shown, routed: value }, __dirname)
  if (route.units.length === 0) return renderMessage('hooks.scratch-guard-subagent.no-unit', { card: card.shown, routed: value }, __dirname)
  const head = renderMessage('hooks.scratch-guard-subagent.route-head', { card: card.shown }, __dirname)
  const tail = [renderMessage('hooks.scratch-guard-subagent.route-tail', { conf: ROUTE_CONF, routed: value }, __dirname)]
  const renderVerdict = (u) => {
    const why = checkBuildable(u, route.build, top, memRoot.trim(), confBytes)
    if (why) return renderMessage('hooks.scratch-guard-subagent.unbuildable', { unit: u.unit, why }, __dirname)
    const st = readStatusCells(fs.readFileSync(path.join(top, buildNativePath(u.spec)), 'utf8'))
    return renderMessage('hooks.scratch-guard-subagent.buildable', { unit: u.unit, tier: st.tier, status: st.status }, __dirname)
  }
  const renderClosing = (n) => renderMessage('hooks.scratch-guard-subagent.closing', { count: n, card: card.shown, cap: ROUTE_CONTEXT_CAP }, __dirname)
  // Budgeted with the closing text at its longest, so whatever count it ends up naming still fits; every
  // length is the rendered text's, read from the table.
  let budget = ROUTE_CONTEXT_CAP - reserve - head.length - tail.reduce((s, l) => s + l.length + 1, 0) - (renderClosing(route.lines.length).length + 1)
  const kept = []
  const verdicts = []
  for (const l of route.lines) {
    const v = l.unit ? renderVerdict(l.unit) : ''
    const cost = l.text.length + 1 + (v ? v.length + 1 : 0)
    if (cost > budget) break
    budget -= cost
    kept.push(l.text)
    if (v) verdicts.push(v)
  }
  // Step 6: the gate's step 9b, read through the same function; only a buildable unit is named. Read
  // only when no card unit is buildable, the set and test `checkRouted` walks at step 9a before it
  // reaches 9b (TOOL-aSmoothedDispatch-8 S6): a card unit that admits means no dispatch row is read.
  if (!route.units.some((u) => !checkBuildable(u, route.build, top, memRoot.trim(), confBytes))) {
    const dispatched = readDispatchedUnits(top, memRoot.trim(), route.build)
    const onCard = new Set(route.units.map((u) => u.unit))
    for (const u of dispatched.units) {
      if (onCard.has(u.unit) || checkBuildable(u, route.build, top, memRoot.trim(), confBytes)) continue
      const st = readStatusCells(fs.readFileSync(path.join(top, buildNativePath(u.spec)), 'utf8'))
      const v = renderMessage('hooks.scratch-guard-subagent.dispatched', { unit: u.unit, file: dispatched.file, tier: st.tier, status: st.status }, __dirname)
      if (v.length + 1 > budget) break
      budget -= v.length + 1
      verdicts.push(v)
    }
  }
  const out = [head, ...kept, ...verdicts, ...tail]
  if (kept.length < route.lines.length) out.push(renderClosing(route.lines.length - kept.length))
  return out.join('\n')
}

/** The session's toplevel and common dir, `{ top, common }`, or null: `CLAUDE_PROJECT_DIR`, else the payload `cwd`, walked to its `.git`. */
function resolveSessionCommon(data, env) {
  const path = require('path')
  const start = env.CLAUDE_PROJECT_DIR || (typeof data.cwd === 'string' ? data.cwd : '')
  if (!start) return null
  const hit = resolveToplevel(path.resolve(buildNativePath(start)))
  const common = hit && resolveCommonDir(hit)
  if (!common) return null
  return { top: hit.toplevel, common }
}

// ---- the slow-suite grant (TOOL-aWarnedSuite-1) ------------------------------------------------

/** The grant files' directory under the common dir; `check_suite_grant` in suite-grant.sh spells the same segment. */
const SUITE_GRANT_DIR = 'suite-grants'
/** One phrase line: `slow suites: all` or `slow suites: <name>[, <name>…]`, the prefix matched ignoring case. */
const SUITE_PHRASE = /^[ \t]*slow suites:[ \t]*([A-Za-z0-9][A-Za-z0-9._-]*(?:[ \t]*,[ \t]*[A-Za-z0-9][A-Za-z0-9._-]*)*)[ \t]*$/i

/** TOOL-dSettledFork-5: the owner's refusal log under SUITE_GRANT_DIR; gate-guard.js spells the same name, pinned equal by its suite. */
const SUITE_REFUSAL_LOG = 'refusals.log'
/**
 * A typed refusal of slow suites (TOOL-dSettledFork-5 S6), on a line that is no `>` quotation, in any
 * case: `no`, `without`, `no more` or `no further`, an optional `any`, then `slow suite(s)`; `do not`,
 * `don't` or `never`, then `run` or `start`, an optional `any`, `the` or `more`, then `slow suite(s)`;
 * and `slow suites:` whose whole list is `none` or `no`. Matching too much only withholds a grant, so
 * `no slow suites were run` refuses too. NOT READ: a refusal in other words or another language.
 */
const SUITE_REFUSALS = [
  /(?:^|[^A-Za-z0-9_])(?:no(?:[ \t]+(?:more|further))?|without)[ \t]+(?:any[ \t]+)?slow[ \t]+suites?(?![A-Za-z0-9_])/i,
  /(?:^|[^A-Za-z0-9_])(?:do[ \t]+not|don['\u2019]t|never)[ \t]+(?:run|start)[ \t]+(?:(?:any|the|more)[ \t]+)?slow[ \t]+suites?(?![A-Za-z0-9_])/i,
  /^[ \t]*slow suites:[ \t]*(?:none|no)[ \t]*$/i,
]

/**
 * The prompt's lines read in order (TOOL-dSettledFork-5 S6): `{ names, refused }`. A phrase line adds its
 * names, `all` folding them to `['all']`, and lifts a refusal above it; a refusal line empties the names
 * collected so far and stands until a later phrase line, so the last line decides. `names` is null when
 * none stands; a line quoted with `>` is neither.
 */
function extractSuiteGrant(prompt) {
  let names = new Set()
  let refused = false
  for (const line of String(prompt || '').replace(/\r/g, '').split('\n')) {
    if (/^[ \t]*>/.test(line)) continue
    if (SUITE_REFUSALS.some((re) => re.test(line))) { names = new Set(); refused = true; continue }
    const m = SUITE_PHRASE.exec(line)
    if (!m) continue
    refused = false
    for (const n of m[1].split(',')) names.add(n.trim().toLowerCase() === 'all' ? 'all' : n.trim())
  }
  return { names: names.size === 0 ? null : names.has('all') ? ['all'] : [...names], refused }
}

/** `ref: refs/heads/x` in `<gitDir>/HEAD` -> the ref; a detached HEAD or an unreadable file -> null. */
function readHeadRef(gitDir) {
  const fs = require('fs')
  const path = require('path')
  try {
    const m = /^ref:\s*(\S+)/.exec(fs.readFileSync(path.join(gitDir, 'HEAD'), 'utf8').trim())
    return m ? m[1] : null
  } catch {
    return null
  }
}

/**
 * The owner's refusal recorded (TOOL-dSettledFork-5 S6): one `<epoch> TAB refuse TAB <session id> TAB
 * <branch>` row of `<common>/suite-grants/SUITE_REFUSAL_LOG` per distinct branch among the project
 * directory's worktree and the payload directory's, each whose common dir is `at.common`, read by
 * readHeadRef, a detached HEAD and a session id of the wrong shape each written `-`; THEN the session's
 * `<id>.tsv` emptied where it exists, so a failure between the two leaves the refusal standing. `kind`
 * `lift` appends the same rows as `lift` and empties nothing. gate-guard.js's readSuiteRefusal reads it.
 */
function writeSuiteRefusal(data, env, at, kind) {
  const fs = require('fs')
  const path = require('path')
  const sid = typeof data.session_id === 'string' && SESSION_ID_SHAPE.test(data.session_id) ? data.session_id : '-'
  const dir = path.join(at.common, SUITE_GRANT_DIR)
  const now = Math.floor(Date.now() / 1000)
  const refs = []
  for (const start of [env.CLAUDE_PROJECT_DIR, typeof data.cwd === 'string' ? data.cwd : '']) {
    if (!start) continue
    const hit = resolveToplevel(path.resolve(buildNativePath(start)))
    if (!hit || resolveCommonDir(hit) !== at.common) continue
    let gitDir = hit.gitPath
    if (hit.isFile) {
      const m = /gitdir:\s*(.+)/.exec(fs.readFileSync(hit.gitPath, 'utf8'))
      if (!m) continue
      gitDir = path.resolve(hit.toplevel, m[1].trim())
    }
    const ref = readHeadRef(gitDir) || '-'
    if (!refs.includes(ref)) refs.push(ref)
  }
  const rows = (refs.length ? refs : ['-']).map((ref) => `${now}\t${kind}\t${sid}\t${ref}\n`).join('')
  fs.mkdirSync(dir, { recursive: true })
  fs.appendFileSync(path.join(dir, SUITE_REFUSAL_LOG), rows, 'utf8')
  if (kind !== 'refuse' || sid === '-') return
  const own = path.join(dir, sid + '.tsv')
  if (fs.existsSync(own)) fs.writeFileSync(own, '', 'utf8')
}

/**
 * The prompt branch: on a standing phrase line appends `<epoch>\t<session id>\t<names>` to
 * `<common>/suite-grants/<session id>.tsv`, and only where SUITE_REFUSAL_LOG exists a `lift` row for the
 * session and its branches; on a standing refusal records it through writeSuiteRefusal. A refusal that
 * could not be recorded prints one line on stdout saying so; nothing else is printed.
 */
function writeSuiteGrant(data, env) {
  const fs = require('fs')
  const path = require('path')
  const { names, refused } = extractSuiteGrant(data.prompt)
  if (refused) {
    let done = false
    try {
      const at = resolveSessionCommon(data, env)
      if (at) { writeSuiteRefusal(data, env, at, 'refuse'); done = true }
    } catch { done = false }
    if (!done) process.stdout.write('scratch-guard: the refusal of slow suites typed here could not be recorded, so a hook may still grant one; type it again from inside the repository\n')
    return
  }
  if (!names) return
  const sid = typeof data.session_id === 'string' ? data.session_id : ''
  if (!SESSION_ID_SHAPE.test(sid)) return
  const at = resolveSessionCommon(data, env)
  if (!at) return
  const dir = path.join(at.common, SUITE_GRANT_DIR)
  fs.mkdirSync(dir, { recursive: true })
  fs.appendFileSync(path.join(dir, sid + '.tsv'), `${Math.floor(Date.now() / 1000)}\t${sid}\t${names.join(' ')}\n`, 'utf8')
  if (fs.existsSync(path.join(dir, SUITE_REFUSAL_LOG))) writeSuiteRefusal(data, env, at, 'lift')
}

/** The first target whose comparable form holds a `suite-grants/` segment, or null: only the prompt hook writes a grant. */
function checkGrantWrite(targets) {
  return targets.find((t) => typeof t === 'string' && /(^|\/)suite-grants\//.test(buildComparablePath(t))) || null
}

// The three read tools the main-loop read arm judges (TOOL-dBoundRoles-10 S2); `main` routes them to
// checkDriverRead and exits, so a read never reaches checkRouted or the Bash checks.
const READ_TOOLS = ['Read', 'Grep', 'Glob']

/**
 * THE MAIN-LOOP READ ARM (TOOL-dBoundRoles-10 S1): the policy key `driver.reads` over a `Read`,
 * `Grep` or `Glob` payload, first match wins. null admits, `{ witness }` admits with one line,
 * `{ deny }` refuses.
 *  1. the payload carries an `agent_type` -> null: a worker keeps its read-only probes (RL-5).
 *  2. the payload `cwd`, else `env.CLAUDE_PROJECT_DIR`, lies in no repository -> null, not this arm's.
 *  3. no policy kit resolves beside this hook (this file's resolvePolicyHelper) -> witness,
 *     `driver.reads unarmed`.
 *  4. `readPolicy('driver.reads')` at the toplevel, the landed revision's value, never the working
 *     tree's: a reader that throws or refuses -> witness naming the reader's line, the read admitted,
 *     since the reads that repair a broken policy mirror are the driver's (TOOL-dBoundRoles-43 S40).
 *  5. `read-only-probes` -> null; `state-reads-only` and a `Read` -> null; any other value and tool,
 *     `state-reads-only`'s `Grep` and `Glob` and every read under `none-scout-only` -> deny.
 * Each refusal names the key, its value, the driver's remedy, a scout dispatched through a rendered
 * handoff, and the owner's, another value set through the policy file's one door (S6). WHAT IT DOES
 * NOT CHECK: which file a `Read` names, since no record says what the driver was handed (§8 F1); and
 * the main loop's `grep`, `find` or `cat` run through Bash, which this arm never sees.
 */
function checkDriverRead(data, env) {
  if (data && typeof data.agent_type === 'string' && data.agent_type !== '') return null
  const fs = require('fs')
  const tool = data.tool_name
  const start = (typeof data.cwd === 'string' && data.cwd !== '') ? data.cwd : ((env && env.CLAUDE_PROJECT_DIR) || '')
  const hit = start ? resolveToplevel(start) : null
  if (!hit) return null
  const helper = resolvePolicyHelper()
  if (!helper || !fs.existsSync(helper)) {
    return { witness: `driver.reads unarmed — no policy kit resolves beside this hook, so the main loop's ${tool} is admitted (TOOL-dBoundRoles-10)` }
  }
  let v
  try {
    v = require(helper).readPolicy('driver.reads', { repo: hit.toplevel }).value
  } catch (e) {
    // TOOL-dBoundRoles-43 S40 (§8 F13): a broken policy mirror is no fault of the driver's, and the reads that
    // repair it are the driver's own, so a throw or a refusal of the reader admits the read with one witness
    return { witness: `driver.reads unread — the policy reader refused (${String((e && e.message) || e).split(/\r?\n/)[0]}), so the main loop's ${tool} is admitted while the policy is repaired (TOOL-dBoundRoles-43)` }
  }
  if (v === 'read-only-probes' || (v === 'state-reads-only' && tool === 'Read')) return null
  const { renderRefusal } = loadMessages()
  if (v === 'state-reads-only') return { deny: renderRefusal('hooks.scratch-guard.driver-read.state-reads-only', { tool }, __dirname) }
  if (v === 'none-scout-only') return { deny: renderRefusal('hooks.scratch-guard.driver-read.none-scout-only', { tool }, __dirname) }
  return { deny: renderRefusal('hooks.scratch-guard.driver-read.malformed', { tool, value: JSON.stringify(v) }, __dirname) }
}

// ---- the item boundary (KICK-dKeptSession-13 S7) -------------------------------------------------

/**
 * The item in flight, as the card file at `<top>/` CARD_FILE_REL holds it (KICK-dKeptSession-8 S3):
 * null when that file is absent (ENOENT), a throw on any other read error, else
 * `{ owner, build, pointers, item }`. `owner` is the session the first `card-owner —` line names, or
 * ''; `build` the route's `- build:` (extractRouteUnits); `pointers` whether a `## pointers` heading
 * stands; `item` the section's first `item —` line, the section ended at the next `## ` heading or the
 * READY line, parsed into `{ key, at }` for an instance key `<item tag>@<pass>#<8 hex>`, `{ none: true,
 * at }` for `none`, `{ skipped: <why>, at }` for `skipped: ` and a non-empty why, the card engine's
 * line when its position read does not answer (KICK-dKeptSession-43), the why running to the line's
 * last ` · at` tail, `{ malformed: <line>, at }` for any other value, or null with no such line. `at`
 * is the line's ` · at <hex|unborn>` tail, or null. No spawn: one file read. checkItemBoundary and the
 * actions.free arm read the line here, and nowhere else.
 */
function readItemPointer(top) {
  const fs = require('fs')
  const path = require('path')
  let text
  try {
    text = fs.readFileSync(path.join(top, CARD_FILE_REL), 'utf8')
  } catch (e) {
    if (e && e.code === 'ENOENT') return null
    throw e
  }
  const lines = text.split(/\r?\n/)
  const owner = lines.map((l) => /^card-owner — ([A-Za-z0-9][A-Za-z0-9._-]*)(?: · .*)?$/.exec(l)).find(Boolean)
  let pointers = false
  let inPointers = false
  let item = null
  for (const l of lines) {
    if (/^## pointers\s*$/.test(l)) { pointers = true; inPointers = true; continue }
    if (inPointers && (l.startsWith('## ') || l.replace(/^- /, '').startsWith('READY — '))) inPointers = false
    if (!inPointers || item || !l.startsWith('item — ')) continue
    const m = / · at ([0-9a-f]+|unborn)$/.exec(l)
    const value = l.slice('item — '.length, m ? m.index : l.length)
    const at = m ? m[1] : null
    const skip = /^skipped: (.+)$/.exec(value)
    item = /^[^\s@#]+@[^\s@#]+#[0-9a-f]{8}$/.test(value) ? { key: value, at } : value === 'none' ? { none: true, at }
      : skip && skip[1].trim() ? { skipped: skip[1], at } : { malformed: l, at }
  }
  return { owner: owner ? owner[1] : '', build: extractRouteUnits(text).build, pointers, item }
}

/**
 * THE ITEM-BOUNDARY STEP, run from `main` after every arm admits a Bash or PowerShell call: what the
 * call is told, or '' for nothing. It never refuses. THE ONE EVALUATION ORDER:
 *  1. `agent_type` or `agent_id` present, or a `session_id` that is not id-shaped → '' (the main
 *     session's step alone)
 *  2. the payload `cwd`, else `CLAUDE_PROJECT_DIR`, under no `.git` → ''
 *  3. the tree's card file at CARD_FILE_REL absent or unreadable, its `card-owner —` line naming another
 *     session, or its route naming no build → '' — the card file is read through readItemPointer, the
 *     one reader of the `item —` line the actions.free arm shares, and no checker spawned
 *  4. `<git common dir>/orientation/<sid>.boundary` present → its text, cut to ROUTE_CONTEXT_CAP, is the
 *     return, and the file is unlinked; then the rows below
 *  5. readItemPointer's `at`, of the card's first `## pointers` `item —` line, equal to `git rev-parse --short=8 HEAD` → no verb,
 *     the one git spawn
 *  6. otherwise the kickoff checker's `--card --boundary` starts DETACHED, `--out` naming that file, run
 *     by the bash resolveCardBash finds, and the step returns without waiting: the verb's position read
 *     alone took 7.3 s, so its lines are reported at the next shell call after it finishes (§8 F4)
 * `checker` overrides the resolved one, for the self-test's stub. WHAT THIS DOES NOT CHECK: a boundary
 * with no local commit, which the next commit or transition notices; a verb the session's next call
 * starts while one runs, which derives the same answer, a lost compare-and-swap re-rendering once.
 */
function checkItemBoundary(data, env, checker) {
  const fs = require('fs')
  const path = require('path')
  const { spawn, spawnSync } = require('child_process')
  if (!data || data.agent_type || data.agent_id) return ''
  const sid = typeof data.session_id === 'string' ? data.session_id : ''
  if (!/^[A-Za-z0-9][A-Za-z0-9._-]*$/.test(sid)) return ''
  const start = typeof data.cwd === 'string' && data.cwd ? data.cwd : (env && env.CLAUDE_PROJECT_DIR) || ''
  if (!start) return ''
  const hit = resolveToplevel(path.resolve(buildNativePath(start)))
  const common = hit && resolveCommonDir(hit)
  if (!common) return ''
  let ptr
  try { ptr = readItemPointer(hit.toplevel) } catch { return '' }
  if (!ptr || ptr.owner !== sid) return ''
  const build = ptr.build
  if (!/^[A-Za-z0-9]+$/.test(build)) return ''
  const file = path.join(common, 'orientation', `${sid}.boundary`)
  let context = ''
  if (fs.existsSync(file)) {
    context = fs.readFileSync(file, 'utf8').trim().slice(0, ROUTE_CONTEXT_CAP)
    fs.unlinkSync(file)
  }
  const at = ptr.item ? ptr.item.at : null
  if (at !== null) {
    const r = spawnSync('git', ['rev-parse', '--short=8', 'HEAD'], { cwd: hit.toplevel, encoding: 'utf8', timeout: CARD_PATH_BOUND_MS, stdio: ['ignore', 'pipe', 'pipe'], windowsHide: true })
    if (r && r.status === 0 && String(r.stdout || '').trim() === at) return context
  }
  const engine = checker === undefined ? resolveKickoffChecker() : checker
  if (!engine) return context
  const found = resolveCardBash(engine)
  if (!found.bash) return context
  // The file's spelling with forward slashes, the one a bash on every host reads as one path.
  const args = [engine, '--card', '--boundary', '--build', build, '--session', sid, '--out', file.replace(/\\/g, '/')]
  if (typeof data.transcript_path === 'string' && data.transcript_path) args.push('--transcript', data.transcript_path.replace(/\\/g, '/'))
  const child = spawn(found.bash, args, { cwd: hit.toplevel, detached: true, stdio: 'ignore', windowsHide: true })
  child.on('error', () => {})
  child.unref()
  return context
}

// ---- the actions.free arm (KICK-dKeptSession-8) -------------------------------------------------

/** The heads of the two commands that move a session to its next item: the loop kit's position engine
 *  (`<slug> --boundary <pointer>`) and the kickoff checker (`--card --boundary`). */
const BOUNDARY_HEADS = ['position.py', 'manifest-check.sh']
/** The log of each off-item act `recorded-anything` admits, under the git common dir. */
const FREE_ACTIONS_LOG = 'gov-free-actions.log'

/**
 * The act a tool call is, strongest first (S2): `push` where PUSH_SHAPED matches a Bash or PowerShell
 * command's view, read for that tool, `commit` where COMMIT_SHAPED does, `write` for a WRITE_TOOLS call or a command in
 * which scanWriteTargets finds a target, `spawn` for an `Agent` or `Workflow` call, else `read`. The
 * command line is read as text: a write from inside a script file the command runs reads `read`.
 */
function deriveActClass(data) {
  const tool = data && data.tool_name
  if (WRITE_TOOLS.includes(tool)) return 'write'
  if (tool === 'Agent' || tool === 'Workflow') return 'spawn'
  if (!TOOLS.includes(tool)) return 'read'
  const cmd = String((data.tool_input && data.tool_input.command) || '')
  const view = buildCommandView(cmd, tool)
  if (PUSH_SHAPED.test(view)) return 'push'
  if (COMMIT_SHAPED.test(view)) return 'commit'
  return scanWriteTargets(cmd, data.cwd, tool).length > 0 ? 'write' : 'read'
}

/** The heads that move a command to another directory, as buildBaseName spells them. */
const DIRECTORY_MOVES = ['cd', 'pushd', 'popd', 'chdir', 'sl', 'set-location', 'push-location', 'pop-location']
/** The options of a `git commit` that choose no path, the first list with a value (TOOL-dSettledFork-3 S3). */
const COMMIT_VALUE_OPTIONS = ['-m', '--message', '-F', '--file', '--trailer', '--author', '--date', '--cleanup']
const COMMIT_BARE_OPTIONS = ['-q', '--quiet', '-v', '--verbose', '-s', '--signoff', '--no-edit']
/** The verbs a `git` command beside the judged commit may have: each reads, so the index stands. */
const GIT_READ_VERBS = ['status', 'diff', 'log', 'show', 'rev-parse']

/**
 * Why the index of the tree at `top` cannot answer for the commit <cmd> makes, or '' where it can
 * (TOOL-dSettledFork-3 S3). It answers for one plain `git commit` in that tree, under `-C` alone before
 * the verb and the two option lists above after it, with every other `git` of the line a GIT_READ_VERBS
 * one, at most one `cd`, and no word outside the commit's own arguments naming a `GIT_` variable. A
 * value opening an unquoted expansion may split into more words, so it is not read. `heads` is
 * scanCommandHeads' inline, reserved answer. What a script the line runs stages is not seen.
 */
function scanCommitShape(cmd, heads, top, cwd, tool) {
  const path = require('path')
  const gits = []
  for (const c of heads) {
    if (!c.raw) continue
    const own = buildBaseName(c.head) === 'git'
    c.raw.forEach((w, i) => { if (own ? i === 0 : w === 'git') gits.push({ c, own, argv: c.argv.slice(i), raw: c.raw.slice(i) }) })
  }
  for (const g of gits) {
    g.at = 1
    while (g.at < g.argv.length && g.argv[g.at].startsWith('-')) g.at += GIT_VALUE_FLAGS.includes(g.argv[g.at]) ? 2 : 1
    g.verb = g.argv[g.at] || ''
  }
  const view = buildCommandView(cmd, tool)
  const shaped = [...view.matchAll(new RegExp(COMMIT_SHAPED.source, 'g'))]
  const commits = gits.filter((g) => g.verb === 'commit')
  const one = commits[0]
  if (commits.length !== 1 || shaped.length !== 1 || !one.own || !/^(?:time\s+|timeout\s+(?:(?:-\S+|\d\S*)\s+)+)*git\s/.test(one.c.text)) return 'the command is not one plain git commit'
  const beside = gits.find((g) => g !== one && !GIT_READ_VERBS.includes(g.verb))
  if (beside) return `git ${beside.verb} runs beside the commit`
  for (let k = 1; k < one.at; k += 2) if (one.argv[k] !== '-C') return `${one.argv[k]} stands before the verb`
  for (let k = one.at + 1; k < one.argv.length; k++) {
    const w = one.argv[k]
    if (COMMIT_BARE_OPTIONS.includes(w)) continue
    const glued = COMMIT_VALUE_OPTIONS.some((o) => w !== o && w.startsWith(o.startsWith('--') ? `${o}=` : o))
    if (!glued && !COMMIT_VALUE_OPTIONS.includes(w)) return `the index does not answer for ${w}`
    if (!glued) k++
    if (k >= one.argv.length) return `${w} has no value`
    if (/^[^\x22\x27]*[$\x60]/.test(one.raw[k])) return `the value ${one.raw[k]} is unquoted and may be more than one word`
  }
  const from = shaped[0].index
  const to = from + shaped[0][0].length
  const stop = view.slice(to).search(/[;|&()\n]/)
  for (const t of view.matchAll(new RegExp(VIEW_TOKEN, 'g'))) {
    if (t.index >= to && (stop === -1 || t.index < to + stop)) continue
    if (/(?:^|[^A-Za-z0-9_])GIT_/i.test(cmd.slice(t.index, t.index + t[0].length))) return 'the command names a GIT_ variable'
  }
  const moves = heads.filter((c) => c.raw && DIRECTORY_MOVES.includes(buildBaseName(c.head)))
  if (moves.length > 1 || moves.some((c) => buildBaseName(c.head) !== 'cd')) return 'the command changes directory more than the one cd this check follows'
  const targets = extractCommitTarget(cmd, view, from, to)
  const start = cwd && !targets.some(checkUnwalkableTarget) ? path.resolve(buildNativePath(cwd), ...targets.map(buildNativePath)) : ''
  const hit = start && require('fs').existsSync(start) ? resolveToplevel(start) : null
  const buildTreeKey = (p) => buildComparablePath(resolveRealPath(p) || p)
  return hit && buildTreeKey(hit.toplevel) === buildTreeKey(top) ? '' : `the commit's tree is not read as ${buildComparablePath(top)}, the tree of this card`
}

/**
 * The repo-relative paths the index of the tree at `top` holds staged, both sides of a rename listed and
 * a submodule among them, or null where git does not answer (TOOL-dSettledFork-3 S3).
 */
function readStagedPaths(top) {
  let r = null
  try {
    r = require('child_process').spawnSync('git', ['diff', '--cached', '--name-only', '--no-renames', '--ignore-submodules=none', '-z'], { cwd: top, encoding: 'utf8', timeout: 20000, maxBuffer: 64 * 1024 * 1024, windowsHide: true })
  } catch { return null }
  return r.status === 0 && !r.error ? String(r.stdout || '').split('\0').filter(Boolean) : null
}

/**
 * The indexes the memory-tree kit's `gen_build_index.py` writes beside a build change, repo-relative
 * (TOOL-dSettledFork-3 S2): the `path` of each `[[generated]]` row of that kit's `kit.toml` whose
 * `generator` is that program, `{memory_root}` filled in. A row whose `when` is `<conf>:<KEY>=<value>`
 * counts where that conf at `top` says so; one of another shape, or a path still holding a token, is
 * dropped. No kit, or no descriptor, is the empty list. The unattended kit's
 * `resolve_generated_indexes` reads the same rows of every kit.
 */
function readGeneratedIndexes(top, memRoot) {
  const fs = require('fs')
  const path = require('path')
  const generator = 'gen_build_index.py'
  let lines
  try { lines = fs.readFileSync(path.join(resolveKitDir('memory-tree', generator, __dirname), 'kit.toml'), 'utf8').split(/\r?\n/) } catch { return [] }
  const rows = []
  let row = null
  for (const l of lines) {
    if (/^\[/.test(l)) {
      row = /^\[\[generated\]\]\s*$/.test(l) ? {} : null
      if (row) rows.push(row)
      continue
    }
    const m = row && /^(path|generator|when)\s*=\s*"([^"]*)"/.exec(l)
    if (m) row[m[1]] = m[2]
  }
  const checkWhen = (when) => {
    if (when === undefined) return true
    const m = /^([^:]+):([A-Za-z_][A-Za-z0-9_]*)=(.*)$/.exec(when)
    try { return Boolean(m) && readConfKey(fs.readFileSync(path.join(top, m[1]), 'utf8'), m[2]) === m[3] } catch { return false }
  }
  return rows.filter((r) => r.generator === generator && r.path && checkWhen(r.when))
    .map((r) => r.path.replace('{memory_root}/', memRoot ? `${memRoot}/` : '').replace(/\/+$/, ''))
    .filter((p) => p && !/[{}]/.test(p))
}

/**
 * THE TWO ROUTES a `write` or a `commit` has at `item — none` under read-only-probes
 * (TOOL-dSettledFork-3 S2 to S4): `{ witness }` where every path of the act is covered, else `{ lines }`,
 * the two a refusal adds. The paths are the write targets, a real device (DEVICE_NAME) dropped and every
 * other target placed through buildNativePath, `/dev/../<path>` where the shell writes it, and for a commit
 * the staged paths too, once scanCommitShape says the index answers for it. The records route covers a path
 * below `<MEMORY_ROOT>/builds/<build>/`, and a staged one readGeneratedIndexes names; nothing else under
 * `builds/` is covered, nor is another tree's path or one that cannot be placed; readRedLane, read once
 * and only where a path needs it, covers the rest. An act with no path to judge is refused.
 */
function checkFreeRoutes(data, cls, top, build, env) {
  const path = require('path')
  const tool = data.tool_name
  const ti = data.tool_input && typeof data.tool_input === 'object' ? data.tool_input : {}
  const cwd = typeof data.cwd === 'string' ? data.cwd : ''
  const shell = TOOLS.includes(tool)
  const cmd = shell ? String(ti.command || '') : ''
  const heads = shell ? scanCommandHeads(cmd, 0, { inline: true, reserved: true, tool }) : []
  let conf = ''
  try { conf = require('fs').readFileSync(path.join(top, ROUTE_CONF), 'utf8') } catch { conf = '' }
  const declared = (readConfKey(conf, 'MEMORY_ROOT') || '').trim()
  const memRoot = declared.replace(/\\/g, '/').replace(/^\.(?:\/|$)/, '').replace(/\/+$/, '')
  const builds = declared ? `${memRoot ? `${memRoot}/` : ''}builds` : ''
  const where = builds ? `below ${builds}/${build}/` : `which no MEMORY_ROOT of ${ROUTE_CONF} places`
  const buildRefusal = (why) => ({ lines: `Two acts are admitted at item — none: a red fix, while a leg is recorded red on this branch, and the records of ${build}, ${where}.\nThis one is neither: ${why}.\n` })
  const staging = 'stage first, then commit in a call of its own'

  let staged = []
  if (cls === 'commit') {
    const why = scanCommitShape(cmd, heads, top, cwd, tool)
    if (why) return buildRefusal(`${why}; ${staging}`)
    staged = readStagedPaths(top)
    if (staged === null) return buildRefusal('git did not list the staged paths')
    if (staged.length === 0) return buildRefusal(`nothing is staged; ${staging}`)
  }

  // One path's route: `{ shown }` with `records`, `lane` or the `why` nothing covers it.
  let generated = null
  const derivePathRoute = (shown, rel, isStaged) => {
    if (builds) {
      const own = `${builds}/${build}/`
      if (rel.startsWith(own) && rel.length > own.length) return { shown, records: true }
      if (isStaged) {
        if (generated === null) generated = readGeneratedIndexes(top, memRoot)
        if (generated.some((g) => checkUnderRoot(rel, g))) return { shown, records: true }
      }
      if (checkUnderRoot(buildComparablePath(rel), buildComparablePath(builds))) return { shown, why: `it lies under ${builds}/ and outside the records of ${build}` }
    }
    return { shown, lane: true }
  }
  const checkGit = (c) => c.raw && buildBaseName(c.head) === 'git' && c.argv.includes('apply')
  const moved = heads.some((c) => c.raw && (DIRECTORY_MOVES.includes(buildBaseName(c.head)) || /(?:^|\s)env\s(?:.*\s)?(?:-C|--chdir)/.test(c.text)))
  const patched = heads.some((c) => checkGit(c) && (c.argv[1] !== 'apply' || c.argv.some((w) => /^(?:-p|--directory)/.test(w))))
  const home = env.HOME || env.USERPROFILE || ''
  const deriveTargetRoute = (t) => {
    const shown = t.value
    const v = home ? shown.replace(/^(?:~|\$\{HOME\}|\$HOME)(?=\/|\\|$)/, () => home) : shown
    if (/[$\x60]/.test(v) || v.startsWith('~')) return { shown, why: 'it is computed when the command runs, so it cannot be placed' }
    const native = buildNativePath(v)
    if (!path.isAbsolute(native)) {
      if (!cwd) return { shown, why: 'it is relative and the payload carries no cwd, so it cannot be placed' }
      if (moved || (patched && t.why === 'git apply')) return { shown, why: 'it is relative in a command that changes directory, so it cannot be placed' }
    }
    const target = resolveTargetPlace(native, cwd)
    const at = resolveToplevel(target)
    if (!at) return { shown, lane: true }
    if (buildComparablePath(at.toplevel) !== buildComparablePath(resolveRealPath(top) || top)) return { shown, why: 'it lies in another repository or worktree' }
    return derivePathRoute(shown, path.relative(at.toplevel, target).split(path.sep).join('/'), false)
  }
  const named = shell ? scanWriteTargets(cmd, cwd, tool) : cls === 'write' ? [{ value: String(ti.file_path || ti.notebook_path || ''), why: '' }] : []
  const writes = named.filter((t) => t.value && !DEVICE_NAME.test(t.value) && !(tool === 'PowerShell' && /^\$null$/i.test(t.value)))
  const routes = [...writes.map(deriveTargetRoute), ...staged.map((rel) => derivePathRoute(rel, rel, true))]
  if (routes.length === 0) return buildRefusal('it names no path this check can judge')

  const lane = routes.some((r) => r.lane) ? readRedLane(resolveToplevel(top), typeof data.agent_type === 'string' ? data.agent_type : '') : { admit: null, why: '' }
  const stop = routes.find((r) => r.why || (r.lane && !lane.admit))
  if (stop) return buildRefusal(`${stop.shown} — ${stop.why || lane.why || `it lies outside the records of ${build}, and the red-fix lane is shut`}`)
  const said = []
  if (lane.admit) said.push(lane.admit.witness.replace(/^.*? — /, ''))
  if (routes.some((r) => r.records)) said.push(`the records of ${build}`)
  return { witness: `actions.free admits this ${tool} ${cls} at item — none — ${said.join(' · ')}` }
}

/**
 * THE SEVENTH CHECK'S ONE EVALUATION ORDER (KICK-dKeptSession-8 S3, S4, S7): null to admit silently,
 * `{ unarmed }` or `{ witness }` to admit with that line, `{ deny }` with the refusal's lines and no hook
 * prefix, which rule 9 of spawn-guard.js prefixes with its own; a `note` rides a deny or a witness, or
 * admits alone, when the value read the default. A throw is the caller's refusal.
 *  1. no checkout root (resolveRoleRoot over the payload `cwd`, then `CLAUDE_PROJECT_DIR`) → null
 *  2. readItemPointer: no card file, or no `## pointers` heading → null; a card file that exists and
 *     does not read throws
 *  3. a `card-owner —` line naming another session, or none, or a route naming no build → unarmed
 *  4. ARMED. No `item —` line, or a malformed one → throw, its message `item pointer malformed:
 *     <line>`; a skipped one → unarmed, `item pointer skipped: <why>` (KICK-dKeptSession-43); an
 *     instance key → null, under every value
 *  5. `item — none`: readPolicyValue('actions.free'); absent or refused reads read-only-probes, noted
 *  6. read-only-probes admits a `read`, and a `write` or `commit` checkFreeRoutes covers; item-reads-only
 *     a `read` whose every simple command's head is in BOUNDARY_HEADS; recorded-anything every act, one
 *     line in FREE_ACTIONS_LOG for each that is no `read`; anything else refuses
 */
function checkFreeAction(data, env) {
  const fs = require('fs')
  const path = require('path')
  const top = resolveRoleRoot(typeof data.cwd === 'string' ? data.cwd : '', env)
  if (!top) return null
  const ptr = readItemPointer(top)
  if (!ptr || !ptr.pointers) return null
  const shown = buildComparablePath(path.join(top, CARD_FILE_REL))
  const sid = typeof data.session_id === 'string' ? data.session_id : ''
  if (!ptr.owner || ptr.owner !== sid) return { unarmed: `the card file ${shown} names card-owner ${ptr.owner || '(none)'}, and this call's session is ${sid || '(none)'}` }
  if (!/^[A-Za-z0-9]+$/.test(ptr.build)) return { unarmed: `the card file ${shown} routes no build` }
  if (!ptr.item) throw new Error(`the ## pointers of ${shown} carry no item — line`)
  if (ptr.item.skipped !== undefined) return { unarmed: `item pointer skipped: ${ptr.item.skipped}` }
  if (ptr.item.malformed !== undefined) throw new Error(`item pointer malformed: ${ptr.item.malformed}`)
  if (ptr.item.key) return null
  const read = readPolicyValue('actions.free', top)
  const value = read.absent || read.refused !== undefined ? 'read-only-probes' : read.value
  const note = read.absent ? 'NOTE — no policy kit resolves beside this hook, so actions.free reads read-only-probes'
    : read.refused !== undefined ? `NOTE — actions.free could not be read (${read.refused}), so it reads read-only-probes` : ''
  const cls = deriveActClass(data)
  const tool = data.tool_name
  const off = `this ${tool} ${cls} — the card of ${ptr.build} reads item — none.`
  const remedy = 'Run the act inside the item that owns it, or file it as an intake.'
  let admit = false
  let routes = {}
  if (value === 'read-only-probes') {
    if (cls === 'write' || cls === 'commit') routes = checkFreeRoutes(data, cls, top, ptr.build, env || {})
    admit = cls === 'read' || Boolean(routes.witness)
  } else if (value === 'item-reads-only') {
    const heads = TOOLS.includes(tool) ? scanCommandHeads(String((data.tool_input && data.tool_input.command) || ''), 0, { tool }) : []
    admit = cls === 'read' && heads.length > 0 && heads.every((c) => BOUNDARY_HEADS.includes(buildBaseName(c.head)))
  } else if (value === 'recorded-anything') {
    if (cls !== 'read') {
      const hit = resolveToplevel(top)
      const common = hit && resolveCommonDir(hit)
      if (!common) throw new Error(`no git common dir resolves at ${buildComparablePath(top)} to hold ${FREE_ACTIONS_LOG}`)
      fs.appendFileSync(path.join(common, FREE_ACTIONS_LOG), `${new Date().toISOString()} · ${sid} · ${cls} · ${tool} · item none\n`, 'utf8')
    }
    admit = true
  } else {
    return { deny: `actions.free reads ${JSON.stringify(value)}, none of read-only-probes, item-reads-only and recorded-anything, so it refuses ${off}\nSet the key to one of the three, or run the act inside the item that owns it.\n`, note }
  }
  if (routes.witness) return { witness: routes.witness, note }
  if (admit) return note ? { note } : null
  return { deny: `actions.free (${value}) refuses ${off}\n${remedy}\n${routes.lines || ''}`, note }
}

/**
 * main's run of the seventh check: prints and exits 2 on a refusal or a throw, else prints its lines and
 * returns. A refused COMMIT ends with renderCardPreconditions over all four rows, `itemRefused` set, after
 * the arm's lines and its note (KICK-aKeptRoute-2 S4); the refusal of any other act, and a throw's one
 * line, carry no list. A list that throws leaves the refusal standing with one line saying so.
 */
function runFreeAction(data) {
  let free = null
  try {
    free = checkFreeAction(data, process.env)
  } catch (e) {
    process.stderr.write(loadMessages().renderRefusal('hooks.scratch-guard.guard-threw.free-arm', { error: (e && e.message) || e, tool: data.tool_name }, __dirname))
    process.exit(2)
  }
  if (free && free.deny) {
    let list = ''
    try {
      if (deriveActClass(data) === 'commit') {
        const top = resolveRoleRoot(typeof data.cwd === 'string' ? data.cwd : '', process.env)
        const hit = top && resolveToplevel(top)
        const common = hit && resolveCommonDir(hit)
        if (!common) throw new Error('no git common dir resolves for this commit')
        list = renderCardPreconditions(readCardPreconditions({ sessionId: data.session_id, toplevel: hit.toplevel, common, itemRefused: true }))
      }
    } catch (e) {
      list = `Card preconditions not listed: ${String((e && e.message) || e).split(/\r?\n/)[0]}\n`
    }
    process.stderr.write(loadMessages().renderRefusal('hooks.scratch-guard.free-action.deny', {
      deny: free.deny.replace(/\n$/, ''), note: free.note || '', list: list.replace(/\n$/, ''),
    }, __dirname))
    process.exit(2)
  }
  if (free && free.witness) process.stderr.write(`scratch-guard: ${free.witness}\n`)
  if (free && free.unarmed) process.stderr.write(`scratch-guard: actions.free unarmed — ${free.unarmed}\n`)
  if (free && free.note) process.stderr.write(`scratch-guard: ${free.note}\n`)
}

function main() {
  let data
  try {
    data = JSON.parse(readStdin())
  } catch {
    process.exit(0)
  }
  if (data && data.hook_event_name === 'UserPromptSubmit') {
    try { writeSuiteGrant(data, process.env) } catch { /* never blocks a prompt */ }
    return
  }
  if (data && data.hook_event_name === 'SubagentStart') {
    // NEVER BLOCKS, NEVER SURFACES AN ERROR: a throw prints nothing. Returning rather than exiting
    // lets node flush a piped stdout, which process.exit does not wait for on every platform.
    let text = ''
    try {
      text = renderRouteContext(data, process.env)
    } catch {
      text = ''
    }
    if (text) process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: 'SubagentStart', additionalContext: text } }) + '\n')
    return
  }
  if (data && READ_TOOLS.includes(data.tool_name)) {
    // The main-loop read arm (TOOL-dBoundRoles-10 S2). It FAILS CLOSED for the main loop, as the write
    // gate does: a throw that admitted would be a silent off. A worker returns at step 1 and is never refused.
    let read
    try {
      read = checkDriverRead(data, process.env)
    } catch (e) {
      read = data.agent_type ? null : { deny: loadMessages().renderRefusal('hooks.scratch-guard.guard-threw.read-arm', { error: (e && e.message) || e, tool: data.tool_name }, __dirname) }
    }
    if (read && read.deny) {
      process.stderr.write(read.deny)
      process.exit(2)
    }
    if (read && read.witness) process.stderr.write(`scratch-guard: ${read.witness}\n`)
    process.exit(0)
  }
  // The grant-write refusal, FIRST on both write paths: a fixture repository under the temp root is a
  // sanctioned scratch root, so the scratch verdict and the write gate would each admit the write.
  const printGrantDenial = (targets) => {
    const hit = checkGrantWrite(targets)
    if (!hit) return
    process.stderr.write(loadMessages().renderRefusal('hooks.scratch-guard.suite-grant', { file: hit }, __dirname))
    process.exit(2)
  }
  if (data && WRITE_TOOLS.includes(data.tool_name)) {
    const input = data.tool_input || {}
    printGrantDenial([input.file_path || input.notebook_path])
    // FAILS CLOSED, unlike the two Bash checks below: a write gate that throws and admits is the
    // silent off D7 gives no bypass. spawn-guard.js keeps the same rule for its spec-audit kind (S8).
    let gate
    try {
      gate = checkRouted(data, process.env)
    } catch (e) {
      gate = { deny: loadMessages().renderRefusal('hooks.scratch-guard.guard-threw.write-gate', { error: (e && e.message) || e, tool: data.tool_name }, __dirname) }
    }
    if (gate && gate.deny) {
      process.stderr.write(gate.deny)
      process.exit(2)
    }
    if (gate && gate.witness) process.stderr.write(`scratch-guard: ${gate.witness}\n`)
    // The actions.free arm (KICK-dKeptSession-8 S6), once the write gate admitted; armed, it FAILS CLOSED.
    runFreeAction(data)
    process.exit(0)
  }
  if (!data || !TOOLS.includes(data.tool_name)) process.exit(0)
  const cmd = (data.tool_input && data.tool_input.command) || ''
  if (!cmd) process.exit(0)
  let grantTargets = []
  try {
    grantTargets = scanWriteTargets(cmd).map((t) => t.value)
  } catch {
    grantTargets = []
  }
  printGrantDenial(grantTargets)

  // The predicate is wrapped because a hygiene guard that THROWS is worse than one that misses: an
  // uncaught error exits 1, which surfaces noise on a command that was probably fine. Fail open and
  // stay consistent with the stdin handling above. The self-test pins this arm so the catch cannot
  // quietly become the normal path.
  // A throw in either of the first two checks skips what remains of THEM and nothing else: the
  // role-gate arm below still runs (TOOL-aOrientedCast-11 S6).
  let verdict = null
  try {
    verdict = checkCommand(cmd, process.env)
  } catch {
    verdict = null
  }
  if (verdict && verdict.bad.length > 0) {
    process.stderr.write(renderDeny(verdict.bad, verdict.allowed))
    process.exit(2)
  }
  // The orientation check, AFTER the scratch verdict and under the same fail-open wrap.
  let orient = null
  if (verdict) {
    try {
      orient = checkOriented(cmd, data)
    } catch {
      orient = null
    }
  }
  if (orient && orient.deny) {
    process.stderr.write(orient.deny)
    process.exit(2)
  }
  if (orient && orient.witness) process.stderr.write(`scratch-guard: ${orient.witness}\n`)
  // The role-gate arm, before the shell-write and actions.free arms after it, and it FAILS CLOSED for a role agent
  // as the write gate does: under a fail-open catch a defect in it would be a silent off (§8 F5). The
  // main loop is never refused by it; the actions.free arm, once armed, refuses the main loop too.
  let gate = null
  try {
    gate = checkRoleGate(cmd, data, process.env)
  } catch (e) {
    gate = data.agent_type ? { deny: loadMessages().renderRefusal('hooks.scratch-guard.guard-threw.role-gate', { error: (e && e.message) || e, tool: data.tool_name }, __dirname) } : null
  }
  if (gate && gate.deny) {
    process.stderr.write(gate.deny)
    process.exit(2)
  }
  if (gate && gate.witness) process.stderr.write(`scratch-guard: ${gate.witness}\n`)
  // The frame caller (TOOL-aCountedHours-26), for every caller, and it FAILS CLOSED for every caller: only a command
  // naming both of its words reaches the walk, so a defect in it holds nothing else.
  let frame = null
  try {
    frame = checkFrameCaller(cmd, data)
  } catch (e) {
    frame = { deny: renderFrameDeny(data, `${cmd} (the check threw: ${(e && e.message) || e})`) }
  }
  if (frame && frame.deny) {
    process.stderr.write(frame.deny)
    process.exit(2)
  }
  // The shell-write arm (TOOL-dBoundRoles-7), after the role-gate arm, and it FAILS CLOSED for a role
  // agent as that arm does (S6). The main loop is never judged by it, and never refused by its throw.
  let shell = null
  try {
    shell = checkShellWrites(cmd, data, process.env)
  } catch (e) {
    shell = data.agent_type ? { deny: loadMessages().renderRefusal('hooks.scratch-guard.guard-threw.shell-arm', { error: (e && e.message) || e, tool: data.tool_name }, __dirname) } : null
  }
  if (shell && shell.deny) {
    process.stderr.write(shell.deny)
    process.exit(2)
  }
  if (shell && shell.witness) process.stderr.write(`scratch-guard: ${shell.witness}\n`)
  // The leak rows (TOOL-aTetheredBrood-4), for every caller and after the role-gate arm, so a role
  // agent's following tail still reads P1. FAILS OPEN beside neighbours that fail closed: a fault in it
  // may not block a call, and the suite holds it to refusing. The functions are PASSED because
  // module.exports is assigned after main runs; `instead` is the rendered refusal, its rule line in it.
  let leak = null
  try {
    if (data.tool_name === 'Bash') leak = require('./leak-rows.js').checkLeak(cmd, { buildCommandView, scanCommandHeads, checkPollWait, readHeredocBodies, resolveKitDir, loadMessages })
  } catch { leak = null }
  if (leak) {
    process.stderr.write(leak.instead)
    process.exit(2)
  }
  // The actions.free arm (KICK-dKeptSession-8 S6), after the role-gate arm admits and before the
  // boundary step, so a refused act starts no boundary verb. Armed, it FAILS CLOSED.
  runFreeAction(data)
  // The item-boundary step, once every arm above admitted the call (KICK-dKeptSession-13 S7). It NEVER
  // REFUSES and fails open: a throw prints nothing. Returning rather than exiting lets node flush a piped
  // stdout, as the SubagentStart branch does.
  let context = ''
  try {
    context = checkItemBoundary(data, process.env)
  } catch {
    context = ''
  }
  if (context) process.stdout.write(JSON.stringify({ hookSpecificOutput: { hookEventName: 'PreToolUse', additionalContext: context } }) + '\n')
}


// TOOL-dBoundRoles-25 S4 — THE HELPERS TWO KITS READ, moved here from the retired agent limit hook (§8 F7). The
// roles kit's spawn guard (`<prefix>/roles/spawn-guard.js`) and this kit's own hooks read the marker reader,
// the args reader, the slug walk, the policy helper's locator and the sibling-kit resolver, and so does the
// review kit's spec-audit opt-in pack; a helper two kits read lives in this file's exports, over the roles
// kit's declared `requires_if` edge. ONE copy each, beside `readUnfencedLines`, which the marker reader walks.
// The `builds/<slug>` a repo-relative path sits under, or null: no `builds` segment, any `..`
// segment, or a spelling that is not repo-relative at all — absolute (`/…`, `X:…`) or `~`-rooted
// (round 2, R1). A direct spec-audit subject is repo-relative by the harness's own contract, and a
// slug walk over an absolute path answers the SLUG axis while a second checkout with the same slug
// sits on the ROOT axis it never asked about. One walk for every subject so containment cannot be
// tested one way (closing review F2).
function extractBuildSlug(p) {
  const q = String(p).replace(/\\/g, '/')
  if (q.startsWith('~') || /^([A-Za-z]:|\/)/.test(q)) return null
  const parts = q.split('/')
  if (parts.indexOf('..') !== -1) return null
  const i = parts.indexOf('builds')
  return i === -1 || !parts[i + 1] ? null : parts[i + 1]
}


// A Workflow call's structured `args`, parsed ONCE for rules 0 and 6: a JSON string is parsed, and
// anything that is not then a plain object — a string that does not parse included — is null. Rule 0
// admits on null, as it always has; rule 6 refuses on it.
function extractWorkflowArgs(data) {
  let a = data && data.tool_input && data.tool_input.args
  if (typeof a === 'string') {
    try { a = JSON.parse(a) } catch { return null }
  }
  return a && typeof a === 'object' && !Array.isArray(a) ? a : null
}

// The roles kit's `MARKER_RE` spelled again with the same named groups (brief I5), since a kit imports no
// sibling kit: `item=` is optional, so a marker written before it still matches (TOOL-dBoundRoles-17 S1).
const HANDOFF_MARK_RE = /^<!-- gov:handoff role=(?<role>\S+) build=(?<build>\S+) unit=(?<unit>\S+)(?: item=(?<item>\S+))? path=(?<path>\S+) role-sha=(?<roleSha>[0-9a-f]{12}) task-sha=(?<taskSha>[0-9a-f]{12}) -->$/

// Every line of `text` outside a fence, carriage returns stripped, that is a whole marker line with its
// fields in order: `{ line, role, build, unit, item, path, roleSha, taskSha }` each, read by group name;
// `item` is the field's string, `-` included, or null for a marker carrying none. The lines are the ones
// scratch-guard's `readUnfencedLines` yields, so a marker quoted inside handed content, which the renderer
// fences, is content and is not counted (TOOL-dBoundRoles-38 S4).
function extractHandoffMarker(text) {
  const out = []
  for (const [, raw] of readUnfencedLines(text)) {
    if (raw === null) continue
    const line = raw.replace(/\r/g, '')
    const m = HANDOFF_MARK_RE.exec(line)
    if (!m) continue
    const g = m.groups
    out.push({ line, role: g.role, build: g.build, unit: g.unit, item: g.item === undefined ? null : g.item, path: g.path, roleSha: g.roleSha, taskSha: g.taskSha })
  }
  return out
}

// TOOL-dFairHearing-43 S6 - found through `resolveKitDir`; a refusal reads as the absent helper, an empty path.
function resolvePolicyHelper() {
  try { return require('path').join(resolveKitDir('policy', 'policy-mirror.js', __dirname), 'policy-mirror.js') } catch { return '' }
}

// TOOL-dFairHearing-32 S25 — THE SIBLING-KIT RESOLVER, ported from `resolve_kit_dir.py` in gov's lib dir
// rung for rung, and held to it row for row by that dir's resolve-python.test.sh (§2k), so it cannot
// drift silently the way a hand port did (TOOL-aMendedFleet-102). The directory holding <anchor> of the
// kit gov homes at <home>: 1. a `.governance/install.json` row, at the root the nearest `.git` names,
// whose `path` is a file inside the tree and whose `source` ends <home>/<anchor>, or a `rendered` row
// whose template sits under <home>/ and whose `path` names <anchor>; a row whose path escapes the tree,
// holds `..` or names no file is skipped; 2. <here>/<home>/<anchor>, then <here>/../<home>/<anchor>;
// 3. a thrown Error naming the three places looked, its `receipt` the receipt's path.
// >>> resolveKitDir
function resolveKitDir(home, anchor, here) {
  const path = require('path')
  const fs = require('fs')
  const checkFile = (f) => { try { return fs.statSync(f).isFile() } catch { return false } }
  here = path.resolve(here)
  let root = here
  for (let d = here; ; d = path.dirname(d)) {
    if (fs.existsSync(path.join(d, '.git'))) { root = d; break }
    if (path.dirname(d) === d) break
  }
  const receipt = path.join(root, '.governance', 'install.json')
  let rows = []
  try {
    const data = JSON.parse(fs.readFileSync(receipt, 'utf8'))
    rows = data && typeof data === 'object' && Array.isArray(data.files) ? data.files : []
  } catch { rows = [] }
  for (const row of rows) {
    if (!row || typeof row !== 'object' || Array.isArray(row) || !row.path) continue
    const src = String(row.source || '').split('/')
    const n = src.length
    const made = row.role === 'rendered' && String(row.path).split('/').pop() === anchor
    if (!(n >= 2 && src[n - 2] === home && (src[n - 1] === anchor || made))) continue
    const hit = path.resolve(root, String(row.path))
    const rel = path.relative(root, hit)
    const inside = rel !== '' && !path.isAbsolute(rel) && rel.split(path.sep)[0] !== '..'
    if (checkFile(hit) && inside && !String(row.path).split(/[\\/]/).includes('..')) return path.dirname(hit)
  }
  const probes = [path.join(here, home), path.join(path.dirname(here), home)]
  for (const cand of probes) if (checkFile(path.join(cand, anchor))) return cand
  const renderPosix = (f) => f.split(path.sep).join('/')
  const e = new Error(`no ${home} kit holding ${anchor} in this install: looked in ${renderPosix(receipt)}, ${renderPosix(probes[0])} and ${renderPosix(probes[1])}`)
  e.receipt = receipt
  throw e
}
// <<< resolveKitDir

/**
 * The hooks kit's `render-message.js`, loaded once through `resolveKitDir`, for this kit's hooks to render
 * their messages from the `messages.json` beside them (TOOL-dWellOiledMachine-964 S5). A byte copy of the unattended
 * kit's run-lease.js#loadMessages, held equal to it by resolve-python.test.sh: where the load throws, a stand-in
 * whose texts name the key and `render-message.js not loaded`, its refusal still ending with the rule line, so a
 * missing module never turns a refusal into an admit. A plain require would throw inside main's fail-closed
 * catches, which compose their own refusal through this, and admit the call.
 */
function loadMessages() {
  if (!loadMessages.at) {
    try {
      loadMessages.at = require(path.join(resolveKitDir('hooks', 'render-message.js', __dirname), 'render-message.js'))
    } catch {
      const why = 'render-message.js not loaded'
      loadMessages.at = {
        renderRefusal: (key) => `BLOCKED by ${String(key).split('.')[1]}: message ${key} unavailable (${why})\nrule — ${String(key).split('.')[2]}\n`,
        renderMessage: (key) => `message ${key} unavailable (${why})`,
      }
    }
  }
  return loadMessages.at
}

if (require.main === module) main()
module.exports = { resolveToplevel, resolveCommonDir, checkCommand, buildCommandView, readHeredocBodies, buildComparablePath, resolveAllowedRoots, readFrontMatterKey, ANCHOR_MODES, KIT_SCRATCH_GUARD_VERSION, checkRouted, checkBuildable, extractRouteUnits, readConfKey, checkUnarmed, readCard, WRITE_TOOLS, ROUTE_CONF, renderRouteContext, ROUTE_CONTEXT_CAP, loadRoleIndex, checkRoleGoverned, ROLE_INDEX, checkStatusOnlyEdit, buildEditResult, checkRoleGate, checkFrameCaller, checkWriteClass, checkRoleClass, checkPollWait, SHELL_RESERVED_WORDS, scanCommandHeads, SHELL_READERS, scanShellReads, resolveRoleRoot, RUN_STATE_FILE, readDispatchedUnits, readOpenReds, checkRedLane, readUnfencedLines, scanWriteTargets, checkShellWrites, extractTaskSection, buildTaskDigest, readWorkOrderAllowance, readWorkOrderText, checkRoutedEntry, checkDriverRead, RUN_ID_RE, WORKFLOW_RUNS_DIR, resolveSessionDir, KIT_AGENT_CAP_VERSION, extractBuildSlug, extractWorkflowArgs, HANDOFF_MARK_RE, extractHandoffMarker, resolvePolicyHelper, resolveKitDir, checkItemBoundary, deriveActClass, readItemPointer, checkFreeAction, buildGitShaped, readPolicyValue, readCardPreconditions, renderCardPreconditions, loadMessages, buildNativePath }
