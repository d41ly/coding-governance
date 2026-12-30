# Kits: making one, and which wiring legs you lose

**What it is.** A kit is a directory under the tool root holding a `kit.toml`, the descriptor the
deployer installs it from. `kit-schema.toml` in the playbook kit declares every key a descriptor may
carry, one gate leg, `kit conformance`, grades every descriptor in the tree against it, and one factory
writes a new kit that gate accepts.

## Make a kit

- **Run the factory**, naming the kit, the layer it belongs to, a row of the playbook kit's
  `layers.toml`, and in one line what the kit is for:

  <!-- run: no — it writes a kit into the tree it runs in -->
  ```bash
  python tools/playbook/core.py new tool-kit my-kit --layer layer.flow --purpose "what my kit does for you"
  ```

  <!-- usage: script:tools/playbook/core.py#new a1f90a64 -->

  It writes `tools/my-kit/kit.toml`, a `README.md` opening with the kit's `gov:kit` version marker, and
  `my_kit.py` holding the version constant the descriptor names. In a tree that holds the deployer it
  also adds the kit's `[[entry]]` row to the registry. A name a kit, a directory or a retired row
  already holds is refused, and so is a layer `layers.toml` has no row for and a purpose that is blank or
  longer than one short line; a refusal writes nothing.
- **Then fill the descriptor in**: `requires` for a kit yours cannot run without, `resolves` for one it
  looks for and does less without, `records` for the record kinds it writes, `policies` for the policy
  keys it reads, and `[check]` for the command that proves an install still matches what it renders.

## Read a red

A `kit conformance` red names the descriptor and the key:

```
kit-factory: red · unknown-key · kit my-kit (tools/my-kit/kit.toml) · key `requries` is no field of tools/playbook/kit-schema.toml · remedy: declare it there with its reader, or drop it
```

- **No `purpose`**: every descriptor says in one line what its kit is for, right after its `id`.
- **A version declared `none`** is refused on a kit that ships a file: give it a constant.
- **A sibling kit probed for and named nowhere**: a file calls `resolve_kit_dir` on a kit that
  `requires`, `requires_if` and `resolves` all leave out. List it in `resolves`, or in `requires` where
  a miss stops your kit from working.
- **`not graded here`** is no red: your tree holds no record registry, policy catalogue or sibling kit
  for that arm to read.

Every kit in install order, each after the kits it requires:

<!-- run: no — a scratch adopter installs the default kits only, so the list is not this one's -->
```bash
python tools/playbook/kit_factory.py --list
```

<!-- usage: script:tools/playbook/kit_factory.py b6d59f2d -->

## A kit you never receive

Two kits in gov carry `installable = false` in their descriptor and on their registry row: `lib`, the
shared primitives every kit carries as inline copies, and `govkit`, the deployer itself. Each says why in
`why_not_installable`. You have nothing to select or update for either: a primitive reaches you inside the
kits you take, and you run the deployer from a gov checkout.
<!-- usage: entry:lib -->
<!-- usage: entry:govkit -->

- `--all` leaves them out, and `--kits lib`, or `lib` in your `deploy.toml`'s `kits`, is refused with that reason:

  ```
  govkit: --kits names lib (gov-internal: copy-installed kits carry its primitives inline, so nothing reaches for this directory in a target): a target never receives an entry marked not installable
  ```
- A `kit:` fence in the charter template that names one is refused at the render, since no selection could keep it.
- `kit conformance` holds such a descriptor to its mark: it says why, every file row is `project-owned`, and it
  declares no gate leg.

The mark is for a directory gov keeps for itself. A kit you may take but that `--all` leaves out is
`selectable = "conditional"` instead.

**In gov, a shared primitive is one `[[inline]]` row** of `tools/lib/kit.toml`: its marker word, the file holding
the one copy you edit, and the path prefix that is no copy. Edit that file and render the copies again:

<!-- run: no — the shared primitives sit in gov's own checkout, which a scratch adopter lacks -->
```bash
python tools/lib/inline_blocks.py --write
```

