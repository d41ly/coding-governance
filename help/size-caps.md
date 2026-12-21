# The size caps, one switch: `budgets.enforce`

**What it is.** Many gates refuse a file for being too big: the charter template over 48 KiB, a
guide over its byte or line cap, a manifest line over 400 bytes, a role body over its slot's ceiling.
Every such cap now reads ONE switch in the policy file, `budgets.enforce`, and it **warns** by <!-- usage: policy:budgets.enforce 7c00d9a7 -->
default: a file over its cap prints a `BUDGET WARN` line and the gate passes. Set the switch to
`refuse` and every cap refuses as it used to. A cap you want refusing whatever the switch says goes
in `budgets.pinned`. <!-- usage: policy:budgets.pinned 35ca426c -->

The caps are listed, one row each, in the census `tools/policy/caps.toml`: the name a cap goes by
under `budgets.*`, its class, its unit, the gate that measures it and where its value is declared <!-- usage: policy:budgets.* 64ab2df1 -->
today. The policy kit's `budgets.py` answers every gate's question, so the switch and the pins live
in one place.

## How to use it

- **Keep the default.** With no `[budgets]` table, `budgets.enforce` is `warn`. A breach prints, for
  example:

  ```text
  BUDGET WARN — AGENTS.md · AGENTS.md · 20481 bytes over 20480 · budgets.enforce is warn
  gate-warn	size	AGENTS.md	AGENTS.md · 20481 bytes over 20480
  ```

  The second line is the `gate-warn` marker, TAB-separated: the class `size`, the file the warning
  measured and what it found. Every size warning prints one after its own line, so a passing bar
  shows the warning instead of hiding it inside a green leg: the runner prints it as
  `GATE warn  <leg>  (<file>: <what it found>; grown by <unit>)` before its closing line, counts it
  there as `(1 warned)`, and records it in the run's verdict. The unit is the newest specced unit
  whose commits touched the file, which may not be the one that grew it. The bar finds the unit of
  every warned file with one python process, not one process per file.

- **A role body that grew still refuses under `warn`.** The `roles catalogue` leg's R5 measures each
  role's static block against its `budget`. Under `warn`, a role over its budget whose source your
  repository owns and grew since the compare base is a defect:

  ```text
  roles: tools/roles/agents/gov-x.agent.md: R5 — static block is 9400 bytes, over its 9306-byte ceiling, and its source grew from 8100 to 8194 bytes since 1a2b3c4d (merge-base of HEAD and origin/main): trim it or raise its budget
  ```

  Trim the role or raise its `budget:` in the same diff; raising it is never read as growth, since
  the front matter's `budget` key is left out of both sizes, as carriage returns are. A body line
  opening `budget:` counts. A role over its budget whose source did not grow keeps the `BUDGET WARN`
  line. Growth through the charter excerpt or a rules line is not graded.

  The install receipt, `.governance/install.json`, decides who owns a role file. You own it where its
  row has the role `adopter-owned` or the evidence `unattributed`, since that row records your own
  bytes, and otherwise once its bytes differ from the ones its row records, line endings apart. So an
  install or update of the roles kit is never a growth defect, however much longer the new role is.
  The warning stays and says why:

  ```text
  BUDGET WARN — role-body · tools/roles/agents/gov-x.agent.md · 9400 bytes over 9306 · budgets.enforce is warn; growth not graded: kit-owned source, its bytes the ones .governance/install.json records
  ```

  The same `; growth not graded:` names the reason where the receipt is missing or has no row for the
  file, the compare base does not resolve (no remote, or no fetched default branch), the base holds
  no roles kit, or a git read of the base fails.

  Two files you edited still read as kit-owned, so their growth is not graded until you edit them
  again: one an update merged gov's changes into, and one whose edit the adoption recorded as gov's,
  because you adopted it with `--pin` or while the edit was unstaged.

- **Make every cap refuse:**

  ```toml
  [budgets]
  enforce = "refuse"
  ```

- **Keep one cap refusing under `warn`:** name it in `budgets.pinned`, by its census name:

  ```toml
  [budgets]
  pinned = ["AGENTS.md", "manifest-line"]
  ```

  The refusal names the rule that set it, `budgets.pinned names it` or `budgets.enforce is refuse`.

