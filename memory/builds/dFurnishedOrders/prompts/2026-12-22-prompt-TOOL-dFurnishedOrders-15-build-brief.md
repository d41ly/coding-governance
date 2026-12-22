# Build brief: dFurnishedOrders, every unit of the build run

**Serves:** research TOOL-dFurnishedOrders-15
**Caused-by:** TOOL-dFurnishedOrders-15

## The prompt

> /unattended dFurnishedOrders

The owner's invocation, 2026-12-22. The mandate is the build README at BASE `5a2644f0`: this is the build run, it builds every carried unit and defers none again.

## The brief

### Goal

Build the one unit your task names, from its spec, on this branch, and commit it.

### Items

1. The spec is the design. It was written at an earlier base, so re-ground every path, symbol and count it names on HEAD, and build what its goal and acceptance criteria require where a detail has moved.
2. Cite nothing by line number that you did not just read. Units earlier in the build order have landed on this branch, and their commits are your ground: `git log --oneline 5a2644f0..HEAD`.
3. Where the spec calls a parent's section that is absent at HEAD, that is a divergence, handed back as your task says.
4. Re-render every generated file your change stales with its own `--write`, in the same commit.
5. The run decided what these units' specs leave open; where your unit is named, build to the decision and record the deviation it makes:
   - `TOOL-dFurnishedOrders-15`: `derive_return_arms` yields no triple for a `[return.<name>]` table that declares no `outcome`, and refuses nothing for it. Unit 31 makes such a table a field table.
   - `TOOL-dFurnishedOrders-7`: the JSON line of `route-repair` carries `reoffer` beside S6's keys, which AC4 reads.
   - `TOOL-dFurnishedOrders-9` AC3: arm 1 prints the ghost actor's `pending` line naming `gov-ghost`, as the landed `role-pending` fixture has it, and refuses nothing. `undeclared` lists the item and no role's row holds it.

### Acceptance

Each criterion in the spec's section 6, observed by a probe of your own code. Record the observations in the unit's acceptance ledger where the spec or the hook asks for one.

### Gates

The spec's section 7 is the close's list, not yours. Run no bar, no gate leg and no `*.test.sh` suite; no slow suite has the owner's opt-in. A new arm is written, and its RED-first reading is the main loop's.

### Non-goals

The spec's section 3. No spec edit but the status flip in your own commit, no push, no merge.

### Limitations

- Write only under the declared write set. A path you need beyond it is declared with the driver's `--dispatch` before you touch it.
- The unattended kit's own self-test suites are waived for this landing (owner, 2026-10-20); a criterion only they could observe is recorded as amended by that rule.
- A kit version line is the lander's to mint: do not bump one.
- The commit message ends, in this order and with nothing after it: `Pass: <unit-id>`, the `Gov-Session:` line your hook writes if any, then `Co-Authored-By: Claude Opus 5 <noreply@anthropic.com>`. If the hook appends `Gov-Session:` last and check 49 refuses, write that line yourself above the co-author line.
- Never `git stash`. Never kill a process you did not start.
- Before you commit, clear four classes the fast legs refuse. A tracked file under `tools/` never spells another kit's path, `tools / "<kit>" / "<file>"` included: glob for the file, `next(tools.glob("*/<file>"))`, or use `resolve_kit_dir`.
- A record states no bare figure such as a count or a size: leave it out, or pin it on its line with a `path#symbol` or a unit id.
- A record or a shipped text cites a method section by its tag, `doc.build-method#<anchor>`, and code as `path#symbol`, never `path:line` or a section number.
- Run `python tools/roles/check_roles.py` only at the main loop: the hook refuses it to you. Say in your return that it is owed, and do not work around it.