<!-- usage: script:tools/lib/inline_blocks.py 2c0463bc -->

## Grade the versions, in gov

Only gov mints and grades kit versions, so this command runs in gov's own checkout. It holds every kit's
version line well formed, every `gov:kit` marker equal to its kit's constant, every shipped byte that moved
since the base dated by a bump, and the charter template's one marker in place:

<!-- run: no — it grades gov's own registry and history, which a scratch adopter lacks -->
```bash
python tools/govkit/govkit.py version --base origin/main
```

<!-- usage: verb:govkit.py:version bebf93d9 -->

With no `--base` and outside a push, a kit that moved with no bump reads `owed at the lander` and passes,
since the lander writes the bump.

## Register an adopter, in gov

Gov keeps one row per project it ships into, in `tools/govkit/adopters.toml`, which never leaves gov's
checkout. A row holds a neutral `key`, the project's `names`, and, once registered, its `remote`, its
`branch` and its `grant`. No file gov ships may spell a name from the register: `govkit.py selfcheck`
fails and tells you to cite the key instead.

Run this when gov first ships into a project, and again when its remote, branch or grant changes:

<!-- run: no — it writes gov's own register, which a scratch adopter lacks -->
```bash
python tools/govkit/govkit.py register --key ab --name "Example" --remote https://example.invalid/owner/repo.git --branch main --grant read
```

<!-- usage: verb:govkit.py:register 74a854a8 -->

- **It asks the remote first.** The row is written only after the branch answers, and the line it prints
  names the commit it read. A remote that does not answer, or holds no such branch, leaves the file as it was.
- **`--grant` is a scope, never a secret**: `read`, or `branch-push` where the project lets gov push a branch
  to it. A `branch-push` is recorded as declared, since only a push can prove it.
- **A URL carrying a password or a token is refused** before the remote is asked, and is never printed.
- **A key already in the register** has its row updated, and a new `--name` is added to that row's names. To give it another
  `--remote`, add `--move-remote` at the end: without it the command is refused, since every offer goes where the row says.
- **A key is a lower-case word**: letters, digits, `-` and `_`. A key, a name, a branch or a remote that git or the file could not hold
  is refused, and nothing is written.
- **Until you register a project it reads as unregistered**, never as up to date. Commit the row afterwards.

## What your next `update` changes

- **Your kits' wiring legs become one.** These legs, each where you held its kit, leave your gate manifest:
  `cleanup skill wiring`, `drift-audit wiring`, `lexicon wiring`, `memory-recall skill wiring`,
  `playbook render wiring`, `process-monitor wiring`, `roles render wiring`, `run-gates wiring`,
  `runlog skill wiring` and `unattended skill wiring`. `kit wiring (every descriptor's check)` joins it with
  the run-gates kit. It runs each installed kit's own `[check]` and prints one line per kit, so a red
  names the kit to look at:

  ```
  kit-wiring: ok   lexicon · 4s
  kit-wiring: RED  runlog · exit 1 · tools/runlog/kit.toml [check]: bash tools/runlog/adopt-runlog.sh --check · 1s
  kit-wiring: 2 check(s) run · 1 red · 0 kit(s) declare none
  ```

  A kit whose check stays red until you fill something in, such as an unratified lexicon table, reds
  this leg until you do, as it did its own.
- **`kit version markers` and `verdict epoch (kit version dates the engine)` leave** with the
  script each one ran. Kit versions are minted and graded in gov, so your copy of a kit has nothing left to
  check there. `update` releases the retired `check-kit-versions` kit and writes an order naming each file
  gov has stopped shipping.
- **A kit you made yourself owes a `purpose`.** `kit conformance` reds one whose `kit.toml` has none: add the
  line after its `id`, saying what the kit is for.
- **`playbook placeholder catalogue` leaves** too. `check-placeholders.sh --check <a> <b>` stays, for
  two filled files of your own.