- **Ask what a cap is:** `python tools/policy/budgets.py resolve AGENTS.md` prints one row, <!-- usage: script:tools/policy/budgets.py#resolve cfbc2b02 -->
  `<cap> <value> <mode> <source>`, tab-separated. `python tools/policy/budgets.py check AGENTS.md
  25000` prints the verdict line and exits 1 when it refuses. Both read the policy file **as
  committed at the landed revision**, as `policy.py get` does, never your working tree.
- **Ask where a cap's value lives:** `budgets.py home codex-instructions`, run in the repository,
  prints one row, `<cap> <home> <value>`, tab-separated: the census row's home as `caps.toml` spells
  it, and for a `constant:` home the integer its file assigns, read from your working tree; `-` for
  any other home. A cap with no census row, or a constant its file does not assign as an integer,
  refuses with exit 2, naming the file. The size gate reads Codex's limit for the charter this way.

## Which caps sit outside the switch

A cap whose consumer drops what is over it, or a check of correctness, is no size budget, and the
switch never reaches it:

- **consumer limits** keep their own behaviour: the orientation card's 8192 bytes, Codex's 32 KiB of
  project instructions (the render's harness limit, which refuses a charter past it), a runlog record, a codebase-map
  feature card and a hook's 10000-character context.
- **correctness checks** keep refusing under `warn`: the template-size gate's checks 3, 5 and 6 (a
  record or a declared limit that is not a number, and a document whose own `**Budget:` line disagrees
  with its row), the spec-token checker's refusal of a limits row that is not a number, and the
  charter's cited files outside any cap.
- **exempt** caps never reach the switch and can never be pinned: the memory slices a work order hands
  a role, `handoff.py render --read <key>`, summed against `memory.item-budget` and answered by
  `memory.over-budget` alone, so `budgets.enforce = "refuse"` never refuses a render over them.

`budgets.pinned` refuses a name outside the switch, and a name the census does not hold.

## Where each cap's value is declared today

No value moved: every cap keeps the value its home holds.

- **The template-size limits file**, `tools/template-size-limits.txt`, holds the charter template,
  `AGENTS.md`, the kickoff engine, the build method, the unattended protocol and Skill, and the class
  row for every live spec. `budgets.py` is its one reader, at the landed revision, so under `refuse`
  or a pin a raise lands before the growth it pays for.
- **`.memory-tree.conf`** holds the memory tree's guide, index, build README, dossier and entry caps
  and the universal-gotchas budget, each falling back to the hygiene engine's own default.
- **A declaration beside its gate** holds the line-length rows and the build README's slot ceilings.
- **A constant in the gate** holds the rest: role bodies, the one-line rule, the roster line, the
  manifest's caps and the recall export.
- **A policy key** holds one family: `code-slot`, the code block a role's handoff carries, takes its
  value from `memory.code-budget`, `16k` or 16,000 bytes by default. Its census home reads
  `policy:memory.code-budget`, a form only a family row may take, so `budgets.code-slot` can never be
  a second home for the same value; set the key instead.

A cap can take a value from the policy file too, `budgets."AGENTS.md" = 21000` say, but a cap held
both there and in its legacy home refuses rather than picking one, and a family cap (line lengths,
README slots, role bodies, the code slot, one value per subject) takes no value from the policy file at all. A
value of `0` means unchecked, as it does in every legacy home; a negative value or one that is not a
whole number makes the file invalid.

## Without the policy kit

A gate that finds no policy kit beside it, or no python launcher to run it with, refuses every breach
as it did before, and says once why. When the policy reader itself refuses, two remotes and no
`GOV_REMOTE` say, the gate still answers, and every cap refuses a breach, never warns: the refusal is
printed once beside the verdict, and where the landed revision could not be read at all the cap's
value is the one its gate holds.

## In a repository that installed the policy kit

The policy check holds every census row to the gate that measures it, but a repository holds only
the gates of the kits it installed. A row whose gate coding-governance never ships, marked
`ships = false` in the census, prints `cap census: <name> · enforcer not shipped`; a row whose kit
your install receipt, `.governance/install.json`, does not list prints
`cap census: <name> · kit <kit> not installed`. Neither is a failure. A row whose kit is installed
but whose gate file is missing from where that kit installs it, the row's `installed` path, is one.
